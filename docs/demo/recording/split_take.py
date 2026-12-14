#!/usr/bin/env python3
"""Split one continuous narration take into seg01.wav ... seg08.wav for make_video.py.

Record the 8 segments of RECORDING_GUIDE.md in a single take (phone voice memo, m4a/mp3/wav all fine),
leaving a pause of about 2 seconds between segments. This script finds the 7 longest pauses,
cuts there, trims leading/trailing silence, normalises loudness and writes 48 kHz mono WAVs.

Usage:
  python3 split_take.py take.m4a [outdir] [--render]
    outdir    default: ./segs next to the take
    --render  also run make_video.py with NARRATION_DIR=outdir (needs network for the live runs)
Env: SILENCE_DB (default -38), MIN_PAUSE seconds (default 0.9)
"""
import os, re, subprocess, sys
from pathlib import Path

NSEG = 8
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if not args:
    sys.exit(__doc__)
take = Path(args[0]).resolve()
out = Path(args[1]).resolve() if len(args) > 1 else take.parent / "segs"
out.mkdir(parents=True, exist_ok=True)
db = os.environ.get("SILENCE_DB", "-38"); minp = float(os.environ.get("MIN_PAUSE", "0.9"))

def ff(a):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-threads", "2", *a], check=True)

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(take)],
                           capture_output=True, text=True, check=True).stdout)
log = subprocess.run(["ffmpeg", "-hide_banner", "-threads", "2", "-i", str(take), "-af",
                      f"silencedetect=n={db}dB:d={minp}", "-f", "null", "-"], capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
gaps = [(e - s, s, e) for s, e in zip(starts, ends) if s > 0.3 and e < dur - 0.3]  # ignore lead-in / tail
if len(gaps) < NSEG - 1:
    sys.exit(f"found only {len(gaps)} pauses >= {minp}s; need {NSEG - 1}. Pause ~2 s between segments, "
             f"or lower MIN_PAUSE / raise SILENCE_DB (e.g. SILENCE_DB=-32).")
cuts = sorted((s + e) / 2 for _, s, e in sorted(gaps, reverse=True)[:NSEG - 1])
bounds = [0.0, *cuts, dur]
trim = (f"silenceremove=start_periods=1:start_threshold={db}dB:start_silence=0.05,"
        f"areverse,silenceremove=start_periods=1:start_threshold={db}dB:start_silence=0.1,areverse,"
        "highpass=f=80,loudnorm=I=-16:TP=-1.5:LRA=11")
for k in range(NSEG):
    t0, t1 = bounds[k], bounds[k + 1]
    dst = out / f"seg{k + 1:02d}.wav"
    ff(["-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", str(take), "-af", trim, "-ar", "48000", "-ac", "1", str(dst)])
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(dst)],
                             capture_output=True, text=True).stdout)
    print(f"seg{k + 1:02d}: take {t0:6.2f}-{t1:6.2f}s -> {d:5.2f}s")
print(f"wrote {NSEG} files to {out}. Listen to each before rendering; if a cut is wrong, adjust SILENCE_DB/MIN_PAUSE.")
if "--render" in sys.argv:
    mv = Path(__file__).resolve().parents[1] / "make_video.py"
    subprocess.run([sys.executable, str(mv)], env={**os.environ, "NARRATION_DIR": str(out)}, check=True,
                   cwd=mv.parents[2])
