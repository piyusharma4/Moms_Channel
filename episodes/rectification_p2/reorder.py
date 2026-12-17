"""Put Mom's 5 WhatsApp recordings (Part 2) into teaching order (step 0b, before edit_audio.py).

She recorded Example 4 before Example 3, and the "book word = type 2 error" summary sits at the end of
Example 3's voice note. So we cut each lesson section out of the joined clean recording and lay them out
in order: Ex 1-4, then the summary, then Ex 5.

Times are in voice_clean.wav seconds (= raw_joined.wav; see raw_parts.json for which file is where).
Boundaries were chosen from 40 ms loudness dips and checked by re-transcribing each candidate cut
(e.g. Ex 3 ends "...10,000" at 460.8 and the summary starts "dekhiye" right after); snap() only nudges them to the quietest 20 ms within +-0.04 s.

Writes voice_ordered.wav, transcript_ordered.json (words keep "src" = clean-recording time) and
order_map.json. Usage: python3 episodes/rectification_p2/reorder.py
"""
import json, os, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
GAP = 0.5  # silence between sections

SECTIONS = [  # (name, src start, src end)
    ("ex1",        2.00, 198.58),   # WA0014: type 2 = book mistakes; Example 1 (Reena, purchase book). Trailing "example" cut
    ("ex2",      200.56, 297.84),   # WA0015: Example 2 (Ramesh, sales book)
    ("ex3",      378.72, 460.78),   # WA0017: Example 3 (Mohan, purchase return book); she recorded it after Ex 4
    ("ex4",      299.82, 373.14),   # WA0016: Example 4 (Sohan, sales return book)
    ("summary",  460.80, 485.44),   # WA0017 tail: "book word likha hai = type 2 error..." moved after Ex 4
    ("ex5",      488.36, 598.10),   # WA0018: Example 5 (salary 3,500 recorded as 3,050) + thank you
]

x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(HERE, "voice_clean.wav"), "-ac", "1", "-ar", str(SR),
                                  "-f", "f32le", "-"], capture_output=True, check=True).stdout, dtype=np.float32)


def snap(t, w=0.04):
    """Quietest 20 ms window centre within t +- w."""
    a, b = int(max(0, t - w) * SR), int(min(len(x) / SR, t + w) * SR)
    hop = SR // 100; win = SR // 50
    best, bt = 1e9, t
    for i in range(a, b - win, hop):
        e = float((x[i:i + win] ** 2).mean())
        if e < best: best, bt = e, (i + win / 2) / SR
    return round(bt, 3)


tr = json.load(open(os.path.join(HERE, "transcript_merged.json")))
words = tr["segments"][0]["words"]
fade = int(0.012 * SR)
out, segmap, new_words, t = [], [], [], 0.0
for name, a, b in SECTIONS:
    a2, b2 = snap(a), snap(b)
    seg = x[int(a2 * SR):int(b2 * SR)].copy()
    seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    out += [seg, np.zeros(int(GAP * SR), np.float32)]
    segmap.append({"name": name, "src": [a2, b2], "dst": round(t, 3)})
    for w in words:
        if a2 <= w["s"] and w["e"] <= b2 + 0.05:
            new_words.append({"w": w["w"], "s": round(t + w["s"] - a2, 3), "e": round(t + min(w["e"], b2) - a2, 3), "src": w["s"]})
    t += (b2 - a2) + GAP
    print(f"{name:6s} src {a2:7.2f}-{b2:7.2f}  ->  {segmap[-1]['dst']:7.2f}")

y = np.concatenate(out)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le",
                os.path.join(HERE, "voice_ordered.wav")], input=y.tobytes(), check=True)
json.dump({"duration": round(t, 3), "segments": [{"start": new_words[0]["s"], "end": new_words[-1]["e"],
           "text": " ".join(w["w"] for w in new_words), "words": new_words}]},
          open(os.path.join(HERE, "transcript_ordered.json"), "w"), ensure_ascii=False, indent=0)
json.dump({"gap": GAP, "sections": segmap}, open(os.path.join(HERE, "order_map.json"), "w"), indent=1)
print(f"voice_ordered.wav: {t:.1f}s, {len(new_words)} words")
