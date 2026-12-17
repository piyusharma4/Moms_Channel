"""Builds episodes/rectification_p1/scenes.json: Rectification of Errors, Part 1 (Simple Errors).

All times below are in voice_clean.wav seconds (the 7 recordings joined in WhatsApp order, as in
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
SEC = {s['name']: s['src'] for s in OM}
END_SPEECH = T(429.9)
DUR = round(END_SPEECH + TAIL, 2)

# ------------------------------------------------------------------ captions (src start, src end, text)
CAP = [
    # intro (WA0006)
    (0.66, 2.9, "Hello bacchon, kaise ho aap?"),
    (3.0, 6.6, "Aaj hum jo chapter karne wale hain, uska naam hai **Rectification of Errors**."),
    (6.6, 9.2, "Rectification of Errors ka kya matlab hota hai?"),
    (9.2, 11.1, "Iska matlab hota hai: **galtiyon ko sudharna**."),
    (11.5, 15.4, "Hum jab accounts banate hain, toh bahut baar galtiyan ho jaati hain."),
    (15.4, 19.5, "Jab galtiyan ho jaati hain, toh usko hum ya toh theek karne ke liye"),
    (19.5, 22.4, "uske upar __whitener__ laga dein, dobara se likh dein,"),
    (22.4, 25.5, "wo __kaat__ dein, uske upar __overwrite__ kar dein..."),
    (25.5, 27.7, "lekin accounts mein aisa **allowed nahi** hota hai."),
    (27.7, 33.3, "Isliye hum kya karte hain? Uske liye alag se **Journal Entries** pass kar dete hain,"),
    (33.3, 36.7, "un galtiyon ko sudharne ke liye, **rectify** karne ke liye."),
    (36.7, 43.0, "Toh hum is chapter mein wahi padhenge, ki kis tarah se accounts mein ki gayi galtiyon ko rectify kiya jaata hai."),
    (43.0, 47.2, "Accounts mein jab hum galtiyan karte hain, toh humein Journal Entry karni hoti hai."),
    (47.2, 52.3, "Isliye is chapter ko samajhne ke liye aapko **Journal Entry** aana bahut zaroori hai."),
    # four categories + simple error (WA0012)
    (440.94, 445.68, "Is chapter ko karne ke liye hum saare errors ko **four categories** mein divide karenge,"),
    (445.68, 451.56, "aur har category ke alag-alag example karke aapko main samjhaungi."),
    (452.46, 456.7, "Pehli type ka jo error hota hai, use hum **Simple Error** bolte hain."),
    (456.7, 461.78, "Ye aisa error hota hai, ye aisi galti hoti hai, jo sirf **ek account** par"),
    (461.78, 468.3, "effect daalti hai, aur usse related jitne bhi account hote hain, un par iska koi effect nahi hota hai."),
    (468.4, 473.5, "Is cheez ko samjhane ke liye main aapko ye chaar-paanch example batati hoon,"),
    (473.5, 478.0, "aur aap mere saath-saath isko kariye, toh aapko samajh aa jaayega."),
    # example 1 (WA0012)
    (478.9, 480.4, "**Example number 1**:"),
    (481.5, 489.0, "A credit sale of ₹2,000 to Ram was posted to Raman's account."),
    (489.0, 494.2, "Dekhiye, a credit sale of ₹2,000 to Ram... jo bhi aapko aisa question milega,"),
    (494.2, 497.3, "jab bhi aap rectification ka question karenge,"),
    (497.3, 501.6, "aapko jo starting ka **first half** hai, usmein **correct entry** mil jaayegi,"),
    (501.6, 504.96, "ki humein actually mein karna kya chahiye tha."),
    (504.96, 510.36, "Toh jab aap ye question solve karenge, toh aap kya karenge? **Working note** mein,"),
    (510.36, 515.82, "**correct entry** banayenge, uske baad aap **wrong entry** banayenge,"),
    (515.82, 520.36, "phir un dono entry ke base par hum **rectified entry** banayenge."),
    (520.36, 525.0, "Toh sabse pehle correct entry banane ke liye aap kya karenge? Ye jo question aapko diya,"),
    (525.0, 527.4, "iske **first half** mein aapko correct entry mil jaayegi."),
    (527.4, 529.8, "Aap sabse pehle aage na padhein, aur uski correct entry pass kar dein."),
    (529.86, 533.7, "A credit sale of ₹2,000 to Ram:"),
    (534.76, 540.08, "credit sale ki hai Ram ko, hamari correct entry banegi: **Ram's A/c Dr. To Sales**,"),
    (540.08, 544.4, "₹2,000. 2,000 debit mein aayega, 2,000 credit mein aayega."),
    (544.4, 549.6, "Aage question hai: __posted to Raman's account__. Humne kya galti kar di?"),
    (549.6, 554.6, "Humne usko Raman ke account mein post kar diya, Raman ke account mein post kar diya,"),
    (554.6, 557.6, "jabki humne **Ram** ke account mein likhna tha."),
    (557.6, 561.5, "Toh iska matlab kya hua? Ki jo Ram humne name likhna tha,"),
    (561.5, 566.5, "ab uski jagah **wrong entry** hum karenge. Toh usmein hum likhenge:"),
    (566.6, 572.2, "__Raman Dr. To Sales__, 2,000, 2,000. Dono mein aa jaayega, debit aur credit mein."),
    (572.24, 576.8, "Ab dekhein, isko rectify kaise karna hai? Is entry mein kuch **common** hai:"),
    (576.8, 583.2, "**To Sales 2,000** pehli entry mein bhi credit ho raha hai, aur To Sales 2,000"),
    (583.2, 586.5, "doosri entry mein bhi credit ho raha hai. Matlab correct entry mein bhi"),
    (586.5, 592.1, "To Sales credit ho raha hai, aur wrong entry mein bhi To Sales credit ho raha hai. Aap ise __hata dijiye__."),
    (592.2, 597.6, "Agar aap ise hatate hain, toh ab hamare paas bachta hai **Ram Dr. 2,000** aur __Raman Dr. 2,000__."),
    (597.6, 603.7, "Ab dekhein, agar hamari galti hui hai, toh jo **correct** hai, use toh humein correct hi rakhna padega,"),
    (603.78, 608.06, "means wo jis place par hai, jahan hai: debit hai toh **debit** hi karna hoga,"),
    (608.06, 612.72, "credit hai toh **credit** hi karna hoga. Lekin jo __wrong__ hai, uski __side__ humein"),
    (612.72, 616.96, "__change__ karni padegi. Tab hi wo rectify hoga, tab hi wo galti sudhregi."),
    (616.96, 620.6, "Ki ye debit tha, ab hum use **credit** karte hain; credit hai, toh use **debit** karte hain."),
    (620.6, 624.44, "Toh hamara sahi ho jaayega, jo galti humne kari thi."),
    (624.44, 627.54, "Toh ab is entry mein hamare paas **Ram Dr.** bacha hai."),
    (627.54, 632.7, "Toh aap sabse pehle correct entry ki taraf dhyaan denge: Ram debit hai, use aapko nahi hilana hai."),
    (632.7, 636.7, "Toh hum rectified entry bana rahe hain: **Ram's A/c Dr.**,"),
    (636.7, 641.7, "aur jo __Raman Dr.__ bacha hua tha, usko aap **credit** kar denge: **To Raman**. Theek hai?"),
    (641.9, 645.3, "2,000, 2,000. Aur ye hamari ban gayi **rectified entry**."),
    (645.5, 649.4, "Aapko exam mein marks sirf is **rectified entry** ke milenge."),
    (649.4, 653.4, "Ye correct entry aur wrong entry, jo aapko banani hai, ye **working note** mein banani hai,"),
    (653.4, 658.4, "ye aapki apni calculation ya help ke liye hai. Theek hai?"),
    (658.4, 663.0, "Ab aapne rectified entry banayi hai: **Ram Dr. To Raman**, 2,000, 2,000."),
    (663.18, 668.4, "Iski aap **narration** likh denge: A credit sale of ₹2,000 to Ram was posted to Raman's account,"),
    (668.4, 672.38, "aur ek word aur add kar denge: **now corrected**,"),
    (673.12, 677.24, "ki ye humne correct kar diya hai, jo gadbad hui thi, usko humne correct kar diya hai."),
    (677.24, 680.4, "Narration mein aapko ye add karna padega."),
    # example 2 (WA0010)
    (247.9, 255.4, "Example: A credit sale of old furniture to Prem for ₹5,000 was credited to Sales account."),
    (255.4, 260.4, "Humne credit sale kiya tha old furniture ka, Prem ko,"),
    (260.4, 266.6, "₹5,000 ka. Wo humne kya kara? Galti se __credit__ kar diya __Sales account__ ko."),
    (266.6, 271.3, "Furniture becha tha, aur humne Sales account ko credit kar diya."),
    (271.3, 276.24, "Toh pehle hum **correct entry** karenge: a credit sale of old furniture to Prem. Toh entry banegi:"),
    (276.24, 282.8, "Humne Prem ko kiya hai, Prem receiver ho gaya: **Prem Dr. To Furniture A/c**, 5,000, 5,000."),
    (283.4, 289.5, "**Wrong entry** banegi: __Prem Dr. To Sales A/c__, kyunki humne Furniture likhna tha,"),
    (289.5, 293.1, "humne galti se uski jagah Sales account ko credit kar diya hai."),
    (293.1, 298.6, "Ye hamari wrong entry ban gayi. Ab dekhiye wrong entry aur correct entry, dono mein **common** kya hai:"),
    (299.46, 303.2, "Kya hai hamare paas common? **Prem Dr.**, Prem Dr.,"),
    (305.1, 308.9, "dono mein debit, debit ho raha hai 5,000 se. Ye **common** hai,"),
    (308.9, 313.56, "ise aap __hata dein__. Ab dekhiye aapke paas kya bach gaya:"),
    (313.56, 317.4, "correct entry mein bacha **To Furniture A/c**, aur wrong entry mein bacha __To Sales A/c__."),
    (317.4, 323.1, "Ab aap dekhein, humne isse banani hai **rectified entry**."),
    (323.1, 327.2, "Rectified entry mein pehle correct entry ki taraf dhyaan dete hain: usmein Furniture credit ho raha hai,"),
    (327.2, 331.0, "toh Furniture toh **credit** hi hoga. Toh aapko Sales ko kya karna padega?"),
    (331.1, 336.7, "**Debit** karna padega. Sales waise bhi humne galti se credit kiya tha, agar uske effect ko khatam karna hai,"),
    (339.9, 343.3, "aapko kya karna hai? Aapko dhyaan dena hai ki correct entry mein jo cheez hai,"),
    (343.3, 346.6, "use nahi hilana hai, usko uske place par hi rakhna hai."),
    (346.6, 351.8, "Toh To Furniture credit hai, usko credit hi rakha, aur Sales ko humne **debit** kar diya: 5,000, 5,000."),
    (351.9, 354.4, "Toh hamari ye ban gayi **rectified entry**."),
    # example 3 (WA0008)
    (102.95, 108.2, "Paid wages for construction of building, debited to Wages account, ₹20,000."),
    (108.7, 113.2, "Humne wages pay kari hain, kyunki building ki construction ho rahi hai."),
    (113.2, 116.9, "Par galti se humne __Wages account__ ko hi debit kar diya."),
    (116.9, 122.2, "Dekhne mein toh yahi lagta hai ki construction ke liye wages diya hai, toh wages hi debit hone chahiye,"),
    (122.2, 126.2, "lekin ye __wrong__ hai. Yahan pe galti humne ye kari hai,"),
    (126.2, 132.1, "ki agar humne **building** pe koi kharcha kiya hai, uski wages pe, toh humein **Building** ko debit karna chahiye tha."),
    (132.1, 138.7, "Toh hamari pehle **correct entry** banegi: **Building A/c Dr. To Cash**, 20,000."),
    (138.7, 145.1, "Ye hamari correct entry hai. Humne galti se Wages ko debit kar diya, toh **wrong entry**: __Wages A/c Dr. To Cash A/c__."),
    (145.1, 153.4, "Ab isse hum rectified entry banayenge. Dono mein **Cash** common hai, isko hum __hata__ denge. Toh hamare paas kya bacha?"),
    (153.5, 158.4, "Hamare paas **Building Dr.** bacha correct entry mein, aur wrong entry mein bacha __Wages Dr.__"),
    (158.4, 163.0, "Toh rectified entry banegi... kyunki correct ko nahi hilana hai: Building debit ho rahi hai correct entry mein,"),
    (163.0, 169.0, "toh hum entry karenge: **Building A/c Dr. To Wages A/c**, 20,000, 20,000."),
    (169.0, 175.3, "Narration likh denge, aur uske baad last mein likh denge: **now corrected**."),
    # example 4 (WA0007)
    (54.53, 61.2, "**Example 4**: ₹10,000 paid for rent, debited to Landlord account."),
    (61.2, 68.0, "Yahan bhi galti ho gayi: humein **Rent account** ko debit karna chahiye tha, humne __Landlord account__ ko debit kar diya."),
    (68.0, 72.0, "Toh hum **correct entry** karenge: **Rent A/c Dr. To Cash**, 10,000, 10,000."),
    (72.0, 76.8, "**Wrong entry**: __Landlord A/c Dr. To Cash__, 10,000, 10,000."),
    (76.8, 79.6, "Cash dono mein **common** hai, __hata dijiye__."),
    (82.36, 86.2, "**Rectified entry** banegi: **Rent A/c Dr. To Landlord A/c**,"),
    (86.2, 89.7, "kyunki jo correct entry mein debit tha, Rent, wo toh **as it is** rahega."),
    (89.7, 94.9, "Jo wrong entry mein Landlord ko humne debit kiya hua tha, us Landlord ko humne **credit** kar diya."),
    (94.9, 98.5, "Narration likh denge, aur last mein add kar denge: **now corrected**."),
    # example 5 (WA0009)
    (186.02, 194.2, "An amount of ₹15,000 withdrawn by the proprietor for his personal use has been debited to the Trade Expenses account."),
    (195.6, 201.2, "An amount of 15,000 withdrawn by the proprietor for **personal use**."),
    (201.2, 205.8, "Yahan 'personal use' word likha hai, it means ye **Drawings** ban jaayenge hamari."),
    (205.8, 210.5, "Jab ye hamari drawings ban gayi, toh pehle hum itne part se apni **correct entry** bana lenge:"),
    (210.5, 213.7, "**Drawings A/c Dr. To Cash**, 15,000."),
    (214.4, 221.2, "Galti kya hui hai? Humne usko Drawings na likh ke __Trade Expenses__ mein daal diya."),
    (221.2, 225.3, "Toh ye hamari **wrong entry** banegi: __Trade Expenses A/c Dr. To Cash__."),
    (225.3, 228.9, "Cash dono mein **common**, hata dijiye. **Rectified entry** ban jaayegi:"),
    (228.9, 233.5, "**Drawings Dr. To Trade Expenses**. Correct entry mein Drawings debit hain,"),
    (233.5, 239.1, "toh debit hi rahenge. Wrong entry mein Trade Expenses debit ho rahe hain, toh unhe **credit** kar denge."),
    (239.1, 242.1, "Aur ye hamari rectified entry ban jaayegi."),
    # example 6 (WA0011)
    (359.69, 372.3, "**Example 6**: A credit sale of old furniture to Mahesh for ₹1,500 __omitted to be recorded__."),
    (373.5, 378.7, "Ye hamari entry kehti hai, ki jo old furniture humne Mahesh ko becha tha, credit"),
    (378.7, 383.5, "sale kari thi, wo hum books mein entry karna hi __bhool gaye__, record karna"),
    (383.5, 388.2, "hi bhool gaye. 'Omitted to be recorded': hum bhool gaye, entry hamari wo chhoot gayi."),
    (388.2, 393.3, "Ab dekhiye iski **correct entry** kya banegi. Humne Mahesh ko old furniture"),
    (393.3, 399.5, "sale kiya hai, toh entry banegi: **Mahesh Dr. To Furniture A/c**. Mahesh ko sale"),
    (399.5, 404.0, "kara, wo receiver ho gaya, aur furniture humne sale kara, toh Furniture credit ho"),
    (404.0, 408.1, "gaya: 1,500 debit, 1,500 credit. Ab iski **wrong entry** kya banegi?"),
    (408.8, 414.0, "Koi wrong entry banayi hi nahi, kyunki unhone toh entry ki hi nahi books mein. Toh wrong entry koi bhi nahi bani."),
    (414.3, 420.6, "Toh ab **rectified entry** kya banegi? Rectified entry wahi entry ho jaayegi, jo hamari correct entry thi:"),
    (422.2, 426.5, "**Mahesh's A/c Dr. To Furniture A/c**, 1,500."),
    (426.5, 429.9, "Aur ye last mein hum likhenge: **now recorded in books**."),
]
captions = [{"s": T(s), "e": T(e), "text": txt} for s, e, txt in CAP]

# ------------------------------------------------------------------ building blocks
scenes = []
S = lambda id, a, b, items: scenes.append({"id": id, "start": a, "end": b, "items": items})
# Layout (1920x1080), sized for a viewer with weak eyesight. One thing per band, nothing shares a band at the same time:
#   y  84-235  question card          y 290-525  correct (left) + wrong (right) entries, 54 px rows
#   y 535-605  NOTE LANE: one stamp or note at a time      y 620-905  rectified entry (the answer), 58 px rows
#   y 915-1052 captions (46 px)
ROWS_Y, LANE_Y, RECT_Y = 290, 570, 620


def q(num, text, galti, t, gt, hl=()):
    """The exam question, set apart in a yellow card: example badge, the question (amount in it), a red chip naming the mistake.
    hl: windows (src seconds) when she reads the question again, so it glows."""
    return {"type": "question", "num": num, "text": text, "galti": galti, "x": 90, "y": 84, "w": 1740, "t": T(t), "gt": T(gt),
            "hl": [[T(a), T(b)] for a, b in hl]}


def box(kind, rows, t, **kw):
    """kind: correct | wrong | rect. rows: (particulars, dr, cr, appear, strike or None, hl windows)."""
    title, color, x, y, w, fs = {"correct": ("✅ Correct entry", "green", 60, ROWS_Y, 880, 54),
                                 "wrong": ("❌ Wrong entry", "red", 980, ROWS_Y, 880, 54),
                                 "rect": ("🛠️ Rectified entry  (answer)", "blue", 260, RECT_Y, 1400, 58)}[kind]
    rs = []
    for i, (p, dr, cr, ta, st, hl) in enumerate(rows):
        r = {"text": p, "dr": dr, "cr": cr, "indent": 1 if p.startswith("To ") else 0, "t": T(ta)}
        if st is not None: r["strike"] = T(st)
        if hl: r["hl"] = [[T(a), T(b)] for a, b in hl]
        rs.append(r)
    it = {"type": "jbox", "title": title, "color": color, "x": x, "y": y, "w": w, "fs": fs, "t": T(t), "rows": rs}
    it.update(kw)
    return it


def lane_stamp(t, out, text, color="red"):
    """A stamp in the note lane between the entry boxes and the answer box."""
    return {"type": "stamp", "text": text, "x": 960, "y": LANE_Y, "size": 34, "color": color, "rot": -1.5, "slam": 0.15, "t": T(t), "out": T(out)}


def lane_text(t, out, text):
    return {"type": "text", "text": text, "x": 960, "y": LANE_Y, "size": 46, "t": T(t), "out": T(out)}


common_stamp = lane_stamp


# ------------------------------------------------------------------ 1. intro: what rectification is
S("intro", 0, T(27.62), [
    {"type": "text", "text": "Aaj ka chapter 📖", "x": 960, "y": 200, "size": 58, "color": "#555", "t": T(1.0), "out": T(11.4)},
    {"type": "text", "text": "**Rectification** of Errors", "font": "head", "x": 960, "y": 340, "size": 120, "t": T(4.4), "dur": 1.0, "out": T(11.4)},
    {"type": "stamp", "text": "Part 1 of 4", "x": 960, "y": 500, "size": 46, "color": "purple", "rot": -3, "t": T(5.6), "out": T(9.1)},
    {"type": "text", "text": "= **galtiyon ko sudharna** 🛠️", "x": 960, "y": 520, "size": 76, "t": T(9.6), "out": T(11.3)},
    {"type": "text", "text": "Accounts mein galti ho gayi... ab kya karein? 🤔", "x": 960, "y": 470, "size": 58, "color": "#444", "t": T(11.6), "out": T(19.4)},
    {"type": "card", "title": "Whitener", "sub": "upar se safed kar do", "icon": "🧴", "color": "red", "x": 150, "y": 330, "w": 500, "h": 300, "t": T(19.9), "tilt": -1},
    {"type": "card", "title": "Kaat ke likho", "sub": "kaat do, dobara likh do", "icon": "✂️", "color": "red", "x": 710, "y": 330, "w": 500, "h": 300, "t": T(21.6), "tilt": 0.6},
    {"type": "card", "title": "Overwrite", "sub": "upar hi likh do", "icon": "✍️", "color": "red", "x": 1270, "y": 330, "w": 500, "h": 300, "t": T(24.1), "tilt": -0.6},
    {"type": "stamp", "text": "Accounts mein ❌ NOT ALLOWED", "x": 960, "y": 770, "size": 60, "color": "red", "rot": -4, "slam": 0.5, "t": T(25.8), "out": T(27.6)},
])
S("intro2", T(27.62), T(52.41), [
    {"type": "text", "text": "Toh galti kaise sudharein? ✅", "font": "head", "x": 960, "y": 190, "size": 74, "t": T(27.8)},
    {"type": "card", "title": "Ek nayi Journal Entry", "sub": "isi ko kehte hain Rectifying Entry", "icon": "📒", "color": "green", "x": 410, "y": 290, "w": 1100, "h": 480,
     "t": T(29.6), "lines": [{"text": "Purani entry ko chhedna nahi", "t": T(31.4)}, {"text": "Alag se entry pass karke **rectify** karo", "t": T(34.0)}]},
    {"type": "stamp", "text": "Pehle Journal Entries pakki karo 💪", "x": 960, "y": 860, "size": 46, "color": "purple", "rot": -2, "slam": 0.5, "t": T(47.8)},
])

# ------------------------------------------------------------------ 2. four categories, simple error
S("categories", T(440.51), T(478.85), [
    {"type": "text", "text": "Errors ki **4** categories", "font": "head", "x": 960, "y": 185, "size": 78, "t": T(441.6), "out": T(452.3)},
    {"type": "card", "title": "Simple Error", "sub": "Part 1 • aaj", "icon": "1️⃣", "color": "blue", "x": 110, "y": 300, "w": 400, "h": 390, "t": T(443.4), "tilt": -1,
     "hl": [[T(446.5), T(452.3)]], "out": T(452.3)},
    {"type": "card", "title": "Category 2", "sub": "agle part mein 🔒", "icon": "2️⃣", "color": "#999", "x": 560, "y": 300, "w": 400, "h": 390, "t": T(443.9), "out": T(452.3)},
    {"type": "card", "title": "Category 3", "sub": "agle part mein 🔒", "icon": "3️⃣", "color": "#999", "x": 1010, "y": 300, "w": 400, "h": 390, "t": T(444.3), "out": T(452.3)},
    {"type": "card", "title": "Category 4", "sub": "agle part mein 🔒", "icon": "4️⃣", "color": "#999", "x": 1460, "y": 300, "w": 400, "h": 390, "t": T(444.7), "out": T(452.3)},
    {"type": "text", "text": "Har category ➜ alag-alag examples ✍️", "x": 960, "y": 790, "size": 54, "color": "#444", "t": T(447.0), "out": T(452.3)},
    {"type": "text", "text": "Type 1: **Simple Error**", "font": "head", "x": 960, "y": 185, "size": 82, "t": T(452.8)},
    {"type": "card", "title": "Galti sirf ek account mein", "sub": "", "icon": "🎯", "color": "blue", "x": 410, "y": 290, "w": 1100, "h": 420, "t": T(458.6),
     "lines": [{"text": "**Ek** account galat likha gaya", "t": T(459.4)}, {"text": "Related doosre accounts par koi effect nahi", "t": T(463.0)}]},
    {"type": "stamp", "text": "Copy-pen lo, saath mein karo ✍️", "x": 960, "y": 800, "size": 50, "color": "green", "rot": -3, "slam": 0.5, "t": T(473.8)},
])

# ------------------------------------------------------------------ 3. example 1: the method
S("ex1", T(478.85), T(680.6), [
    q(1, "A credit sale of **₹2,000** to Ram was posted to Raman's A/c.", "Galti: Ram ki jagah Raman ❌", 479.0, 548.0,
      hl=[(529.86, 533.7), (544.4, 549.6)]),
    # question split into its two halves
    {"type": "text", "text": "A credit sale of ₹2,000 to Ram", "x": 560, "y": 340, "size": 58, "t": T(489.3), "write": False,
     "hl": [[T(497.3), T(504.9)], [T(525.0), T(529.8)]], "out": T(533.8)},
    {"type": "text", "text": "was posted to Raman's A/c", "x": 1420, "y": 340, "size": 58, "color": "#777", "t": T(489.3), "write": False, "out": T(533.8)},
    {"type": "text", "text": "⬆️ First half = **Correct entry** ✅", "x": 560, "y": 440, "size": 46, "t": T(498.6), "out": T(533.8)},
    {"type": "text", "text": "⬆️ Second half = __Galti__ ❌", "x": 1420, "y": 440, "size": 46, "t": T(500.3), "out": T(533.8)},
    {"type": "card", "title": "Working Note 📝", "sub": "rough mein, apni help ke liye", "icon": "", "color": "purple", "x": 560, "y": 480, "w": 800, "h": 440,
     "t": T(505.4), "out": T(527.2), "lines": [{"text": "1. Correct entry ✅", "t": T(510.6)}, {"text": "2. Wrong entry ❌", "t": T(513.4)},
                                              {"text": "3. Rectified entry 🛠️ = answer", "t": T(517.2)}]},
    {"type": "stamp", "text": "Aage mat padho! Pehle correct entry ✋", "x": 960, "y": 650, "size": 44, "color": "red", "rot": -2, "slam": 0.5, "t": T(527.6), "out": T(533.8)},
    # the three entries
    box("correct", [("Ram's A/c ...Dr.", "2,000", "", 536.0, None, [(597.6, 604.0), (624.4, 632.7)]),
                    ("To Sales A/c", "", "2,000", 538.5, 586.3, [(576.8, 586.3)])], 534.8),
    box("wrong", [("Raman's A/c ...Dr.", "2,000", "", 567.2, None, [(608.2, 620.6), (636.7, 641.7)]),
                  ("To Sales A/c", "", "2,000", 568.6, 590.4, [(583.0, 590.4)])], 561.6),
    common_stamp(588.0, 592.6, "To Sales dono mein ➜ hatao ✂️"),
    lane_text(593.2, 599.4, "Bacha: **Ram Dr.** (correct)  •  __Raman Dr.__ (wrong)"),
    # the rule, where the answer will go
    {"type": "rule", "label": "Rule 🔑", "color": "purple", "x": 150, "y": 620, "t": T(598.0), "out": T(632.6),
     "hl": [[T(598.0), T(632.6)]],
     "dr": "<b>Correct ✅ ➜ side wahi</b>", "drT": T(600.2), "drGloss": "Dr. hai toh **Dr.**, Cr. hai toh **Cr.**", "drGlossT": T(604.2),
     "cr": "<i>Wrong ❌ ➜ side ulti</i>", "crT": T(609.4), "crGloss": "Dr. tha ➜ ab __Cr.__ (aur ulta)", "crGlossT": T(617.0)},
    box("rect", [("Ram's A/c ...Dr.", "2,000", "", 634.4, None, [(658.4, 661.0)]),
                 ("To Raman's A/c", "", "2,000", 639.6, None, [(661.0, 663.0)])], 632.9,
        narration={"text": "(A credit sale of ₹2,000 to Ram was posted to Raman's A/c, <b style=\"color:var(--red)\">now corrected</b>)", "t": T(665.0)}, hl=[[T(668.6), T(672.4)]]),
    lane_stamp(645.6, 658.3, "Exam mein answer = sirf Rectified entry 🎯", "purple"),
])

# ------------------------------------------------------------------ 4.-8. examples 2-6, same layout
S("ex2", T(247.86), T(354.62), [
    q(2, "A credit sale of old furniture to Prem for **₹5,000** was credited to Sales A/c.", "Galti: Furniture ki jagah Sales ❌", 247.9, 262.5),
    {"type": "text", "text": "Becha kya? **Old furniture** 🪑 (goods nahi!)", "x": 960, "y": 420, "size": 58, "t": T(266.6), "out": T(271.2)},
    box("correct", [("Prem's A/c ...Dr.", "5,000", "", 279.0, 308.8, [(299.4, 308.8)]),
                    ("To Furniture A/c", "", "5,000", 280.4, None, [(313.6, 315.5), (323.1, 331.0), (346.6, 348.5)])], 271.3),
    box("wrong", [("Prem's A/c ...Dr.", "5,000", "", 285.0, 309.2, [(301.0, 308.8)]),
                  ("To Sales A/c", "", "5,000", 286.6, None, [(315.5, 317.4), (327.2, 336.7), (348.5, 351.8)])], 283.4),
    common_stamp(303.0, 317.4, "Prem Dr. dono mein ➜ hatao ✂️"),
    box("rect", [("Sales A/c ...Dr.", "5,000", "", 331.2, None, None), ("To Furniture A/c", "", "5,000", 347.0, None, None)], 317.6,
        narration={"text": "(Being sale of old furniture to Prem wrongly credited to Sales A/c, <b style=\"color:var(--red)\">now corrected</b>)", "t": T(351.9)}),
    lane_stamp(333.0, 339.9, "Sales galti se Cr. hua tha ➜ ab Dr. 🔁", "purple"),
])

S("ex3", T(102.94), T(175.32), [
    q(3, "Paid wages for construction of building **₹20,000**, debited to Wages A/c.", "Galti: Building ki jagah Wages ❌", 102.95, 113.4),
    {"type": "text", "text": "Building banane ki wages 👷 ➜ **Building ka hi kharcha** 🏗️", "x": 960, "y": 420, "size": 56, "t": T(126.3), "out": T(132.0)},
    {"type": "text", "text": "Dekhne mein lagta hai: Wages ➜ Wages A/c 🤔 ... __Wrong__!", "x": 960, "y": 420, "size": 54, "color": "#444", "t": T(117.0), "out": T(126.2)},
    box("correct", [("Building A/c ...Dr.", "20,000", "", 134.3, None, [(153.5, 156.0), (158.4, 166.0)]),
                    ("To Cash A/c", "", "20,000", 136.6, 149.5, None)], 132.1),
    box("wrong", [("Wages A/c ...Dr.", "20,000", "", 142.4, None, [(156.0, 158.4)]),
                  ("To Cash A/c", "", "20,000", 144.3, 150.2, None)], 138.7),
    common_stamp(148.1, 158.4, "Cash dono mein ➜ hatao ✂️"),
    box("rect", [("Building A/c ...Dr.", "20,000", "", 164.3, None, None), ("To Wages A/c", "", "20,000", 166.0, None, None)], 158.5,
        narration={"text": "(Being wages for construction of building wrongly debited to Wages A/c, <b style=\"color:var(--red)\">now corrected</b>)", "t": T(169.1)}),
])

S("ex4", T(54.27), T(98.58), [
    q(4, "**₹10,000** paid for rent, debited to Landlord's A/c.", "Galti: Rent ki jagah Landlord ❌", 54.6, 64.0),
    box("correct", [("Rent A/c ...Dr.", "10,000", "", 69.4, None, [(86.2, 89.7)]),
                    ("To Cash A/c", "", "10,000", 70.4, 77.6, None)], 68.0),
    box("wrong", [("Landlord's A/c ...Dr.", "10,000", "", 72.7, None, [(89.7, 94.9)]),
                  ("To Cash A/c", "", "10,000", 74.8, 78.1, None)], 72.0),
    common_stamp(77.0, 82.4, "Cash dono mein ➜ hatao ✂️"),
    box("rect", [("Rent A/c ...Dr.", "10,000", "", 83.0, None, None), ("To Landlord's A/c", "", "10,000", 85.0, None, None)], 82.4,
        narration={"text": "(Being rent wrongly debited to Landlord's A/c, <b style=\"color:var(--red)\">now corrected</b>)", "t": T(95.0)}),
])

S("ex5", T(186.02), T(242.12), [
    q(5, "**₹15,000** withdrawn by the proprietor for personal use, debited to Trade Expenses A/c.", "Galti: Drawings ki jagah Trade Exp. ❌", 186.1, 214.6,
      hl=[(195.6, 201.2)]),
    {"type": "text", "text": "Personal use 🏠 = **Drawings**", "font": "head", "x": 960, "y": 420, "size": 76, "t": T(202.0), "out": T(205.7)},
    box("correct", [("Drawings A/c ...Dr.", "15,000", "", 210.5, None, [(231.0, 234.4)]),
                    ("To Cash A/c", "", "15,000", 212.0, 225.4, None)], 205.9, w=780),
    box("wrong", [("Trade Expenses A/c ...Dr.", "15,000", "", 222.0, None, [(234.4, 239.1)]),
                  ("To Cash A/c", "", "15,000", 223.8, 225.9, None)], 221.2, x=880, w=980),  # wider: long account name
    common_stamp(225.4, 228.6, "Cash dono mein ➜ hatao ✂️"),
    box("rect", [("Drawings A/c ...Dr.", "15,000", "", 229.0, None, None), ("To Trade Expenses A/c", "", "15,000", 230.2, None, None)], 226.6,
        narration={"text": "(Being drawings wrongly debited to Trade Expenses A/c, <b style=\"color:var(--red)\">now corrected</b>)", "t": T(239.2)}),
])

S("ex6", T(359.47), END_SPEECH + 0.2, [
    q(6, "A credit sale of old furniture to Mahesh for **₹1,500** was omitted to be recorded.", "Galti: entry hi nahi hui 🙈", 359.8, 381.0),
    {"type": "text", "text": "Omitted = **bhool gaye** 🙈  (entry hi chhoot gayi)", "x": 960, "y": 420, "size": 58, "t": T(381.2), "out": T(388.1)},
    box("correct", [("Mahesh's A/c ...Dr.", "1,500", "", 396.0, None, [(399.5, 401.0)]),
                    ("To Furniture A/c", "", "1,500", 397.4, None, [(401.0, 404.0)])], 388.3),
    box("wrong", [("— Koi entry nahi hui —", "", "", 409.0, None, [(409.0, 414.0)])], 405.6),
    lane_text(416.5, 420.6, "Wrong entry nahi ➜ Rectified = **Correct entry** hi"),
    box("rect", [("Mahesh's A/c ...Dr.", "1,500", "", 422.3, None, None), ("To Furniture A/c", "", "1,500", 423.6, None, None)], 420.7,
        narration={"text": "(Being credit sale of old furniture to Mahesh, <b style=\"color:var(--red)\">now recorded in books</b>)", "t": T(426.6)}),
])

# ------------------------------------------------------------------ end card: recap on the left, right half free for end screen
E = END_SPEECH
S("end", E + 0.2, DUR, [
    {"type": "text", "text": "Part 1 ✅ Simple Errors", "font": "head", "x": 640, "y": 190, "size": 70, "t": E + 0.3},
    {"type": "card", "title": "Yaad rakho 📝", "sub": "har question mein yahi 4 step", "icon": "", "color": "purple", "x": 150, "y": 260, "w": 980, "h": 560,
     "t": E + 0.8, "lines": [{"text": "1. Correct entry (first half se)", "t": E + 1.4}, {"text": "2. Wrong entry (jo galti se hui)", "t": E + 2.0},
                             {"text": "3. Common account hatao ✂️", "t": E + 2.6}, {"text": "4. Correct: side wahi • Wrong: side ulti 🔁", "t": E + 3.2}]},
    {"type": "text", "text": "Part 2 ka video yahan dekho 👉", "font": "head", "x": 640, "y": 900, "size": 56, "color": "red", "t": E + 4.4},
    {"type": "text", "text": "Subscribe karo 🔔 taaki agla part miss na ho", "x": 640, "y": 985, "size": 38, "color": "#444", "t": E + 5.0},
])

out = {"brand": "Ma'am ki Copy ✏️", "topic": "Class 11 • Accountancy • Rectification of Errors • Part 1", "captionWords": 8,
       "css": "#stage { --capfs: 46px; }", "duration": DUR, "scenes": scenes, "captions": captions}
json.dump(out, open(os.path.join(HERE, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
print('duration', DUR, 'end of speech', END_SPEECH, 'scenes', len(scenes), 'captions', len(captions))
for sc in scenes: print(f"  {sc['id']:10s} {sc['start']:7.2f}-{sc['end']:7.2f}")
