"""Builds episodes/petty_cashbook_p1/scenes.json and voice_final.wav (lesson + standard outro lines 1, 3, 8, 6).

Times are voice_clean.wav seconds; D() maps them onto voice_edit.wav (edit_map.json). Captions live in cap.py.
Part 1 = the SIMPLE Petty Cash Book: one Amount Paid column, as Ma'am teaches it (Analytical is the next part).
"""
import json, os, subprocess
import numpy as np
from tmap import D
from cap import CAP
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SR = 48000
rd = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                            capture_output=True, check=True).stdout, dtype=np.float32)
lesson = rd(os.path.join(HERE, 'voice_edit.wav'))
L = len(lesson) / SR
o1, o3, o8, o6 = [rd(os.path.join(ROOT, 'branding', 'outro', f'{n:02d}.wav')) for n in (1, 3, 8, 6)]
T1 = round(L + 0.5, 2)                         # "Toh bachchon, aaj ke liye itna hi."
T3 = round(T1 + len(o1) / SR + 0.45, 2)        # practice question line
END = round(T3 + len(o3) / SR + 0.6, 2)        # end card starts
T8 = round(END + 0.5, 2)                       # subscribe line
T6 = round(T8 + len(o8) / SR + 0.55, 2)        # playlist line
DUR = round(max(T6 + len(o6) / SR + 1.6, END + 16.0), 2)
assert DUR - END <= 20, 'end card must fit YouTube end screen (max 20 s)'
y = np.zeros(int(DUR * SR) + SR, np.float32)
y[:len(lesson)] = lesson
for t, c in [(T1, o1), (T3, o3), (T8, o8), (T6, o6)]:
    y[int(t * SR):int(t * SR) + len(c)] += c
y = y[:int(DUR * SR)]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le',
                os.path.join(HERE, 'voice_final.wav')], input=y.tobytes(), check=True)

captions = [{"s": D(s), "e": D(e), "text": txt} for s, e, txt in CAP]
captions += [
    {"s": T1, "e": T1 + len(o1) / SR, "text": "Toh bachchon, aaj ke liye itna hi."},
    {"s": T3, "e": T3 + len(o3) / SR, "text": "Ek **practice question** comment mein diya hai. Apna answer wahin likhiye, main dekhungi."},
]

# ---------------------------------------------------------------- the question (photo: raw/question.jpg)
Q = [("Apr 1", "Received for petty cash", "2,000"), ("Apr 3", "Paid for postage", "300"), ("Apr 5", "Paid for telephone bill", "40"),
     ("Apr 8", "Paid for cartage", "140"), ("Apr 9", "Paid for postage", "200"), ("Apr 12", "Paid for sundry expenses", "100"),
     ("Apr 27", "Paid for taxi fare", "240")]
PAID = [int(a) for _, _, a in Q[1:]]
assert sum(PAID) == 1020 and 2000 - sum(PAID) == 980

# (card t, verdict t, verdict, colour, row: cell times {received | part | paid})
TX = [
    (129.4, 134.0, "Cash mila ➜ Amount Received column", "dr", dict(row=152.6, amt=155.2, part="To Cash A/c")),
    (161.2, 165.2, "Kharcha ➜ By Postage A/c • Amount Paid column", "cr", dict(row=165.2, amt=167.0, part="By Postage A/c")),
    (170.4, 174.7, "Kharcha ➜ By Telephone Bill A/c • Amount Paid column", "cr", dict(row=174.8, amt=177.4, part="By Telephone Bill A/c")),
    (179.9, 183.0, "Kharcha ➜ By Cartage A/c • Amount Paid column", "cr", dict(row=183.1, amt=185.2, part="By Cartage A/c")),
    (186.6, 190.6, "Kharcha ➜ By Postage A/c • Amount Paid column", "cr", dict(row=190.7, amt=192.6, part="By Postage A/c")),
    (193.9, 196.6, "Kharcha ➜ By Sundry Expenses A/c • Amount Paid column", "cr", dict(row=197.0, amt=199.9, part="By Sundry Expenses A/c")),
    (201.9, 206.8, "Taxi fare ➜ By Travelling Expenses A/c • Amount Paid column", "cr", dict(row=207.2, amt=208.7, part="By Travelling Expenses A/c")),
]
COLS = [{"h": "Amount Received (₹)", "w": 230, "a": "r", "c": "green", "bg": "#1f4bb8"}, {"h": "C.B.F.", "w": 100, "a": "c"}, {"h": "Date", "w": 225},
        {"h": "Particulars"}, {"h": "V. No.", "w": 110, "a": "c"}, {"h": "Amount Paid (₹)", "w": 230, "a": "r", "c": "red", "bg": "#b83232"}]


def row(i, live):
    d, _, a = Q[i]; x = TX[i][4]
    T = (lambda s: D(s)) if live else (lambda s: -30)
    r = {"t": T(x['row']), "c": [a if i == 0 else "", "", ("2026 " if i == 0 else "") + d, x['part'], "", a if i else ""], "ct": {("0" if i == 0 else "5"): T(x['amt'])}}
    return r


def sheet(t, rows, **extra):
    it = {"type": "sheet", "x": 160, "y": 238, "w": 1600, "t": t, "title": "Simple Petty Cash Book • April 2026", "fs": 36, "rh": 51, "minRows": 11,
          "cols": [dict(c) for c in COLS], "rows": rows}
    it.update(extra); return it


scenes = []
S = lambda id, a, b, items: scenes.append({"id": id, "start": a, "end": b, "items": items})

# 1. title + the question this video answers, on screen from the first seconds
S("intro", -0.5, D(10.7), [
    {"type": "text", "text": "Class 11 • Cash Book ka Part 3 📒", "x": 960, "y": 170, "size": 52, "color": "#555", "t": 0.1},
    {"type": "text", "text": "**Petty Cash Book**", "font": "head", "x": 960, "y": 305, "size": 130, "t": 0.3, "dur": 0.9},
    {"type": "text", "text": "Simple Cash Book ✅   Double Column ✅", "x": 960, "y": 440, "size": 54, "t": D(3.8)},
    {"type": "card", "title": "Aaj ka sawaal", "icon": "🤔", "color": "purple", "x": 330, "y": 520, "w": 1260, "h": 410, "t": 1.6, "hl": [[D(7.2), D(10.4)]],
     "lines": [{"text": "1 April ko ₹2,000 mile, mahine mein ₹1,020 kharch", "t": 2.2}, {"text": "1 May ko **kitna aur** milega?", "t": 3.2}]},
])
# 2. petty = small
EXP = [("🖨️", "Printing &<br>Stationery", 22.4), ("☕", "Chai-paani", 25.8), ("✉️", "Postage", 27.2), ("🛒", "Cartage", 28.2), ("🚕", "Travelling", 29.6)]
its = [{"type": "text", "text": "**Petty** = chhota-mota 🤏", "font": "head", "x": 960, "y": 200, "size": 96, "t": D(11.2)},
       {"type": "text", "text": "Roz ke chhote cash kharche", "x": 960, "y": 340, "size": 64, "t": D(17.9)}]
for i, (e, n, t) in enumerate(EXP):
    x = 265 + 350 * i
    its += [{"type": "emoji", "text": e, "x": x, "y": 530, "size": 150, "t": D(t)}, {"type": "text", "text": n, "x": x, "y": 725, "size": 54, "t": D(t) + 0.15}]
S("petty", D(10.7), D(31.8), its)
# 3. who keeps it
S("cashier", D(31.8), D(52.5), [
    {"type": "text", "text": "Chhote kharche **kaun** likhega?", "font": "head", "x": 960, "y": 175, "size": 74, "t": D(32.0)},
    {"type": "card", "title": "Head Cashier", "sub": "poore business ka cash", "icon": "👨‍💼", "color": "blue", "x": 150, "y": 270, "w": 780, "h": 480,
     "t": D(33.8), "tilt": -1, "hl": [[D(35.4), D(41.8)]], "lines": [{"text": "Har chhota kharcha likhna", "t": D(37.2)}, {"text": "bahut mushkil 😓", "t": D(40.8)}]},
    {"type": "card", "title": "Petty Cashier", "sub": "junior cashier", "icon": "🧾", "color": "green", "x": 990, "y": 270, "w": 780, "h": 480,
     "t": D(43.4), "tilt": 0.8, "hl": [[D(46.6), D(52.0)]], "lines": [{"text": "Sirf chhote-mote", "t": D(47.4)}, {"text": "expenses ka hisaab", "t": D(48.6)}]},
])
# 4. imprest system, step by step
STEP = [("1 tareekh", "💵", "blue", 53.2, 58.0, ["Fixed amount", "mila"], 57.0), ("Poora mahina", "🧾", "orange", 58.2, 64.8, ["Chhote kharche", "aur hisaab"], 60.2),
        ("Mahine ka end", "👛", "purple", 65.2, 70.9, ["Kuch amount", "bacha"], 69.0), ("Agla mahina", "🔁", "green", 71.2, 82.3, ["Jitna kharch,", "utna wapas"], 78.4)]
its = [{"type": "text", "text": "Paisa kaise chalta hai? 👇", "font": "head", "x": 960, "y": 165, "size": 70, "t": D(53.0), "out": D(90.0)},
       {"type": "text", "text": "**Imprest System** 🔁", "font": "head", "x": 960, "y": 165, "size": 90, "t": D(90.5), "dur": 0.7},
       {"type": "text", "text": "Reimburse = kharcha wapas ➜ amount **phir poora** ✅", "x": 960, "y": 800, "size": 62, "t": D(82.6), "hl": [[D(87.6), D(90.2)]]}]
for i, (ti, ic, c, a, b, ln, lt) in enumerate(STEP):
    its.append({"type": "card", "title": ti, "icon": ic, "color": c, "x": 60 + 460 * i, "y": 270, "w": 420, "h": 420, "t": D(a), "hl": [[D(a), D(b)]],
                "lines": [{"text": ln[0], "t": D(lt)}, {"text": ln[1], "t": D(lt) + 0.4}]})
S("imprest", D(52.5), D(92.9), its)
# 5. two methods
S("methods", D(92.9), D(104.1), [
    {"type": "text", "text": "Banane ke **2 tareeke**", "font": "head", "x": 960, "y": 175, "size": 78, "t": D(93.5)},
    {"type": "card", "title": "Simple", "sub": "Petty Cash Book", "icon": "📄", "color": "green", "x": 150, "y": 270, "w": 780, "h": 440, "t": D(96.9), "tilt": -1,
     "hl": [[D(100.0), D(104.1)]], "lines": [{"text": "**Aaj** ye karenge", "t": D(100.6)}]},
    {"type": "card", "title": "Analytical", "sub": "Petty Cash Book", "icon": "📊", "color": "orange", "x": 990, "y": 270, "w": 780, "h": 440, "t": D(98.0), "tilt": 0.8,
     "lines": [{"text": "Ye uske baad", "t": D(101.6)}]},
])
# 6. the format: each column lights up as she names it
fmt = sheet(D(104.1), [], minRows=9)
for c, t in zip(fmt['cols'], (108.9, 111.5, 112.7, 113.8, 115.3, 116.3)): c['t'] = D(t)
S("format", D(104.1), D(118.3), [
    {"type": "text", "text": "Petty Cash Book ka **format** ✍️", "font": "head", "x": 960, "y": 165, "size": 70, "t": D(104.4)}, fmt])
# 7. the question
qi = [{"date": d, "text": x, "amt": a} for d, x, a in Q]; qi[0]["hl"] = [[D(124.8), D(129.2)]]
S("question", D(118.3), D(129.3), [
    {"type": "qlist", "x": 260, "y": 110, "w": 1400, "t": D(118.6), "perCol": 7, "title": "Q. Prepare a Petty Cash Book • April 2026", "items": qi},
    {"type": "text", "text": "Imprest amount **₹2,000** hai. Agle mahine kitna milega? 🤔", "x": 960, "y": 850, "size": 58, "t": D(121.5)},
])
# 8. entries
cards = [{"t": D(a), "date": Q[i][0], "text": Q[i][1], "amt": Q[i][2], "verdict": v, "vt": D(b), "side": c} for i, (a, b, v, c, _) in enumerate(TX)]
rows = [row(i, True) for i in range(7)]
rows[0]["chl"] = {"0": [[D(134.0), D(137.3)]], "3": [[D(137.8), D(148.0)]]}   # empty cells glow: where it will go
S("entries", D(129.3), D(294.2), [
    {"type": "txns", "x": 160, "y": 88, "w": 1600, "t": D(129.4), "items": cards},
    sheet(D(129.3), rows),
    {"type": "stamp", "text": "To aur By, dono isi column mein", "x": 975, "y": 640, "size": 46, "color": "orange", "rot": -3, "t": D(144.8), "out": D(151.8), "overlapOK": True},
])
# 9. closing balance (rough work)
NM = ["Postage", "Telephone", "Cartage", "Postage", "Sundry", "Taxi fare"]
S("balance", D(294.2), D(308.0), [
    {"type": "text", "text": "April 30: **Closing balance** ⚖️", "font": "head", "x": 960, "y": 170, "size": 76, "t": D(294.5)},
    {"type": "sum", "x": 230, "y": 260, "t": D(299.0), "title": "Saare expenses (Amount Paid)",
     "items": [{"v": f"{n} &nbsp; {a}", "t": D(300.4) + 0.3 * i, "op": "+" if i else ""} for i, (n, a) in enumerate(zip(NM, PAID))], "total": {"v": "1,020", "t": D(303.4)}},
    {"type": "sum", "x": 1060, "y": 330, "t": D(298.0), "title": "Balance",
     "items": [{"v": "Mila &nbsp; 2,000", "t": D(298.3)}, {"v": "Kharch &nbsp; 1,020", "t": D(303.6), "op": "−"}], "total": {"v": "980", "t": D(306.0)}},
])
# 10. c/d, totals, b/d and the reimbursement, in the book
CD = {"c": ["", "", "Apr 30", "By Balance c/d", "", "980"]}
TOT = {"kind": "tot", "c": ["2,000", "", "", "", "", "2,000"]}
BD = {"c": ["980", "", "May 1", "To Balance b/d", "", ""]}
CA = {"c": ["1,020", "", "May 1", "To Cash A/c", "", ""]}
S("may", D(308.0), D(330.6), [
    {"type": "txns", "x": 160, "y": 88, "w": 1600, "t": D(308.2), "items": [
        {"t": D(308.2), "date": "May 1", "text": "Balance c/d ➜ brought down", "amt": "980", "verdict": "To Balance b/d ➜ Amount Received column", "vt": D(312.8), "side": "dr"},
        {"t": D(317.4), "date": "May 1", "text": "Head cashier ne aur diye (2,000 poora karne ko)", "amt": "1,020", "verdict": "Jitna kharch hua, utna hi wapas ➜ To Cash A/c", "vt": D(322.6), "side": "c"}]},
    sheet(D(308.0), [row(i, False) for i in range(7)] + [dict(CD, t=D(308.3), hl=[[D(309.8), D(312.6)]]), dict(TOT, t=D(308.9)),
          dict(BD, t=D(312.8), ct={"0": D(314.0)}), dict(CA, t=D(321.8), ct={"0": D(323.6)}, hl=[[D(323.6), D(326.2)]])], title="Simple Petty Cash Book"),
])
# 11. the answer, and why it is called imprest
S("answer", D(330.6), D(345.7), [
    {"type": "text", "text": "1 May: phir se **₹2,000** ✅", "font": "head", "x": 960, "y": 175, "size": 88, "t": D(330.9)},
    {"type": "sum", "x": 230, "y": 300, "t": D(332.4), "title": "Petty cashier ke paas",
     "items": [{"v": "Bacha tha &nbsp; 980", "t": D(332.6)}, {"v": "Aur mila &nbsp; 1,020", "t": D(333.4)}], "total": {"v": "2,000", "t": D(334.6)}},
    {"type": "card", "title": "May ka mahina", "icon": "🧾", "color": "green", "x": 960, "y": 290, "w": 800, "h": 380, "t": D(337.0), "hl": [[D(337.0), D(343.0)]],
     "lines": [{"text": "₹2,000 se petty expenses", "t": D(338.2)}, {"text": "Isi book mein record", "t": D(340.6)}]},
    {"type": "text", "text": "Yahi hai **Imprest System** 🔁", "font": "head", "x": 960, "y": 800, "size": 76, "t": D(343.3)},
])
# 12. finished book (stays up for "aaj ke liye itna hi")
S("final", D(345.7), T3 - 0.2, [
    {"type": "text", "text": "Balance **₹980** • May 1 ko mile **₹1,020** ✅", "font": "head", "x": 960, "y": 165, "size": 64, "t": D(345.8)},
    sheet(D(345.7), [row(i, False) for i in range(7)] + [dict(r, t=-30) for r in (CD, TOT, BD, CA)], title="Simple Petty Cash Book"),
])
# 13. practice question (outro line 3)
S("practice", T3 - 0.2, END, [
    {"type": "text", "text": "Practice question ✍️ (comment mein bhi hai)", "font": "head", "x": 960, "y": 165, "size": 64, "t": T3},
    {"type": "qlist", "x": 330, "y": 250, "w": 1260, "t": T3 + 0.3, "perCol": 6, "title": "Petty Cash Book banao • June 2026 • Imprest ₹1,500",
     "items": [{"date": d, "text": tx, "amt": a} for d, tx, a in [
         ("Jun 1", "Received for petty cash", "1,500"), ("Jun 4", "Paid for postage", "120"), ("Jun 9", "Paid for refreshments", "180"),
         ("Jun 15", "Paid for cartage", "250"), ("Jun 22", "Paid for taxi fare", "300"), ("Jun 28", "Paid for stationery", "90")]]},
    {"type": "stamp", "text": "July 1 ko kitna milega? 👇", "x": 960, "y": 850, "size": 46, "color": "green", "rot": -3, "t": T3 + 2.2},
])
# 14. end card: content on the LEFT half only; YouTube end-screen elements go on the empty right half
S("end", END, DUR, [
    {"type": "text", "text": "Thank you bachchon 🙏", "font": "head", "x": 560, "y": 230, "size": 76, "t": END + 0.2},
    {"type": "text", "text": "Yaad rakho 👇", "x": 560, "y": 370, "size": 46, "color": "#555", "t": END + 0.6},
    {"type": "text", "text": "🤏 **Petty** = chhote-mote kharche", "x": 560, "y": 470, "size": 42, "t": END + 1.0},
    {"type": "text", "text": "🔁 **Imprest** = jitna kharch, utna wapas", "x": 560, "y": 570, "size": 42, "t": END + 1.6},
    {"type": "text", "text": "Subscribe karo 🔔", "font": "head", "x": 560, "y": 740, "size": 64, "color": "red", "t": T8 + 1.5},
    {"type": "text", "text": "Poora chapter: playlist 👉", "x": 560, "y": 850, "size": 46, "color": "#444", "t": T6 + 0.5},
])

CSS = """
.scene[data-id="imprest"] .card .title { font-size: 42px; } .scene[data-id="imprest"] .card .line { font-size: 40px; margin-top: 10px; }
.scene[data-id="imprest"] .card .line + .line { margin-top: 0; } .scene[data-id="imprest"] .card .line + .line::before { content: ''; }
.scene[data-id="petty"] .txt { text-align: center; line-height: 1.4; }
.scene[data-id="cashier"] .card .line + .line { margin-top: 0; } .scene[data-id="cashier"] .card .line + .line::before { content: '   '; white-space: pre; }
.scene[data-id="question"] .qgrid, .scene[data-id="practice"] .qgrid { grid-template-columns: 1fr; }
.scene[data-id="question"] .qrow, .scene[data-id="practice"] .qrow { font-size: 46px; line-height: 78px; grid-template-columns: 160px 1fr 180px; } .scene[data-id="question"] .qd, .scene[data-id="practice"] .qd { font-size: 38px; }
.scene[data-id="balance"] .srow, .scene[data-id="answer"] .srow { font-size: 54px; line-height: 66px; } .scene[data-id="balance"] .stitle, .scene[data-id="answer"] .stitle { font-size: 40px; }
.scene[data-id="balance"] .srow .op, .scene[data-id="answer"] .srow .op { width: 60px; } .scene[data-id="balance"] .stot, .scene[data-id="answer"] .stot { font-size: 64px; }
.scene[data-id="practice"] .qrow { font-size: 42px; line-height: 70px; }
"""
out = {"brand": "Ma'am ki Copy ✏️", "topic": "Class 11 • Accountancy • Petty Cash Book", "captionWords": 8, "css": CSS,
       "duration": DUR, "scenes": scenes, "captions": captions}
json.dump(out, open(os.path.join(HERE, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
json.dump({"lesson_end": round(L, 2), "T1": T1, "T3": T3, "END": END, "T8": T8, "T6": T6, "DUR": DUR,
           "scenes": {s['id']: round(s['start'], 2) for s in scenes}}, open(os.path.join(HERE, 'timing.json'), 'w'), indent=1)
print(open(os.path.join(HERE, 'timing.json')).read())
