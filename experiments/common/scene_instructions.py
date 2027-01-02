"""Write the instruction of every scene of an experiment. Runs in the simulator's Python; asks no model.

    scene_instructions.py <out folder> TASK SEED...      # writes <out folder>/<task>_s<seed>.txt

The instruction names objects and places that differ between seeds, so experience is looked up per scene.
"""

from pathlib import Path
import sys

HERE = str(Path(__file__).resolve().parent)
sys.path[:] = [p for p in sys.path if p != HERE]

from hexashell.benches.robocasa.sim import CasaSim  # noqa: E402

out, task, seeds = Path(sys.argv[1]), sys.argv[2], [int(s) for s in sys.argv[3:]]
out.mkdir(parents=True, exist_ok=True)
for seed in seeds:
    target = out / f"{task}_s{seed}.txt"
    if target.exists():
        continue
    sim = CasaSim(task, split="pretrain50")
    target.write_text(sim.reset(seed)["instruction"] + "\n")
    print(task, seed, target.read_text().strip(), flush=True)
    sim.close()
