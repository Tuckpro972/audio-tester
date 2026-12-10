import subprocess
import os
import soundfile as sf
import numpy as np

BARK_SCRIPT = "/Volumes/Tuckpro AI/bark-fresh/bark_generate.py"
PIPER_MODEL = "/Volumes/Tuckpro AI/piper/en_US-amy-medium.onnx"

LINES = [
    "Energy is rising across the stadium tonight.",
    "The crowd is on their feet and ready for action.",
    "Momentum is building — this team looks unstoppable.",
]

OUTPUT_ROOT = "/Volumes/Tuckpro AI/tester"
BARK_DIR = os.path.join(OUTPUT_ROOT, "bark")
PIPER_DIR = os.path.join(OUTPUT_ROOT, "piper")
LOG_FILE = os.path.join(OUTPUT_ROOT, "logs/results.txt")

os.makedirs(BARK_DIR, exist_ok=True)
os.makedirs(PIPER_DIR, exist_ok=True)
os.makedirs(os.path.join(OUTPUT_ROOT, "logs"), exist_ok=True)

def check_audio(path):
    data, sr = sf.read(path)
    duration = len(data) / sr
    silence = np.mean(np.abs(data)) < 0.001
    clipping = np.max(np.abs(data)) >= 0.999
    return duration, silence, clipping

with open(LOG_FILE, "w") as log:
    for i, line in enumerate(LINES, start=1):
        bark_out = os.path.join(BARK_DIR, f"line_{i}.wav")
        piper_out = os.path.join(PIPER_DIR, f"line_{i}.wav")

        # Bark (correct venv)
        subprocess.run([
            "/Volumes/Tuckpro AI/bark-fresh/venv/bin/python3.11",
            BARK_SCRIPT,
            "--text", line,
            "--output", bark_out
        ])

        # Piper
        subprocess.run([
            "piper",
            "--model", PIPER_MODEL,
            "--output_file", piper_out
        ], input=line, text=True)

        # QC
        bark_dur, bark_sil, bark_clip = check_audio(bark_out)
        piper_dur, piper_sil, piper_clip = check_audio(piper_out)

        log.write(f"Line {i}\n")
        log.write(f"  Bark:  duration={bark_dur:.2f}s silence={bark_sil} clipping={bark_clip}\n")
        log.write(f"  Piper: duration={piper_dur:.2f}s silence={piper_sil} clipping={piper_clip}\n\n")

print("Dual-engine test complete.")
