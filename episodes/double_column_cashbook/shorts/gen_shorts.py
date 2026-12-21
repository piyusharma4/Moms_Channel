"""Two Shorts (1080x1920) cut from the Double Column Cash Book video, in Ma'am's own voice, each closed with her
standard Shorts line (branding/outro/15.wav: "Poora video channel par hai").

  ds1_contra   What a Contra Entry is (deposit into bank / withdraw from bank)            ~35 s
  ds2_cheque   Cheque received but not deposited the same day -> Cheque in Hand            ~57 s

Clip times are in voice_clean.wav (source) seconds like the long video's gen_scenes.py; L() maps them onto the
long video (voice_edit.wav), T() onto the Short.
Build:
  python3 episodes/double_column_cashbook/shorts/gen_shorts.py
  node pipeline/check_layout.js episodes/double_column_cashbook/shorts/<short>/scenes.json
  node pipeline/render.js episodes/double_column_cashbook/shorts/<short>/scenes.json episodes/double_column_cashbook/shorts/<short>/voice.wav \
       episodes/double_column_cashbook/shorts/<short>/<short>.mp4 --workers 4
"""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..')
ROOT = os.path.abspath(os.path.join(EP, '..', '..'))
sys.path.insert(0, EP)
from tmap import D as L

SR = 48000
X, W = 40, 1000
CSS = """
#caption { bottom: 430px; max-width: 960px; font-size: 50px; padding: 12px 28px 14px; }
#brand { top: 150px; left: 50%; right: auto; transform: translateX(-50%); font-size: 34px; }
#brand img { width: 64px; height: 64px; }
.card .title { font-size: 58px; } .card .line { font-size: 48px; }
"""
rd = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                            capture_output=True, check=True).stdout, dtype=np.float32)
LESSON = rd(os.path.join(EP, 'voice_edit.wav'))
O15 = rd(os.path.join(ROOT, 'branding', 'outro', '15.wav'))
LONG_CAPS = json.load(open(os.path.join(EP, 'scenes.json')))['captions']


def build(name, a_src, b_src, make_items, end_items, first_cap=None):
    a, b = L(a_src) - 0.12, L(b_src) + 0.25
    speech = round(b - a, 2)
    t15 = round(speech + 0.35, 2)
    dur = round(t15 + len(O15) / SR + 1.4, 2)
    T = lambda src: round(L(src) - a, 2)
    clip = LESSON[int(a * SR):int(b * SR)].copy()
    f = int(0.03 * SR); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
    y = np.zeros(int(dur * SR), np.float32); y[:len(clip)] = clip
    y[int(t15 * SR):int(t15 * SR) + len(O15)] += O15
    d = os.path.join(HERE, name); os.makedirs(d, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le',
                    os.path.join(d, 'voice.wav')], input=y.tobytes(), check=True)
    caps = [{"s": round(max(0, c['s'] - a), 2), "e": round(min(c['e'], b) - a, 2), "text": c['text']}
            for c in LONG_CAPS if a - 0.3 <= c['s'] < b]
    if first_cap: caps.insert(0, {"s": 0.0, "e": caps[0]['s'] if caps else speech, "text": first_cap})
    caps.append({"s": t15, "e": round(t15 + len(O15) / SR, 2), "text": "Poora video channel par hai ▶️"})
    scenes = [{"id": "main", "start": -0.5, "end": speech, "items": make_items(T)},
              {"id": "end", "start": speech, "end": dur + 0.5, "items": end_items(speech)}]
    out = {"width": 1080, "height": 1920, "duration": dur, "brand": "Ma'am ki Copy ✏️", "captionWords": 6,
           "hideProgress": True, "css": CSS, "scenes": scenes, "captions": caps}
    json.dump(out, open(os.path.join(d, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{name}: long {a:.2f}-{b:.2f}, speech {speech}s, total {dur}s, {len(caps)} captions')


def end_card(E, lines, cta, more):
    its = [{"type": "text", "text": "Ab aap batao 👇", "font": "head", "x": 540, "y": 400, "size": 84, "t": E + 0.05, "dur": 0.4}]
    y = 580
    for i, (txt, size) in enumerate(lines):
        its.append({"type": "text", "text": txt, "x": 540, "y": y, "size": size, "t": E + 0.35 + 0.35 * i, "dur": 0.5}); y += size + 50
    its += [{"type": "stamp", "text": cta, "x": 540, "y": y + 80, "size": 56, "color": "green", "rot": -4, "t": E + 1.4},
            {"type": "text", "text": more, "x": 540, "y": y + 270, "size": 44, "color": "#555", "t": E + 1.2, "dur": 0.6}]
    return its


# ------------------------------------------------------------------ ds1: Contra Entry
def ds1(T):
    return [
        {"type": "text", "text": "**Contra Entry** kya hai? 🔁", "font": "head", "x": 540, "y": 330, "size": 78, "t": -0.5, "write": False},
        {"type": "text", "text": "Cash + Bank, **dono** par asar", "x": 540, "y": 450, "size": 54, "t": T(52.6)},
        {"type": "card", "title": "Bank mein jama 🏦", "icon": "💵➡️🏦", "color": "blue", "x": X, "y": 540, "w": W, "h": 380, "t": T(62.1),
         "hl": [[T(62.1), T(70.7)]], "lines": [{"text": "Bank ⬆️ badha • Cash ⬇️ kam", "t": T(66.0)}]},
        {"type": "card", "title": "Bank se nikala 💵", "icon": "🏦➡️💵", "color": "purple", "x": X, "y": 960, "w": W, "h": 380, "t": T(72.2),
         "hl": [[T(72.2), T(81.4)]], "lines": [{"text": "Cash ⬆️ badha • Bank ⬇️ kam", "t": T(76.1)}]},
    ]


build('ds1_contra', 46.2, 81.4, ds1,
      lambda E: end_card(E, [("Bank se ₹5,000 nikaale", 56), ("office use ke liye.", 56), ("Contra hai ya nahi? 🤔", 76)],
                         "Comment karo 💬", "Poora video: Double Column Cash Book ▶️"))


# ------------------------------------------------------------------ ds2: Cheque in Hand
def ds2(T):
    return [
        {"type": "text", "text": "Cheque mila 🧾", "font": "head", "x": 540, "y": 320, "size": 84, "t": -0.5, "write": False},
        {"type": "text", "text": "par bank mein jama **nahi** kiya?", "x": 540, "y": 440, "size": 56, "t": -0.5, "write": False},
        {"type": "card", "title": "Usi din jama ✅", "color": "green", "x": X, "y": 540, "w": W, "h": 250, "t": T(89.4),
         "hl": [[T(89.4), T(96.3)]], "lines": [{"text": "Bank column ⬆️ (Dr.)", "t": T(95.2)}], "out": T(120.4)},
        {"type": "card", "title": "Baad mein jama ⏳", "color": "orange", "x": X, "y": 840, "w": W, "h": 250, "t": T(97.1),
         "hl": [[T(97.1), T(120.2)]], "lines": [{"text": "Na Cash ⬆️, na Bank ⬆️", "t": T(103.9)}], "out": T(120.4)},
        {"type": "text", "text": "Cash Book ke **neeche** ✍️", "font": "head", "x": 540, "y": 600, "size": 62, "t": T(121.2)},
        {"type": "journal", "x": X, "y": 690, "w": W, "t": T(122.0),
         "rows": [{"text": "Cheque in Hand A/c ...Dr.", "dr": "₹", "t": T(130.4)}, {"text": "To (jisse mila)", "indent": True, "cr": "₹", "t": T(132.4)}]},
        {"type": "text", "text": "Jama ke din 🏦", "font": "head", "x": 540, "y": 1010, "size": 60, "t": T(135.1)},
        {"type": "text", "text": "Dr. side: **To Cheque in Hand**", "x": 540, "y": 1110, "size": 52, "t": T(140.9)},
        {"type": "text", "text": "Bank column ⬆️", "x": 540, "y": 1200, "size": 52, "t": T(143.4)},
    ]


build('ds2_cheque', 88.7, 145.3, ds2,
      lambda E: end_card(E, [("Jan 5: Cheque mila ₹6,000", 56), ("Jan 8: bank mein jama", 56), ("Jan 5 ki entry? 🤔", 76)],
                         "Comment karo 💬", "Poora video: Double Column Cash Book ▶️"))
