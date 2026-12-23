"""Two more Shorts from the Double Column Cash Book video, asked for by Ma'am (23 Dec): the two solved cheque transactions.
CS3 (ds2_cheque) teaches the rule; these two show the actual entries.

  ds3_sameday   Jan 15: Sethi Bros.' cheque 8,000, deposited the same day      -> Bank column, To Sethi Bros.
  ds4_laterday  Jan 18: Ram's cheque 7,000, deposited on Jan 20                -> Cheque in Hand, then To Cheque in Hand

Clips are voice_edit.wav seconds. ds4 leaves out one sentence she says twice (394.52-402.45).
Build: python3 gen_cheque_examples.py, then check_layout.js and render.js as in gen_shorts.py.
"""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..')
ROOT = os.path.abspath(os.path.join(EP, '..', '..'))
sys.path.insert(0, EP)
from tmap import D as L
SR, X, W = 48000, 40, 1000
CSS = """
#caption { bottom: 430px; max-width: 960px; font-size: 50px; padding: 12px 28px 14px; }
#brand { top: 150px; left: 50%; right: auto; transform: translateX(-50%); font-size: 34px; }
#brand img { width: 64px; height: 64px; }
.card .title { font-size: 58px; } .card .line { font-size: 50px; }
.sh-head > div { font-size: 34px; line-height: 36px; } .sh-title { font-size: 38px; line-height: 50px; }
"""
rd = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                            capture_output=True, check=True).stdout, dtype=np.float32)
LESSON = rd(os.path.join(EP, 'voice_edit.wav'))
O15 = rd(os.path.join(ROOT, 'branding', 'outro', '15.wav'))
CAPS = json.load(open(os.path.join(EP, 'scenes.json')))['captions']


def build(name, clips, items, end):
    f, parts, starts, n = int(0.02 * SR), [], [], 0
    for a, b in clips:
        c = LESSON[int(a * SR):int(b * SR)].copy()
        c[:f] *= np.linspace(0, 1, f); c[-f:] *= np.linspace(1, 0, f)
        starts.append(n / SR); parts.append(c); n += len(c)
    speech = round(n / SR, 2)
    t15 = round(speech + 0.35, 2)
    dur = round(t15 + len(O15) / SR + 1.4, 2)

    def T(src):                              # voice_clean seconds -> Short seconds
        e = L(src)
        for (a, b), s in zip(clips, starts):
            if e <= b: return round(s + max(0, e - a), 2)
        return speech
    y = np.zeros(int(dur * SR), np.float32)
    y[:n] = np.concatenate(parts); y[int(t15 * SR):int(t15 * SR) + len(O15)] += O15
    d = os.path.join(HERE, name); os.makedirs(d, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le',
                    os.path.join(d, 'voice.wav')], input=y.tobytes(), check=True)
    caps = []
    for (a, b), s in zip(clips, starts):
        caps += [{"s": round(s + max(0, c['s'] - a), 2), "e": round(s + min(c['e'], b) - a, 2), "text": c['text'].replace('Next: ', '').replace('Rs. ', '₹')}
                 for c in CAPS if a - 0.6 <= c['s'] < b - 0.3]
    caps.append({"s": t15, "e": round(t15 + len(O15) / SR, 2), "text": "Poora video channel par hai ▶️"})
    out = {"width": 1080, "height": 1920, "duration": dur, "brand": "Ma'am ki Copy ✏️", "captionWords": 6, "hideProgress": True, "css": CSS,
           "scenes": [{"id": "main", "start": -0.5, "end": speech, "items": items(T)}, {"id": "end", "start": speech, "end": dur + 0.5, "items": end(speech)}],
           "captions": caps}
    json.dump(out, open(os.path.join(d, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
    print(name, 'speech', speech, 'total', dur, [(c['s'], c['text'][:40]) for c in caps])


def end_card(E, lines, cta="Comment karo 💬", more="Poora video: Double Column Cash Book ▶️"):
    its = [{"type": "text", "text": "Ab aap batao 👇", "font": "head", "x": 540, "y": 400, "size": 84, "t": E + 0.05, "dur": 0.4}]
    y = 580
    for i, (txt, size) in enumerate(lines):
        its.append({"type": "text", "text": txt, "x": 540, "y": y, "size": size, "t": E + 0.35 + 0.35 * i, "dur": 0.5}); y += size + 50
    return its + [{"type": "stamp", "text": cta, "x": 540, "y": y + 80, "size": 56, "color": "green", "rot": -4, "t": E + 1.4},
                  {"type": "text", "text": more, "x": 540, "y": y + 270, "size": 44, "color": "#555", "t": E + 1.2, "dur": 0.6}]


def book(y, t, date, part, amt, tr, ta):
    return {"type": "sheet", "x": X, "y": y, "w": W, "t": t, "title": "Cash Book • Debit side", "fs": 46, "rh": 76, "minRows": 1,
            "cols": [{"h": "Date", "w": 170}, {"h": "Particulars"}, {"h": "Cash (₹)", "w": 170, "a": "r"}, {"h": "Bank (₹)", "w": 190, "a": "r", "c": "green", "bg": "#1f4bb8"}],
            "rows": [{"t": tr, "c": [date, part, "", amt], "ct": {"3": ta}}]}


def ds3(T):
    return [
        {"type": "text", "text": "Cheque mila 🧾", "font": "head", "x": 540, "y": 320, "size": 84, "t": -0.5, "write": False},
        {"type": "text", "text": "**Usi din** bank mein jama. Entry? 🤔", "x": 540, "y": 440, "size": 58, "t": -0.5, "write": False},
        {"type": "card", "title": "Jan 15 • ₹8,000", "color": "blue", "x": X, "y": 530, "w": W, "h": 350, "t": T(384.6), "hl": [[T(384.6), T(393.2)]],
         "lines": [{"text": "Sethi Bros. ka cheque", "t": T(387.6)}, {"text": "Same day bank mein jama 🏦", "t": T(390.6)}]},
        {"type": "text", "text": "**Bank** ⬆️ badha ➜ Debit side", "font": "head", "x": 540, "y": 965, "size": 58, "t": T(399.0)},
        book(1040, T(401.7), "Jan 15", "To Sethi Bros.", "8,000", T(403.0), T(404.9)),
    ]


def ds4(T):
    sw = T(435.5)
    return [
        {"type": "text", "text": "Cheque mila **18** ko 🧾", "font": "head", "x": 540, "y": 320, "size": 76, "t": -0.5, "write": False},
        {"type": "text", "text": "Bank mein jama **20** ko. Entry? 🤔", "x": 540, "y": 440, "size": 58, "t": -0.5, "write": False},
        {"type": "card", "title": "Jan 18: Ram ka cheque ₹7,000", "color": "orange", "x": X, "y": 530, "w": W, "h": 250, "t": T(408.9), "out": sw,
         "hl": [[T(430.1), T(434.9)]], "lines": [{"text": "Na Cash ⬆️, na Bank ⬆️", "t": T(431.5)}]},
        {"type": "card", "title": "Jan 20: bank mein jama 🏦", "color": "purple", "x": X, "y": 820, "w": W, "h": 250, "t": T(416.8), "out": sw,
         "lines": [{"text": "Do din baad", "t": T(419.0)}]},
        {"type": "text", "text": "**Jan 18:** Cash Book ke neeche ✍️", "font": "head", "x": 540, "y": 570, "size": 54, "t": sw + 0.3},
        {"type": "journal", "x": X, "y": 650, "w": W, "t": sw + 0.5,
         "rows": [{"text": "Cheque in Hand A/c ...Dr.", "dr": "7,000", "t": T(438.3)}, {"text": "To Ram", "indent": True, "cr": "7,000", "t": T(440.7)}]},
        {"type": "text", "text": "**Jan 20:** Bank ⬆️ badha 🏦", "font": "head", "x": 540, "y": 980, "size": 54, "t": T(443.2)},
        book(1060, T(449.4), "Jan 20", "To Cheque in Hand", "7,000", T(452.6), T(455.6)),
    ]


build('ds3_sameday', [(L(384.5) - 0.12, L(406.7) + 0.2)], ds3,
      lambda E: end_card(E, [("Amit ka cheque ₹6,500,", 60), ("usi din bank mein jama.", 60), ("Kaun sa column? 🤔", 72)]))
build('ds4_laterday', [(381.6, 394.52), (402.45, L(457.5) + 0.2)], ds4,
      lambda E: end_card(E, [("Feb 10: Neha ka cheque ₹4,000", 56), ("Feb 12: bank mein jama", 56), ("Feb 12 ki entry? 🤔", 72)]))
