"""Builds episodes/rectification_p2/scenes.json: Rectification of Errors, Part 2 (Type 2: book errors).

All times below are in voice_clean.wav seconds (the 5 recordings joined in WhatsApp order, as in
transcript_merged.json and the line list in REVIEW.md). T() maps them through order_map.json (teaching
order) and edit_map.json (pauses/slips removed) onto the final audio, so re-editing needs no re-timing.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OM = json.load(open(os.path.join(HERE, 'order_map.json')))['sections']
EM = json.load(open(os.path.join(HERE, 'edit_map.json')))
TAIL = 16.0  # end card; YouTube end-screen elements go on its right half


def O(t):  # clean-recording time -> teaching-order time
    for s in OM:
        a, b = s['src']
        if a - 0.05 <= t <= b + 0.05: return s['dst'] + min(max(t, a), b) - a
    raise ValueError(f'{t} is not in a kept section')


def D(t):  # teaching-order time -> edited time
    segs = EM['segments']
    for sg in segs:
        a, b = sg['src']
        if a <= t <= b: return sg['dst'] + (t - a) / EM['tempo']
    nxt = [sg for sg in segs if sg['src'][0] > t]
    return nxt[0]['dst'] if nxt else segs[-1]['dst'] + (segs[-1]['src'][1] - segs[-1]['src'][0]) / EM['tempo']


T = lambda t: round(D(O(t)), 2)
END_SPEECH = T(598.0)
DUR = round(END_SPEECH + TAIL, 2)

# ------------------------------------------------------------------ captions (src start, src end, text): her words, in Roman Hinglish
CAP = [
    # intro (WA0014)
    (2.1, 5.6, "Aaj hum thodi badi mistakes ko theek karna seekhenge,"),
    (5.9, 8.2, "jinhe hum **Type 2 error** bolte hain."),
    (8.4, 12.5, "Ye actually **book mistakes** hoti hain, jinhe hum book mistake bolte hain."),
    (12.5, 17.8, "Kyunki **account mistake** wo hoti hai, jo sirf individual account pe effect daalti hai,"),
    (17.9, 24.5, "lekin **book mistakes** apne saath-saath connected accounts par bhi effect daalti hain."),
    (24.7, 27.1, "Chaliye, example ki help se samajhte hain."),
    # example 1
    (27.2, 35.3, "**Example number 1**: Credit sale to Reena for ₹20,000, wrongly passed through Purchase Book."),
    (35.8, 41.0, "Ab isme dekhiye: **'Book'** word likha hai, isme 'account' word nahi likha hai."),
    (41.0, 48.0, "It means ye aisi galti hui hai, jisse usse **connected accounts** bhi affected honge."),
    (48.4, 53.1, "Toh chaliye, pehle hum karte hain **correct entry**: **Reena A/c Dr. To Sales**."),
    (53.4, 60.2, "Likha tha: credit sale to Reena for ₹20,000. Hum pehle itna question padhenge, aur apni correct entry banayenge."),
    (60.7, 68.3, "Reena ko credit sale ki gayi hai ₹20,000 ki, toh entry: **Reena Dr. To Sales**, 20,000."),
    (68.5, 75.1, "Ab __wrong__ kya kar diya? Wrongly passed through Purchase Book: humne use __Purchase Book__ mein daal diya."),
    (75.1, 80.0, "Matlab use **Sales Book** mein daalna chahiye tha, daal diya __Purchase Book__ mein."),
    (80.0, 86.4, "Ab yahan pe kya gadbad hogi? Sales toh hamari credit hoti hai, purchase book mein daal diya, toh wo bhi problem hogi."),
    (86.8, 92.8, "Toh **wrong entry** hogi: __Purchases A/c Dr. To Reena__, 20,000."),
    (93.2, 101.0, "Ab in dono entries ko dekhein: jaise humne **Type 1** mein kiya tha, kuch **common** mil jaata tha,"),
    (101.0, 105.4, "us common ko hum hata dete the, ignore karke,"),
    (105.4, 111.9, "aur phir correct aur wrong entry ko mila ke ek rectified entry kar dete the."),
    (111.9, 115.8, "Ab yahan pe bhi dono ko mila ke **rectified entry** karni hai,"),
    (115.8, 122.9, "but problem ye hai ki in dono entries mein __common kuch nahi__ hai, toh hum kuch bhi hata nahi sakte."),
    (123.0, 130.2, "Common ye hai ki **Reena** dono entries mein aa raha hai: ek baar Reena **debit** hai, aur ek baar __credit__."),
    (130.3, 136.2, "Ab jab hum rectified entry karenge, toh sabse pehle **correct entry** ke according chalenge."),
    (136.3, 142.9, "Correct entry mein jo cheez hai, use **as it is** rakhna hai: Reena debit ho rahi hai, toh Reena **debit** hi hogi."),
    (143.2, 149.6, "Lekin wrong entry mein Reena __credit__ ho rahi hai, use bhi theek karna hai: is Reena ko bhi **debit** karna padega."),
    (150.0, 157.6, "Matlab Reena humein **do baar debit** karni padegi. Do baar na likh kar, hum **amount double** kar denge."),
    (157.6, 162.7, "Toh **Reena A/c Dr.**, usmein hum **40,000** lenge."),
    (163.0, 167.7, "**To Sales**, kyunki correct entry mein To Sales hai, wo toh rahega hi."),
    (168.0, 177.7, "Lekin wrong entry mein Purchases __debit__ hai, use **reverse** karna padega, kyunki wrong entry ko correct karne ke liye reverse karna padta hai."),
    (177.7, 183.9, "To Sales already tha, **To Purchases A/c** aur ho jaayega: 20,000, 20,000."),
    (184.2, 191.4, "Toh hamari final entry banegi: **Reena Dr. To Sales A/c, To Purchases A/c**."),
    (191.7, 198.5, "Reena ke aage debit mein **40,000**, Sales ke aage 20,000, aur Purchases ke aage 20,000."),
    # example 2 (WA0015)
    (200.9, 210.5, "**Example 2**: A purchase of goods from Ramesh amounting to ₹15,000 has been wrongly passed through the Sales Book."),
    (210.8, 218.3, "Pehle **correct entry** banate hain: a purchase of goods from Ramesh amounting to ₹15,000."),
    (218.6, 227.7, "Humne Ramesh se ₹15,000 ki purchases ki hain, toh correct entry: **Purchases A/c Dr. To Ramesh**, 15,000."),
    (227.9, 235.3, "Par humne kiya kya? Wrongly passed through the Sales Book: purchase ko humne __Sales Book__ mein daal diya."),
    (235.5, 242.5, "Toh **wrong entry** banegi: __Ramesh Dr. To Sales A/c__, 15,000."),
    (242.8, 247.0, "Ab iski **rectified entry** kaise banayenge? Correct entry ke according chalenge."),
    (247.2, 251.6, "Correct entry mein Purchases A/c **debit** hai, toh Purchases A/c debit ho jaayega,"),
    (251.8, 257.0, "aur Ramesh A/c **credit** hai, toh Ramesh A/c credit ho jaayega."),
    (257.0, 261.3, "Lekin wrong entry mein Ramesh __debit__ ho raha hai, use bhi **credit** karna padega."),
    (261.4, 268.3, "Toh Ramesh **double credit** ho raha hai: To Ramesh ek hi baar likh kar, usmein double amount: **30,000**."),
    (268.5, 275.6, "Toh final entry: **Purchases A/c Dr., Sales A/c Dr. To Ramesh**, 30,000,"),
    (276.0, 280.9, "aur 15,000 Purchases mein aayega, 15,000 Sales mein."),
    (281.1, 284.5, "Dekhiye, correct entry **as it is** rahi: Purchases To Ramesh."),
    (284.8, 290.9, "Aur wrong entry, Ramesh To Sales, use humne **reverse** kar diya: Sales Dr. To Ramesh."),
    (291.2, 297.8, "To Ramesh do baar aa raha tha, toh humne do baar na likh kar **amount double** kar diya."),
    # example 3 (WA0017)
    (378.8, 387.2, "**Example 3**: A return of goods worth ₹5,000 by Mohan was entered in the Purchases Return Book."),
    (387.5, 396.1, "Mohan ne humein goods return ki thi, ₹5,000 ki."),
    (396.2, 400.4, "Toh ye goods return matlab **Sales Return** ho gaye: humein goods wapas mili hain."),
    (400.5, 406.5, "Toh **correct entry**: **Sales Return A/c Dr. To Mohan**, 5,000."),
    (406.7, 411.7, "Lekin galti se humne use __Purchases Return Book__ mein enter kar diya."),
    (411.8, 416.5, "Purchases hamari **debit** hoti hain, par Purchases Return hamari **credit** hoti hai."),
    (416.6, 422.3, "Toh **wrong entry**: __Mohan Dr. To Purchases Return A/c__, 5,000."),
    (422.5, 425.6, "Ab iske base par jab hum **rectified entry** banayenge,"),
    (426.1, 431.0, "toh Sales Return A/c Dr. **as it is** rahega, To Mohan **as it is** rahega."),
    (431.3, 438.5, "Lekin Mohan, jo wrong entry mein __debit__ tha, wo bhi **credit** hoga."),
    (438.6, 443.7, "Toh Mohan credit ho jaayega: do baar karne ke bajaaye, ek baar karke **double** le lenge."),
    (443.9, 448.2, "Aur jo wrong entry mein Purchases Return __credit__ tha, uski entry ban jaayegi:"),
    (448.5, 453.3, "**Sales Return A/c Dr., Purchases Return A/c Dr. To Mohan**:"),
    (453.6, 460.7, "Sales Return 5,000, Purchases Return 5,000, aur To Mohan mein aa jaayega **10,000**."),
    # example 4 (WA0016)
    (299.9, 308.2, "**Example 4**: A return of goods worth ₹8,000 to Sohan was passed through the Sales Return Book."),
    (308.6, 312.5, "Dekhiye, **'Book'** likha hai yahan par. Ab hum iski **correct entry** karenge:"),
    (312.9, 317.6, "**Sohan Dr. To Purchases Return A/c**, 8,000."),
    (317.7, 322.4, "Kyunki question mein likha tha: a return of goods worth ₹8,000 to Sohan."),
    (322.7, 328.8, "Humne Sohan ko goods return kiye: khareede honge, toh return kar diye. Toh ye **Purchases Return** ho gaya."),
    (329.0, 334.2, "Isliye correct entry bani: Sohan Dr. To Purchases Return A/c, 8,000."),
    (334.4, 341.4, "But galti kya hui? Passed through the Sales Return Book: humne use __Sales Return Book__ mein daal diya."),
    (341.6, 346.4, "Toh **wrong entry**: __Sales Return A/c Dr. To Sohan__, 8,000."),
    (346.8, 352.5, "Dekhiye, Sohan correct entry mein **debit** ho raha hai, aur wrong entry mein __credit__."),
    (352.5, 357.8, "Toh wrong entry wale ko bhi **debit** karna hai: Sohan A/c debit, **double amount** se: **16,000**."),
    (358.2, 361.8, "Aur correct entry mein To Purchases Return tha, wo **as it is** rahega."),
    (361.9, 367.3, "Aur wrong entry mein jo Sales Return __debit__ hai, wo bhi **credit** ho jaayega."),
    (367.4, 373.1, "Toh final entry bani: **Sohan Dr. 16,000**, Return A/c 8,000..."),
    # summary (WA0017 tail)
    (460.9, 466.0, "Dekhiye, jo bhi examples main aapko bata rahi hoon, in sab mein aap dekhenge"),
    (466.0, 469.8, "ki **'Book'** word likha hua hai: iska matlab ye **Type 2 error** hai."),
    (469.8, 477.7, "Type 2 error means aise error jo sirf ek account pe effect nahi daalte, connected accounts ko bhi **lapete** mein le lete hain."),
    (477.8, 485.3, "Aur isiliye humein correct aur wrong entry ko **merge** karke ek nayi **rectified entry** banani padti hai."),
    # example 5 (WA0018)
    (488.6, 496.3, "**Example 5**: Salary paid ₹3,500, recorded in Cash Book as __₹3,050__."),
    (497.7, 504.6, "Humne salary pay ki thi ₹3,500, lekin galti se Cash Book mein entry kar di __3,050__."),
    (505.3, 510.4, "Toh ab entry banate hain. **Correct entry**: **Salary A/c Dr. To Cash**, 3,500."),
    (511.2, 514.4, "**Wrong entry**: Salary A/c Dr. To Cash, __3,050__."),
    (515.3, 519.3, "Ab in dono mein entry toh **same** hai, entry mein koi gadbad nahi hai,"),
    (519.3, 525.9, "but __amount__ lene mein gadbad kar di hai: correct entry mein extra amount hai, **450**."),
    (526.9, 538.5, "Dekhein toh, wrong entry aur correct entry mein **3,050** amount same hai, dono mein: use hum __ignore__ karenge."),
    (539.5, 546.8, "Toh hamara **450** amount, humein correct entry ki taraf aur lena padega."),
    (547.3, 555.6, "Agar ye balance __wrong entry__ mein aata, matlab wrong entry mein faltu amount liya hota, toh hum entry **reverse** kar dete."),
    (555.8, 562.1, "But ye correct entry mein extra aa raha hai, 450, toh hum correct entry hi rectify karenge."),
    (562.5, 567.4, "Entry banegi: **Salary A/c Dr. To Cash**, amount aayega **450**."),
    (568.0, 578.5, "Agar ye 450 wrong entry mein aata, toh entry reverse karni padti: tab hum karte __Cash A/c Dr. To Salary A/c__."),
    (578.8, 588.1, "But abhi 450 ka balance hamari first entry, jo correct entry thi, usmein aa raha hai,"),
    (588.2, 592.9, "isliye correct entry ko correct hi lete hain, use reverse nahi karte."),
    (593.0, 596.2, "Entry banegi: **Salary A/c Dr. To Cash, 450**."),
    (596.6, 598.0, "Thank you! 🙏"),
]
captions = [{"s": T(s), "e": T(e), "text": txt} for s, e, txt in CAP]

# ------------------------------------------------------------------ building blocks (Part 1 layout rules; see pipeline/README.md)
# y 84-280 question • y 285-510 correct + wrong • NOTE LANE y≈557, one note at a time • y 604-950 answer (3 rows + narration) • captions
scenes = []
S = lambda id, a, b, items: scenes.append({"id": id, "start": a, "end": b, "items": items})
ROWS_Y, LANE_Y, RECT_Y = 285, 557, 604


def q(num, text, galti, t, gt, hl=()):
    return {"type": "question", "num": num, "text": text, "galti": galti, "x": 90, "y": 84, "w": 1740, "t": T(t), "gt": T(gt),
            "hl": [[T(a), T(b)] for a, b in hl]}


def box(kind, rows, t, **kw):
    """kind: correct | wrong | rect. rows: (particulars, dr, cr, appear, hl windows)."""
    title, color, x, y, w, fs, amtw = {"correct": ("✅ Correct entry", "green", 24, ROWS_Y, 924, 52, 175),
                                       "wrong": ("❌ Wrong entry", "red", 972, ROWS_Y, 924, 52, 175),
                                       "rect": ("🛠️ Rectified entry  (answer)", "blue", 240, RECT_Y, 1440, 54, 200)}[kind]
    rs = []
    for p, dr, cr, ta, hl in rows:
        r = {"text": p, "dr": dr, "cr": cr, "indent": 1 if p.startswith("To ") else 0, "t": T(ta)}
        if hl: r["hl"] = [[T(a), T(b)] for a, b in hl]
        rs.append(r)
    it = {"type": "jbox", "title": title, "color": color, "x": x, "y": y, "w": w, "fs": fs, "amtw": amtw, "t": T(t), "rows": rs}
    it.update(kw)
    return it


def narr(text, t):
    return {"text": f"({text}, <b style=\"color:var(--red)\">now corrected</b>)", "t": T(t)}


def lane_stamp(t, out, text, color="red"):
    return {"type": "stamp", "text": text, "x": 960, "y": LANE_Y, "size": 32, "color": color, "rot": -1.5, "slam": 0.15, "t": T(t), "out": T(out)}


def lane_text(t, out, text, size=44):
    return {"type": "text", "text": text, "x": 960, "y": LANE_Y, "size": size, "t": T(t), "out": T(out)}


def rule(t, out, drT, crT):
    """Part 1's rule, shown in the answer band before the answer appears."""
    return {"type": "rule", "label": "Rule 🔑", "color": "purple", "x": 150, "y": RECT_Y + 20, "t": T(t), "out": T(out),
            "dr": "<b>Correct ✅ ➜ side wahi</b>", "drT": T(drT), "drGloss": "Dr. hai toh **Dr.**, Cr. hai toh **Cr.**", "drGlossT": T(drT + 1),
            "cr": "<i>Wrong ❌ ➜ side ulti</i>", "crT": T(crT), "crGloss": "Dr. tha ➜ ab __Cr.__ (aur ulta)", "crGlossT": T(crT + 1)}


# ------------------------------------------------------------------ 1. intro: type 1 vs type 2
S("intro", 0, T(27.15), [
    {"type": "text", "text": "Part 2: **Type 2 Errors** 📚", "font": "head", "x": 960, "y": 190, "size": 80, "t": T(2.2)},
    {"type": "card", "title": "Type 1: Account mistake", "sub": "Part 1 mein kar liya ✅", "icon": "1️⃣", "color": "#888", "x": 130, "y": 300, "w": 800, "h": 450,
     "t": T(12.5), "tilt": -0.8, "lines": [{"text": "Sirf **ek** account par effect", "t": T(15.3)}]},
    {"type": "card", "title": "Type 2: Book mistake", "sub": "aaj yahi seekhenge", "icon": "📚", "color": "blue", "x": 990, "y": 300, "w": 800, "h": 450,
     "t": T(8.4), "tilt": 0.8, "hl": [[T(17.9), T(24.5)]], "lines": [{"text": "Connected accounts bhi affected 🔗", "t": T(19.9)}]},
    {"type": "stamp", "text": "Chalo, examples se samjhein ✍️", "x": 960, "y": 860, "size": 46, "color": "green", "rot": -2, "slam": 0.5, "t": T(24.8)},
])

# ------------------------------------------------------------------ 2. example 1: Reena, sales entered in the purchases book (the full method)
S("ex1", T(27.15), T(198.6), [
    q(1, "A credit sale to Reena for **₹20,000** was wrongly passed through the Purchases Book.", "Galti: Sales Book ki jagah Purchases Book ❌", 27.3, 70.3,
      hl=[(53.4, 56.6)]),
    {"type": "text", "text": "**'Book'** likha hai ➜ **Type 2** error 📚", "x": 960, "y": 420, "size": 66, "t": T(35.9), "out": T(48.2)},
    {"type": "text", "text": "(account nahi, poori **book** galat ➜ connected accounts bhi 🔗)", "x": 960, "y": 540, "size": 46, "color": "#444", "t": T(41.2), "out": T(48.2)},
    box("correct", [("Reena's A/c ...Dr.", "20,000", "", 51.1, [(123.0, 128.3), (136.3, 142.9)]),
                    ("To Sales A/c", "", "20,000", 52.7, [(163.0, 167.7)])], 48.4),
    box("wrong", [("Purchases A/c ...Dr.", "20,000", "", 90.0, [(168.0, 177.7)]),
                  ("To Reena's A/c", "", "20,000", 91.3, [(128.4, 130.2), (143.2, 149.6)])], 86.8),
    lane_stamp(99.1, 111.8, "Type 1 mein: common ➜ hatao ✂️", "purple"),
    lane_stamp(115.9, 122.9, "Is baar common kuch nahi ❌", "red"),
    lane_text(123.2, 130.2, "**Reena**: correct mein **Dr.**  •  wrong mein __Cr.__"),
    rule(130.6, 157.4, 136.3, 143.2),
    lane_text(150.1, 157.5, "Reena 2 baar **Dr.** ➜ ek baar likho, amount **double** ✖️2"),
    box("rect", [("Reena's A/c ...Dr.", "40,000", "", 159.6, [(191.7, 193.9)]),
                 ("To Sales A/c", "", "20,000", 164.0, [(194.0, 195.9)]),
                 ("To Purchases A/c", "", "20,000", 180.2, [(196.0, 198.5)])], 157.6,
        narration=narr("Being sale to Reena wrongly entered in Purchases Book", 184.3)),
    lane_stamp(168.2, 177.6, "Wrong ka Purchases Dr. ➜ ab Cr. 🔁", "purple"),
])

# ------------------------------------------------------------------ 3. example 2: Ramesh, purchase entered in the sales book
S("ex2", T(200.54), T(297.87), [
    q(2, "A purchase of goods from Ramesh amounting to **₹15,000** has been wrongly passed through the Sales Book.",
      "Galti: Purchases Book ki jagah Sales Book ❌", 200.9, 229.1, hl=[(210.8, 218.3)]),
    box("correct", [("Purchases A/c ...Dr.", "15,000", "", 223.0, [(247.2, 251.6), (281.1, 284.5)]),
                    ("To Ramesh's A/c", "", "15,000", 225.0, [(251.8, 257.0)])], 218.6),
    box("wrong", [("Ramesh's A/c ...Dr.", "15,000", "", 237.3, [(257.0, 261.3)]),
                  ("To Sales A/c", "", "15,000", 238.7, [(284.8, 290.9)])], 235.5),
    lane_stamp(242.9, 247.0, "Correct entry ke according chalo ✅", "green"),
    lane_text(261.5, 268.3, "Ramesh 2 baar **Cr.** ➜ ek baar likho, amount **double**: **30,000**"),
    box("rect", [("Purchases A/c ...Dr.", "15,000", "", 270.9, [(276.0, 278.0)]),
                 ("Sales A/c ...Dr.", "15,000", "", 272.3, [(278.0, 280.9), (288.8, 290.9)]),
                 ("To Ramesh's A/c", "", "30,000", 273.7, [(291.2, 297.8)])], 268.5,
        narration=narr("Being purchase from Ramesh wrongly entered in Sales Book", 281.0)),
    lane_text(281.2, 290.9, "Correct ➜ **as it is** ✅   •   Wrong ➜ __reverse__ 🔁"),
])

# ------------------------------------------------------------------ 4. example 3: Mohan, sales return entered in the purchases return book
S("ex3", T(378.69), T(460.81), [
    q(3, "A return of goods worth **₹5,000** by Mohan was entered in the Purchases Return Book.",
      "Galti: Sales Return Book ki jagah Purchases Return Book ❌", 378.8, 406.8),
    {"type": "text", "text": "Mohan ne goods **wapas** kiye ➜ hamare liye **Sales Return** 📦↩️", "x": 960, "y": 420, "size": 56, "t": T(393.6), "out": T(400.4)},
    box("correct", [("Sales Return A/c ...Dr.", "5,000", "", 402.4, [(426.1, 429.3)]),
                    ("To Mohan's A/c", "", "5,000", 404.0, [(429.8, 431.0)])], 400.5, amtw=150),
    lane_text(411.9, 416.4, "Purchases ➜ **Dr.**   •   Purchases Return ➜ **Cr.**"),
    box("wrong", [("Mohan's A/c ...Dr.", "5,000", "", 417.9, [(433.9, 438.5)]),
                  ("To Purchases Return A/c", "", "5,000", 419.2, [(443.9, 448.2)])], 416.6, amtw=150),
    lane_text(438.7, 443.7, "Mohan 2 baar **Cr.** ➜ ek baar likho, amount **double**: **10,000**"),
    box("rect", [("Sales Return A/c ...Dr.", "5,000", "", 448.7, [(453.6, 455.4)]),
                 ("Purchases Return A/c ...Dr.", "5,000", "", 451.0, [(455.8, 457.4)]),
                 ("To Mohan's A/c", "", "10,000", 452.8, [(457.8, 460.7)])], 448.5,
        narration=narr("Being return by Mohan wrongly entered in Purchases Return Book", 449.5)),
])

# ------------------------------------------------------------------ 5. example 4: Sohan, purchase return entered in the sales return book
S("ex4", T(299.79), T(373.16), [
    q(4, "A return of goods worth **₹8,000** to Sohan was passed through the Sales Return Book.",
      "Galti: Purchases Return Book ki jagah Sales Return Book ❌", 299.9, 336.7, hl=[(317.7, 322.4)]),
    {"type": "text", "text": "**'Book'** likha hai ➜ **Type 2** 📚", "x": 960, "y": 420, "size": 66, "t": T(308.7), "out": T(312.4)},
    box("correct", [("Sohan's A/c ...Dr.", "8,000", "", 313.1, [(346.8, 350.8)]),
                    ("To Purchases Return A/c", "", "8,000", 314.9, [(358.2, 361.8)])], 312.5, amtw=150),
    lane_text(322.9, 328.8, "Humne goods **wapas** kiye ➜ **Purchases Return** 📦➡️"),
    box("wrong", [("Sales Return A/c ...Dr.", "8,000", "", 343.0, [(361.9, 367.3)]),
                  ("To Sohan's A/c", "", "8,000", 344.6, [(350.9, 352.5)])], 341.6, amtw=150),
    lane_text(352.6, 357.6, "Sohan 2 baar **Dr.** ➜ ek baar likho, amount **double**: **16,000**"),
    box("rect", [("Sohan's A/c ...Dr.", "16,000", "", 355.2, [(367.4, 371.0)]),
                 ("To Purchases Return A/c", "", "8,000", 359.0, [(371.0, 373.1)]),
                 ("To Sales Return A/c", "", "8,000", 364.6, None)], 354.9,
        narration=narr("Being return to Sohan wrongly entered in Sales Return Book", 367.6)),
])

# ------------------------------------------------------------------ 6. how to spot a type 2 error
S("summary", T(460.9), T(485.46), [
    {"type": "text", "text": "Type 2 kaise pehchanein? 🔍", "font": "head", "x": 960, "y": 190, "size": 76, "t": T(460.9)},
    {"type": "card", "title": "Pehchaan + Tareeka", "sub": "har Type 2 question mein", "icon": "📚", "color": "blue", "x": 310, "y": 290, "w": 1300, "h": 560, "t": T(461.6),
     "lines": [{"text": "Question mein **'Book'** likha ➜ **Type 2** error", "t": T(466.0)},
               {"text": "Connected accounts bhi lapete mein 🔗", "t": T(472.6)},
               {"text": "Correct + Wrong entry ➜ **merge** ➜ ek Rectified entry", "t": T(479.6)}]},
])

# ------------------------------------------------------------------ 7. example 5: salary, wrong amount
S("ex5", T(488.35), END_SPEECH + 0.2, [
    q(5, "Salary paid **₹3,500** was recorded in the Cash Book as ₹3,050.", "Galti: amount galat likha (₹3,050) ❌", 488.6, 500.6),
    box("correct", [("Salary A/c ...Dr.", "3,500", "", 508.6, [(519.3, 525.9)]),
                    ("To Cash A/c", "", "3,500", 509.5, None)], 505.4),
    box("wrong", [("Salary A/c ...Dr.", "3,050", "", 512.8, None),
                  ("To Cash A/c", "", "3,050", 513.8, None)], 511.2),
    lane_text(515.4, 519.2, "Entry **same** ✅   •   sirf __amount__ galat ❌"),
    lane_text(527.0, 538.5, "**3,050** dono mein same ➜ __ignore__"),
    {"type": "card", "title": "Farak nikalo 🧮", "sub": "", "icon": "", "color": "orange", "x": 410, "y": RECT_Y + 10, "w": 1100, "h": 300, "t": T(527.2), "out": T(562.2),
     "lines": [{"text": "3,500 − 3,050 = **450**", "t": T(539.6)}, {"text": "450 **correct** mein zyada ➜ wahi side ✅", "t": T(555.9)}]},
    lane_text(547.4, 555.6, "Faltu amount __wrong__ entry mein hota ➜ entry **reverse** 🔁", size=40),
    box("rect", [("Salary A/c ...Dr.", "450", "", 564.1, [(593.0, 596.2)]),
                 ("To Cash A/c", "", "450", 565.3, [(593.0, 596.2)])], 562.5,
        narration=narr("Being salary ₹3,500 wrongly recorded as ₹3,050", 588.3)),
    lane_text(568.1, 578.5, "Agar zyada __wrong__ mein hota ➜ __Cash A/c Dr. To Salary A/c__", size=40),
])

# ------------------------------------------------------------------ end card: recap left, right half free for the end screen
E = END_SPEECH
S("end", E + 0.2, DUR, [
    {"type": "text", "text": "Part 2 ✅ Book Errors", "font": "head", "x": 640, "y": 190, "size": 70, "t": E + 0.3},
    {"type": "card", "title": "Yaad rakho 📝", "sub": "Type 2 ka tareeka", "icon": "", "color": "purple", "x": 120, "y": 260, "w": 1040, "h": 560,
     "t": E + 0.8, "lines": [{"text": "1. **'Book'** likha ➜ Type 2 error", "t": E + 1.4}, {"text": "2. Correct entry ➜ side wahi ✅", "t": E + 2.0},
                             {"text": "3. Wrong entry ➜ side ulti 🔁", "t": E + 2.6}, {"text": "4. Account 2 baar ➜ ek baar, amount double", "t": E + 3.2}]},
    {"type": "text", "text": "Part 1 nahi dekha? Yahan dekho 👉", "font": "head", "x": 640, "y": 900, "size": 54, "color": "red", "t": E + 4.4},
    {"type": "text", "text": "Part 3 jald aa raha hai 🔔 Subscribe karo", "x": 640, "y": 985, "size": 38, "color": "#444", "t": E + 5.0},
])

out = {"brand": "Ma'am ki Copy ✏️", "topic": "Class 11 • Accountancy • Rectification of Errors • Part 2", "captionWords": 8,
       "css": "#stage { --capfs: 46px; }", "duration": DUR, "scenes": scenes, "captions": captions}
json.dump(out, open(os.path.join(HERE, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
print('duration', DUR, 'end of speech', END_SPEECH, 'scenes', len(scenes), 'captions', len(captions))
for sc in scenes: print(f"  {sc['id']:10s} {sc['start']:7.2f}-{sc['end']:7.2f}")
