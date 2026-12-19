"""Three Shorts (1080x1920) cut from the Rectification of Errors long videos, in Ma'am's own voice.

  s01_rent    Part 1, Example 4: rent debited to the Landlord's A/c (the whole 4-step method in 39 s)
  s02_reena   Part 2, Example 1: why a Rs 20,000 mistake needs a Rs 40,000 entry (one cut inside)
  s03_type2   Part 2: the one word that tells you it's a Type 2 error
  s04_overcast Part 3: the Overcast / Undercast rule (side ulti / side wahi)

Times below are in the LONG video's seconds (its voice_final.wav / captions.srt), so they can be checked
against the long video; T() maps them onto the Short. Cut points were chosen in the gaps between words
(transcript_edit.json) and re-checked by transcribing each Short's audio.

Build:
  python3 episodes/rectification_shorts/gen_shorts.py              # writes <short>/scenes.json + voice.wav
  node pipeline/check_layout.js episodes/rectification_shorts/<short>/scenes.json
  node pipeline/render.js episodes/rectification_shorts/<short>/scenes.json episodes/rectification_shorts/<short>/voice.wav \
       episodes/rectification_shorts/<short>/<short>.mp4 --workers 4 --no-clean
"""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..')
GAP = 0.25        # silence between two joined clips
TAIL = 3.6        # end card after her last word
X, W = 40, 1000   # content column (the right ~60 px stays clear of YouTube's buttons)

CSS = """
#caption { bottom: 430px; max-width: 960px; font-size: 50px; padding: 12px 28px 14px; }
#brand { top: 150px; left: 50%; right: auto; transform: translateX(-50%); font-size: 34px; }
#brand img { width: 64px; height: 64px; }
.qcard .q-text { font-size: 40px; line-height: 52px; }
"""


def build(name, ep, clips, make_items, end_items):
    """clips: [(in, out)] in the long video's seconds. make_items(T) -> items; end_items(E) -> end-card items."""
    offs, acc = [], 0.0
    for a, b in clips:
        offs.append((a, b, acc)); acc += (b - a) + GAP
    speech = round(acc - GAP, 2); dur = round(speech + TAIL, 2)

    def T(x):
        for a, b, o in offs:
            if a - 0.6 <= x <= b + 0.6: return round(o + max(0.0, x - a), 2)
        raise ValueError(f'{name}: {x} is outside every clip')

    long_caps = json.load(open(os.path.join(EP, ep, 'scenes.json')))['captions']
    caps = []
    for c in long_caps:
        for a, b, o in offs:
            if a - 0.3 <= c['s'] < b:
                caps.append({"s": round(o + max(0.0, c['s'] - a), 2), "e": round(o + min(c['e'], b) - a, 2), "text": c['text']})
    scenes = [{"id": "main", "start": -0.5, "end": speech, "items": make_items(T)},
              {"id": "end", "start": speech, "end": dur + 0.5, "items": end_items(speech)}]
    out = {"width": 1080, "height": 1920, "duration": dur, "brand": "Ma'am ki Copy ✏️", "captionWords": 6,
           "hideProgress": True, "css": CSS, "scenes": scenes, "captions": caps}
    d = os.path.join(HERE, name); os.makedirs(d, exist_ok=True)
    json.dump(out, open(os.path.join(d, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)

    # audio: her words from the long video's final mix (already cleaned, -14 LUFS); 30 ms fades at every cut
    src = os.path.join(EP, ep, 'voice_final.wav')
    parts, chain = [], []
    for i, (a, b) in enumerate(clips):
        L = b - a
        chain.append(f'[0:a]atrim={a}:{b},asetpts=N/SR/TB,afade=t=in:d=0.03,afade=t=out:st={L - 0.03:.3f}:d=0.03'
                     + (f',apad=pad_dur={GAP}' if i < len(clips) - 1 else '') + f'[c{i}]')
        parts.append(f'[c{i}]')
    flt = ';'.join(chain) + ';' + ''.join(parts) + f'concat=n={len(clips)}:v=0:a=1,apad=whole_dur={dur}[o]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-filter_complex', flt, '-map', '[o]',
                    os.path.join(d, 'voice.wav')], check=True)
    print(f'{name}: speech {speech}s, total {dur}s, {len(caps)} captions')


def jbox(title, color, y, rows, t, fs=50, amtw=170, **kw):
    rs = []
    for r in rows:
        p, dr, cr, ta = r[:4]
        o = {"text": p, "dr": dr, "cr": cr, "indent": 1 if p.startswith('To ') else 0, "t": ta}
        if len(r) > 4 and r[4]: o["hl"] = r[4]
        if len(r) > 5 and r[5] is not None: o["strike"] = r[5]
        rs.append(o)
    it = {"type": "jbox", "title": title, "color": color, "x": X, "y": y, "w": W, "fs": fs, "amtw": amtw, "t": t, "rows": rs}
    it.update(kw); return it


def question(num, text, galti, gt):
    return {"type": "question", "num": num, "text": text, "galti": galti, "x": X, "y": 250, "w": W, "t": -0.5, "gt": gt}


def lane(t, out, text, y=1070, size=46):
    return {"type": "text", "text": text, "x": 540, "y": y, "size": size, "t": t, "out": out}


def end_card(E, lines, cta, more):
    its = [{"type": "text", "text": "Ab aap batao 👇", "font": "head", "x": 540, "y": 400, "size": 84, "t": E + 0.05, "dur": 0.4}]
    y = 580
    for i, (txt, size) in enumerate(lines):
        its.append({"type": "text", "text": txt, "x": 540, "y": y, "size": size, "t": E + 0.35 + 0.35 * i, "dur": 0.5}); y += size + 50
    its += [{"type": "stamp", "text": cta, "x": 540, "y": y + 80, "size": 56, "color": "green", "rot": -4, "t": E + 1.4},
            {"type": "text", "text": more, "x": 540, "y": y + 260, "size": 44, "color": "#555", "t": E + 1.2, "dur": 0.6}]
    return its


# ------------------------------------------------------------------ s01: Part 1, Example 4 (rent -> landlord)
def s01(T):
    return [
        question(4, "₹10,000 paid for rent was **debited to the Landlord's A/c**.", "Galti: Rent ki jagah Landlord ❌", T(448.6)),
        # on-screen hook for the first seconds: different words from the spoken line
        {"type": "text", "text": "Rent ki entry **Landlord** ke naam? 😬", "font": "head", "x": 540, "y": 700, "size": 52, "t": -0.5, "write": False, "out": T(454.9)},
        {"type": "text", "text": "4 steps mein theek karo ✅", "x": 540, "y": 820, "size": 56, "t": 0.6, "out": T(454.9)},
        jbox("✅ Correct entry", "green", 470, [("Rent A/c ...Dr.", "10,000", "", T(455.6), [[T(470.0), T(473.4)]]),
                                              ("To Cash A/c", "", "10,000", T(457.0), None, T(463.7))], T(455.1)),
        jbox("❌ Wrong entry", "red", 710, [("Landlord's A/c ...Dr.", "10,000", "", T(459.2), [[T(473.4), T(478.4)]]),
                                           ("To Cash A/c", "", "10,000", T(461.0), None, T(463.9))], T(458.9)),
        {"type": "stamp", "text": "Cash dono mein common ➜ hatao ✂️", "x": 540, "y": 1010, "size": 40, "color": "purple", "rot": -2, "slam": 0.4,
         "t": T(463.6), "out": T(465.9)},
        jbox("🛠️ Rectified entry", "blue", 970, [("Rent A/c ...Dr.", "10,000", "", T(466.6), [[T(470.0), T(473.4)]]),
                                                ("To Landlord's A/c", "", "10,000", T(468.0), [[T(473.4), T(478.4)]])], T(466.3), fs=54, amtw=180),
        {"type": "stamp", "text": "now corrected ✅", "x": 540, "y": 1260, "size": 38, "color": "green", "rot": -2, "slam": 0.4, "t": T(478.6)},
    ]


build('s01_rent', 'rectification_p1', [(442.55, 481.85)], s01,
      lambda E: end_card(E, [("₹2,000 paid for electricity,", 54), ("**Rent A/c** mein debit ho gaya ❌", 54), ("Rectified entry? 🤔", 76)],
                         "Comment karo 💬", "Poora chapter: Part 1 ▶️ channel par"))


# ------------------------------------------------------------------ s02: Part 2, Example 1 (Reena: amount double)
def s02(T):
    return [
        question(1, "A credit sale to Reena for **₹20,000** was wrongly passed through the **Purchases Book**.",
                 "Galti: Sales Book ki jagah Purchases Book ❌", 0.3),
        jbox("✅ Correct entry", "green", 520, [("Reena's A/c ...Dr.", "20,000", "", -0.5, [[T(114.1), T(121.0)], [T(126.9), T(133.2)]]),
                                              ("To Sales A/c", "", "20,000", -0.5)], -0.5),
        jbox("❌ Wrong entry", "red", 760, [("Purchases A/c ...Dr.", "20,000", "", -0.5),
                                           ("To Reena's A/c", "", "20,000", -0.5, [[T(114.1), T(121.0)], [T(133.5), T(139.6)]])], -0.5),
        {"type": "text", "text": "₹20,000 ki galti ➜ entry **₹40,000** ki? 🤔", "font": "head", "x": 540, "y": 1070, "size": 50, "t": -0.5,
         "write": False, "out": T(107.1)},
        {"type": "stamp", "text": "Common account? Kuch nahi ❌", "x": 540, "y": 1070, "size": 42, "color": "red", "rot": -2, "slam": 0.4,
         "t": T(107.4), "out": T(113.7)},
        lane(T(114.1), T(120.7), "**Reena**: correct mein **Dr.**  •  wrong mein __Cr.__"),
        lane(T(121.1), T(133.1), "Correct ✅ ➜ side **wahi**", size=52),
        lane(T(133.5), T(139.6), "Wrong ❌ ➜ side **ulti** 🔁", size=52),
        lane(T(140.0), T(146.9), "Reena 2 baar **Dr.** ➜ amount **double** ✖️2"),
        jbox("🛠️ Rectified entry", "blue", 1010, [("Reena's A/c ...Dr.", "40,000", "", T(147.5), [[T(151.4), T(152.7)], [T(180.3), T(182.4)]]),
                                                ("To Sales A/c", "", "20,000", T(176.6), [[T(182.5), T(184.0)]]),
                                                ("To Purchases A/c", "", "20,000", T(179.2), [[T(184.1), T(186.5)]])], T(147.3), fs=52, amtw=180),
    ]


build('s02_reena', 'rectification_p2', [(103.42, 152.76), (172.97, 186.8)], s02,
      lambda E: end_card(E, [("Credit sale to Aman ₹12,000,", 54), ("**Purchases Book** mein chali gayi ❌", 50), ("Aman ke aage kitna? 🤔", 72)],
                         "Comment karo 💬", "5 examples: Part 2 ▶️ channel par"))


# ------------------------------------------------------------------ s03: Part 2, "Book" = Type 2 error
def s03(T):
    return [
        {"type": "text", "text": "Question mein ye **1 word** dikhe? 👀", "font": "head", "x": 540, "y": 300, "size": 54, "t": -0.5, "write": False},
        {"type": "card", "title": "Part 2 ke questions 📒", "icon": "", "color": "blue", "x": X, "y": 400, "w": W, "h": 470, "t": T(426.1),
         "hl": [[T(429.3), T(430.5)]],
         "lines": [{"text": "Sale ➜ Purchases **Book** mein", "t": T(426.6)},
                   {"text": "Purchase ➜ Sales **Book** mein", "t": T(427.2)},
                   {"text": "Return ➜ Purchases Return **Book** mein", "t": T(427.8)},
                   {"text": "Return ➜ Sales Return **Book** mein", "t": T(428.4)}]},
        {"type": "stamp", "text": "'Book' likha hai ➜ Type 2 error", "x": 540, "y": 1000, "size": 50, "color": "red", "rot": -3, "slam": 0.6, "t": T(429.4)},
        {"type": "text", "text": "Connected accounts bhi **lapete** mein ⛓️", "x": 540, "y": 1150, "size": 48, "t": T(437.6)},
        {"type": "text", "text": "Correct + Wrong ➜ **merge** ➜ Rectified entry 🛠️", "x": 540, "y": 1260, "size": 42, "t": T(445.3)},
    ]


build('s03_type2', 'rectification_p2', [(424.6, 448.62)], s03,
      lambda E: end_card(E, [("Type 1 ya Type 2? 🤔", 76), ("\"Cash paid to Ram was", 52), ("debited to Shyam's A/c\"", 52)],
                         "Comment karo 💬", "5 examples: Part 2 ▶️ channel par"))


# ------------------------------------------------------------------ s04: Part 3, Overcast / Undercast rule
def s04(T):
    return [
        {"type": "text", "text": "Overcast ya Undercast? 🤔", "font": "head", "x": 540, "y": 300, "size": 64, "t": -0.5, "write": False},
        {"type": "text", "text": "Bas **1 rule** yaad karo ✅", "x": 540, "y": 400, "size": 52, "t": 0.4},
        {"type": "card", "title": "OVERCAST ⬆️", "sub": "total mein zyada likh diya", "icon": "➕", "color": "red", "x": X, "y": 480, "w": W, "h": 360,
         "t": T(39.2), "hl": [[T(42.6), T(52.9)], [T(63.2), T(67.7)]],
         "lines": [{"text": "Affected A/c ➜ side **ulti** 🔁", "t": T(48.2)}]},
        {"type": "card", "title": "UNDERCAST ⬇️", "sub": "total mein kam likh diya", "icon": "➖", "color": "green", "x": X, "y": 880, "w": W, "h": 360,
         "t": T(53.2), "hl": [[T(53.2), T(57.9)], [T(59.4), T(63.1)]],
         "lines": [{"text": "Affected A/c ➜ side **wahi** ✅", "t": T(55.5)}]},
    ]


build('s04_overcast', 'rectification_p3', [(39.0, 67.8)], s04,
      lambda E: end_card(E, [("Purchases Book", 54), ("**overcast** by ₹1,500 ⬆️", 54), ("Rectified entry? 🤔", 76)],
                         "Comment karo 💬", "7 examples: Part 3 ▶️ channel par"))
