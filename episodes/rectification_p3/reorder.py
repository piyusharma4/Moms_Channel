"""Part 3 is one WhatsApp recording (WA0005), already in teaching order, so there is one section.
Kept for the same file layout as Parts 1-2 (voice_ordered.wav, transcript_ordered.json, order_map.json),
so make_edit.py / gen_scenes.py can use source (voice_clean.wav) seconds throughout.
Usage: python3 episodes/rectification_p3/reorder.py
"""
import json, os, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
GAP = 0.5  # silence between sections

SECTIONS = [  # (name, src start, src end)
    ("all", 0.60, 283.60),   # "Rectification of Error, Type 3..." ... 7 examples ... "thank you"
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
