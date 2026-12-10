import subprocess
import os
import soundfile as sf
import numpy as np

# Piper model path
PIPER_MODEL = "/Volumes/Tuckpro AI/piper/en_US-amy-medium.onnx"

# Lines to test
LINES = [
    "Energy is rising across the stadium tonight.",
    "The crowd is on their feet and ready for action.",
    "Momentum is building — this team looks unstoppable.",
]

# Output folders
OUTPUT_ROOT = "/Volumes/Tuckpro AI/tester"
PIPER_DIR = os.path.join(OUTPUT_ROOT, "piper_only")
LOG_FILE = os.path.join(OUTPUT_ROOT, "logs/piper_results.txt")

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

with open(LOG_FILE, "w") as log:
    for i, line in enumerate(LINES, start=1):

        piper_out = os.path.join(PIPER_DIR, f"line_{i}.wav")

        # Generate audio
        run_piper(line, piper_out)

        # QC
        dur, sil, clip = check_audio(piper_out)

        log.write(f"Line {i}\n")
        log.write(f"  duration={dur:.2f}s silence={sil} clipping={clip}\n\n")

print("Piper-only test complete.")
