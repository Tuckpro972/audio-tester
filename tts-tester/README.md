# TTS Tester

Text-to-speech testers that generate voice lines with Bark and Piper, then check each one for quality.

Built by Michael Tucker / TuckProDigital, August 2026.

## What it does

- Generates the same lines with two TTS engines — Bark and Piper — so you can compare them
- Checks each generated file for:
  - Duration
  - Silence (average volume < 0.001)
  - Clipping (max volume >= 0.999)
- Logs the results in `logs/`

## Files

- `tester.py` — runs 3 lines through both Bark and Piper, QC-checks both, logs to `logs/results.txt`
- `piper_tester.py` — Piper only, 3 lines, logs to `logs/piper_results.txt`
- `piper_500_tester.py` — Piper, 500 lines from `piper_lines_500.txt`, saves 100 WAVs to `piper_500_pack/`, logs to `logs/piper_500_results.txt`
- `piper_lines_500.txt` — the 500 lines used by the 500-pack tester

## Models / setup

- Piper model: `en_US-amy-medium.onnx`
- Bark script: `bark-fresh/bark_generate.py`, Python 3.11 venv
- Test lines are sports / stadium lines, e.g. "Energy is rising across the stadium tonight."

## How to use it

```
python tester.py
python piper_tester.py
python piper_500_tester.py
```

## Requirements

- Python 3.11
- `soundfile`, `numpy`
- Bark and Piper installed, with the model paths above updated to your machine

## Why I built it

I make voice packs. Before a pack ships, every line has to sound right — not silent, not clipped. This tester generates the lines and checks them automatically, so bad takes get caught before they reach a buyer.
