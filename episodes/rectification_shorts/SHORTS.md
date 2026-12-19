# Rectification of Errors: Shorts, with upload sheets

All three Shorts are cut from the approved long videos, in Ma'am's own voice; no new words were added.
**Ma'am should watch all three once (2 minutes in total) and OK the practice questions on the end cards before they go up.**

| # | File | Length | From | Post on | Related video |
|---|---|---|---|---|---|
| 1 | `s01_rent/s01_rent.mp4` | 0:43 | Part 1, Example 4 | **Sat 19 Dec**, 6 PM | Part 1 |
| 2 | `s02_reena/s02_reena.mp4` | 1:07 | Part 2, Example 1 | **Sun 20 Dec**, 6 PM | Part 2 |
| 3 | `s03_type2/s03_type2.mp4` | 0:28 | Part 2, "Book" trick | **Tue 22 Dec**, 6 PM | Part 2 |

All three are 1080×1920 at −14 LUFS. The brand mark (name + avatar) is at the top. Text stays between y 250 and 1,300, so YouTube's title bar and buttons cover nothing. Every Short ends on a 3.6 s "Ab aap batao 👇" question card that sends viewers to the comments. Shorts 2 and 3 need Part 2 to be public first.

## Why these three

**What the public numbers say** (checked 18 Dec, about 1–2 days after upload):

| Video | Views | Note |
|---|---|---|
| Rectification Part 1 (long) | **56 in 17 h** | the fastest on the channel |
| Cash Book Short | 60, 3 likes | the first Short |
| Cash Book (long) | 30 in a day | |

- The channel has 18 subscribers.
- **Rectification is the topic that's moving**, so the Shorts feed that playlist rather than older topics.
- **Rectification Shorts by Indian channels that work** (from YouTube search, ranked by views) are framed as a **trick or shortcut** ("Best trick to solve", "3-step trick": 24k–50k views), a **concept in one go** ("types of errors", "practical problems basic concept": 100k–135k views) or a **numbered series** ("#4 / #5 Rectification of Error": 51k–88k).
- So each Short is one complete idea with a clear payoff:
  1. **Rent → Landlord:** a full question solved with the 4-step method, start to finish in 39 s. This is the "practical problem" format, and it's the strongest stand-alone teaching moment in Part 1.
  2. **Reena, ₹20,000 → ₹40,000:** the twist from Part 2. The hook is the paradox: why does a ₹20,000 mistake need a ₹40,000 entry? The answer only comes at the end, so people watch to the end.
  3. **"Book" = Type 2:** a 24 s spotting trick. It's the "trick" format, short enough to replay, and it ends with a Type 1 or Type 2 question that invites comments.
- **Not picked this time:**
  - Part 1 Example 5 (Drawings vs Trade Expenses) is a good backup if one of these doesn't land.
  - Part 2 Example 5 (₹3,500 vs ₹3,050) runs 1:44, too long without cutting her explanation.

## How they were made
- **Audio:** cut from each long video's final mix, so it's already cleaned and level.
  - Cut points sit in gaps between words, and every cut was re-transcribed to check for half-words.
  - Short 2 has one cut inside. It goes from "…Reena A/c Dr., usmein hum 40,000 lenge" to "toh hamari final entry banegi…". This drops her 20 s explanation of the To Sales / To Purchases lines; the screen shows those lines as she reads the final entry.
- **Visuals:** laid out again for vertical rather than cropped from 16:9. The same question card and entry boxes are used, with one note at a time in the note lane. `pipeline/check_layout.js` found 0 problems on all three.
- **Rebuild:** `python3 episodes/rectification_shorts/gen_shorts.py`, then the render line in its docstring.
- **Fixed on the way:** the first entry box on screen was shrinking to tiny text. This was an engine bug in its auto-fit, which measured before the handwriting font had loaded. It only hit Shorts and thumbnails, and the long videos were not affected (checked). It's fixed in `pipeline/engine/engine.js`.

---

## Short 1: Rent → Landlord's A/c (`s01_rent.mp4`, 0:43)

**On screen:**
- **Hook (first 3 s):** "Rent ki entry **Landlord** ke naam? 😬 / 4 steps mein theek karo ✅"
- **Then:** the Ex. 4 question card → ✅ Correct entry → ❌ Wrong entry → "Cash dono mein common ➜ hatao ✂️" (both "To Cash" rows struck out) → 🛠️ Rectified entry → "now corrected ✅"
- **End card:** "₹2,000 paid for electricity, **Rent A/c** mein debit ho gaya ❌. Rectified entry? 🤔 Comment karo 💬"

```
TITLE
Rent ki entry Landlord A/c mein? 😬 Rectification of Errors | Class 11 #shorts

DESCRIPTION
Galti: ₹10,000 rent paid, lekin Landlord ka account debit ho gaya ❌
4 steps:
1. Correct entry ✅  2. Wrong entry ❌  3. Common account (Cash) hatao ✂️
4. Correct ka side wahi • Wrong ka side ulti 🔁
Answer: Rent A/c Dr. To Landlord's A/c, 10,000

Poora Part 1 (6 examples): https://youtu.be/LQDi4HUjnyM

#Class11Accountancy #RectificationOfErrors #AccountancyInHindi

RELATED VIDEO (Shorts editor → Related video)
Rectification of Errors Class 11 | Simple Errors Part 1 in Hindi

PINNED COMMENT
₹2,000 paid for electricity, Rent A/c mein debit ho gaya: rectified entry kya hogi? 👇
Poore 6 examples: https://youtu.be/LQDi4HUjnyM
```
**Answer** (for Ma'am, if someone comments): Electricity A/c Dr. 2,000 To Rent A/c 2,000. Cash is common, so it's removed.

## Short 2: ₹20,000 ki galti, ₹40,000 ki entry (`s02_reena.mp4`, 1:07)

**On screen:**
- **From the first frame:** the Ex. 1 question, the correct entry and the wrong entry. Hook line: "₹20,000 ki galti ➜ entry **₹40,000** ki? 🤔"
- **Notes as she speaks:**
  - "Common account? Kuch nahi ❌"
  - "Reena: correct mein Dr. • wrong mein Cr."
  - "Correct ✅ ➜ side wahi"
  - "Wrong ❌ ➜ side ulti 🔁"
  - "Reena 2 baar Dr. ➜ amount double ✖️2"
- **Answer box:** Reena's A/c Dr. 40,000 / To Sales A/c 20,000 / To Purchases A/c 20,000.
- **End card:** "Credit sale to Aman ₹12,000, **Purchases Book** mein chali gayi ❌. Aman ke aage kitna? 🤔"

```
TITLE
₹20,000 ki galti, entry ₹40,000 ki? 🤔 Rectification of Errors | Class 11 #shorts

DESCRIPTION
Credit sale to Reena ₹20,000 galti se Purchases Book mein chali gayi.
Common account kuch nahi, toh Reena do baar Debit hogi ➜ amount double!
Answer: Reena's A/c Dr. 40,000 / To Sales A/c 20,000 / To Purchases A/c 20,000

Poora Part 2 (5 examples, Book errors): <paste Part 2 link>

#Class11Accountancy #RectificationOfErrors #AccountancyInHindi

RELATED VIDEO
Rectification of Errors Class 11 | Book Errors Part 2 in Hindi

PINNED COMMENT
Aman ko ₹12,000 ki credit sale, Purchases Book mein chali gayi. Aman ke aage kitna aayega? 👇
Poora method + 4 aur examples: <paste Part 2 link>
```
**Answer:** Aman's A/c Dr. 24,000 / To Sales A/c 12,000 / To Purchases A/c 12,000. This matches Part 2's pinned comment, so the two threads feed each other.

## Short 3: ye 1 word dikhe toh Type 2 Error (`s03_type2.mp4`, 0:28)

**On screen:**
- **Hook:** "Question mein ye **1 word** dikhe? 👀"
- **Then:**
  - A card listing Part 2's 4 questions, with **Book** in blue in each.
  - The stamp "'BOOK' LIKHA HAI ➜ TYPE 2 ERROR".
  - "Connected accounts bhi lapete mein ⛓️"
  - "Correct + Wrong ➜ merge ➜ Rectified entry 🛠️"
- **End card:** "Type 1 ya Type 2? 🤔 'Cash paid to Ram was debited to Shyam's A/c'"

```
TITLE
Ye 1 word dikhe toh Type 2 Error! 📒 Rectification of Errors Class 11 #shorts

DESCRIPTION
Question mein "Book" likha hai (Sales Book, Purchases Book, Returns Book…)?
➜ Type 2 error. Correct + Wrong entry ko merge karke rectified entry banao.

5 examples solved, Part 2: <paste Part 2 link>
Part 1 (Simple Errors): https://youtu.be/LQDi4HUjnyM

#Class11Accountancy #RectificationOfErrors #AccountancyInHindi

RELATED VIDEO
Rectification of Errors Class 11 | Book Errors Part 2 in Hindi

PINNED COMMENT
"Cash paid to Ram was debited to Shyam's A/c": Type 1 ya Type 2? Comment karo 👇
```
**Answer:** Type 1. No "Book" is mentioned; it's the wrong person's account, like Ram/Raman in Part 1. **Ma'am, please confirm this follows your classification.**

## Short 4: Overcast ya Undercast? Ek rule (`s04_overcast/s04_overcast.mp4`, 0:32)

This comes from the 19 Dec analytics review (Strategy Log action 1). It's cut from Part 3, 0:39–1:08 of the source recording, which is her rule explanation.

**On screen:**
- **Hook:** "Overcast ya Undercast? 🤔 Bas **1 rule** yaad karo ✅"
- **Cards:**
  - OVERCAST ⬆️ ➜ side **ulti** 🔁
  - UNDERCAST ⬇️ ➜ side **wahi** ✅
- **End card:** "Purchases Book **overcast** by ₹1,500 ⬆️ Rectified entry? 🤔 Comment karo 💬"

All copy (title, description, related video, pinned comment, schedule **Mon 21 Dec 6 PM IST**) is in `s04_overcast/upload.txt`, and the same file is in Drive → 01 Ready to Upload → `2026-12-21 Short RS4 Overcast`.
**Answer:** Suspense A/c Dr. 1,500 / To Purchases A/c 1,500.

## Settings (the same for all Shorts)
| Setting | Choose |
|---|---|
| Audience | No, it's not made for kids |
| Altered or synthetic content | No (her real voice; the visuals are graphics) |
| Category | Education |
| Video language | Hindi |
| Playlist | Class 11 Accountancy: Rectification of Errors |
| Comments | On; reply to every comment in the first 48 h |

**Instagram Reels:** use the same files. They carry no YouTube watermark, and the text is safe for Reels' UI too. In the caption, replace the link with "Poora video: link in bio". Use her original audio and add no music. Try each first as a **Trial Reel**.

**Cadence:** one Short every 1–2 days, never several at once. Each Short points to a long video, and the long videos carry the channel.
