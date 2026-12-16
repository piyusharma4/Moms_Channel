"""Short #1 from Ep02: "Cash = Asset, so Debit/Credit" (the Cash Book rule), 1080x1920.

Times below are in the LONG video's seconds (ep02_simple_cash_book.mp4 / voice_final.wav), so they can be
checked against episodes/ep02/captions.srt; T() shifts them onto the Short's clip.

Build:
  python3 episodes/ep02/shorts/s01_cash_rule/gen_short.py      # writes scenes.json + voice.wav
  node pipeline/render.js episodes/ep02/shorts/s01_cash_rule/scenes.json \
       episodes/ep02/shorts/s01_cash_rule/voice.wav episodes/ep02/shorts/s01_cash_rule/short01_cash_rule.mp4 --workers 4 --no-clean
"""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', 'voice_final.wav')

CLIP_IN, CLIP_OUT = 63.30, 101.36   # silence before "Bataiye, Cash hamara kya hai?" ... after "Credit side lenge"
TAIL = 3.2                          # end card (comment question) after her last word
SPEECH = round(CLIP_OUT - CLIP_IN, 2)
DUR = round(SPEECH + TAIL, 2)
T = lambda x: round(x - CLIP_IN, 2)

CAP = [
    (63.30, 65.17, "Bataiye, Cash hamara kya hai?"),
    (65.17, 67.08, "Cash hamara **Asset** hai."),
    (67.17, 74.22, "Aur Accounting Rule ke according, Cash agar hamara Asset hai, toh Assets ka rule hota hai"),
    (74.31, 78.22, "ki jab Assets **increase** hoti hain, toh wo **Debit side** aati hain,"),
    (78.41, 80.98, "aur jab wo __decrease__ hoti hain, toh wo __Credit side__ aati hain."),
    (81.27, 86.19, "Toh hum Cash Book mein transactions Debit aur Credit ke rule ke hisaab se daalte hain."),
    (86.48, 92.29, "Jis transaction se hamara Cash **increase** ho raha hai, business mein badh raha hai,"),
    (92.39, 93.53, "use hum **Debit side** lenge,"),
    (93.91, 99.15, "aur jis transaction se Cash business se bahar ja raha hai, __decrease__ ho raha hai,"),
    (99.24, 101.24, "use hum __Credit side__ lenge."),
]
captions = [{"s": T(s), "e": T(e), "text": txt} for s, e, txt in CAP]

E = SPEECH
scenes = [
    {"id": "rule", "start": -0.5, "end": E,  # starts before 0: fully visible on frame 1
     "items": [
        # first 2 s: on-screen hook, different words from the spoken line
        {"type": "text", "text": "Cash Book entry:", "font": "head", "x": 540, "y": 330, "size": 70, "t": 0.0, "write": False, "out": T(67.1)},
        {"type": "text", "text": "**Debit** ya __Credit__? 🤔", "font": "head", "x": 540, "y": 440, "size": 84, "t": 0.0, "write": False, "out": T(67.1)},
        {"type": "emoji", "text": "📒", "x": 540, "y": 800, "size": 240, "t": -0.5, "out": T(64.9)},
        {"type": "emoji", "text": "💰", "x": 540, "y": 760, "size": 220, "t": T(65.2), "out": T(67.1)},
        {"type": "text", "text": "Cash = **Asset**", "font": "head", "x": 540, "y": 1000, "size": 96, "t": T(65.4), "dur": 0.6, "out": T(67.1)},
        # the rule, as two stacked cards
        {"type": "text", "text": "Cash = **Asset** 💰", "font": "head", "x": 540, "y": 300, "size": 76, "t": T(67.17)},
        {"type": "card", "title": "⬆️ Debit (Dr.)", "sub": "left side", "icon": "", "color": "blue", "x": 110, "y": 400, "w": 860, "h": 360,
         "t": T(74.31), "tilt": -1, "hl": [[T(74.31), T(78.3)], [T(86.48), T(93.6)]],
         "lines": [{"text": "Asset **increase**", "t": T(75.3)}, {"text": "Cash **aaya** business mein 💵", "t": T(88.5)}]},
        {"type": "card", "title": "⬇️ Credit (Cr.)", "sub": "right side", "icon": "", "color": "red", "x": 110, "y": 800, "w": 860, "h": 360,
         "t": T(78.41), "tilt": 0.8, "hl": [[T(78.41), T(81.0)], [T(93.91), T(101.3)]],
         "lines": [{"text": "Asset __decrease__", "t": T(79.2)}, {"text": "Cash __gaya__ business se 💸", "t": T(95.6)}]},
        {"type": "stamp", "text": "Cash Book ka rule ✅", "x": 540, "y": 1240, "size": 44, "color": "purple", "rot": -3, "t": T(81.6)},
    ]},
    # end card: a question for the comments; its answer is in the long video (Apr 9: By Bank, Cr. side)
    {"id": "end", "start": E, "end": DUR + 0.5,  # past the end: no fade on the last frame
     "items": [
        {"type": "text", "text": "Ab aap batao 👇", "font": "head", "x": 540, "y": 420, "size": 84, "t": E + 0.05, "dur": 0.4},
        {"type": "text", "text": "Cash **bank** mein jama kiya 🏦", "x": 540, "y": 620, "size": 64, "t": E + 0.4, "dur": 0.6},
        {"type": "text", "text": "**Dr.** ya __Cr.__?", "font": "head", "x": 540, "y": 790, "size": 120, "t": E + 0.9, "dur": 0.4},
        {"type": "stamp", "text": "Comment karo 💬", "x": 540, "y": 1010, "size": 56, "color": "green", "rot": -4, "t": E + 1.5},
        {"type": "text", "text": "Poora Q.1 solved: channel par 📒", "x": 540, "y": 1200, "size": 44, "color": "#555", "t": E + 1.2, "dur": 0.7},
    ]},
]

CSS = """
#caption { bottom: 430px; max-width: 900px; font-size: 52px; padding: 12px 28px 14px; }
#brand { top: 180px; left: 50%; right: auto; transform: translateX(-50%); font-size: 34px; }
"""

out = {"width": 1080, "height": 1920, "duration": DUR, "brand": "Ma'am ki Copy ✏️", "captionWords": 6,
       "hideProgress": True, "css": CSS, "scenes": scenes, "captions": captions}
json.dump(out, open(os.path.join(HERE, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)

# audio: cut her words from the long video's final mix (already cleaned, -14 LUFS), short fades, pad for the end card
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-af',
                f'atrim={CLIP_IN}:{CLIP_OUT},asetpts=N/SR/TB,afade=t=in:d=0.03,afade=t=out:st={SPEECH - 0.06}:d=0.06,apad=whole_dur={DUR}',
                os.path.join(HERE, 'voice.wav')], check=True)
print(f"scenes.json + voice.wav: speech {SPEECH}s, total {DUR}s")
