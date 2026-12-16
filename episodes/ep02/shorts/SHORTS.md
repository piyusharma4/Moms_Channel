# Ep02 Shorts: Simple Cash Book Q.1

Picked with `/yt-shorts`. A Short has to make sense without the long video around it, so each one needs:
1. a complete first thought,
2. a turn,
3. a clean last line.

Timecodes are in the long video (`ep02_simple_cash_book.mp4`).

## Candidates

| # | Long-video span | Length | First line she says | The turn | Status |
|---|---|---|---|---|---|
| **1** | **01:03–01:41** | 38 s | "Bataiye, Cash hamara kya hai?" | Cash is an Asset, so increase = Debit and decrease = Credit | **Rendered** |
| 2 | 04:16–04:40 | 24 s | "April 9: Paid into Bank…" | Bank balance goes up, but Cash goes down, so it is Credit ("By Bank") | Next. This answers Short #1's end question, so post it 1–2 days later. |
| 3 | 00:31–00:57 | 26 s | "Cash Book aur Cash Account mein kya farak hota hai?" | "Dono ek hi cheez hain", but only cash transactions go in, never credit | Ready to build |
| 4 | 02:33–03:10 | 37 s | "First transaction: Ram Gopal commenced business with cash" | Dr. side gets **To**, Cr. side gets **By** ("To Capital A/c, 8,000") | Ready to build |
| 5 | 06:19–07:04 | 45 s | "Ab hum iska Balance nikalenge." | Balance c/d on 30 April becomes Balance b/d on 1 May | Needs a narrow, vertical cash-book layout first |

## Short #1: "Cash = Asset, so Debit or Credit"

**File:** `s01_cash_rule/short01_cash_rule.mp4`

**Specs:**
- 1080×1920, 41.3 s, 30 fps.
- Audio −14.1 LUFS, peak −1.2 dBFS.
- No platform watermark, so the same file works for Instagram Reels.

**How it was made:**
- The audio is her own words, cut from the long video's final mix: 63.30–101.36 s, plus a 3.2 s end card.
- Both cuts were checked by re-transcribing: no half-words.
- Nothing is generated and no ElevenLabs credits were spent.
- To rebuild: `python3 episodes/ep02/shorts/s01_cash_rule/gen_short.py`, then run the render command in its docstring.

**On-screen text vs. what she says:**

| Time | On screen | She says |
|---|---|---|
| 0–2 s (hook) | "Cash Book entry: **Debit** ya **Credit**? 🤔" and 📒 | "Bataiye, Cash hamara kya hai?" |
| 2–4 s | 💰 Cash = Asset | "Cash hamara Asset hai." |
| 4–38 s | Two stacked cards: ⬆️ Debit (Asset increase → Cash **aaya**) and ⬇️ Credit (Asset decrease → Cash **gaya**). Each glows while she explains it. Stamp: "Cash Book ka rule ✅". | The rule |
| 38–41 s (end card) | "Ab aap batao 👇 Cash bank mein jama kiya 🏦 → **Dr.** ya **Cr.**? Comment karo 💬" | (silence) |

**Loop point:** the end card asks a Dr./Cr. question, and the loop restarts on her own question, "Bataiye, Cash hamara kya hai?". A second watch gives the rule that answers the first.

**Vertical framing:**
- This is not a crop of the 16:9 frame. The long video's rule graphic is 1,640 px wide and would be cut off, so the scene was laid out again for 1080×1920.
- Nothing is lost.
- Text sits between y≈180 and y≈1,500. The bottom ~420 px and the right edge are left clear for YouTube's title bar and buttons.

**Hook score:** `hookscore.py` gives 34 (WEAK). As with Ep03, the scorer only recognises English patterns, so every Hinglish line scores 31–36. The English "You keep mixing up Debit and Credit…" scores 42. We kept the Hinglish question because it matches her voice and what students search for.

### Upload sheet (copy this)

```
TITLE
Cash Book mein Debit ya Credit? Ek rule 📒 | Class 11 Accountancy #shorts

DESCRIPTION
Cash hamara Asset hai, isliye:
Cash aaya ⬆️ = Debit side (To ...)
Cash gaya ⬇️ = Credit side (By ...)

Poora Q.1 step by step (Simple Cash Book): <paste Ep02 link>

#Class11Accountancy #CashBook #AccountancyInHindi

RELATED VIDEO (Shorts editor → "Related video")
Simple Cash Book Kaise Banate Hain? Q.1 Solved | Class 11 Accountancy

PINNED COMMENT
Cash bank mein jama kiya: Dr. ya Cr.? Apna answer neeche likho 👇
Poora question solved yahan hai: <paste Ep02 link>

SETTINGS
Audience: No, it's not made for kids · Altered/synthetic content: No (her real voice)
Category: Education · Language: Hindi
```

**When to post:**
- After Ep02 is public, because the Related-video link needs it.
- 1–2 days after Ep02, around 6 PM IST.
- Short #2 (the "Paid into Bank" answer) goes 1–2 days after this one.

**Instagram Reel:**
- Use the same file.
- Caption: the description text above, with "Poora video: link in bio" instead of the link.
- Use her original audio; don't add music.
- Try it first as a Trial Reel.

---

**Ship it, or change it?**
