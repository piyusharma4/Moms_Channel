"""Put Mom's 7 WhatsApp recordings into teaching order (step 0b, before edit_audio.py).

WhatsApp numbered the files in the order they were sent, not the lesson order, and she split some
spoken labels across files ("...now corrected, third" | "example, paid wages..."). So we cut each
lesson section out of the joined clean recording and lay them out in order.

Times are in voice_clean.wav seconds (= raw_joined.wav; see raw_parts.json for which file is where).
Boundaries were chosen from 40 ms loudness dips and checked by re-transcribing each candidate cut
(e.g. "now correc|ted" runs to 175.26 s); snap() only nudges them to the quietest 20 ms within +-0.04 s.

Writes voice_ordered.wav, transcript_ordered.json (words keep "src" = clean-recording time) and
order_map.json. Usage: python3 episodes/rectification_p1/reorder.py
"""
import json, os, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
GAP = 0.5  # silence between sections

SECTIONS = [  # (name, src start, src end)
    ("intro",      0.00,  52.40),   # WA0006: what rectification means; why no whitener/overwrite
    ("ex1",      440.50, 680.60),   # WA0012: 4 categories, simple error, Example 1 (Ram / Raman) + the method
    ("ex2",      247.86, 354.60),   # WA0010: Prem, old furniture credited to Sales ("second | example" label cut)
    ("ex3",      102.95, 175.30),   # WA0008: wages for building ("third | example" label cut)
    ("ex4",       54.30,  98.56),   # WA0007: rent debited to landlord ("Example 4" kept: she says it whole)
    ("ex5",      186.02, 242.10),   # WA0009: drawings debited to trade expenses (stray label "example 5" cut)
    ("ex6",      359.50, 430.00),   # WA0011: Mahesh, omitted to be recorded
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
