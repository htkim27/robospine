"""Draw a run's MP4 from the states that sim_recorder.py saved. Runs in the simulator's Python.

    render_video.py <run folder> [--label TEXT] [--out video.mp4]

The scene is opened again with the run's task and seed, its first state is compared with the recorded one, and every
recorded state is drawn: nothing is simulated again. One frame per control step at 20 fps, so the video runs at the
robot's own speed; the time the model spent thinking is not in it. The three pictures are the cameras the model can look
through (left, right, wrist); below them is the cell (the model's code) that was moving the robot. Writes ``video.mp4``,
``thumb.jpg`` and ``video.json``.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys

HERE = str(Path(__file__).resolve().parent)
sys.path[:] = [p for p in sys.path if p != HERE]

import mujoco  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

FPS = 20
SIDE, STRIP = 360, 120  # a camera picture's size; the height of the text below the pictures
CAMERAS = ("robot0_agentview_left", "robot0_agentview_right", "robot0_eye_in_hand")
WIDTH, HEIGHT = SIDE * len(CAMERAS), SIDE + STRIP
FONTS = ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")
INK, DIM, PANEL = (235, 238, 242), (150, 158, 170), (22, 25, 31)
GOOD, BAD = (74, 200, 120), (235, 110, 90)


def font(size: int):
    for path in FONTS:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


def read_states(folder: Path) -> tuple[dict, np.ndarray]:
    header = json.loads((folder / "header.json").read_text())
    raw = np.fromfile(folder / "states.bin", dtype=np.float64)
    columns = header["columns"]
    return header, raw[: len(raw) // columns * columns].reshape(-1, columns)  # a cut last row is dropped


def read_cells(run: Path) -> list[dict]:
    cells = []
    for path in sorted((run / "record").glob("*/cells.jsonl")):
        cells += [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    return cells


def cell_at(cells: list[dict], step: int) -> dict | None:
    """The cell that made control step ``step`` (steps count from 1)."""
    for cell in cells:
        if (cell.get("step_before") or 0) < step <= (cell.get("step_after") or 0):
            return cell
    return None


class Panel:
    def __init__(self, label: str, header: dict, rows: int):
        self.label, self.header, self.rows = label, header, rows
        self.big, self.small, self.code = font(18), font(14), font(12)

    def draw(self, pictures: list[np.ndarray], step: int, success: bool, cell: dict | None) -> Image.Image:
        out = Image.new("RGB", (WIDTH, HEIGHT), PANEL)
        for i, picture in enumerate(pictures):
            out.paste(Image.fromarray(picture), (i * SIDE, 0))
        d = ImageDraw.Draw(out)
        x, y = 12, SIDE + 10
        d.text((x, y), self.header["task"], font=self.big, fill=INK)
        d.text((x, y + 26), f"seed {self.header['seed']}  {self.label}", font=self.small, fill=DIM)
        d.text((x, y + 48), f"step {step}/{self.header['horizon']}   {step / FPS:.1f} s", font=self.small, fill=INK)
        if success:
            d.text((x, y + 72), "SUCCESS", font=self.big, fill=GOOD)
        elif step == self.rows - 1:
            d.text((x, y + 72), "FAILED", font=self.big, fill=BAD)
        if cell:
            d.text((SIDE, y), f"cell {cell['cell']}", font=self.small, fill=DIM)
            lines = [line for line in cell["code"].splitlines() if line.strip() and not line.strip().startswith("#")]
            shown = lines if len(lines) <= 6 else lines[:5] + [f"... {len(lines) - 5} more lines"]
            for i, line in enumerate(shown):
                d.text((SIDE + 60, y + 1 + 16 * i), line[:100], font=self.code, fill=INK)
        return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run", type=Path)
    ap.add_argument("--label", default="")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--stills", type=Path, default=None, help="only write one picture per camera (to choose a view)")
    args = ap.parse_args()
    from hexashell.benches.robocasa.sim import CasaSim

    header, states = read_states(args.run / "sim")
    sim = CasaSim(header["task"], size=header["size"], split=header["split"])
    sim.reset(header["seed"])
    m, d = sim.model, sim.data
    nq, nm = header["nq"], header["nmocap"]
    drift = float(np.abs(states[0][2:2 + nq] - d.qpos).max()) if m.nq == nq else float("inf")
    if drift > 1e-9:
        sys.exit(f"the scene that opened is not the recorded one (qpos differs by {drift:.3g})")

    visual = [json.loads(line) for line in (args.run / "sim" / "visual.jsonl").read_text().splitlines()]

    def show(row: np.ndarray) -> None:
        d.qpos[:] = row[2:2 + nq]
        d.mocap_pos[:] = row[2 + nq:2 + nq + 3 * nm].reshape(nm, 3)
        d.mocap_quat[:] = row[2 + nq + 3 * nm:].reshape(nm, 4)
        while visual and visual[0]["step"] <= row[0]:
            change = visual.pop(0)
            getattr(m, change["array"])[change["rows"]] = change["values"]
        mujoco.mj_forward(m, d)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for k in (0, len(states) // 2, len(states) - 1):
            show(states[k])
            for i in range(m.ncam):
                name = m.camera(i).name
                Image.fromarray(sim.env.sim.render(width=SIDE, height=SIDE, camera_name=name)[::-1]).save(
                    args.stills / f"{k:04d}_{name}.jpg")
        return

    out = args.out or args.run / "video.mp4"
    cells, panel = read_cells(args.run), Panel(args.label, header, len(states))
    part = out.with_suffix(".part.mp4")
    ffmpeg = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r",
         str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "26", "-pix_fmt", "yuv420p", "-threads",
         "4", "-movflags", "+faststart", str(part)], stdin=subprocess.PIPE)
    frame = None
    for row in states:
        show(row)
        step = int(row[0])
        pictures = [sim.env.sim.render(width=SIDE, height=SIDE, camera_name=name)[::-1] for name in CAMERAS]
        frame = panel.draw(pictures, step, bool(row[1]), cell_at(cells, max(step, 1)))
        ffmpeg.stdin.write(frame.tobytes())
    ffmpeg.stdin.write(frame.tobytes() * FPS)  # hold the last picture for a second
    ffmpeg.stdin.close()
    if ffmpeg.wait() != 0:
        sys.exit("ffmpeg failed")
    part.rename(out)
    frame.save(out.with_name("thumb.jpg"), quality=85)
    out.with_suffix(".json").write_text(json.dumps(
        {"frames": len(states) + FPS, "steps": int(states[-1][0]), "fps": FPS, "cameras": CAMERAS,
         "initial_state_error": drift}, indent=1) + "\n")
    print(out)


if __name__ == "__main__":
    main()
