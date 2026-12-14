"""Step 1: transcribe a Hinglish voice note into word-timed JSON.

Usage: python pipeline/transcribe.py <audio> <out.json> [--model medium]

Uses faster-whisper locally (free). Whisper writes Hindi in Devanagari and
often mangles English terms, so the transcript is a *timing source* only:
Claude corrects the words against the topic before building scenes.
For production, compare against Sarvam Saaras / ElevenLabs Scribe on her real
recordings and keep whichever makes fewer errors.
"""
import json, sys, argparse
import subprocess
import numpy as np
from faster_whisper import WhisperModel

ap = argparse.ArgumentParser()
ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--model", default="large-v3")  # much better than medium on Hinglish; ~10 min per 2 min audio on CPU
ap.add_argument("--lang", default="hi")
ap.add_argument("--prompt", default="Class 11-12 commerce class in Hinglish: Accountancy, Business Studies, Economics.")
a = ap.parse_args()

model = WhisperModel(a.model, device="cpu", compute_type="int8")
# decode with ffmpeg (avoids PyAV version issues): 16 kHz mono float32
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", a.audio, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
audio = np.frombuffer(pcm, dtype=np.float32)
segments, info = model.transcribe(
    audio, language=a.lang, word_timestamps=True, vad_filter=True,
    initial_prompt=a.prompt)
out = {"duration": info.duration, "segments": []}
for s in segments:
    out["segments"].append({
        "start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
        "words": [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for w in s.words],
    })
    print(f"[{s.start:6.1f}-{s.end:6.1f}] {s.text.strip()}", flush=True)
json.dump(out, open(a.out, "w"), ensure_ascii=False, indent=1)
