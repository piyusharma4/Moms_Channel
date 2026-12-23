"""Transcribe a whole recording in short chunks cut at pauses, so large-v3 can't skip speech inside long 30 s windows.

Usage: python3 pipeline/chunk_transcribe.py <in.wav> <out.json> "<initial prompt: chapter words, names, numbers>" [lang] [from] [to] [chunk]
  lang: hi (default) or en; from/to: only this span (s); chunk: longest chunk (s, default 16; use ~7 for hard spans)
Two workers with 2 threads each; output per chunk is capped so a looping decode can't hang the run.
"""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
INP, OUT, PROMPT = sys.argv[1:4]
LANG = sys.argv[4] if len(sys.argv) > 4 else 'hi'; CH = float(sys.argv[7]) if len(sys.argv) > 7 else 16.0
SR = 16000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', INP, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                 capture_output=True, check=True).stdout, dtype=np.float32)
hop = SR // 50
db = np.array([20 * np.log10(np.sqrt((x[i:i + hop] ** 2).mean()) + 1e-9) for i in range(0, len(x) - hop, hop)])
A, B = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0.0, len(x) / SR)
cuts = [A]
while cuts[-1] + CH < B:
    lo, hi = int((cuts[-1] + CH / 2) * 50), int((cuts[-1] + CH) * 50)
    k = lo + int(np.argmin([db[i:i + 10].mean() for i in range(lo, hi)])) + 5   # quietest 0.2 s
    cuts.append(k / 50)
cuts.append(B)


def work(job):
    """One worker: its own model, its share of the chunks."""
    m = WhisperModel('large-v3', device='cpu', compute_type='int8', cpu_threads=2)
    out = []
    for a, b in job:
        seg, _ = m.transcribe(x[int(a * SR):int(b * SR)], language=LANG, word_timestamps=True, vad_filter=False, temperature=[0.0, 0.4],
                              best_of=2, max_new_tokens=int(12 * (b - a) + 30), condition_on_previous_text=False, initial_prompt=PROMPT)
        for s in seg:
            ws = [{"w": w.word.strip(), "s": round(a + w.start, 2), "e": round(a + w.end, 2)} for w in s.words]
            out.append({"start": round(a + s.start, 2), "end": round(a + s.end, 2), "text": s.text.strip(), "words": ws})
            print(f"[{a + s.start:6.1f}-{a + s.end:6.1f}] {s.text.strip()}", flush=True)
    return out


if __name__ == '__main__':
    from multiprocessing import Pool
    jobs = list(zip(cuts, cuts[1:])); k = (len(jobs) + 1) // 2; parts = [p for p in (jobs[:k], jobs[k:]) if p]
    with Pool(len(parts)) as pool: res = pool.map(work, parts)
    json.dump({"segments": sorted(sum(res, []), key=lambda s: s['start'])}, open(OUT, 'w'), ensure_ascii=False, indent=1)
