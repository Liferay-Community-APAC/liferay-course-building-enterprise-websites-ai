#!/usr/bin/env python3
"""
Record the narration clips of the walkthroughs (docs-src/walkthroughs/).

Each scene's "say" text becomes docs-src/walkthroughs/<name>/audio/<hash>.mp3,
where the hash covers the text and the voice, so only new or changed lines are
recorded again. narration.json keeps each clip's length, and the workbook text
each scene showed when it was recorded (build_walkthroughs.py warns when that
text changes). Clips no scene uses any more are deleted.

Needs the Kokoro text-to-speech model, run locally, and ffmpeg:

    pip install kokoro-onnx soundfile
    # kokoro-v1.0 ONNX model and a voices file holding af_heart, from
    # https://github.com/thewh1teagle/kokoro-onnx (or onnx-community/Kokoro-82M-v1.0-ONNX)
    python scripts/narrate_walkthroughs.py --model kokoro.onnx --voices voices.npz

Then run scripts/build_docs.py and commit docs-src/ and docs/ together.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_walkthroughs as bw  # noqa: E402

VOICE_NAME, SPEED = "af_heart", 1.05  # must match bw.VOICE
assert bw.VOICE == f"kokoro-v1.0/{VOICE_NAME}/{SPEED}", "update VOICE_NAME and SPEED with build_walkthroughs.VOICE"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[1], formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", default=os.environ.get("KOKORO_MODEL", "kokoro.onnx"))
    parser.add_argument("--voices", default=os.environ.get("KOKORO_VOICES", "voices.npz"))
    parser.add_argument("names", nargs="*", help="walkthroughs to narrate (default: all)")
    args = parser.parse_args()

    books = {p.stem: bw.Workbook(p, bw.ROOT / "docs" / "workbook" / ("setup.html" if p.stem == "00-setup" else f"level-{int(p.stem[:2])}.html"))
             for p in bw.WORKBOOK.glob("[0-9][0-9]-*.md")}
    tts = None
    for spec_path in sorted(bw.SRC.glob("*.json")):
        name = spec_path.stem
        if args.names and name not in args.names:
            continue
        _, data, _ = bw.build_one(spec_path, books)
        folder = bw.SRC / name
        audio = folder / "audio"
        audio.mkdir(parents=True, exist_ok=True)
        narration_path = folder / "narration.json"
        narration = json.loads(narration_path.read_text(encoding="utf-8")) if narration_path.exists() else {}
        old_clips = narration.get("clips", {})
        clips, sources, made = {}, {}, 0
        for scene in data["scenes"]:
            h = bw.clip_hash(scene["say"])
            mp3 = audio / f"{h}.mp3"
            if h not in old_clips or not mp3.exists():
                if tts is None:
                    from kokoro_onnx import Kokoro
                    tts = Kokoro(args.model, args.voices)
                samples, rate = tts.create(scene["say"], voice=VOICE_NAME, speed=SPEED, lang="en-us")
                record(samples, rate, mp3)
                made += 1
                print(f"{name}/{scene['id']}: recorded {mp3.name}")
                clips[h] = {"dur": duration(mp3)}
            else:
                clips[h] = old_clips[h]
            sources[scene["id"]] = scene["source"]
        for stale in audio.glob("*.mp3"):
            if stale.stem not in clips:
                stale.unlink()
                print(f"{name}: deleted unused {stale.name}")
        narration = {"voice": bw.VOICE, "clips": dict(sorted(clips.items())), "sources": sources}
        narration_path.write_text(json.dumps(narration, indent="\t") + "\n", encoding="utf-8")
        total = sum(c["dur"] for c in clips.values())
        print(f"{name}: {made} new clip(s), {len(clips)} in all, {total / 60:.1f} min of narration")


def record(samples, rate: int, mp3: Path) -> None:
    import soundfile

    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "clip.wav"
        soundfile.write(wav, samples, rate)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-ac", "1", "-ar", "24000",
                        "-codec:a", "libmp3lame", "-b:a", "48k", "-map_metadata", "-1", "-write_xing", "1", str(mp3)], check=True)


def duration(mp3: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(mp3)],
                         capture_output=True, text=True, check=True).stdout
    return round(float(out), 2)


if __name__ == "__main__":
    main()
