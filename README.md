# Audio Tester

Python tools I built for making and checking voice / sound packs — generate the lines, then check every file before it ships.

Built by Michael Tucker / TuckProDigital.

## What's in here

- **`tester.py` (root) — Audio Tester:** checks MP3 / WAV files you already have and reports their specs — duration, bitrate, sample rate, channels. See below.
- **`tts-tester/` — TTS Tester:** generates voice lines with Bark and Piper, then checks each one for duration, silence and clipping. See `tts-tester/README.md`.

## What it does

- Takes MP3 and WAV files from `input/`
- Checks each file's specs:
  - Duration
  - Bitrate (MP3)
  - Sample rate
  - Channels
- If a file is OK, it saves a JSON report in `output/`
- If a file errors, it moves the file to `remake/` and still saves a report

## How to use it

1. Put your MP3 or WAV files in `input/`
2. Run:
   ```
   python tester.py
   ```
3. Check `output/` for a JSON report per file, e.g. `Lets-go.wav_1787374476.json`:
   ```json
   {
       "file": "Lets-go.wav",
       "type": "wav",
       "duration": 1.42,
       "bitrate": null,
       "sample_rate": 44100,
       "channels": 2,
       "status": "ok"
   }
   ```

## Requirements

- Python 3.9+
- `mutagen` — `pip install mutagen`

## Project layout

```
AudioTester/
  tester.py       # the tester
  input/          # drop MP3 / WAV files here to test
  output/         # JSON spec reports, one per file
  remake/         # files that errored, moved here to fix
  final_pack/     # finished, checked files go here
```

## Why I built it

I make voice packs and sound packs (e.g. Varsity Voice Pack). Before a pack ships, every line has to be checked — is it the right format, the right sample rate, not broken? This tool does that check automatically, file by file, so bad files get caught before they reach a buyer.
