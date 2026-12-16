"""Builds episodes/ep02/scenes.json.

Every time below is in the ORIGINAL recording's seconds (as in transcript_merged.json), which makes them
easy to look up; D() maps them onto the edited audio (voice_edit.wav) through edit_map.json.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, 'edit_map.json')))
TAIL = 16.0  # seconds of silence appended for the end card; YouTube end-screen elements sit on its right half


def D(t):
    segs = M['segments']
    for sg in segs:
        a, b = sg['src']
        if a <= t <= b:
            return round(sg['dst'] + (t - a) / M['tempo'], 2)
    # inside a cut or trimmed pause: snap to the next kept audio
    nxt = [sg for sg in segs if sg['src'][0] > t]
    return round(nxt[0]['dst'] if nxt else segs[-1]['dst'] + (segs[-1]['src'][1] - segs[-1]['src'][0]) / M['tempo'], 2)


END_SPEECH = D(492.3)
DUR = round(END_SPEECH + TAIL, 2)

# ---------------------------------------------------------------- captions (src start, src end, text)
CAP = [
    (2.1, 8.8, "Hello bacchon, aaj hum 11th class ka ek bahut important chapter **Cash Book** start karenge."),
    (8.9, 13.4, "Jaise aapne Journal Entries mein padha hai, jab hum Journal Entries karte hain"),
    (13.8, 17.2, "toh usmein sabse zyada **Cash** ki entries hoti hain."),
    (17.4, 22.4, "Ab itni saari Cash ki entries ko jab hum ek book mein dikhate hain,"),
    (22.5, 24.6, "that is, toh use **Cash Book** kehte hain."),
    (24.9, 30.9, "Do tarah ki Cash Book hoti hai: **Simple Cash Book** aur **Double Column Cash Book**."),
    (31.1, 34.3, "Toh aaj hum padhenge **Simple Cash Book**."),
    (34.5, 39.1, "Ab Cash Book aur Cash Account mein kya farak hota hai? Dono ek hi cheez hain,"),
    (39.3, 41.7, "bas Cash Account mein transactions kam hoti hain,"),
    (41.8, 45.5, "lekin jab bahut saari Cash ki transactions hamare paas ho jaati hain,"),
    (45.7, 52.4, "toh hum ek poora **register** hi Cash ki entries ke liye laga dete hain. Use kehte hain **Cash Book**."),
    (52.6, 58.2, "Cash Book ke andar dhyan rakhna hai ki sirf **Cash transactions** leni hain,"),
    (58.4, 62.0, "__Credit transactions__ uske andar bilkul bhi nahi leni hain."),
    (62.1, 69.9, "Ab jab hum Cash Book banana start karenge, toh dhyan dena padega: Cash hamara kya hai?"),
    (70.2, 72.2, "Cash hamara **Asset** hai."),
    (72.3, 79.7, "Aur Accounting Rule ke according, Cash agar hamara Asset hai, toh Assets ka rule hota hai"),
    (79.8, 83.9, "ki jab Assets **increase** hoti hain, toh wo **Debit side** aati hain,"),
    (84.1, 86.8, "aur jab wo __decrease__ hoti hain, toh wo __Credit side__ aati hain."),
    (87.1, 92.6, "Toh hum Cash Book mein transactions Debit aur Credit ke rule ke hisaab se daalte hain."),
    (92.9, 99.0, "Jis transaction se hamara Cash **increase** ho raha hai, business mein badh raha hai,"),
    (99.1, 100.3, "use hum **Debit side** lenge,"),
    (100.7, 106.2, "aur jis transaction se Cash business se bahar ja raha hai, __decrease__ ho raha hai,"),
    (106.3, 108.0, "use hum __Credit side__ lenge."),
    (108.5, 113.7, "Chaliye, ab iska practical question karke samajhte hain. Hamari book ka **Question Number 1**."),
    (115.3, 117.0, "Ismein hum **Simple Cash Book** banayenge."),
    (117.8, 123.9, "Iske liye, jaise humne Ledger Posting mein seekha tha, ye **T-shape** account banate hain."),
    (131.0, 133.6, "**Left side** hoti hai, wo hamari **Debit side** hoti hai,"),
    (133.9, 136.3, "aur __Right side__ hamari __Credit side__ hoti hai."),
    (136.8, 138.8, "Upar humein heading deni hogi: **Cash Book**."),
    (139.4, 146.3, "Debit side mein columns banenge: **Date**, phir **Particulars**,"),
    (149.6, 153.4, "**L.F.**, aur phir **Amount**."),
    (154.6, 161.4, "Same, Credit side mein bhi columns banenge: **Date**, **Particulars**,"),
    (162.4, 169.0, "phir **L.F.**, aur phir **Amount**."),
    (171.2, 178.2, "Chaliye start karte hain. Date wale column mein hum date daalenge: **April 1**."),
    (179.3, 184.9, "First transaction: April 1, Mr. Ram Gopal commenced business with cash."),
    (185.6, 189.5, "Business start hua, business mein paisa badh gaya, **increase** hua."),
    (189.7, 193.5, "Agar business mein paisa badha hai, toh jaise maine rule bataya,"),
    (193.5, 197.3, "Cash Book ka rule: Cash **increase** ho raha ho toh **Debit side**,"),
    (197.6, 200.3, "aur jis transaction se __decrease__ ho raha ho, toh __Credit side__."),
    (200.5, 202.4, "Toh ismein business mein Cash badha hai,"),
    (202.5, 208.1, "toh Debit side mein hum **To** likhte hain, aur Credit side ki transactions mein __By__ likhte hain."),
    (208.2, 210.4, "**To** likhenge, aur aap likhenge reason:"),
    (210.6, 216.1, "kya reason hai ki hamara Cash badha hai? **To Capital Account**,"),
    (216.6, 220.4, "aur Amount wale column mein aa jaayega **8,000**."),
    (220.7, 225.9, "Next: He bought goods for cash. Cash transaction hai, goods khareedi hain."),
    (226.2, 231.8, "Cash se khareedi hain, toh hamara Cash jaayega, __decrease__ hoga."),
    (231.9, 234.4, "Toh hum kya karenge? __Credit side__ likhenge."),
    (237.2, 240.9, "3rd April ko goods khareedi gayi hain. Reason hai __By__,"),
    (241.3, 244.6, "kyunki Credit side likhna padega, Cash __decrease__ ho raha hai."),
    (244.9, 250.4, "**By Purchases**. Goods ke liye hum Purchase word use karte hain: **5,000**."),
    (251.6, 256.4, "Purchase ho toh **Purchase** word, aur sale kiya ho toh **Sales** word use karte hain."),
    (256.6, 262.4, "Next: April 5, Sold goods for cash. Goods sale ki hain unhone."),
    (262.6, 266.6, "Sale ki hai toh Cash **increase** hoga. Reason hai Sales,"),
    (266.8, 271.6, "toh Debit side mein **To Sales Account**, aur amount daal denge **100**."),
    (271.8, 276.0, "Next: April 6, Received cash..."),
    (278.2, 281.4, "Cash received hua hai, Cash business mein **badhega**."),
    (281.7, 286.2, "Phir hum date daalenge, April 6, **Debit side**, **To**..."),
    (286.6, 295.0, "Reason kya hai? Kisne diya humein Cash? Mr. **Manohar Lal** ne. Naam likh denge, **360**."),
    (296.6, 304.2, "April 9: Paid into Bank, matlab Cash bank mein deposit karaya gaya hai."),
    (304.4, 307.9, "Bank mein Cash deposit karaya hai, toh Bank balance badh jaayega,"),
    (308.1, 312.0, "but Cash toh __reduce__ ho jaayega, business ke paas kam ho jaayega."),
    (312.2, 316.1, "Toh agar Cash kam ho raha hai, toh rule ke according wo __Credit side__ jaayega."),
    (316.5, 324.9, "April 9, reason likhenge, Cash kam kyon hua? **By Bank**, kyunki bank mein chala gaya: **3,000**."),
    (326.2, 328.8, "Next: April 13, Paid cash to **Hari Krishan**."),
    (331.2, 334.6, "April 13, Cash kam ho gaya, __decrease__ ho gaya business se,"),
    (334.9, 336.6, "isliye __Credit side__ likhenge: **By Hari Krishan, 215**."),
    (341.4, 347.4, "Next entry: April 16, Sold goods for cash. Goods bechi hain, same, sale ki hai,"),
    (347.6, 350.4, "toh Debit side mein karenge **To Sales Account**."),
    (351.1, 354.5, "Debit side isliye likha kyunki sale kiya hai, toh humein Cash milega,"),
    (354.8, 357.0, "Cash business ke paas badhega: **1,500**."),
    (358.0, 364.1, "Next: April 17, Paid for stationery. __Credit side__ likhenge,"),
    (364.4, 372.8, "April 17, **By Stationery**, kyunki stationery ke liye Cash pay kiya, toh Cash gaya hai: **15**."),
    (373.0, 378.7, "April 18, Paid for office furniture. Same, office furniture khareeda hai,"),
    (378.9, 386.1, "Cash kam ho gaya: **By Office Furniture**, **185**."),
    (386.4, 392.9, "April 21: Received from Mr. **Kailash Chand**. Matlab Cash received hua hai."),
    (393.2, 399.0, "April 21, **To Kailash Chand**, amount aa jaayega **680**."),
    (399.5, 405.4, "Then: Paid for advertisement. Advertisement ke liye pay kiya hai, April 22,"),
    (405.8, 411.3, "Cash kam ho gaya, __Credit side__ aayega: **By Advertisement**, **90**."),
    (413.9, 418.2, "Postage stamps: pay hui hai, 25 April."),
    (418.4, 423.6, "Hum likhenge **By Postage Stamps**, **8**."),
    (424.0, 431.2, "Rent pay hua hai, April 28, __Credit side__ hi aayega: **By Rent Account**, **100**."),
    (431.6, 435.3, "Next: Paid electricity charges. Ye bhi payment hui hai,"),
    (435.4, 440.4, "April 30, **By Electricity Charges**, **15**."),
    (440.7, 443.7, "Ab hum iska **Balance** nikalenge."),
    (444.1, 448.9, "Jaise Ledger Posting mein hum saare accounts ke balances nikalte the,"),
    (448.9, 452.5, "waise hi **Closing Balance** hum nikalte hain at the end of the month,"),
    (453.1, 455.2, "toh **April 30** ko hum nikalenge."),
    (455.5, 459.6, "Total karenge **Debit side** ka, aur same __Credit side__ ka bhi."),
    (459.7, 462.4, "Same total likhenge, aur jo inka **difference** aayega,"),
    (462.8, 465.9, "wo **By Balance c/d** likha jaayega."),
    (470.3, 471.9, "Iska total **equal** ho gaya."),
    (472.0, 475.9, "Ye jo hamara **Balance c/d** hai, next day of the month,"),
    (476.2, 479.3, "jaise April 30 ko ye close hua hai, April ke baad May,"),
    (479.6, 485.6, "toh **1st May** ko ye balance **brought down** ho jaayega: **To Balance b/d**."),
    (486.2, 492.3, "Aur phir isi mein aage hamari next month ki Cash Book continue ho jaayegi. Thank you!"),
]
captions = [{"s": D(s), "e": D(e), "text": txt} for s, e, txt in CAP]

# ---------------------------------------------------------------- the question and the book
Q = [("Apr 1", "Commenced business with cash", "8,000"), ("Apr 3", "Bought goods for cash", "5,000"),
     ("Apr 5", "Sold goods for cash", "100"), ("Apr 6", "Received from Manohar Lal", "360"),
     ("Apr 9", "Paid into Bank", "3,000"), ("Apr 13", "Paid to Hari Krishan", "215"),
     ("Apr 16", "Sold goods for cash", "1,500"), ("Apr 17", "Paid for stationery", "15"),
     ("Apr 18", "Paid for office furniture", "185"), ("Apr 21", "Received from Kailash Chand", "680"),
     ("Apr 22", "Paid for advertising", "90"), ("Apr 25", "Purchased postage stamps", "8"),
     ("Apr 28", "Paid rent", "100"), ("Apr 30", "Paid electricity charges", "15")]

# (side, card shown, verdict shown, row written, date, card text, amount, particulars, verdict)
AYA, GAYA = "Cash aaya ⬆️ ➜ Dr. side", "Cash gaya ⬇️ ➜ Cr. side"
TX = [
    ("dr", 179.3, 188.5, 215.3, "2007 Apr 1", "Ram Gopal ne business shuru kiya (cash se)", "8,000", "To Capital A/c", "Business mein cash aaya ⬆️ ➜ Dr. side"),
    ("cr", 220.7, 229.4, 245.0, "2007 Apr 3", "Goods khareede (cash se)", "5,000", "By Purchases A/c", GAYA),
    ("dr", 256.6, 263.9, 267.6, "Apr 5", "Goods beche (cash mein)", "100", "To Sales A/c", AYA),
    ("dr", 271.8, 278.3, 291.5, "Apr 6", "Manohar Lal se cash mila", "360", "To Manohar Lal", AYA),
    ("cr", 296.6, 309.8, 320.6, "Apr 9", "Cash bank mein jama kiya", "3,000", "By Bank A/c", "Cash bank mein gaya ⬇️ ➜ Cr. side"),
    ("cr", 326.2, 332.1, 335.4, "Apr 13", "Hari Krishan ko cash diya", "215", "By Hari Krishan", GAYA),
    ("dr", 341.4, 348.6, 349.1, "Apr 16", "Goods beche (cash mein)", "1,500", "To Sales A/c", AYA),
    ("cr", 358.0, 363.1, 365.5, "Apr 17", "Stationery ke liye diya", "15", "By Stationery A/c", GAYA),
    ("cr", 373.0, 378.9, 380.6, "Apr 18", "Office furniture khareeda", "185", "By Furniture A/c", GAYA),
    ("dr", 386.4, 391.6, 393.8, "Apr 21", "Kailash Chand se cash mila", "680", "To Kailash Chand", AYA),
    ("cr", 399.5, 406.6, 408.6, "Apr 22", "Advertisement ke liye diya", "90", "By Advertisement A/c", GAYA),
    ("cr", 413.9, 414.8, 419.6, "Apr 25", "Postage stamps khareede", "8", "By Postage A/c", GAYA),
    ("cr", 424.0, 426.9, 428.0, "Apr 28", "Rent diya", "100", "By Rent A/c", GAYA),
    ("cr", 431.6, 434.6, 436.4, "Apr 30", "Electricity charges diye", "15", "By Electricity A/c", GAYA),
]
CB_HEAD = ['Date', 'Particulars', 'L.F.', 'Amount (₹)', '', 'Date', 'Particulars', 'L.F.', 'Amount (₹)']


def book(t, rows_at=None, **extra):
    """Cash book item; rows_at(tx) gives the time a row is written (None = all written before t)."""
    dr = [{"t": rows_at(x) if rows_at else t - 30, "date": x[4], "part": x[7], "amt": x[6]} for x in TX if x[0] == "dr"]
    cr = [{"t": rows_at(x) if rows_at else t - 30, "date": x[4], "part": x[7], "amt": x[6]} for x in TX if x[0] == "cr"]
    it = {"type": "cashbook", "x": 80, "y": 245, "w": 1760, "t": t, "title": "Cash Book of Mr. Ram Gopal", "rows": 10,
          "head": CB_HEAD, "dr": dr, "cr": cr}
    it.update(extra)
    return it


scenes = []
S = lambda id, a, b, items: scenes.append({"id": id, "start": a, "end": b, "items": items})

# 1. hook: what is a cash book
S("intro", 0, D(24.75), [
    {"type": "text", "text": "Aaj ka chapter 📖", "x": 960, "y": 210, "size": 58, "color": "#555", "t": D(2.3)},
    {"type": "text", "text": "**Cash Book**", "font": "head", "x": 960, "y": 360, "size": 140, "t": D(6.7), "dur": 0.9},
    {"type": "emoji", "text": "📒", "x": 960, "y": 610, "size": 170, "t": D(7.2), "out": D(8.8)},
    {"type": "text", "text": "Journal Entries 📝 ➜ sabse zyada kiski?", "x": 960, "y": 560, "size": 62, "color": "#444", "t": D(8.9), "out": D(17.3)},
    {"type": "text", "text": "**Cash** ki! 💵", "x": 960, "y": 700, "size": 84, "t": D(15.2), "out": D(17.3)},
    {"type": "text", "text": "Saari Cash entries ➜ ek alag **Book** mein", "x": 960, "y": 600, "size": 66, "t": D(17.5)},
    {"type": "stamp", "text": "= Cash Book", "x": 960, "y": 780, "size": 50, "color": "green", "rot": -4, "t": D(23.6)},
])

# 2. two kinds
S("types", D(24.75), D(34.45), [
    {"type": "text", "text": "Cash Book ke **2** types", "font": "head", "x": 960, "y": 185, "size": 78, "t": D(24.9)},
    {"type": "card", "title": "Simple", "sub": "sirf Cash column", "icon": "💵", "color": "blue", "x": 230, "y": 290, "w": 680, "h": 450,
     "t": D(27.0), "tilt": -1, "hl": [[D(31.1), D(34.45)]], "lines": [{"text": "Cash ka hisaab", "t": D(27.6)}]},
    {"type": "card", "title": "Double Column", "sub": "Cash + Bank columns", "icon": "🏦", "color": "purple", "x": 1010, "y": 290, "w": 680, "h": 450,
     "t": D(28.3), "tilt": 0.8, "lines": [{"text": "Cash + Bank dono", "t": D(29.8)}]},
    {"type": "stamp", "text": "Aaj yeh ✅", "x": 570, "y": 800, "size": 46, "color": "green", "rot": -5, "t": D(32.7)},
])

# 3. cash account vs cash book
S("vs", D(34.45), D(52.5), [
    {"type": "text", "text": "Cash Account 🆚 Cash Book", "font": "head", "x": 960, "y": 185, "size": 74, "t": D(34.6)},
    {"type": "table", "x": 250, "y": 300, "t": D(35.0), "cols": ["", "Cash Account", "Cash Book"], "colW": [360, 520, 540],
     "rows": [[["Hisaab kiska?", 37.9], ["Cash 💵", 38.4], ["Cash 💵", 38.7]],
              [["Transactions", 39.4], ["kam 🤏", 41.0, "orange"], ["bahut saari 📚", 42.4, "blue"]],
              [["Kahan?", 45.7], ["Ledger ka ek account", 46.3], ["Poora alag register 📒", 47.4, "green"]]]},
    {"type": "stamp", "text": "Dono ek hi cheez 🤝", "x": 1330, "y": 760, "size": 40, "color": "purple", "rot": 4, "t": D(38.0)},
])
for r in scenes[-1]["items"][1]["rows"]:
    for c in r: c[1] = D(c[1])

# 4. only cash transactions
S("only-cash", D(52.5), D(62.05), [
    {"type": "text", "text": "Cash Book mein kya likhein?", "font": "head", "x": 960, "y": 185, "size": 74, "t": D(52.7)},
    {"type": "card", "title": "Cash transactions", "sub": "paisa haath mein aaya/gaya", "icon": "✅", "color": "green", "x": 230, "y": 290, "w": 680, "h": 450,
     "t": D(56.2), "tilt": -1, "hl": [[D(56.2), D(58.3)]], "lines": [{"text": "Cash se kharida/becha", "t": D(56.9)}, {"text": "Cash diya / liya", "t": D(57.5)}]},
    {"type": "card", "title": "Credit (udhaar)", "sub": "abhi paisa nahi hila", "icon": "❌", "color": "red", "x": 1010, "y": 290, "w": 680, "h": 450,
     "t": D(58.4), "tilt": 0.8, "hl": [[D(58.4), D(62.0)]], "lines": [{"text": "Udhaar kharida/becha", "t": D(59.4)}, {"text": "Cash Book mein NAHI", "t": D(60.8)}]},
])

# 5. the rule
S("rule", D(62.05), D(108.3), [
    {"type": "text", "text": "Pehle ye samjho 👇", "x": 960, "y": 200, "size": 60, "color": "#555", "t": D(62.3), "out": D(69.9)},
    {"type": "text", "text": "Cash kya hai? 🤔", "font": "head", "x": 960, "y": 420, "size": 90, "t": D(68.9), "out": D(71.9)},
    {"type": "text", "text": "Cash = hamara **Asset** 💰", "font": "head", "x": 960, "y": 200, "size": 84, "t": D(70.2)},
    {"type": "rule", "label": "Cash 💰", "color": "blue", "x": 139, "y": 330, "t": D(72.6), "hl": [[D(79.8), D(87.0)], [D(92.9), D(108.2)]],
     "dr": "<b>Increase ⬆️ ➜ Debit</b>", "drT": D(80.6), "drGloss": "Cash **aaya** business mein", "drGlossT": D(94.5),
     "cr": "<i>Decrease ⬇️ ➜ Credit</i>", "crT": D(84.6), "crGloss": "Cash __gaya__ business se", "crGlossT": D(101.6)},
    {"type": "stamp", "text": "Cash Book ka rule", "x": 960, "y": 700, "size": 44, "color": "purple", "rot": -3, "t": D(87.2)},
])

# 6. the question
S("question", D(108.3), D(117.75), [
    {"type": "qlist", "x": 110, "y": 120, "w": 1700, "t": D(108.6),
     "title": "Q.1  Prepare a Simple Cash Book of Mr. Ram Gopal, Delhi (April 2007)",
     "items": [{"date": d, "text": tx, "amt": a} for d, tx, a in Q]},
])

# 7. T-shape and the columns
S("t-shape", D(117.75), D(171.1), [
    {"type": "text", "text": "**T-shape** account ✍️", "font": "head", "x": 960, "y": 160, "size": 66, "t": D(117.9), "out": D(130.9)},
    {"type": "text", "text": "⬅️ Left = **Debit (Dr.)**", "x": 520, "y": 170, "size": 54, "t": D(131.0)},
    {"type": "text", "text": "__Credit (Cr.)__ = Right ➡️", "x": 1400, "y": 170, "size": 54, "t": D(133.9)},
    {"type": "cashbook", "x": 80, "y": 245, "w": 1760, "t": D(122.6), "title": "Cash Book", "rows": 10, "head": CB_HEAD,
     "headT": [D(t) for t in (143.0, 145.7, 149.6, 152.9, 158.4, 160.8, 164.5, 168.6)], "dr": [], "cr": []},
    {"type": "stamp", "text": "L.F. = Ledger Folio", "x": 1350, "y": 700, "size": 38, "color": "orange", "rot": -3, "t": D(150.0), "out": D(158.0)},
])

# 8. the entries, one by one
cards = [{"t": D(x[1]), "date": x[4].replace("2007 ", ""), "text": x[5], "amt": x[6], "verdict": x[8], "vt": D(x[2]), "side": x[0]} for x in TX]
S("entries", D(171.1), D(440.65), [
    {"type": "txns", "x": 110, "y": 95, "w": 1700, "t": D(179.2), "items": cards},
    book(D(171.1), rows_at=lambda x: D(x[3])),
    {"type": "text", "text": "Saal pehli entry mein likho: **2007** ✍️", "x": 960, "y": 160, "size": 54, "t": D(171.4), "out": D(179.1)},
    {"type": "stamp", "text": "Dr. side ➜ To ...   |   Cr. side ➜ By ...", "x": 960, "y": 640, "size": 40, "color": "purple", "rot": -2,
     "t": D(202.6), "out": D(216.2)},
    {"type": "stamp", "text": "Goods kharide ➜ Purchases  |  Goods beche ➜ Sales", "x": 960, "y": 700, "size": 36, "color": "orange", "rot": -2,
     "t": D(251.6), "out": D(256.5)},
    {"type": "stamp", "text": "Bank ⬆️ badha, par Cash ⬇️ ghata", "x": 1300, "y": 720, "size": 38, "color": "purple", "rot": -3,
     "t": D(304.6), "out": D(316.4)},
])

# 9. rough work for the balance
dr_amts = [x[6] for x in TX if x[0] == "dr"]
cr_amts = [x[6] for x in TX if x[0] == "cr"]
S("rough", D(440.65), D(462.65), [
    {"type": "text", "text": "Ab **Balance** nikalenge ⚖️", "font": "head", "x": 960, "y": 170, "size": 74, "t": D(440.8)},
    {"type": "text", "text": "Closing Balance ➜ month ke end mein (**30 April**)", "x": 960, "y": 280, "size": 52, "color": "#444", "t": D(448.9), "out": D(455.3)},
    {"type": "sum", "x": 250, "y": 270, "t": D(455.4), "title": "Dr. side (Cash aaya)",
     "items": [{"v": v, "t": D(455.5) + 0.25 * i} for i, v in enumerate(dr_amts)], "total": {"v": "10,640", "t": D(457.0)}},
    {"type": "sum", "x": 720, "y": 270, "t": D(458.7), "title": "Cr. side (Cash gaya)",
     "items": [{"v": v, "t": D(458.8) + 0.18 * i} for i, v in enumerate(cr_amts)], "total": {"v": "8,628", "t": D(460.6)}},
    {"type": "sum", "x": 1230, "y": 400, "t": D(461.5), "title": "Difference = Balance",
     "items": [{"v": "10,640", "t": D(461.6)}, {"v": "8,628", "t": D(461.9), "op": "−"}], "total": {"v": "2,012", "t": D(462.3)}},
])

# 10. balancing the book
S("balance", D(462.65), DUR, [
    book(D(462.65), bal={"t": D(463.0), "date": "Apr 30", "part": "By Balance c/d", "amt": "2,012", "hl": [[D(463.0), D(470.2)]]},
         totals={"t": D(470.3), "dr": "10,640", "cr": "10,640"},
         bd={"t": D(479.7), "date": "May 1", "part": "To Balance b/d", "amt": "2,012", "hl": [[D(479.7), D(486.0)]]}),
    {"type": "text", "text": "Dono side ka Total **barabar** ✅", "x": 960, "y": 165, "size": 58, "t": D(470.3), "out": D(472.6)},
    {"type": "text", "text": "c/d = **carried down**   •   b/d = **brought down**", "x": 960, "y": 165, "size": 52, "t": D(472.8), "out": D(486.1)},
    {"type": "text", "text": "May ki Cash Book yahin se continue ➡️", "x": 960, "y": 165, "size": 56, "t": D(486.2), "out": END_SPEECH + 0.2},
])
# end card (over the last seconds). Content stays on the left half: YouTube's end-screen elements
# (next-video tile + subscribe button) are placed over the empty right half in YouTube Studio.
E = END_SPEECH
S("end", E + 0.2, DUR, [
    {"type": "text", "text": "Thank you bacchon 🙏", "font": "head", "x": 610, "y": 250, "size": 80, "t": E + 0.3},
    {"type": "text", "text": "Practice: ye question khud banao ✍️", "x": 610, "y": 410, "size": 50, "t": E + 0.8, "dur": 0.9},
    {"type": "stamp", "text": "Answer check: Balance = ₹2,012", "x": 610, "y": 550, "size": 44, "color": "green", "rot": -3, "t": E + 1.9},
    {"type": "text", "text": "Agla video yahan dekho 👉", "font": "head", "x": 610, "y": 740, "size": 60, "color": "red", "t": E + 3.0},
    {"type": "text", "text": "Subscribe karo 🔔 taaki agla sawaal miss na ho", "x": 610, "y": 860, "size": 38, "color": "#444", "t": E + 3.6},
])
# the balance scene ends where the end card starts
scenes[-2]["end"] = END_SPEECH + 0.2

out = {"brand": "Ma'am ki Copy ✏️", "topic": "Class 11 • Accountancy • Simple Cash Book", "captionWords": 8,
       "duration": DUR, "scenes": scenes, "captions": captions}
json.dump(out, open(os.path.join(HERE, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
print('duration', DUR, 'scenes', len(scenes), 'captions', len(captions))
