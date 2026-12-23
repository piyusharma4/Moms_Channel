"""Transcribe a whole recording in short chunks cut at pauses, so large-v3 can't skip speech inside long 30 s windows.

Usage: python3 pipeline/chunk_transcribe.py <in.wav> <out.json> "<initial prompt: chapter words, names, numbers>"
"""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
INP, OUT, PROMPT = sys.argv[1:4]
SR = 16000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', INP, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                 capture_output=True, check=True).stdout, dtype=np.float32)
hop = SR // 50
db = np.array([20 * np.log10(np.sqrt((x[i:i + hop] ** 2).mean()) + 1e-9) for i in range(0, len(x) - hop, hop)])
A, B = 0.0, len(x) / SR
cuts = [A]
while cuts[-1] + 16 < B:
    lo, hi = int((cuts[-1] + 8) * 50), int((cuts[-1] + 16) * 50)
    k = lo + int(np.argmin([db[i:i + 10].mean() for i in range(lo, hi)])) + 5   # quietest 0.2 s
    cuts.append(k / 50)
cuts.append(B)
m = WhisperModel('large-v3', device='cpu', compute_type='int8')
out = {"segments": []}
for a, b in zip(cuts, cuts[1:]):
    seg, _ = m.transcribe(x[int(a * SR):int(b * SR)], language='hi', word_timestamps=True, vad_filter=False,
                          condition_on_previous_text=False, initial_prompt=PROMPT)
    for s in seg:
        ws = [{"w": w.word.strip(), "s": round(a + w.start, 2), "e": round(a + w.end, 2)} for w in s.words]
        out["segments"].append({"start": round(a + s.start, 2), "end": round(a + s.end, 2), "text": s.text.strip(), "words": ws})
        print(f"[{a + s.start:6.1f}-{a + s.end:6.1f}] {s.text.strip()}", flush=True)
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)
