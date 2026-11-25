"""Extract board snapshots from a lecture video.

Usage:  python -P הקלטות/tools/board_frames.py "הקלטות/הרצאה 4.mp4" [interval_sec=5]
Samples a frame every `interval` seconds, splits the timeline into "board states"
(runs of similar frames), and keeps the LAST frame of each state (the fullest board
before it changes or is erased). Output: <video folder>/<name>/board/NNN_h-mm-ss.jpg
"""
import sys, pathlib, subprocess, shutil
import numpy as np
from PIL import Image
import imageio_ffmpeg

video = pathlib.Path(sys.argv[1]).resolve()
interval = float(sys.argv[2]) if len(sys.argv) > 2 else 5
out = video.parent / video.stem
raw = out / "frames_raw"
board = out / "board"
raw.mkdir(parents=True, exist_ok=True)
if not any(raw.iterdir()):
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-i", str(video),
                    "-vf", f"fps=1/{interval}", "-q:v", "3", str(raw / "f%05d.jpg")], check=True)
files = sorted(raw.glob("f*.jpg"))

def sig(p):
    im = Image.open(p).convert("L").resize((160, 90))
    return np.asarray(im, dtype=np.float32)

sigs = [sig(p) for p in files]
# change between consecutive samples: fraction of pixels that changed noticeably
diff = [0.0] + [float((np.abs(a - b) > 25).mean()) for a, b in zip(sigs, sigs[1:])]
THRESH = 0.04          # >4% of the image changed -> new board state
MIN_STATE = 2          # ignore states shorter than 2 samples (people walking by)

states, start = [], 0
for i in range(1, len(files)):
    if diff[i] > THRESH:
        states.append((start, i - 1)); start = i
states.append((start, len(files) - 1))

if board.exists():
    shutil.rmtree(board)
board.mkdir()
kept = 0
last_sig = None
for s, e in states:
    if e - s + 1 < MIN_STATE:
        continue
    # skip if almost identical to the previously kept snapshot
    if last_sig is not None and float((np.abs(sigs[e] - last_sig) > 25).mean()) < 0.02:
        continue
    t = e * interval
    name = f"{kept:03d}_{int(t // 3600)}-{int(t % 3600 // 60):02d}-{int(t % 60):02d}.jpg"
    shutil.copy(files[e], board / name)
    last_sig = sigs[e]; kept += 1
print(f"samples={len(files)} states={len(states)} kept={kept} -> {board}")
