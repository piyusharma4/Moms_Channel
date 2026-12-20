# Ma'am ke liye: Video ke end ki lines 🎙️

(This page can be sent to Mummy on WhatsApp as it is.)

Ma'am, ye chhoti-chhoti lines hain jo har video ke end mein lagengi. Har line **ek baar record karni hai**, phir hum inko har video mein jod denge.

## Kaise record karna hai

- **Wahi phone, wahi kamra, wahi doori** (ek baalisht) jaise lessons record karti ho, taaki awaaz same lage.
- **Har line 2 baar** boliye. Har line ke beech **2-3 second chup** rahiye.
- Line ka **number bolne ki zaroorat nahi**. Bas upar se neeche, isi order mein.
- **Aaram se, muskurate hue**, jaise class khatam karte waqt bachchon se baat karti ho. Jaldi nahi, zor se nahi.
- Shabd thode badal jaayein toh koi baat nahi. Apne tarike se boliye, matlab wahi rahe.
- Poori recording ek hi file mein bhej dijiye. Naam: `Outro lines`

---

## A. Class khatam (har video mein ek)

1. Toh bachchon, aaj ke liye itna hi.
2. Bas, aaj ka topic yahin poora hua.

## B. Practice aur doubt (comment ke liye)

3. Ek practice question comment mein diya hai. Apna answer wahin likhiye, main dekhungi.
4. Koi bhi doubt ho, toh comment mein likhiye. Main jawab dungi.

## C. Aage kya dekhein (end screen ke saath)

5. Agla part screen par hai. Wahan milte hain.
6. Is chapter ke saare parts playlist mein hain. Revision ke liye wahi dekhiye.
7. Iske baad yeh video dekhiye. Agla step wahan samjhaaya hai.

## D. Subscribe (fayda bata kar, request nahi)

8. Agar yeh tareeka samajh aaya, toh channel subscribe kar lijiye. Agla chapter bhi isi tarah aasaan karenge.
9. Aise hi ek-ek chapter aasaan karne ke liye, channel subscribe kar lijiye.

## E. Like aur Share

10. Video kaam ki lagi ho, toh like kar dijiye. Isse yeh aur bachchon tak pahunchti hai.
11. Aapka koi dost is topic mein confuse hota hai? Yeh video usko bhej dijiye.
12. Exam se pehle revision ke liye, yeh video apne class group mein share kar dijiye.

## F. Aakhri line

13. Padhte rahiye, likhte rahiye. Milte hain agli video mein.
14. All the best, bachchon.

## G. Shorts ke liye (sirf ek line)

15. Poora chapter channel par hai.

---

*Bas itna hi, Ma'am. Ek baar record kar lijiye. Har video mein inhi lines ka mix lagega, aapko dobara bolne ki zaroorat nahi.* 🙏

---

## For us: how the lines get stitched (not for Ma'am)

**Where:** over the 16 s end card, starting right after her own "thank you" in the lesson. The total is about 10–13 s, so it ends before the video does.
- The end-screen tiles (playlist / next video + Subscribe) show at the same time.
- C-lines say "screen par", so they must match the tile that's really there.
- No music under her voice. An optional quiet Audio Library bed may play only after she stops.

**Standard mixes.** One line from each group at most, never every group.

| Video | Lines (≈ length) |
|---|---|
| Series part (next part exists) | 1 + 3 + 5 + 9 (≈ 12 s) |
| Last part of a chapter / compilation | 2 + 3 + 6 + 8 (≈ 13 s) |
| Standalone video | 1 + 4 + 7 + 13 (≈ 11 s) |
| Exam season (Feb–Mar), any video | 1 + 3 + 12 + 14 (≈ 11 s) |
| Shorts | 15 only, after the payoff, or nothing. Shorts loop, so an outro can hurt replays. Use 15 only where the Short points to a long video. |

Rotate between 1/2, 8/9, 10/11 and 13/14 so repeat viewers don't hear the same outro every time.

**Why these lines** (from our analytics and the 19 Dec review):
- **Comments (B) come first.** The pinned practice question is how this channel teaches, and comments are an engagement signal. "Main dekhungi" is true, so it builds trust.
- **The next video (C) comes before subscribe (D).** A viewer who keeps watching is worth more than a subscribe click. Part 1 is our best video for gaining subscribers, so a series viewer often subscribes anyway.
- **Subscribe gives a reason** ("agla chapter bhi aasaan karenge"). It is never "please" or "bell icon dabana mat bhoolna". This audience is students; a teacher's tone works, a YouTuber's plea doesn't.
- **Share has a real use:** a confused friend, or a class group before exams. This is how study videos actually spread in India.
- **There's no "like, share, subscribe" rapid list.** It is the most-skipped part of any video, and it sounds desperate.
- **Nothing promises marks or results.** That follows the channel's voice rules.

**Processing:**
1. Cut each take, keeping the cleaner one.
2. Clean the audio and level it to −14 LUFS, the same as the lessons.
3. Save each line as `branding/outro/NN.wav`.
4. Each episode's `gen_scenes.py` names its mix. The audio is appended after the lesson's last word, and the end card stays 16 s, or is extended if the mix runs longer.
