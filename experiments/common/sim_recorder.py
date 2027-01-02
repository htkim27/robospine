"""Record what the simulator shows at every control step, without changing HexaShell or the episode.

Runs the simulator server that HexaShell asked for (``-m <module> <fd>``) with ``CasaSim.reset`` and
``CasaSim.step`` wrapped. Nothing is rendered here: the joint positions are appended to a file, and
``render_video.py`` draws them after the episode. Files in ``$RUA_SIM_RECORD``:

- ``header.json``   task, seed, split, kitchen, row layout, a check value of the initial state
- ``states.bin``    float64 rows: step, success, qpos, mocap_pos, mocap_quat (row 0 is the reset)
- ``visual.jsonl``  model arrays that changed what is seen (colours, sizes), with the step they changed at

Rows are written as they happen, so an interrupted episode keeps the part that ran.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import runpy
import sys

HERE = str(Path(__file__).resolve().parent)
sys.path[:] = [p for p in sys.path if p != HERE]  # this folder's modules are not the simulator's

import numpy as np  # noqa: E402

VISUAL = ("geom_rgba", "site_rgba", "mat_rgba", "geom_matid", "geom_size", "site_size", "body_pos", "body_quat",
          "light_active")


class Recorder:
    def __init__(self, folder: Path):
        self.folder = folder
        self.states = None
        self.visual = None
        self.last: dict[str, np.ndarray] = {}

    def begin(self, sim, seed: int) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        if self.states:
            self.states.close()
            self.visual.close()
        m, d = sim.model, sim.data
        header = {"task": sim.task, "seed": int(seed), "split": sim.split, "size": sim.size, "facts": sim.facts,
                  "horizon": sim.horizon, "nq": int(m.nq), "nmocap": int(m.nmocap),
                  "columns": 2 + int(m.nq) + 7 * int(m.nmocap), "dtype": "float64",
                  "qpos_abs_sum": float(np.abs(d.qpos).sum())}
        (self.folder / "header.json").write_text(json.dumps(header, indent=1, default=str))
        self.states = open(self.folder / "states.bin", "wb", buffering=0)
        self.visual = open(self.folder / "visual.jsonl", "w", buffering=1)
        self.last = {name: getattr(m, name).copy() for name in VISUAL}
        self.row(sim)

    def row(self, sim) -> None:
        d = sim.data
        self.states.write(np.concatenate([[sim.steps, float(sim.success)], d.qpos, d.mocap_pos.ravel(),
                                          d.mocap_quat.ravel()]).astype(np.float64).tobytes())
        for name, before in self.last.items():
            now = getattr(sim.model, name)
            if not np.array_equal(now, before):
                rows = np.flatnonzero((now != before).reshape(len(now), -1).any(axis=1))
                self.visual.write(json.dumps({"step": sim.steps, "array": name, "rows": rows.tolist(),
                                              "values": np.asarray(now[rows]).tolist()}) + "\n")
                self.last[name] = now.copy()


def install(folder: Path) -> None:
    from hexashell.benches.robocasa import sim as S

    recorder = Recorder(folder)
    reset, step = S.CasaSim.reset, S.CasaSim.step

    def recorded_reset(self, seed):
        facts = reset(self, seed)
        recorder.begin(self, seed)
        return facts

    def recorded_step(self, action):
        before = self.steps
        going = step(self, action)
        if self.steps != before:
            recorder.row(self)
        return going

    S.CasaSim.reset, S.CasaSim.step = recorded_reset, recorded_step


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "-m":
        sys.exit("usage: sim_recorder.py -m <server module> <fd>")
    install(Path(os.environ["RUA_SIM_RECORD"]))
    module, sys.argv = sys.argv[2], sys.argv[2:]
    runpy.run_module(module, run_name="__main__", alter_sys=True)
