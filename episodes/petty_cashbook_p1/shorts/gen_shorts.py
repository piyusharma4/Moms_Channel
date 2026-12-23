"""Two Shorts (1080x1920) cut from the Petty Cash Book Part 1 video, in Ma'am's own voice, each closed with her
standard Shorts line (branding/outro/15.wav: "Poora video channel par hai").

  ps1_imprest   What the Imprest System is: jitna kharch, utna wapas          (theory)
  ps2_may1      2,000 mile, 1,020 kharch: 1 tareekh ko kitna aur milega?      (the question's answer)

Clip times are in voice_clean.wav seconds like the long video's gen_scenes.py. Build: see double_column_cashbook/shorts/gen_shorts.py.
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
.srow { font-size: 62px; line-height: 78px; } .srow .op { width: 70px; } .stitle { font-size: 44px; } .stot { font-size: 76px; } .sum { min-width: 760px; }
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


# ------------------------------------------------------------------ ps1: Imprest System
def ps1(T):
    st = [("1 tareekh: fixed amount 💵", "blue", 53.2, 58.0, "Head cashier ne diya", 55.0), ("Poora mahina: kharche 🧾", "orange", 58.2, 64.8, "Petty cashier ne hisaab rakha", 60.6),
          ("Agla mahina: reimburse 🔁", "green", 71.2, 90.2, "**Jitna kharch, utna wapas**", 78.4)]
    its = [{"type": "text", "text": "**Imprest System** kya hai?", "font": "head", "x": 540, "y": 330, "size": 72, "t": -0.5, "write": False},
           {"type": "text", "text": "Ek rule 👇", "x": 540, "y": 440, "size": 56, "t": -0.5, "write": False}]
    for i, (ti, c, a, b, ln, lt) in enumerate(st):
        its.append({"type": "card", "title": ti, "color": c, "x": X, "y": 520 + 270 * i, "w": W, "h": 235, "t": T(a), "hl": [[T(a), T(b)]], "lines": [{"text": ln, "t": T(lt)}]})
    return its


build('ps1_imprest', 53.0, 92.4, ps1,
      lambda E: end_card(E, [("₹2,000 mile, ₹1,020 kharch", 60), ("Agle mahine kitna milega? 🤔", 62)], "Comment karo 💬", "Poora video: Petty Cash Book ▶️"))


# ------------------------------------------------------------------ ps2: how much on May 1?
def ps2(T):
    return [
        {"type": "text", "text": "₹2,000 mile, **₹1,020** kharch", "font": "head", "x": 540, "y": 320, "size": 62, "t": -0.5, "write": False},
        {"type": "text", "text": "1 tareekh ko kitna aur milega? 🤔", "x": 540, "y": 430, "size": 58, "t": -0.5, "write": False},
        {"type": "sum", "x": 160, "y": 520, "t": T(297.9), "title": "April 30: closing balance",
         "items": [{"v": "Mila &nbsp; 2,000", "t": T(298.3)}, {"v": "Kharch &nbsp; 1,020", "t": T(301.6), "op": "−"}], "total": {"v": "980", "t": T(306.0)}},
        {"type": "sum", "x": 160, "y": 920, "t": T(312.8), "title": "May 1: fixed amount ₹2,000",
         "items": [{"v": "Balance b/d &nbsp; 980", "t": T(314.0)}, {"v": "Aur milega &nbsp; 1,020", "t": T(323.6)}], "total": {"v": "2,000 ✅", "t": T(334.6)}},
    ]


build('ps2_may1', 294.35, 336.6, ps2,
      lambda E: end_card(E, [("₹1,500 mile, ₹940 kharch", 60), ("Agle mahine kitna milega? 🤔", 62)], "Comment karo 💬", "Poora video: Petty Cash Book ▶️"))
