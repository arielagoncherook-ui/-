"""Build clean board snapshots (lecturer removed) from sampled frames.

Usage:  python -P הקלטות/tools/board_clean.py "הקלטות/הרצאה 4.mp4" [window_sec=120] [interval_sec=5]
Needs frames_raw/ from board_frames.py. For each time window it takes the per-pixel
MEDIAN of the frames, which removes the moving lecturer and keeps the static board.
Then it keeps the last snapshot of each "board state" (before the board changes a lot,
e.g. erasure). Output: <name>/board_clean/NN_h-mm-ss.jpg
"""
import sys, pathlib, shutil
import numpy as np
from PIL import Image

video = pathlib.Path(sys.argv[1]).resolve()
window = float(sys.argv[2]) if len(sys.argv) > 2 else 120
interval = float(sys.argv[3]) if len(sys.argv) > 3 else 5
base = video.parent / video.stem
files = sorted((base / "frames_raw").glob("f*.jpg"))
per = max(3, int(window / interval))
Y0, Y1 = 250, 900          # board area (rows) in a 1080p frame

medians, times = [], []
for i in range(0, len(files), per):
    chunk = files[i:i + per]
    if len(chunk) < 3:
        break
    arr = np.stack([np.asarray(Image.open(p))[Y0:Y1] for p in chunk])
    medians.append(np.median(arr, axis=0).astype(np.uint8))
    times.append((i + len(chunk) - 1) * interval)

def ink(img):  # dark pixels = writing
    g = np.asarray(Image.fromarray(img).convert("L").resize((480, 162)), dtype=np.float32)
    return g < 120

inks = [ink(m) for m in medians]
out = base / "board_clean"
if out.exists():
    shutil.rmtree(out)
out.mkdir()
kept = 0
for k in range(len(medians)):
    last = k == len(medians) - 1
    if not last:
        a, b = inks[k], inks[k + 1]
        lost = (a & ~b).sum() / max(1, a.sum())     # fraction of ink that disappeared
        gained = (~a & b).sum() / max(1, a.sum())
        # keep a snapshot just before ink is erased; skip if next window only adds ink
        if lost < 0.15:
            continue
    t = times[k]
    name = f"{kept:02d}_{int(t // 3600)}-{int(t % 3600 // 60):02d}-{int(t % 60):02d}.jpg"
    Image.fromarray(medians[k]).save(out / name, quality=92)
    # also save left/right halves at full resolution for reading
    w = medians[k].shape[1]
    Image.fromarray(medians[k][:, : w // 2 + 40]).save(out / name.replace(".jpg", "_L.jpg"), quality=92)
    Image.fromarray(medians[k][:, w // 2 - 40:]).save(out / name.replace(".jpg", "_R.jpg"), quality=92)
    kept += 1
print(f"windows={len(medians)} kept={kept} -> {out}")
