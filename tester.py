import os
import json
import time
from pathlib import Path
from mutagen.mp3 import MP3
from mutagen.wave import WAVE

INPUT_DIR = "input"
OUTPUT_DIR = "output"
REMAKE_DIR = "remake"

def ensure_dirs():
    os.makedirs(INPUT_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(REMAKE_DIR, exist_ok=True)

def analyze_audio(file_path):
    ext = file_path.suffix.lower()

    try:
        if ext == ".mp3":
            audio = MP3(file_path)
            return {
                "file": file_path.name,
                "type": "mp3",
                "duration": audio.info.length,
                "bitrate": audio.info.bitrate,
                "sample_rate": audio.info.sample_rate,
                "channels": audio.info.channels,
                "status": "ok"
            }

        elif ext == ".wav":
            audio = WAVE(file_path)
            return {
                "file": file_path.name,
                "type": "wav",
                "duration": audio.info.length,
                "bitrate": None,
                "sample_rate": audio.info.sample_rate,
                "channels": audio.info.channels,
                "status": "ok"
            }

        else:
            return {
                "file": file_path.name,
                "type": "unknown",
                "status": "unsupported"
            }

    except Exception as e:
        return {
            "file": file_path.name,
            "type": ext.replace(".", ""),
            "status": "error",
            "error": str(e)
        }

def save_report(result):
    timestamp = int(time.time())
    out_file = Path(OUTPUT_DIR) / f"{result['file']}_{timestamp}.json"

    with open(out_file, "w") as f:
        json.dump(result, f, indent=4)

def move_to_remake(file_path):
    target = Path(REMAKE_DIR) / file_path.name
    os.rename(file_path, target)

def run_tests():
    ensure_dirs()
    input_path = Path(INPUT_DIR)

    files = list(input_path.glob("*.*"))
    if not files:
        print("No files found in input/. Add MP3 or WAV files.")
        return

    print(f"Testing {len(files)} file(s)...")

    for file in files:
        print(f"→ Processing: {file.name}")
        result = analyze_audio(file)

        if result["status"] == "ok":
            save_report(result)
            print(f"✓ OK: {file.name}")
        else:
            move_to_remake(file)
            save_report(result)
            print(f"✗ ERROR: {file.name} moved to remake/")

    print("Done.")

if __name__ == "__main__":
    run_tests()

