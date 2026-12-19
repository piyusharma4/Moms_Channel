"""Builds episodes/rectification_p4/scenes.json: Rectification of Errors, Part 4 (Type 4: two-sided errors that also
put the Trial Balance out, so the difference goes to Suspense A/c). Last part of the series.

5 recordings (WA0006-10, joined in order). All times below are voice_clean.wav seconds (transcript_merged.json).
T(t) maps them through order_map.json (cold open + lesson) and edit_map.json (pauses + 3 example labels removed) onto
the final audio. T(t, "teaser") maps a time inside the cold open (src 482.6-491.0, the IOC payoff).

Layout = Part 2 (Part 1 rules): question y 84 • correct (left) + wrong (right) y 285 • one note in the lane y 557 •
rectified entry (answer) y 604 • captions. Common lines are struck through when she says "hata dijiye".
Screen numbers the examples 1-4 (she recorded "Example 1, 3, 4, 5"; no Example 2 recording).
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from tmap import T  # noqa: E402

TAIL = 16.0  # end card; YouTube end-screen elements go on its right half
END_SPEECH = T(501.5)
DUR = round(END_SPEECH + TAIL, 2)
TS = lambda t: T(t, "teaser")

# ------------------------------------------------------------------ captions: her words in Roman Hinglish (src start, src end, text)
CAP_TEASER = [
    (482.6, 484.8, "Do baar IOC credit nahi karenge,"),
    (484.86, 488.0, "lekin hum is amount ko **double** kar denge,"),
    (488.04, 491.0, "toh credit side IOC aa jaayega: **30,000**."),
]
CAP = [
    (1.4, 3.4, "Hello bachchon, kaise ho aap?"),
    (3.42, 6.0, "Aaj hum **Type 4** errors karenge."),
    (6.02, 9.22, "Aapko maine **Type 1** error sikhaaya hai, jismein humne padha"),
    (9.3, 13.0, "ki jo **individual account** ko affect karne waale errors hote hain,"),
    (13.26, 16.06, "woh **book** error nahi hote, woh **account** error hote hain."),
    (16.06, 19.16, "Woh humne Type 1 mein padha. Phir humne **Type 2** mein padha:"),
    (19.2, 23.8, "**book** errors, aise errors jo apne saath **connected account** ko bhi affect kar dete the."),
    (24.22, 29.26, "Phir humne **Type 3** mein **undercast** aur **overcast** waale questions kiye."),
    (29.32, 33.44, "Ab **Type 4** jo hote hain, woh thoda sa **complex** hote hain,"),
    (33.44, 37.28, "kyunki **oot-patang** type ki galtiyaan usmein hoti hain, aur students ko thoda sa"),
    (37.6, 40.74, "mushkil lagta hai usko **rectify** karna aur **identify** karna."),
    (40.82, 43.34, "Koi baat nahi, main aapko sikhaaungi."),
    (43.34, 45.6, "Iske liye aap ek **copy-pen** nikaaliye ✍️"),
    (45.6, 51.64, "Example ke saath main aapko ek-ek example karwaati jaaungi, aur aap mere saath kariye."),
    # ex 1: Preeti / Jyoti
    (54.12, 55.02, "**Example 1**:"),
    (56.14, 62.8, "Preeti was paid **₹2,800** but **Jyoti** was debited by **₹2,000**."),
    (63.06, 67.54, "Dekhiye, is question mein woh keh rahe hain ki Preeti ko 2,800 rupees pay kare."),
    (67.72, 71.72, "Pehle hum is **first half** se apni **correct entry** bana lenge:"),
    (71.86, 77.52, "**Preeti A/c Dr. To Cash**, 2,800, 2,800."),
    (77.68, 82.4, "Galti kya hui hai? **Jyoti** was debited by ₹2,000."),
    (83.0, 87.4, "Aur inhone kya kara? Jyoti ko debit kar diya, 2,000 se."),
    (87.8, 90.94, "**Naam bhi galat** likh diya: Preeti ki jagah Jyoti ho gaya,"),
    (90.94, 95.38, "aur **amount bhi** 2,000 rupees le liye, instead of 2,800."),
    (95.6, 100.74, "Toh hamaari jo **wrong entry** banegi, woh banegi: **Jyoti A/c Dr. To Cash**."),
    (100.88, 105.58, "Ab dekhiye amount kaise daalenge: Jyoti mein toh **2,000** aayega, kyunki unhone galti kari hai."),
    (105.66, 109.8, "But cash ke liye inhone kuch nahi kaha ki cash account mein kuch gadbad hui hai."),
    (109.98, 117.58, "Toh hum yahi maan ke chalenge ki cash mein koi gadbad nahi hui, toh cash mein **2,800** hi likhenge."),
    (117.62, 122.86, "Toh hamaari entry hogi: **Jyoti Dr. 2,000** aur **To Cash 2,800**."),
    (123.1, 127.12, "Ab hum banaayenge **rectified entry**. Ab dekhiye, isme **common** kya hai?"),
    (127.22, 134.58, "In dono mein common hai **To Cash 2,800**: correct entry mein bhi hai,"),
    (134.96, 138.8, "wrong entry mein bhi hai. Ise hum **hata denge** ✂️"),
    (138.92, 143.94, "Ab dekhiye, rectified entry kaise banegi. Pehle aap dekhenge:"),
    (143.94, 149.28, "correct entry mein **Preeti debit** ho rahi hai 2,800 se. Debit kar dijiye: **Preeti A/c Dr.**"),
    (149.82, 155.5, "2,800. Wrong entry mein hamaare paas **Jyoti** bachi hui hai, 2,000 ke saath debit ho rahi hai."),
    (155.78, 161.48, "Ise hum **reverse** karenge, kyunki yeh wrong entry hai: **To Jyoti**, 2,000 rupees likha jaayega."),
    (161.6, 166.64, "Ab dekhiye, **balance equal nahi** ho raha: Preeti ke aage 2,800, Jyoti 2,000."),
    (167.16, 171.72, "Toh jo hamaara bacha balance, usko hum likhenge **To Suspense Account 800**."),
    # ex 2: Mohan / Sohan
    (176.56, 182.48, "A sale of **₹2,000** made to **Mohan** was correctly entered in the Sales Book"),
    (182.48, 187.24, "but wrongly posted to the debit of **Sohan** as **₹200**."),
    (188.16, 192.8, "Pehle hum **correct entry** banaate hain: a sale of 2,000 made to Mohan."),
    (193.04, 198.14, "Entry banegi: **Mohan Dr. To Sales**, 2,000 rupees."),
    (198.42, 205.24, "Wrongly posted to debit of **Sohan**: sirf Sohan mein gadbad hui hai."),
    (205.3, 210.06, "Toh Sohan ko inhone debit kar diya hai, 200 rupees se. Toh entry hogi:"),
    (210.06, 215.26, "**Sohan Dr. To Sales**. Sales mein koi gadbad nahi boli gayi hai, isliye Sales mein **2,000** aayega,"),
    (215.28, 217.68, "Sohan mein **200** rupees aayega."),
    (217.74, 221.04, "Ab isse **rectified entry** agar hum banaate hain, toh isse pehle dekhiye:"),
    (221.1, 226.12, "**To Sales A/c 2,000**, To Sales A/c 2,000: dono mein **common** hai, hata dijiye ✂️"),
    (226.22, 230.76, "Aur correct entry mein Mohan debit ho raha hai, toh entry banegi **Mohan A/c Dr.**"),
    (231.32, 236.38, "Ab Sohan wrong entry mein debit ho raha hai; humein ise **credit** karna padega,"),
    (236.38, 241.26, "kyunki isko **reverse** karna hai, yeh wrong hai. Toh hum **To Sohan**, aur amount iske aage **200**."),
    (242.24, 246.9, "Hum dekhein: debit mein Mohan ke saamne **2,000** aur credit mein Sohan ke saamne **200**."),
    (246.9, 252.58, "Toh baaki jo credit mein balance ban raha hai, **1,800** ka, use hum likhenge **To Suspense Account**."),
    # ex 3: Piyush, discount not entered
    (258.08, 264.86, "**Discount allowed** to Piyush of **₹50** on his payment of **₹4,450**"),
    (264.86, 269.84, "has **not been entered** in the discount column of Cash Book."),
    (270.02, 276.22, "The credit to Piyush's account stands at **₹4,500**. Yeh hamaara question hai."),
    (276.34, 285.34, "Ab is question mein woh kehte hain ki Piyush ne humein payment kari 4,450 ki, aur 50 rupees ka humne use discount allow kar diya."),
    (285.38, 291.82, "Pehle hum **correct entry** banaate hain: **Cash A/c Dr., Discount Allowed A/c Dr., To Piyush**."),
    (291.96, 298.66, "Cash humein mila hai 4,450 ka, likh denge debit mein; Discount Allowed ke aage likh denge 50 rupees,"),
    (299.0, 303.98, "aur To Piyush mein total aa jaayega **4,500**. Yeh hamaari correct entry ban gayi."),
    (304.1, 310.08, "Ab wrong entry mein kya hai? Inhone bola hai ki humne cash book mein **discount dikhaaya hi nahi**."),
    (310.46, 314.42, "Toh hamaari **wrong entry** kya banegi? **Cash A/c Dr. To Piyush**."),
    (314.6, 323.18, "Aur yeh bhi bola gaya hai ki humne Piyush ko credit kara hai 4,500 se, toh Piyush ke aage **4,500** hi aa jaayega."),
    (323.2, 329.44, "But jo cash hai, uske liye kuch nahi kaha gaya. Iska matlab cash toh **4,450** hi hoga,"),
    (329.46, 336.56, "aur humne discount ko debit nahi karna, kyunki discount inhone nahi dikhaaya. Toh hamaari wrong entry bani:"),
    (336.98, 344.7, "**Cash A/c Dr. 4,450** aur **To Piyush 4,500**. Dekhiye, yeh **match nahi** ho raha. Koi baat nahi,"),
    (344.72, 346.96, "ab hum banaayenge **rectified entry**."),
    (348.54, 357.84, "**Cash A/c Dr. 4,450** dono entries mein hai, wrong mein bhi: common hai, kaat dijiye ✂️ **To Piyush**"),
    (358.38, 365.98, "4,500, To Piyush 4,500: dono entry se **cancel** kar dijiye. Same hai dono: amount bhi same, entry bhi same."),
    (366.18, 373.58, "Ab hamaare paas kya bachta hai? Sirf **Discount Allowed**, woh bhi correct entry mein, debit side. Toh hum iski rectified entry banaayenge:"),
    (374.1, 379.24, "**Discount Allowed A/c Dr. To Suspense A/c**, rupees 50, rupees 50."),
    # ex 4: IOC debited instead of credited
    (384.62, 389.84, "**₹15,000** received from **IOC** were **debited** to its account."),
    (390.22, 394.18, "'Its account' likha, means sirf **IOC ke account** mein gadbad hui hai."),
    (394.26, 399.94, "**Correct entry** banaate hain: humein 15,000 received hue hain: **Cash A/c Dr. To IOC**,"),
    (400.14, 403.98, "15,000, 15,000. Ab **wrong entry** kya hogi?"),
    (404.04, 409.28, "Were debited to its account: humne IOC ke account ko **debit** kar diya."),
    (409.42, 414.42, "Sirf IOC ke account mein gadbad hui hai, toh **cash as it is** rahega, koi gadbad nahi hui hogi."),
    (414.82, 418.56, "Toh entry banegi: **Cash A/c Dr.**: jo pehle bhi debit tha, woh toh debit hi rahega."),
    (418.74, 424.34, "Ek gadbad aur hogi: IOC ko humne usko bhi debit kar diya. Toh entry ban gayi: **IOC A/c Dr.**"),
    (424.96, 430.22, "Ab credit kya hua? **Kuch nahi**. Entry aadhi-adhoori hai, but humein wrong entry mein yahi dikhaana hai:"),
    (430.24, 437.1, "Cash A/c Dr. 15,000 aur IOC A/c Dr. 15,000: dono 15,000-15,000 **debit** honge."),
    (437.12, 444.0, "Aur mujhe lagta hai ki yeh gadbad zyaada accountant se us samay hui hogi, jab woh **ledger posting** kar rahe honge."),
    (444.1, 451.24, "Unhone cash account ko toh debit kiya; jab IOC ke account mein posting karne lage, toh use bhi **debit side** daal diya amount ko."),
    (451.24, 454.82, "Chaliye, koi baat nahi, aap isko **rectify** karte hain."),
    (454.82, 464.06, "Correct aur wrong, dono entries mein **Cash A/c Dr. 15,000** ho raha hai: **common** hai,"),
    (464.36, 469.9, "hata dijiye ✂️ Ab rectified entry banaane ke liye: correct entry mein **IOC credit** ho rahi hai,"),
    (471.02, 475.88, "toh humein rectified entry mein IOC ko toh credit karna hi hai,"),
    (475.88, 480.36, "aur wrong entry mein IOC **debit** ho rahi hai; ise bhi humein theek karna hai, iski **side change** karni hai."),
    (480.72, 484.8, "Toh IOC yahaan phir **credit** hogi. Do baar IOC credit nahi karenge,"),
    (484.86, 491.0, "lekin hum is amount ko **double** kar denge, toh credit side IOC aa jaayega **30,000**."),
    (491.18, 495.04, "Toh debit side kya aayega? **Suspense Account**. Toh entry ban jaayegi:"),
    (495.04, 499.66, "**Suspense A/c Dr. 30,000 To IOC 30,000**."),
    (499.8, 501.46, "Thank you 🙏"),
]
captions = [{"s": TS(s), "e": TS(e), "text": txt} for s, e, txt in CAP_TEASER] + [{"s": T(s), "e": T(e), "text": txt} for s, e, txt in CAP]

# ------------------------------------------------------------------ building blocks (Part 1 layout rules; see pipeline/README.md)
scenes = []
S = lambda id, a, b, items: scenes.append({"id": id, "start": a, "end": b, "items": items})
ROWS_Y, LANE_Y, RECT_Y = 285, 557, 604


def q(num, text, galti, t, gt, hl=(), tf=T):
    return {"type": "question", "num": num, "text": text, "galti": galti, "x": 90, "y": 84, "w": 1740, "t": tf(t), "gt": tf(gt),
            "hl": [[tf(a), tf(b)] for a, b in hl]}


def box(kind, rows, t, tf=T, **kw):
    """kind: correct | wrong | rect. rows: (particulars, dr, cr, appear, hl windows[, strike time])."""
    title, color, x, y, w, fs, amtw = {"correct": ("✅ Correct entry", "green", 24, ROWS_Y, 924, 50, 175),
                                       "wrong": ("❌ Wrong entry", "red", 972, ROWS_Y, 924, 50, 175),
                                       "rect": ("🛠️ Rectified entry  (answer)", "blue", 240, RECT_Y, 1440, 54, 200)}[kind]
    rs = []
    for row in rows:
        p, dr, cr, ta, hl = row[:5]
        r = {"text": p, "dr": dr, "cr": cr, "indent": 1 if p.startswith("To ") else 0, "t": tf(ta)}
        if hl: r["hl"] = [[tf(a), tf(b)] for a, b in hl]
        if len(row) > 5 and row[5] is not None: r["strike"] = tf(row[5])
        rs.append(r)
    it = {"type": "jbox", "title": title, "color": color, "x": x, "y": y, "w": w, "fs": fs, "amtw": amtw, "t": tf(t), "rows": rs}
    it.update(kw)
    return it


def lane_stamp(t, out, text, color="red", y=LANE_Y):
    return {"type": "stamp", "text": text, "x": 960, "y": y, "size": 32, "color": color, "rot": -1.5, "slam": 0.15, "t": T(t), "out": T(out)}


def lane_text(t, out, text, size=44, y=LANE_Y):
    return {"type": "text", "text": text, "x": 960, "y": y, "size": size, "t": T(t), "out": T(out)}


# ------------------------------------------------------------------ 0. cold open: the IOC payoff (her own words, ~8 s)
S("teaser", -0.5, T(1.2) - 0.05, [
    q(4, "**₹15,000** received from **IOC** were debited to its account.", "₹15,000 ki galti ➜ entry ₹30,000 ki? 🤔", 482.6, 484.9,
      tf=TS),
    {"type": "text", "text": "Galti **₹15,000** ki ➜ entry **₹30,000** ki? 🤔", "font": "head", "x": 960, "y": 380, "size": 72, "t": -0.4,
     "write": False},
    box("rect", [("Suspense A/c ...Dr.", "30,000", "", 489.4, None),
                 ("To IOC A/c", "", "30,000", 489.6, [(488.6, 491.0)])], 486.0, tf=TS),
])

# ------------------------------------------------------------------ 1. intro: types 1-3 recap, type 4, the method
INTRO_END = T(53.9)
S("intro", T(1.2), INTRO_END, [
    {"type": "text", "text": "Part 4: **Type 4 Errors** 🧩", "font": "head", "x": 960, "y": 170, "size": 80, "t": T(1.3)},
    {"type": "card", "title": "Type 1 👤", "sub": "Account ki galti", "icon": "", "color": "green", "x": 60, "y": 250, "w": 420, "h": 300, "out": T(37.3),
     "t": T(6.0), "tilt": -0.8, "lines": [{"text": "Part 1 ✅", "t": T(6.3)}]},
    {"type": "card", "title": "Type 2 📒", "sub": "Book ki galti", "icon": "", "color": "blue", "x": 520, "y": 250, "w": 420, "h": 300, "out": T(37.3),
     "t": T(17.3), "tilt": 0.6, "lines": [{"text": "Part 2 ✅", "t": T(17.6)}]},
    {"type": "card", "title": "Type 3 🧮", "sub": "Total ki galti", "icon": "", "color": "orange", "x": 980, "y": 250, "w": 420, "h": 300, "out": T(37.3),
     "t": T(24.2), "tilt": -0.6, "lines": [{"text": "Part 3 ✅", "t": T(24.5)}]},
    {"type": "card", "title": "Type 4 🧩", "sub": "Thoda complex", "icon": "", "color": "red", "x": 1440, "y": 250, "w": 420, "h": 300, "out": T(37.3),
     "t": T(29.3), "tilt": 0.8, "hl": [[T(29.3), T(53.9)]], "lines": [{"text": "**Aaj** 👈", "t": T(29.6)}]},
    {"type": "card", "title": "Type 4 ka tareeka 🔑", "sub": "har example mein yahi 4 steps (copy mein likh lo ✍️)", "icon": "", "color": "purple",
     "x": 260, "y": 260, "w": 1400, "h": 600, "t": T(37.6),
     "lines": [{"text": "1. **Correct** ✅ + **Wrong** ❌ entry banao", "t": T(38.4)},
               {"text": "2. **Common** hatao ✂️", "t": T(40.0)},
               {"text": "3. Correct ➜ side **wahi** • Wrong ➜ **ulti** 🔁", "t": T(41.6)},
               {"text": "4. Bacha **farak** ➜ **Suspense A/c** ⚖️", "t": T(43.0)}]},
])

# ------------------------------------------------------------------ 2. example 1: Preeti paid, Jyoti debited with a smaller amount
S("ex1", INTRO_END, T(173.8), [
    q(1, "**Preeti** was paid **₹2,800** but **Jyoti** was debited by **₹2,000**.", "Galti: naam bhi ❌ amount bhi ❌", 54.1, 87.8,
      hl=[(56.1, 62.8), (77.7, 82.4)]),
    box("correct", [("Preeti's A/c ...Dr.", "2,800", "", 71.9, [(143.9, 149.3)]),
                    ("To Cash A/c", "", "2,800", 73.9, [(127.2, 134.6)], 137.0)], 67.7),
    box("wrong", [("Jyoti's A/c ...Dr.", "2,000", "", 97.7, [(150.9, 158.3)]),
                  ("To Cash A/c", "", "2,800", 100.2, [(134.9, 137.0)], 137.0)], 95.6),
    lane_text(100.9, 109.8, "Jyoti ➜ **2,000** (jo galti hui)  •  Cash ➜ ?"),
    lane_text(110.0, 122.9, "Cash ke baare mein kuch nahi likha ➜ **2,800 hi** ✅"),
    lane_stamp(125.3, 138.8, "Common: To Cash 2,800 ➜ hatao ✂️", "purple"),
    lane_text(143.9, 149.3, "Correct ✅ ➜ side **wahi**: **Preeti Dr.**"),
    lane_text(150.9, 161.5, "Wrong ❌ ➜ side **ulti** 🔁: Jyoti Dr. ➜ **To Jyoti**"),
    lane_text(161.6, 171.8, "Dr. **2,800** − Cr. **2,000** = farak **800** ➜ Suspense ⚖️"),
    box("rect", [("Preeti's A/c ...Dr.", "2,800", "", 147.9, None),
                 ("To Jyoti's A/c", "", "2,000", 158.4, None),
                 ("To Suspense A/c", "", "800", 167.2, [(167.2, 171.8)])], 138.9),
])

# ------------------------------------------------------------------ 3. example 2: sale to Mohan posted to Sohan's debit as 200
S("ex2", T(173.8), T(254.3), [
    q(2, "A sale of **₹2,000** made to **Mohan** was correctly entered in the Sales Book but wrongly posted to the debit of **Sohan** as **₹200**.",
      "Galti: Mohan ki jagah Sohan ❌ • 2,000 ki jagah 200 ❌", 175.2, 203.7, hl=[(176.6, 187.2)]),
    box("correct", [("Mohan's A/c ...Dr.", "2,000", "", 195.9, [(226.2, 230.8)]),
                    ("To Sales A/c", "", "2,000", 197.0, [(221.1, 222.3)], 225.5)], 188.2),
    box("wrong", [("Sohan's A/c ...Dr.", "200", "", 210.1, [(231.3, 238.2)]),
                  ("To Sales A/c", "", "2,000", 210.7, [(222.6, 223.6)], 225.5)], 205.3),
    lane_text(211.5, 217.7, "Sales mein galti nahi ➜ **2,000 hi** ✅  •  Sohan ➜ **200**"),
    lane_stamp(221.1, 226.1, "Common: To Sales 2,000 ➜ hatao ✂️", "purple"),
    lane_text(226.2, 230.8, "Correct ✅ ➜ side **wahi**: **Mohan Dr.**"),
    lane_text(231.3, 238.1, "Wrong ❌ ➜ side **ulti** 🔁: Sohan Dr. ➜ **Cr.**"),
    lane_stamp(238.2, 242.0, "To Sohan's A/c ➜ 200 ✅", "purple"),
    lane_text(242.2, 252.6, "Dr. **2,000** − Cr. **200** = farak **1,800** ➜ Suspense ⚖️"),
    box("rect", [("Mohan's A/c ...Dr.", "2,000", "", 228.6, None),
                 ("To Sohan's A/c", "", "200", 239.0, [(238.2, 241.3)]),
                 ("To Suspense A/c", "", "1,800", 250.0, [(249.0, 252.6)])], 217.7),
])

# ------------------------------------------------------------------ 4. example 3: discount allowed not entered in the cash book
S("ex3", T(254.3), T(380.2), [
    q(3, "Discount **₹50** allowed to **Piyush** on his payment of **₹4,450** not entered in Cash Book. Piyush's A/c credited **₹4,500**.", "Galti: discount ₹50 likha hi nahi ❌", 256.7, 306.0,
      hl=[(258.1, 269.8)]),
    box("correct", [("Cash A/c ...Dr.", "4,450", "", 287.2, None, 355.3),
                    ("Discount Allowed A/c ...Dr.", "50", "", 288.9, [(366.2, 371.0)]),
                    ("To Piyush's A/c", "", "4,500", 291.0, None, 361.3)], 285.4),
    box("wrong", [("Cash A/c ...Dr.", "4,450", "", 312.1, [(323.2, 329.4)], 355.3),
                  ("To Piyush's A/c", "", "4,500", 313.2, [(314.6, 323.2)], 361.3)], 310.5),
    # correct entry has 3 rows here, so the notes sit in the (still empty) answer band
    lane_stamp(336.98, 346.9, "Dr. 4,450 ≠ Cr. 4,500 ➜ match nahi ⚖️", "red", y=720),
    lane_stamp(348.5, 366.0, "Common: Cash 4,450 + To Piyush 4,500 ➜ hatao ✂️", "purple", y=720),
    lane_text(366.2, 371.1, "Bacha: sirf **Discount Allowed Dr.** ✅ ➜ doosri side **Suspense**", y=720),
    box("rect", [("Discount Allowed A/c ...Dr.", "50", "", 374.1, None),
                 ("To Suspense A/c", "", "50", 375.5, [(375.5, 379.2)])], 371.2, y=660),
])

# ------------------------------------------------------------------ 5. example 4: receipt from IOC debited to its account (the payoff)
E = END_SPEECH
S("ex4", T(380.2), E + 0.2, [
    q(4, "**₹15,000** received from **IOC** were debited to its account.", "Galti: IOC Cr. ki jagah Dr. ❌", 383.3, 404.0,
      hl=[(384.6, 389.8)]),
    box("correct", [("Cash A/c ...Dr.", "15,000", "", 397.4, None, 464.0),
                    ("To IOC A/c", "", "15,000", 398.8, [(467.2, 475.9)])], 394.3),
    box("wrong", [("Cash A/c ...Dr.", "15,000", "", 415.7, [(409.4, 414.4)], 464.0),
                  ("IOC A/c ...Dr.", "15,000", "", 423.1, [(418.7, 424.3), (475.9, 480.4)])], 414.8),
    lane_text(404.0, 414.4, "Sirf **IOC** mein galti  •  Cash ➜ **as it is** ✅"),
    lane_stamp(424.96, 437.0, "Credit side? Kuch nahi ➜ entry adhoori ❗", "red"),
    lane_text(437.1, 451.2, "Ledger posting mein dono taraf **Dr.** daal diya 🙈"),
    lane_stamp(454.8, 466.8, "Common: Cash 15,000 ➜ hatao ✂️", "purple"),
    lane_text(467.2, 480.4, "Correct ✅ IOC **Cr.**  •  Wrong ❌ IOC Dr. ➜ ulti ➜ **Cr.** 🔁"),
    lane_text(480.7, 491.0, "IOC **2 baar Cr.** ➜ ek baar likho, amount **double** ✖️2"),
    lane_text(491.2, 499.7, "Doosri side ➜ **Suspense A/c** ⚖️"),
    box("rect", [("Suspense A/c ...Dr.", "30,000", "", 493.1, [(495.0, 496.2)]),
                 ("To IOC A/c", "", "30,000", 488.6, [(488.6, 491.0), (496.4, 499.7)])], 466.9),
])

# ------------------------------------------------------------------ end card: the method on the left, right half free for the end screen
S("end", E + 0.2, DUR, [
    {"type": "text", "text": "Part 4 ✅ Series complete 🎉", "font": "head", "x": 640, "y": 170, "size": 64, "t": E + 0.3},
    {"type": "card", "title": "Type 4: yaad rakho 📝", "sub": "Suspense A/c wale two-sided errors", "icon": "", "color": "purple",
     "x": 100, "y": 240, "w": 1080, "h": 560, "t": E + 0.8,
     "lines": [{"text": "1. Correct ✅ + Wrong ❌ entry", "t": E + 1.4}, {"text": "2. Common hatao ✂️", "t": E + 2.0},
               {"text": "3. Correct ➜ side wahi • Wrong ➜ ulti 🔁", "t": E + 2.6}, {"text": "4. Farak ➜ Suspense A/c ⚖️", "t": E + 3.2}]},
    {"type": "text", "text": "Part 1-4 ek saath: playlist 👉", "font": "head", "x": 640, "y": 880, "size": 52, "color": "red", "t": E + 4.4},
    {"type": "text", "text": "Practice question comment mein hai 💬 • Subscribe 🔔", "x": 640, "y": 965, "size": 36, "color": "#444", "t": E + 5.0},
])

out = {"brand": "Ma'am ki Copy ✏️", "topic": "Class 11 • Accountancy • Rectification of Errors • Part 4", "captionWords": 8,
       "css": "#stage { --capfs: 46px; }", "duration": DUR, "scenes": scenes, "captions": captions}
json.dump(out, open(os.path.join(HERE, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
print('duration', DUR, 'end of speech', END_SPEECH, 'scenes', len(scenes), 'captions', len(captions))
for sc in scenes: print(f"  {sc['id']:10s} {sc['start']:7.2f}-{sc['end']:7.2f}")
