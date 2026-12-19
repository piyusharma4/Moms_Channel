"""Builds episodes/rectification_p3/scenes.json: Rectification of Errors, Part 3 (Type 3: totalling errors, Suspense A/c).

One recording (WA0005), in teaching order. All times below are voice_clean.wav seconds (transcript_merged.json);
T() maps them through order_map.json and edit_map.json (pauses + one stutter removed) onto the final audio.

Every example uses the same 3-line logic in the middle band, so the method is visible each time:
  1. overcast = total zyada / undercast = total kam
  2. the account's normal side -> reversed (overcast) or kept (undercast)
  3. the other side -> Suspense A/c
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OM = json.load(open(os.path.join(HERE, 'order_map.json')))['sections']
EM = json.load(open(os.path.join(HERE, 'edit_map.json')))
TAIL = 16.0  # end card; YouTube end-screen elements go on its right half


def O(t):
    for s in OM:
        a, b = s['src']
        if a - 0.05 <= t <= b + 0.05: return s['dst'] + min(max(t, a), b) - a
    raise ValueError(f'{t} is not in a kept section')


def D(t):
    segs = EM['segments']
    for sg in segs:
        a, b = sg['src']
        if a <= t <= b: return sg['dst'] + (t - a) / EM['tempo']
    nxt = [sg for sg in segs if sg['src'][0] > t]
    return nxt[0]['dst'] if nxt else segs[-1]['dst'] + (segs[-1]['src'][1] - segs[-1]['src'][0]) / EM['tempo']


T = lambda t: round(D(O(t)), 2)
END_SPEECH = T(283.5)
DUR = round(END_SPEECH + TAIL, 2)

# ------------------------------------------------------------------ captions: her words in Roman Hinglish (src start, src end, text)
CAP = [
    (0.9, 5.1, "Rectification of Errors: **Type 3** ke errors hote hain,"),
    (5.2, 7.8, "**total** ki mistake wale errors."),
    (7.8, 10.4, "Ye journal entry ki galti nahi hai."),
    (10.8, 14.4, "Aise questions mein hum __correct aur wrong entry nahi__ banate,"),
    (14.4, 17.1, "**direct rectified entry** banate hain."),
    (17.1, 19.9, "Inhe hum **one-sided error** bhi kehte hain."),
    (19.9, 24.9, "Aur agar ye mistake ho gayi ho, toh hamara **Trial Balance match nahi** karta."),
    (24.9, 30.0, "Trial Balance ko match karne ke liye hum usmein **Suspense Account** likh dete hain,"),
    (30.0, 33.6, "aur journal entry karke us galti ko sudhaar dete hain."),
    (34.3, 38.2, "Jo is type ke errors hain,"),
    (38.2, 42.1, "inhe **undercast** ya **overcast** wale questions bhi kehte hain."),
    (42.1, 44.5, "Agar **overcast** ho gaya ho,"),
    (45.7, 50.7, "toh iska matlab hai ki humne total mein **zyada** likh diya hai."),
    (51.1, 56.7, "Toh hum affected account ko journal entry mein **reverse side** lenge."),
    (57.0, 61.9, "Aur agar **undercast** hua hai, toh affected amount ko **same side** dikhayenge."),
    (62.0, 63.4, "Ye bahut **important point** hai:"),
    (63.5, 67.4, "agar **undercast** likha hai, toh aapko **same side** dikhana hai,"),
    (67.4, 72.2, "aur agar **overcast** likha hai, toh aapne side ko **reverse** kar dena hai."),
    # ex 1
    (72.3, 75.0, "Toh chaliye, example se samajh lete hain. **Example number 1**:"),
    (75.1, 79.3, "The Sales Book was **overcast** by ₹2,000."),
    (80.1, 86.6, "Isme kya hua ki Sales Book ko humne overcast kar diya: humne usko **2,000 zyada** dikha diya."),
    (86.7, 91.0, "Ab Sales Book par effect pada hai, toh hum kya karenge? Entry hogi:"),
    (91.1, 95.7, "**Sales A/c Dr. To Suspense A/c**. Kyun kiya humne ise?"),
    (96.0, 101.8, "Sales account toh __credit__ hota hai, par **debit** kyun kiya? Kyunki isme **overcast** word likha hua tha."),
    (101.9, 107.9, "Jab bhi overcast hoga, toh jo bhi affected account hai, usko humne **reverse** kar dena hai."),
    (108.0, 114.0, "Hamara Sales account hamesha credit hota hai, but overcast word hai, isliye"),
    (114.1, 119.9, "**Sales A/c Dr.**, aur credit side kya likhein? **Suspense A/c**: 2,000, 2,000."),
    # ex 2
    (121.1, 128.1, "**Second**: The Purchases Book was **overcast** by ₹1,000. Purchases Book overcast hogi."),
    (128.2, 131.9, "Purchases ko hum **debit** side likhte hain,"),
    (131.9, 139.2, "but overcast hai, isliye Purchases **credit** ho jaayegi. Debit side kya bachega? **Suspense account**."),
    (139.2, 144.7, "Toh entry banegi: **Suspense A/c Dr. To Purchases A/c**, 1,000, 1,000."),
    # ex 3
    (146.3, 155.3, "**Third**: The Sales Book was **undercast** by ₹3,000. Sales Book ko humne **kam** dikhaya hai."),
    (155.9, 161.3, "Agar Sales Book mein 3,000 kam dikhaya hai, toh maine bataya tha: jab bhi undercast likha hota hai,"),
    (161.3, 165.0, "toh hum **same side** lete hain, usko reverse nahi karte."),
    (165.1, 170.2, "Isliye Sales toh **credit** hogi. Ab debit mein kya likhna hai? **Suspense account**."),
    (170.3, 174.8, "Toh entry banegi: **Suspense A/c Dr. To Sales A/c**, 3,000."),
    # ex 4
    (176.6, 185.4, "Next, **question number 4**: The Purchases Book was **undercast** by ₹5,000."),
    (185.5, 191.3, "Agar undercast likha hai toh **seedha** hi lena hai: Purchases ko hum debit karte hain, debit hi karenge."),
    (191.4, 195.6, "**Purchases A/c Dr.**, aur credit kisko karna padega? **Suspense account**."),
    # ex 5
    (195.7, 205.6, "Next, **fifth example**: The Sales Book has been totalled ₹4,000 **short**."),
    (205.7, 211.7, "Yahan likha hai ki Sales Book ko humne total karte samay 4,000 **short** le liya."),
    (211.8, 218.9, "**Short** means wahi **undercast** ho gaya. Undercast hai toh **same** entry leni hai, koi change nahi karna."),
    (219.2, 224.2, "Sales Book hamari **credit** hoti hai, toh hum credit hi karenge. Toh debit kya hoga?"),
    (224.4, 228.4, "**Suspense A/c Dr. To Sales A/c**, 4,000."),
    # ex 6
    (230.4, 239.1, "**Sixth**: Purchases Return Book **overcast** by ₹6,000."),
    (239.2, 245.9, "Purchases Return ko hum generally **credit** karte hain: Purchases debit hoti hai, Purchases Return credit."),
    (246.1, 252.9, "Lekin wo overcast ho gayi hai, toh humein **reverse** karna padega: credit ke bajaye **debit** side lena padega."),
    (253.1, 257.7, "Entry banegi: **Purchases Return A/c Dr. To Suspense A/c**, 6,000."),
    # ex 7
    (259.3, 264.1, "**Seventh example**: Sales Return Book **undercast** by ₹3,000."),
    (264.2, 269.9, "Ab Sales Return Book undercast ho gayi hai. Undercast hai toh **same** hi lena hai."),
    (270.0, 276.2, "Sales hamari credit hoti hai, toh Sales Return Book hamari **debit** hoti hai."),
    (276.3, 281.1, "Aur banegi: **Sales Return A/c Dr. To Suspense A/c**, ₹3,000."),
    (281.2, 283.5, "Thank you."),
]
captions = [{"s": T(s), "e": T(e), "text": txt} for s, e, txt in CAP]

# ------------------------------------------------------------------ building blocks (layout bands as in Parts 1-2)
# y 84 question • y 340 / 430 / 520 the 3 logic lines • y 604 answer box • captions
scenes = []
S = lambda id, a, b, items: scenes.append({"id": id, "start": a, "end": b, "items": items})
L1, L2, L3, RECT_Y = 335, 425, 515, 604


def q(num, text, chip, t, gt, hl=()):
    return {"type": "question", "num": num, "text": text, "galti": chip, "x": 90, "y": 84, "w": 1740, "t": T(t), "gt": T(gt),
            "hl": [[T(a), T(b)] for a, b in hl]}


def line(y, t, text, size=54):
    return {"type": "text", "text": text, "x": 960, "y": y, "size": size, "t": T(t)}


def ans(rows, t):
    rs = []
    for p, dr, cr, ta, hl in rows:
        r = {"text": p, "dr": dr, "cr": cr, "indent": 1 if p.startswith("To ") else 0, "t": T(ta)}
        if hl: r["hl"] = [[T(a), T(b)] for a, b in hl]
        rs.append(r)
    return {"type": "jbox", "title": "🛠️ Rectified entry  (answer)", "color": "blue", "x": 240, "y": RECT_Y, "w": 1440, "fs": 58, "amtw": 210,
            "t": T(t), "rows": rs}


OVER = "Overcast ⬆️ ➜ side ulti 🔁"
UNDER = "Undercast ⬇️ ➜ side wahi ✅"

# ------------------------------------------------------------------ 1. intro
S("intro", 0, T(34.2), [
    # on-screen hook for the first seconds (different words from her opening line)
    {"type": "text", "text": "Trial Balance **match nahi** ho raha? ⚖️🤔", "font": "head", "x": 960, "y": 190, "size": 76, "t": -0.2, "write": False, "out": T(4.4)},
    {"type": "text", "text": "Part 3: **Type 3 Errors** 🧮", "font": "head", "x": 960, "y": 190, "size": 80, "t": T(4.6)},
    {"type": "card", "title": "Total ki galti ➕", "sub": "Book ka total galat", "icon": "🧮", "color": "blue", "x": 130, "y": 290, "w": 800, "h": 540,
     "t": T(5.2), "tilt": -0.8, "lines": [{"text": "Journal entry ki galti nahi", "t": T(7.9)},
                                          {"text": "Correct / Wrong entry __nahi__", "t": T(11.0)},
                                          {"text": "**Direct** rectified entry", "t": T(14.5)}]},
    {"type": "card", "title": "One-sided error ⚖️", "sub": "Trial Balance match nahi karta", "icon": "📒", "color": "purple", "x": 990, "y": 290, "w": 800, "h": 540,
     "t": T(17.2), "tilt": 0.8, "hl": [[T(24.9), T(30.0)]],
     "lines": [{"text": "Farak ➜ **Suspense A/c** mein", "t": T(26.0)}, {"text": "Journal entry se sudhaaro ✍️", "t": T(30.2)}]},
])

# ------------------------------------------------------------------ 2. the rule
S("rule", T(34.2), T(72.2), [
    {"type": "text", "text": "Undercast ya Overcast? 🔍", "font": "head", "x": 960, "y": 170, "size": 72, "t": T(38.3)},
    {"type": "card", "title": "OVERCAST ⬆️", "sub": "total mein zyada likh diya", "icon": "➕", "color": "red", "x": 130, "y": 260, "w": 800, "h": 470,
     "t": T(42.1), "tilt": -0.8, "hl": [[T(42.1), T(56.7)], [T(67.4), T(72.1)]],
     "lines": [{"text": "Affected A/c ➜ side **reverse** 🔁", "t": T(51.1)}, {"text": "Dr. tha ➜ **Cr.**  •  Cr. tha ➜ **Dr.**", "t": T(55.9)}]},
    {"type": "card", "title": "UNDERCAST ⬇️", "sub": "total mein kam likh diya", "icon": "➖", "color": "green", "x": 990, "y": 260, "w": 800, "h": 470,
     "t": T(57.0), "tilt": 0.8, "hl": [[T(57.0), T(61.9)], [T(63.5), T(67.4)]],
     "lines": [{"text": "Affected A/c ➜ **same** side ✅", "t": T(58.9)}, {"text": "Dr. tha ➜ **Dr.**  •  Cr. tha ➜ **Cr.**", "t": T(61.0)}]},
    {"type": "stamp", "text": "Bahut important point ⭐", "x": 960, "y": 830, "size": 48, "color": "purple", "rot": -2, "slam": 0.5, "t": T(62.0)},
])

# ------------------------------------------------------------------ 3-9. the 7 examples
S("ex1", T(72.2), T(120.6), [
    q(1, "The Sales Book was **overcast** by **₹2,000**.", OVER, 72.3, 100.1, hl=[(75.1, 79.3)]),
    line(L1, 82.9, "Overcast = total **₹2,000 zyada** ⬆️"),
    line(L2, 96.0, "Sales A/c normally **Cr.** ➜ overcast ➜ ulta ➜ **Dr.** 🔁"),
    line(L3, 116.3, "Doosri side ➜ **Suspense A/c** 🧾"),
    ans([("Sales A/c ...Dr.", "2,000", "", 91.1, [(96.0, 101.8), (114.1, 115.6)]),
         ("To Suspense A/c", "", "2,000", 93.2, [(117.8, 119.8)])], 90.0),
])

S("ex2", T(120.6), T(145.6), [
    q(2, "The Purchases Book was **overcast** by **₹1,000**.", OVER, 121.1, 132.9, hl=[(121.8, 125.9)]),
    line(L1, 125.9, "Overcast = total **₹1,000 zyada** ⬆️"),
    line(L2, 128.7, "Purchases A/c normally **Dr.** ➜ overcast ➜ ulta ➜ **Cr.** 🔁"),
    line(L3, 136.4, "Debit side bachi ➜ **Suspense A/c** 🧾"),
    ans([("Suspense A/c ...Dr.", "1,000", "", 140.4, [(140.4, 141.5)]),
         ("To Purchases A/c", "", "1,000", 141.9, [(141.9, 143.4)])], 139.2),
])

S("ex3", T(145.6), T(175.8), [
    q(3, "The Sales Book was **undercast** by **₹3,000**.", UNDER, 146.3, 160.1, hl=[(147.0, 150.5)]),
    line(L1, 153.8, "Undercast = total **₹3,000 kam** ⬇️"),
    line(L2, 165.1, "Sales A/c normally **Cr.** ➜ undercast ➜ **Cr.** hi ✅"),
    line(L3, 168.1, "Debit side ➜ **Suspense A/c** 🧾"),
    ans([("Suspense A/c ...Dr.", "3,000", "", 171.4, [(171.4, 172.3)]),
         ("To Sales A/c", "", "3,000", 172.4, [(172.4, 174.6)])], 170.3),
])

S("ex4", T(175.8), T(195.65), [
    q(4, "The Purchases Book was **undercast** by **₹5,000**.", UNDER, 176.6, 186.5, hl=[(178.9, 183.0)]),
    line(L1, 184.6, "Undercast = total **₹5,000 kam** ⬇️"),
    line(L2, 188.5, "Purchases A/c normally **Dr.** ➜ undercast ➜ **Dr.** hi ✅"),
    line(L3, 193.4, "Credit side ➜ **Suspense A/c** 🧾"),
    ans([("Purchases A/c ...Dr.", "5,000", "", 191.4, [(191.4, 192.7)]),
         ("To Suspense A/c", "", "5,000", 194.8, None)], 191.0),
])

S("ex5", T(195.65), T(229.5), [
    q(5, "The Sales Book was totalled **₹4,000 short**.", "Short = Undercast ⬇️ ➜ side wahi ✅", 195.7, 212.6, hl=[(199.0, 205.0)]),
    line(L1, 211.8, "**Short** = total **kam** = **Undercast** ⬇️"),
    line(L2, 219.2, "Sales A/c normally **Cr.** ➜ **Cr.** hi ✅"),
    line(L3, 223.5, "Debit side ➜ **Suspense A/c** 🧾"),
    ans([("Suspense A/c ...Dr.", "4,000", "", 224.8, [(224.8, 226.4)]),
         ("To Sales A/c", "", "4,000", 226.5, [(226.5, 228.4)])], 224.4),
])

S("ex6", T(229.5), T(258.6), [
    q(6, "The Purchases Return Book was **overcast** by **₹6,000**.", OVER, 230.4, 247.0, hl=[(232.3, 236.3)]),
    line(L1, 237.8, "Overcast = total **₹6,000 zyada** ⬆️"),
    line(L2, 241.0, "Purchases Return A/c normally **Cr.** ➜ overcast ➜ **Dr.** 🔁"),
    line(L3, 255.9, "Credit side ➜ **Suspense A/c** 🧾"),
    ans([("Purchases Return A/c ...Dr.", "6,000", "", 254.2, [(254.2, 255.9)]),
         ("To Suspense A/c", "", "6,000", 256.0, [(256.0, 257.7)])], 253.1),
])

S("ex7", T(258.6), END_SPEECH, [
    q(7, "The Sales Return Book was **undercast** by **₹3,000**.", UNDER, 259.3, 267.9, hl=[(260.5, 264.1)]),
    line(L1, 266.7, "Undercast = total **₹3,000 kam** ⬇️"),
    line(L2, 273.8, "Sales Return A/c normally **Dr.** ➜ undercast ➜ **Dr.** hi ✅"),
    line(L3, 278.5, "Credit side ➜ **Suspense A/c** 🧾"),
    ans([("Sales Return A/c ...Dr.", "3,000", "", 277.0, [(277.0, 278.4)]),
         ("To Suspense A/c", "", "3,000", 278.5, [(278.5, 281.1)])], 276.3),
])

# ------------------------------------------------------------------ end card: all 7 answers on the left (pause-and-revise), right half free
E = END_SPEECH
ROWS = [("1", "Sales Book overcast ₹2,000", "Sales Dr. / To Suspense"),
        ("2", "Purchases Book overcast ₹1,000", "Suspense Dr. / To Purchases"),
        ("3", "Sales Book undercast ₹3,000", "Suspense Dr. / To Sales"),
        ("4", "Purchases Book undercast ₹5,000", "Purchases Dr. / To Suspense"),
        ("5", "Sales Book ₹4,000 short", "Suspense Dr. / To Sales"),
        ("6", "Purchases Return overcast ₹6,000", "Purchases Return Dr. / To Suspense"),
        ("7", "Sales Return undercast ₹3,000", "Sales Return Dr. / To Suspense")]
S("end", E + 0.2, DUR, [
    {"type": "text", "text": "Part 3 ✅ Saare 7 answers 📝", "font": "head", "x": 620, "y": 150, "size": 60, "t": E + 0.3},
    {"type": "table", "x": 50, "y": 215, "cols": ["#", "Galti", "Rectified entry"], "colW": [60, 520, 560],
     "rows": [[[n, E + 0.8 + 0.4 * i], [g, E + 0.8 + 0.4 * i], [a, E + 1.0 + 0.4 * i, "blue"]] for i, (n, g, a) in enumerate(ROWS)]},
    {"type": "text", "text": "Overcast ➜ side ulti 🔁  •  Undercast ➜ side wahi ✅", "x": 620, "y": 880, "size": 40, "color": "purple", "t": E + 4.2},
    {"type": "text", "text": "Part 2 dekho 👉  •  Part 4 jald 🔔", "font": "head", "x": 620, "y": 960, "size": 44, "color": "red", "t": E + 4.8},
])

out = {"brand": "Ma'am ki Copy ✏️", "topic": "Class 11 • Accountancy • Rectification of Errors • Part 3", "captionWords": 8,
       "css": "#stage { --capfs: 46px; } .tbl td { font-size: 36px; padding: 5px 22px; } .tbl th { font-size: 30px; padding: 8px 22px; }", "duration": DUR, "scenes": scenes, "captions": captions}
json.dump(out, open(os.path.join(HERE, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
print('duration', DUR, 'end of speech', END_SPEECH, 'scenes', len(scenes), 'captions', len(captions))
for sc in scenes: print(f"  {sc['id']:10s} {sc['start']:7.2f}-{sc['end']:7.2f}")
