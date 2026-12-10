import subprocess
import os
import soundfile as sf
import numpy as np

PIPER_MODEL = "/Volumes/Tuckpro AI/piper/en_US-amy-medium.onnx"
LINES_FILE = "/Volumes/Tuckpro AI/tester/piper_lines_500.txt"

OUTPUT_ROOT = "/Volumes/Tuckpro AI/tester"
PIPER_DIR = os.path.join(OUTPUT_ROOT, "piper_500_pack")
LOG_FILE = os.path.join(OUTPUT_ROOT, "logs/piper_500_results.txt")

os.makedirs(PIPER_DIR, exist_ok=True)
os.makedirs(os.path.join(OUTPUT_ROOT, "logs"), exist_ok=True)

def check_audio(path):
    data, sr = sf.read(path)
    duration = len(data) / sr
    silence = np.mean(np.abs(data)) < 0.001
    clipping = np.max(np.abs(data)) >= 0.999
    return duration, silence, clipping

def run_piper(line, outpath):
    subprocess.run([
        "piper",
        "--model", PIPER_MODEL,
        "--output_file", outpath
    ], input=line, text=True)

with open(LINES_FILE, "r") as f:
    lines = [l.strip() for l in f.readlines() if l.strip()]

with open(LOG_FILE, "w") as log:
    for i, line in enumerate(lines, start=1):
        outpath = os.path.join(PIPER_DIR, f"line_{i}.wav")
        run_piper(line, outpath)
        dur, sil, clip = check_audio(outpath)
        log.write(f"Line {i}\n")
        log.write(f"  duration={dur:.2f}s silence={sil} clipping={clip}\n\n")

print("Piper 500-pack generation complete.")
