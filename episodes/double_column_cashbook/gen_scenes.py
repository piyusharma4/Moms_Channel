"""Builds episodes/double_column_cashbook/scenes.json and voice_final.wav (lesson + standard outro).

Times below are in voice_clean.wav seconds (transcript_chunks.json); D() maps them onto voice_edit.wav (edit_map.json).
After the lesson, the channel's standard outro is stitched in from branding/outro/NN.wav (OUTRO_SCRIPT.md):
  1 "Toh bachchon, aaj ke liye itna hi."          over the finished cash book
  3 "Ek practice question comment mein diya hai"  over the practice question
  8 "Agar yeh tareeka samajh aaya ... subscribe"  } over the end card (YouTube end-screen elements
  6 "Is chapter ke saare parts playlist mein hain" }  sit on its right half)
"""
import json, os, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
from tmap import D

SR = 48000
rd = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                            capture_output=True, check=True).stdout, dtype=np.float32)
lesson = rd(os.path.join(HERE, 'voice_edit.wav'))
L = len(lesson) / SR
OUT = lambda n: rd(os.path.join(ROOT, 'branding', 'outro', f'{n:02d}.wav'))
o1, o3, o8, o6 = OUT(1), OUT(3), OUT(8), OUT(6)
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

# ---------------------------------------------------------------- captions (src start, src end, text)
CAP = [
    (0.8, 5.7, "Hello kids, how are you? Today we will do **Double Column Cash Book**."),
    (5.8, 10.7, "As you can see from the name, Double Column means that there are **two columns**."),
    (11.5, 17.0, "Toh Double Column Cash Book mein humein do column banane padte hain:"),
    (17.0, 22.4, "ek **Cash** column aur ek **Bank** ka column. Saari transactions jo Cash aur Bank ko affect karti hain."),
    (22.6, 27.6, "Lekin dhyan rakhna hai ki jisse **Cash** kam ya zyada ho raha hai, use **Cash column** mein daalna hai,"),
    (27.6, 32.5, "aur jisse **Bank** kam ya zyada ho raha hai, use **Bank column** mein daalna hai."),
    (32.5, 36.5, "Rule same wahi follow karna hai jo humne Simple Cash Book mein kiya tha."),
    (36.8, 41.0, "Cash ya Bank **badh** raha hai, toh use **Debit side** dikhana hai,"),
    (41.0, 45.1, "aur Cash ya Bank __kam__ ho raha hai, toh use __Credit side__ dikhana hai."),
    (46.2, 52.6, "Lekin Two Column Cash Book mein ek cheez ka dhyan rakhna hota hai,"),
    (52.6, 59.0, "kuch transactions Cash Book ki **dono sides** ko affect karti hain: Cash aur Bank dono involved."),
    (59.1, 64.7, "Aisi transaction ko hum **Contra Entry** bolte hain. Agar humne bank mein paisa jama karwaya,"),
    (64.7, 70.7, "toh hamara **Bank badhega**, __Cash kam__ ho jaayega. Cash par bhi effect, Bank par bhi."),
    (71.0, 76.0, "Ye Contra Entry hogi. Business ne bank se paisa **withdraw** karwaya,"),
    (76.0, 81.6, "toh ismein bhi Cash aur Bank dono involved ho gaye, toh ise bhi **Contra Entry** bolte hain."),
    (84.0, 89.5, "Isi tarah jab humein **cheque receive** hota hai, toh kuch baaton ka dhyan rakhna hota hai."),
    (89.5, 95.0, "Agar cheque mila aur aapne **same day** bank mein deposit kar diya,"),
    (95.2, 99.6, "toh Cash Book mein **Bank column** badhega."),
    (99.6, 104.5, "Lekin agar usi din bank mein deposit **nahi** kiya,"),
    (104.5, 108.9, "toh na hum use Cash mein dikha sakte hain, na Bank mein: na Cash badha, na Bank."),
    (109.3, 115.0, "Us din cheque humne apne drawer mein rakh liya, bank mein jama nahi karaya,"),
    (115.0, 120.2, "kisi aur date mein jaake jama karaya,"),
    (120.6, 127.0, "toh hum uski ek entry Cash Book ke **neeche** kar dete hain, Cash Book mein nahi dikhate:"),
    (127.0, 133.6, "**Cheque in Hand A/c Dr.** __To__ jisse bhi wo cheque mila."),
    (135.1, 140.5, "Lekin jis din wo jama karaya gaya hai, us din hum uski entry Cash Book mein karenge:"),
    (140.5, 145.6, "Debit side **To Cheque in Hand**, aur **Bank column** badha denge."),
    (147.9, 153.5, "Chaliye, ab ek example ki help se Double Column Cash Book samajhte hain."),
    (153.5, 159.5, "Record the following transactions in a Double Column Cash Book with Cash and Bank column. 2026."),
    (160.0, 166.7, "First transaction: January 1, Cash in hand is **50,000** and Cash at bank is **40,000**."),
    (167.3, 173.3, "Two Column Cash Book ka format same tarah banayenge. Let's start, Debit side."),
    (174.4, 179.5, "Date column: 2026, January 1, **To Balance b/d**."),
    (179.5, 184.4, "Cash column **50,000**, Bank column **40,000**."),
    (184.4, 190.0, "January 2: Paid wages by cheque, Rs. 900."),
    (190.0, 195.6, "900 rupees ki payment hui hai, lekin cheque ke through, toh Credit side Bank ko kam karenge."),
    (195.6, 201.1, "Credit side likhenge: January 2, **By Wages**, Rs. 900."),
    (201.5, 206.6, "January 3: Received cash from Mohan, Rs. 10,000."),
    (207.0, 210.6, "Mohan se cash receive hua hai, Cash **badhega**, Debit side likhenge."),
    (211.2, 216.0, "January 3 ko **To Mohan**, aur Cash wale column mein **10,000**."),
    (216.5, 222.6, "January 4: Bought goods for cash, Rs. 2,000."),
    (223.9, 228.8, "Goods khareedi hain 2,000 rupees ki, aur wo bhi cash, toh Cash __jaayega__."),
    (229.2, 237.2, "January 4, Credit side, **By Purchases A/c**, Rs. 2,000, Cash wale column mein."),
    (237.7, 241.6, "January 5: Bought goods by cheque, Rs. 5,000."),
    (242.8, 247.5, "Goods khareedi hain, but payment cheque ke through hui hai, toh Credit side likhenge,"),
    (248.1, 255.5, "**By Purchases**, January 5 ko, 5,000 **Bank** wale column mein."),
    (255.8, 259.5, "January 6: Cash sales, Rs. 4,000."),
    (260.8, 267.4, "Humne nakad maal becha hai, toh Cash aayega, Cash **badhega**, Debit side likhenge,"),
    (268.0, 271.8, "January 6, **To Sales**, aur Cash wale column mein."),
    (273.3, 276.7, "January 7: Deposited into bank, Rs. 9,000."),
    (277.5, 280.1, "Ab dekhiye, ye aa gayi aapki **Contra Entry**!"),
    (280.8, 285.0, "Dhyan se suniye. Jab humne bank mein paisa deposit kiya hai,"),
    (285.4, 289.0, "toh hamara **Bank badhega** aur hamara __Cash kam__ ho jaayega."),
    (289.5, 295.3, "Toh ye 9,000 **dono side** lena padega. Debit side hum Bank wale column mein dikhayenge,"),
    (296.0, 302.1, "Credit side Cash wale column mein, kyunki bank balance badh gaya aur cash kam ho gaya."),
    (302.4, 306.7, "Bank wale column mein 9,000 dikhayenge toh Debit side likhenge **To Cash**,"),
    (307.4, 312.8, "aur Cash wale column mein dikhayenge toh likhenge __By Bank A/c__."),
    (313.1, 319.4, "Is entry ko highlight karne ke liye **L.F.** wale column mein **C** likh dete hain: C for Contra."),
    (321.1, 329.7, "Next: January 10, Purchased furniture by cheque, Rs. 3,000."),
    (330.4, 336.9, "3,000 ka furniture purchase kiya hai, cheque se payment hui hai, Credit side aayega:"),
    (337.5, 341.5, "January 10, **By Furniture**, Bank wale column mein 3,000."),
    (342.2, 348.3, "January 12: Withdrew from bank for office use, Rs. 1,000."),
    (349.3, 355.2, "Yahan dekhiye, phir **Contra Entry** aa gayi hai. Office use ke liye bank se 1,000 nikaale."),
    (355.8, 361.0, "Toh kya hoga? Hamara **Cash badh** jaayega aur hamara __Bank kam__ ho jaayega."),
    (361.5, 368.3, "Cash badh raha hai, isliye Debit side hum Cash wale column mein daalenge,"),
    (368.5, 371.0, "aur Credit side Bank wale column mein."),
    (371.7, 375.8, "Cash wale column mein daalenge toh likhenge **To Bank**,"),
    (376.1, 380.0, "Bank wale column mein daala hai toh likhenge __By Cash__,"),
    (380.9, 383.0, "aur L.F. wale column mein likh denge **C**."),
    (384.5, 393.2, "January 15: Received a cheque of Rs. 8,000 from Sethi Bros. and deposited in bank on the same day."),
    (393.7, 401.5, "8,000 Sethi Bros. se mile aur same day bank mein deposit, toh Bank balance **badh** gaya,"),
    (401.7, 406.7, "Debit side likhenge **To Sethi Bros.**, Bank column mein 8,000."),
    (407.3, 412.5, "Next: Received cheque from Ram, Rs. 7,000."),
    (412.8, 421.2, "January 18 ko cheque receive kiya Ram se, aur January 20 ko bank mein deposit kiya."),
    (421.7, 429.6, "Ram se January 18 ko 7,000 ka cheque mila tha, use January 20 ko jaake deposit kiya."),
    (430.1, 434.9, "January 18 ko toh **na Cash badhega, na Bank badhega**, isliye"),
    (435.7, 442.1, "Cash Book ke **neeche** entry pass kar sakte hain: **Cheque in Hand A/c Dr.** __To Ram__, 7,000."),
    (442.6, 446.7, "Aur January 20 ko jab humne wo bank mein deposit kiya,"),
    (447.4, 451.7, "toh hamara Bank balance **badh** jaayega. Likhna padega January 20 ko,"),
    (452.1, 457.5, "Particulars mein **To Cheque in Hand**, aur Bank wale column mein 7,000."),
    (458.8, 464.9, "January 25: Withdrew from bank for personal use, Rs. 1,800."),
    (466.8, 472.2, "Bank se withdrawal personal use ke liye kiya hai, ye hamari **Drawings** ban jaayengi."),
    (472.7, 475.9, "Bank balance __kam__ hoga, kyunki withdrawal hua hai,"),
    (476.5, 482.0, "Credit side likhenge: January 25 ko **By Drawings**, 1,800."),
    (499.0, 503.0, "January 26: Paid salary, Rs. 2,500 in cash."),
    (503.2, 510.1, "Salary paid 2,500, cash paid, Credit side jaayega: **By Salaries**, 2,500."),
    (513.0, 516.2, "January 28: Paid rent by cheque, Rs. 4,500."),
    (517.3, 521.0, "Rent pay hua hai, payment hua hai, Credit side aayega: **By Rent A/c**,"),
    (521.0, 524.3, "but cheque se payment hua hai, isliye Bank wale column mein 4,500."),
    (527.4, 530.3, "Iska **balance** nikaalenge. Pehle Cash ka balance."),
    (531.1, 535.8, "Cash ka Debit side total karte hain: 50,000, 10,000, 4,000, 1,000."),
    (536.6, 541.3, "Total **65,000**. Usmein se Credit side ka total minus karenge,"),
    (541.9, 544.0, "toh balance bachega **51,500**."),
    (545.7, 550.0, "Credit side: January 31, **By Balance c/d**, 51,500."),
    (551.6, 557.0, "Ab Bank ka total. Bank column, Debit side: 40,000, 9,000, 8,000, 7,000."),
    (557.9, 563.1, "Total **64,000**. Isme se Credit wale Bank column ka total minus karenge,"),
    (563.6, 565.9, "toh balance bachega **47,800**."),
    (568.7, 569.3, "Thank you."),
]
captions = [{"s": D(s), "e": D(e), "text": txt} for s, e, txt in CAP]
captions += [
    {"s": T1, "e": T1 + len(o1) / SR, "text": "Toh bachchon, aaj ke liye itna hi."},
    {"s": T3, "e": T3 + len(o3) / SR, "text": "Ek **practice question** comment mein diya hai. Apna answer wahin likhiye, main dekhungi."},
]

# ---------------------------------------------------------------- the question
Q = [("Jan 1", "Cash in hand", "50,000"), ("Jan 1", "Cash at bank", "40,000"), ("Jan 2", "Paid wages by cheque", "900"),
     ("Jan 3", "Received cash from Mohan", "10,000"), ("Jan 4", "Bought goods for cash", "2,000"),
     ("Jan 5", "Bought goods by cheque", "5,000"), ("Jan 6", "Cash sales", "4,000"), ("Jan 7", "Deposited into bank", "9,000"),
     ("Jan 10", "Furniture bought by cheque", "3,000"), ("Jan 12", "Drew from bank for office", "1,000"),
     ("Jan 15", "Cheque from Sethi Bros., deposited", "8,000"), ("Jan 18", "Received a cheque from Ram", "7,000"),
     ("Jan 20", "Deposited Ram's cheque in bank", ""), ("Jan 25", "Withdrew from bank (personal)", "1,800"),
     ("Jan 26", "Paid salaries in cash", "2,500"), ("Jan 28", "Paid rent by cheque", "4,500")]

# ---------------------------------------------------------------- transactions
# (card t, verdict t, date, card text, amt, verdict, verdict colour, rows=[(side, row t, date, particulars, lf, cash, bank)])
AYA_C, AYA_B = "Cash aaya ⬆️ ➜ Dr. side • Cash column", "Bank aaya ⬆️ ➜ Dr. side • Bank column"
GAYA_C, GAYA_B = "Cash gaya ⬇️ ➜ Cr. side • Cash column", "Bank gaya ⬇️ ➜ Cr. side • Bank column"
TX = [
    (174.4, 177.3, "Jan 1", "Opening: Cash ₹50,000 • Bank ₹40,000", "", "Opening balance ➜ Dr. side: To Balance b/d", "dr",
     [("dr", 177.8, "2026 Jan 1", "To Balance b/d", "", "50,000", "40,000")]),
    (184.0, 192.5, "Jan 2", "Wages diye (cheque se)", "900", GAYA_B, "cr", [("cr", 197.6, "2026 Jan 2", "By Wages A/c", "", "", "900")]),
    (201.5, 208.9, "Jan 3", "Mohan se cash mila", "10,000", AYA_C, "dr", [("dr", 212.5, "Jan 3", "To Mohan", "", "10,000", "")]),
    (216.5, 228.4, "Jan 4", "Goods khareede (cash se)", "2,000", GAYA_C, "cr", [("cr", 232.3, "Jan 4", "By Purchases A/c", "", "2,000", "")]),
    (237.7, 245.0, "Jan 5", "Goods khareede (cheque se)", "5,000", GAYA_B, "cr", [("cr", 248.1, "Jan 5", "By Purchases A/c", "", "", "5,000")]),
    (255.8, 265.2, "Jan 6", "Cash sales", "4,000", AYA_C, "dr", [("dr", 269.6, "Jan 6", "To Sales A/c", "", "4,000", "")]),
    (273.3, 279.5, "Jan 7", "Cash bank mein jama kiya", "9,000", "Contra 🔁 Bank ⬆️ Dr. • Cash ⬇️ Cr.", "c",
     [("dr", 305.7, "Jan 7", "To Cash A/c", "C", "", "9,000"), ("cr", 311.8, "Jan 7", "By Bank A/c", "C", "9,000", "")]),
    (321.1, 335.3, "Jan 10", "Furniture khareeda (cheque se)", "3,000", GAYA_B, "cr", [("cr", 339.0, "Jan 10", "By Furniture A/c", "", "", "3,000")]),
    (342.2, 350.3, "Jan 12", "Bank se cash nikala (office ke liye)", "1,000", "Contra 🔁 Cash ⬆️ Dr. • Bank ⬇️ Cr.", "c",
     [("dr", 372.4, "Jan 12", "To Bank A/c", "C", "1,000", ""), ("cr", 377.0, "Jan 12", "By Cash A/c", "C", "", "1,000")]),
    (384.5, 399.0, "Jan 15", "Sethi Bros. ka cheque, usi din bank mein", "8,000", AYA_B, "dr", [("dr", 403.0, "Jan 15", "To Sethi Bros.", "", "", "8,000")]),
    # Jan 18 has its own scene (no Cash Book entry)
    (443.9, 448.0, "Jan 20", "Ram ka cheque bank mein jama", "7,000", "Bank aaya ⬆️ ➜ Dr. side: To Cheque in Hand", "dr",
     [("dr", 453.9, "Jan 20", "To Cheque in Hand", "", "", "7,000")]),
    (458.8, 471.6, "Jan 25", "Bank se nikala (personal use)", "1,800", "Drawings ➜ Bank gaya ⬇️ Cr. side", "cr",
     [("cr", 480.3, "Jan 25", "By Drawings A/c", "", "", "1,800")]),
    (499.0, 506.0, "Jan 26", "Salaries diye (cash mein)", "2,500", GAYA_C, "cr", [("cr", 508.1, "Jan 26", "By Salaries A/c", "", "2,500", "")]),
    (513.0, 518.3, "Jan 28", "Rent diya (cheque se)", "4,500", GAYA_B, "cr", [("cr", 519.7, "Jan 28", "By Rent A/c", "", "", "4,500")]),
]
ROWS = [r for x in TX for r in x[7]]


def book(t, upto=None, **extra):
    """Double column cash book; rows written (with their own times) up to src time `upto` (None = all, already written)."""
    sel = [r for r in ROWS if upto is None or r[1] <= upto]
    mk = lambda r: {"t": D(r[1]) if upto is not None else t - 30, "date": r[2], "part": r[3], "lf": r[4], "cash": r[5], "bank": r[6]}
    it = {"type": "cashbook", "double": True, "x": 60, "y": 238, "w": 1800, "t": t, "title": "Double Column Cash Book", "rows": 10,
          "dr": [mk(r) for r in sel if r[0] == "dr"], "cr": [mk(r) for r in sel if r[0] == "cr"]}
    it.update(extra)
    return it


def cards(txs):
    return [{"t": D(x[0]), "date": x[2], "text": x[3], "amt": x[4], "verdict": x[5], "vt": D(x[1]), "side": x[6]} for x in txs]


scenes = []
S = lambda id, a, b, items: scenes.append({"id": id, "start": a, "end": b, "items": items})

# 1. title + promise (no cold open: straight into the topic)
S("intro", -0.5, D(11.3), [
    {"type": "text", "text": "Class 11 • Cash Book ka Part 2 📒", "x": 960, "y": 200, "size": 52, "color": "#555", "t": 0.2},
    {"type": "text", "text": "**Double Column Cash Book**", "font": "head", "x": 960, "y": 330, "size": 112, "t": D(3.1), "dur": 1.0},
    {"type": "text", "text": "💵 **Cash** column + 🏦 **Bank** column", "x": 960, "y": 470, "size": 66, "t": D(5.8)},
    {"type": "card", "title": "Aaj seekhenge", "icon": "🎯", "color": "purple", "x": 330, "y": 545, "w": 1260, "h": 410, "t": D(7.0),
     "lines": [{"text": "Contra Entry (C) 🔁", "t": D(7.6)}, {"text": "Cheque in Hand 🧾 + Balance ⚖️", "t": D(8.6)}]},
])
# 2. two columns
S("columns", D(11.3), D(32.4), [
    {"type": "text", "text": "**2** amount columns, har side par", "font": "head", "x": 960, "y": 175, "size": 74, "t": D(11.5)},
    {"type": "card", "title": "Cash column", "sub": "Cash par asar? ➜ yahan", "icon": "💵", "color": "blue", "x": 150, "y": 270, "w": 780, "h": 470,
     "t": D(15.6), "tilt": -1, "hl": [[D(22.6), D(27.6)]], "lines": [{"text": "Cash aaya / Cash gaya", "t": D(24.0)}]},
    {"type": "card", "title": "Bank column", "sub": "Bank par asar? ➜ yahan", "icon": "🏦", "color": "purple", "x": 990, "y": 270, "w": 780, "h": 470,
     "t": D(17.6), "tilt": 0.8, "hl": [[D(27.6), D(32.4)]], "lines": [{"text": "Bank mein aaya / gaya", "t": D(28.6)}]},
])
# 3. the rule
S("rule", D(32.4), D(46.0), [
    {"type": "text", "text": "Rule wahi: **Simple Cash Book** jaisa ✅", "font": "head", "x": 960, "y": 190, "size": 72, "t": D(32.6)},
    {"type": "rule", "label": "💵 🏦", "color": "blue", "x": 139, "y": 320, "t": D(35.0), "hl": [[D(36.8), D(41.0)], [D(41.0), D(45.5)]],
     "dr": "<b>Increase ⬆️ ➜ Debit</b>", "drT": D(37.8), "drGloss": "Cash / Bank **badha**", "drGlossT": D(38.8),
     "cr": "<i>Decrease ⬇️ ➜ Credit</i>", "crT": D(41.8), "crGloss": "Cash / Bank __ghata__", "crGlossT": D(43.0)},
])
# 4. contra entry
S("contra", D(46.0), D(83.8), [
    {"type": "text", "text": "**Contra Entry** 🔁 = Cash + Bank dono par asar", "font": "head", "x": 960, "y": 180, "size": 66, "t": D(46.4)},
    {"type": "card", "title": "Bank mein jama", "sub": "cash deposit kiya", "icon": "🏦⬅️💵", "color": "blue", "x": 150, "y": 270, "w": 780, "h": 470,
     "t": D(61.0), "tilt": -1, "hl": [[D(62.0), D(70.7)]], "lines": [{"text": "Bank ⬆️ badha", "t": D(65.5)}, {"text": "Cash ⬇️ kam hua", "t": D(67.7)}]},
    {"type": "card", "title": "Bank se nikala", "sub": "cash withdraw kiya", "icon": "🏦➡️💵", "color": "purple", "x": 990, "y": 270, "w": 780, "h": 470,
     "t": D(72.5), "tilt": 0.8, "hl": [[D(72.5), D(81.6)]], "lines": [{"text": "Cash ⬆️ badha", "t": D(75.0)}, {"text": "Bank ⬇️ kam hua", "t": D(76.2)}]},
    {"type": "stamp", "text": "L.F. column mein likho: C", "x": 960, "y": 820, "size": 46, "color": "orange", "rot": -3, "t": D(79.5)},
])
# 5. cheques
S("cheque", D(83.8), D(147.5), [
    {"type": "text", "text": "Cheque mila 🧾 ➜ **2 case**", "font": "head", "x": 960, "y": 175, "size": 74, "t": D(84.2)},
    {"type": "card", "title": "Usi din jama", "sub": "same day deposit", "icon": "✅", "color": "green", "x": 110, "y": 265, "w": 820, "h": 580,
     "t": D(89.5), "tilt": -1, "hl": [[D(89.5), D(99.6)]], "lines": [{"text": "Bank column ⬆️ (Dr.)", "t": D(95.6)}]},
    {"type": "card", "title": "Baad mein jama", "sub": "cheque drawer mein rakha", "icon": "⏳", "color": "orange", "x": 990, "y": 265, "w": 820, "h": 580,
     "t": D(99.8), "tilt": 0.8, "hl": [[D(99.8), D(145.6)]],
     "lines": [{"text": "Us din: na Cash, na Bank", "t": D(105.0)}, {"text": "Neeche: Cheque in Hand A/c Dr.", "t": D(127.0)},
               {"text": "Jama: To Cheque in Hand", "t": D(140.5)}]},
])
# 6. the question
qitems = [{"date": d, "text": tx, "amt": a} for d, tx, a in Q]
qitems[0]["hl"] = [[D(161.0), D(166.8)]]; qitems[1]["hl"] = [[D(164.4), D(166.8)]]
S("question", D(147.5), D(174.2), [
    {"type": "qlist", "x": 70, "y": 105, "w": 1780, "t": D(148.0), "perCol": 8,
     "title": "Q. Record in a Double Column Cash Book (Cash + Bank columns) • January 2026", "items": qitems},
])
# 7. entries Jan 1 - Jan 15
S("entries1", D(174.2), D(407.1), [
    {"type": "txns", "x": 110, "y": 88, "w": 1700, "t": D(174.4), "items": cards(TX[:10])},
    book(D(174.2), upto=406.0),
    {"type": "stamp", "text": "C = Contra (L.F. column)", "x": 960, "y": 760, "size": 44, "color": "orange", "rot": -3,
     "t": D(316.0), "out": D(320.8), "overlapOK": True},
    {"type": "stamp", "text": "C = Contra (L.F. column)", "x": 960, "y": 760, "size": 44, "color": "orange", "rot": -3,
     "t": D(380.9), "out": D(384.2), "overlapOK": True},
])
# 8. Jan 18: cheque in hand (not in the Cash Book)
S("chq-hand", D(407.1), D(443.6), [
    {"type": "txns", "x": 110, "y": 88, "w": 1700, "t": D(408.9),
     "items": [{"t": D(408.9), "date": "Jan 18", "text": "Ram se cheque mila (abhi jama nahi)", "amt": "7,000",
                "verdict": "Na Cash ⬆️ na Bank ⬆️ ➜ Cash Book mein NAHI", "vt": D(430.4), "side": "c"}]},
    {"type": "card", "title": "Jan 18", "sub": "cheque mila, drawer mein rakha", "icon": "🧾", "color": "orange", "x": 150, "y": 290, "w": 780, "h": 420,
     "t": D(413.0), "tilt": -1, "out": D(435.4), "hl": [[D(430.4), D(434.9)]], "lines": [{"text": "Na Cash ⬆️, na Bank ⬆️", "t": D(431.5)}]},
    {"type": "card", "title": "Jan 20", "sub": "bank mein jama kiya", "icon": "🏦", "color": "purple", "x": 990, "y": 290, "w": 780, "h": 420,
     "t": D(416.8), "tilt": 0.8, "out": D(435.4), "lines": [{"text": "Ab Bank ⬆️ badhega", "t": D(428.8)}]},
    {"type": "text", "text": "Cash Book ke **neeche** likho ✍️", "font": "head", "x": 960, "y": 330, "size": 66, "t": D(435.7)},
    {"type": "journal", "x": 320, "y": 420, "t": D(436.0),
     "rows": [{"text": "Jan 18  Cheque in Hand A/c  ...Dr.", "dr": "7,000", "t": D(438.3)},
              {"text": "To Ram", "indent": True, "cr": "7,000", "t": D(440.7)}],
     "narration": {"text": "(Cheque mila, bank mein abhi jama nahi hua)", "t": D(441.6)}},
])
# 9. entries Jan 20 - Jan 28
S("entries2", D(443.6), D(526.6), [
    {"type": "txns", "x": 110, "y": 88, "w": 1700, "t": D(443.9), "items": cards(TX[10:])},
    book(D(443.6), upto=526.0),
])
# 10. cash balance (rough work)
S("bal-cash", D(526.6), D(545.4), [
    {"type": "text", "text": "Pehle **Cash** ka balance 💵", "font": "head", "x": 960, "y": 175, "size": 74, "t": D(527.4)},
    {"type": "sum", "x": 300, "y": 280, "t": D(531.1), "title": "Dr. side (Cash column)",
     "items": [{"v": v, "t": D(tt)} for v, tt in [("50,000", 533.5), ("10,000", 534.5), ("4,000", 535.0), ("1,000", 535.6)]],
     "total": {"v": "65,000", "t": D(536.6)}},
    {"type": "sum", "x": 780, "y": 280, "t": D(539.2), "title": "Cr. side (Cash column)",
     "items": [{"v": v, "t": D(539.3) + 0.25 * i} for i, v in enumerate(["2,000", "9,000", "2,500"])], "total": {"v": "13,500", "t": D(540.4)}},
    {"type": "sum", "x": 1270, "y": 380, "t": D(541.9), "title": "Balance",
     "items": [{"v": "65,000", "t": D(542.0)}, {"v": "13,500", "t": D(542.3), "op": "−"}], "total": {"v": "51,500", "t": D(543.6)}},
])
# 11. cash c/d into the book
BAL = {"date": "Jan 31", "part": "By Balance c/d", "cash": "51,500", "bank": "47,800"}
S("cd-cash", D(545.4), D(551.4), [
    {"type": "text", "text": "Jan 31: **By Balance c/d** ➜ Cash ₹51,500", "x": 960, "y": 160, "size": 58, "t": D(545.7)},
    book(D(545.4), bal=dict(BAL, bank="", t=D(548.0), hl=[[D(548.0), D(551.3)]])),
])
# 12. bank balance (rough work)
S("bal-bank", D(551.4), D(566.4), [
    {"type": "text", "text": "Ab **Bank** ka balance 🏦", "font": "head", "x": 960, "y": 175, "size": 74, "t": D(551.6)},
    {"type": "sum", "x": 230, "y": 280, "t": D(553.6), "title": "Dr. side (Bank column)",
     "items": [{"v": v, "t": D(tt)} for v, tt in [("40,000", 555.3), ("9,000", 555.9), ("8,000", 556.4), ("7,000", 556.9)]],
     "total": {"v": "64,000", "t": D(557.9)}},
    {"type": "sum", "x": 710, "y": 280, "t": D(560.5), "title": "Cr. side (Bank column)",
     "items": [{"v": v, "t": D(560.6) + 0.2 * i} for i, v in enumerate(["900", "5,000", "3,000", "1,000", "1,800", "4,500"])],
     "total": {"v": "16,200", "t": D(562.3)}},
    {"type": "sum", "x": 1220, "y": 380, "t": D(563.6), "title": "Balance",
     "items": [{"v": "64,000", "t": D(563.7)}, {"v": "16,200", "t": D(564.0), "op": "−"}], "total": {"v": "47,800", "t": D(565.3)}},
])
# 13. the finished book (stays up for "aaj ke liye itna hi")
S("final", D(566.4), T3 - 0.2, [
    {"type": "text", "text": "Cash **₹51,500** ✅   Bank **₹47,800** ✅", "font": "head", "x": 960, "y": 160, "size": 64, "t": D(566.6)},
    book(D(566.4), bal=dict(BAL, t=D(566.6), hl=[[D(566.6), D(569.5)]]),
         totals={"t": D(567.2), "drCash": "65,000", "drBank": "64,000", "crCash": "65,000", "crBank": "64,000"}),
])
# 14. practice question (outro line 3)
S("practice", T3 - 0.2, END, [
    {"type": "text", "text": "Practice question ✍️ (comment mein bhi hai)", "font": "head", "x": 960, "y": 165, "size": 64, "t": T3},
    {"type": "qlist", "x": 330, "y": 250, "w": 1260, "t": T3 + 0.3, "perCol": 5, "title": "Double Column Cash Book banao • March 2026",
     "items": [{"date": d, "text": tx, "amt": a} for d, tx, a in [
         ("Mar 1", "Cash ₹20,000 • Bank ₹15,000", ""), ("Mar 5", "Cash deposited into bank", "6,000"),
         ("Mar 9", "Cheque from Rita, deposited same day", "4,000"), ("Mar 14", "Withdrew from bank for office", "2,000"),
         ("Mar 20", "Paid rent by cheque", "3,000")]]},
    {"type": "stamp", "text": "Balance comment mein likho 👇", "x": 960, "y": 840, "size": 46, "color": "green", "rot": -3, "t": T3 + 2.2},
])
# 15. end card: content on the LEFT half only; YouTube end-screen elements go on the empty right half
S("end", END, DUR, [
    {"type": "text", "text": "Thank you bachchon 🙏", "font": "head", "x": 560, "y": 230, "size": 76, "t": END + 0.2},
    {"type": "text", "text": "Yaad rakho 👇", "x": 560, "y": 370, "size": 46, "color": "#555", "t": END + 0.6},
    {"type": "text", "text": "🔁 **Contra** = Cash + Bank dono (C)", "x": 560, "y": 470, "size": 42, "t": END + 1.0},
    {"type": "text", "text": "🧾 Baad mein jama = **Cheque in Hand**", "x": 560, "y": 570, "size": 42, "t": END + 1.6},
    {"type": "text", "text": "Subscribe karo 🔔", "font": "head", "x": 560, "y": 740, "size": 64, "color": "red", "t": T8 + 1.5},
    {"type": "text", "text": "Poora chapter: playlist 👉", "x": 560, "y": 850, "size": 46, "color": "#444", "t": T6 + 0.5},
])

out = {"brand": "Ma'am ki Copy ✏️", "topic": "Class 11 • Accountancy • Double Column Cash Book", "captionWords": 8,
       "duration": DUR, "scenes": scenes, "captions": captions}
json.dump(out, open(os.path.join(HERE, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
json.dump({"lesson_end": round(L, 2), "T1": T1, "T3": T3, "END": END, "T8": T8, "T6": T6, "DUR": DUR,
           "chapters_src": {}}, open(os.path.join(HERE, 'timing.json'), 'w'), indent=1)
print('lesson', round(L, 2), 'end card', END, 'duration', DUR, 'scenes', len(scenes), 'captions', len(captions))
