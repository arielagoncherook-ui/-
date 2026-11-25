"""Transcribe a lecture recording (Hebrew) with faster-whisper on the GPU.

Usage:  python -P הקלטות/tools/transcribe.py "הקלטות/הרצאה 4.mp4"
Output: <video folder>/<name>/transcript.md  (timestamped segments)
        <video folder>/<name>/transcript.txt
"""
import os, sys, glob, pathlib, subprocess, time

# make the pip-installed CUDA DLLs visible on Windows
for pat in ["nvidia/cublas/bin", "nvidia/cudnn/bin"]:
    for base in sys.path:
        d = os.path.join(base, *pat.split("/"))
        if os.path.isdir(d):
            os.add_dll_directory(d)
            os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]

import imageio_ffmpeg
from faster_whisper import WhisperModel

video = pathlib.Path(sys.argv[1]).resolve()
out = video.parent / video.stem
out.mkdir(exist_ok=True)
wav = out / "audio16k.wav"
if not wav.exists():
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-i", str(video),
                    "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)

model_name = os.environ.get("WHISPER_MODEL", "large-v3")
try:
    model = WhisperModel(model_name, device="cuda", compute_type="int8_float16")
except Exception as e:
    print("GPU failed, falling back to CPU:", e, flush=True)
    model = WhisperModel("medium", device="cpu", compute_type="int8")

import wave, numpy as np
with wave.open(str(wav), "rb") as w:
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0

t0 = time.time()
segments, info = model.transcribe(audio, language="he", vad_filter=True, beam_size=5,
                                  condition_on_previous_text=False)
def ts(s):
    return f"{int(s // 3600):d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d}"
md = [f"# תמלול: {video.stem}\n", f"> תמלול אוטומטי (Whisper {model_name}). עלולות להיות בו שגיאות, במיוחד במונחים מתמטיים.\n"]
txt = []
with open(out / "transcript.md", "w", encoding="utf-8") as f_md:
    f_md.write("\n".join(md) + "\n")
    for seg in segments:
        line = f"**[{ts(seg.start)}]** {seg.text.strip()}"
        f_md.write(line + "\n\n"); f_md.flush()
        txt.append(seg.text.strip())
        print(ts(seg.start), flush=True)
(out / "transcript.txt").write_text("\n".join(txt), encoding="utf-8")
print(f"done in {time.time() - t0:.0f}s, duration {info.duration:.0f}s", flush=True)
