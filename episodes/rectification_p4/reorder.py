"""Part 4: 5 WhatsApp recordings (WA0006-10), joined in order (raw_parts.json), already in teaching order.

Strategy Log 19 Dec: P1 lost 56% of viewers by 0:30, so Part 4 opens with a cold open: ~8 s of her own words from the
last example's climax (IOC: "do baar IOC credit nahi karenge, lekin hum is amount ko double kar denge... 30,000"),
then the whole lesson from the start. The teaser repeats in the lesson; that's intended (it's the payoff).
Usage: python3 episodes/rectification_p4/reorder.py
"""
import json, os, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
GAP = 0.9  # silence between sections (teaser -> lesson: a beat for the title card)

SECTIONS = [  # (name, src start, src end)
    ("teaser", 482.58, 491.05),  # "do baar IOC credit nahi karenge, lekin ... double kar denge, to credit side to IOC aajayega 30,000"
    ("all", 1.20, 501.75),       # "Hello bachchon..." ... 4 examples ... "thank you"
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
words = [w for seg in tr["segments"] for w in seg["words"]]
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
