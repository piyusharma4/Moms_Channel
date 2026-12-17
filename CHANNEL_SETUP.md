# Channel Setup Playbook — "Ma'am ki Copy"

This is the plan for creating the channel this weekend. It covers what to name it, how to set it up, and how to title, describe and thumbnail every video. Sources are listed at the bottom. Where research disagrees, the conflict is noted and the choice explained.

> Research date: December 2026. YouTube changes things often, so trust YouTube Studio over this file when they differ.

---

## 0. Weekend checklist (do these in order)

1. [ ] **Claim the handle `@MaamKiCopy` first** (and the Instagram username `maamkicopy`). Handles are first come, first served.
2. [ ] **Create the channel as a Brand Account**, not as your personal name. In YouTube, go to *Settings → Add or manage your channel(s) → Create a channel*. This gives the channel its own name, and you can later add managers (you, your mom, an editor) without sharing a password.
3. [ ] **Verify with a phone number** at youtube.com/verify. This unlocks custom thumbnails, videos longer than 15 minutes, and pinned comments/links.
4. [ ] **Upload the profile picture** (`branding/UPLOAD_profile_800x800.png`, 800×800) and the **banner** (`branding/UPLOAD_banner_2560x1440.png`, 2560×1440).
5. [ ] **Paste the description** from section 4, add the channel keywords from section 5, and add contact links.
6. [ ] **Set upload defaults** (section 6) once, so every upload inherits them.
7. [ ] **Create playlists** (section 7) before uploading, so each video goes into one on day 1.
8. [ ] **Upload Ep02 as the first video** (Ep01 is shelved because of its voice quality). Follow `episodes/ep02/youtube_metadata.md` step by step.
9. [ ] **Set the channel trailer** (Ep02 for now) and a **watermark** (the profile logo, shown "at end of video" or "entire video").
10. [x] Ep01 and Ep02 are re-rendered with the "Ma'am ki Copy ✏️" brand mark (done 16 Dec).

---

## 1. Channel name

### Decision: **Ma'am ki Copy** ✏️ — handle `@MaamKiCopy`

*Decided 16 Dec 2026.* The earlier picks were dropped. "Ma'am ki Class" is taken. "Ma'am ki Diary" (`@Maamkidiary`) belongs to a teacher-vlog channel, and search confuses it with dozens of "Maa ki Diary" channels.

Why "Ma'am ki Copy" works:

| Criterion | Why it fits |
|---|---|
| **Free** | The handle `@MaamKiCopy` had no channel, and a YouTube channel search for "maam ki copy" in India showed no teacher or education channel with this name. The nearest names are unrelated personal channels ("Kriss ki copy", "Ansari ki copy"). |
| **Pure Indian-school feeling** | "Copy" is what every Indian student calls their notebook. "Ma'am ki copy" is *the* notebook everyone wants to borrow before the exam: neat, complete, correct. That's exactly what each video is: her solved, neat copy of the question. |
| **Not boxed in** | Works for Accounts, BST, Eco, Maths and the life-advice series alike. |
| **Fits the brand we already have** | Notebook-paper visuals, handwritten font, red teacher's ✓. Nothing needs redesigning. |
| **Easy to say in a WhatsApp group** | "Ma'am ki Copy pe dekh, Q.1 ka poora solution hai." |
| **Keywords go elsewhere** | Research is consistent: the **channel name is a weak SEO lever**. Video titles and descriptions do the ranking, so subject keywords go in the banner, description and channel keywords. |

**Taglines that build on the name** (use on the banner, Shorts and pinned comments): *"Topper wali copy, ab sabke paas."* / *"Copy kholo, saath mein solve karo."*

**Note:** "copy" can also mean copy-paste. That's harmless here, because the notebook meaning is the first one any Indian student thinks of. Just never use "copy" to mean *copying answers*: the channel is about understanding.

"Ma'am ki Diary" stays as the name of the **life-advice series/playlist** inside the channel.

### Names that were checked and are taken or crowded (avoid)
- **"Ma'am ki Class"** is **taken** by an existing channel. It was the working name in the first renders; both videos now say "Ma'am ki Copy".
- **"Ma'am ki Diary"**: the handle `@Maamkidiary` is taken by a teacher-vlog channel, and search confuses the name with "Maa ki Diary".
- "Seedha Hisaab" and "HisaabKitaab" are taken many times.

### Other names considered (handles had no channel on 16 Dec 2026)
| Name | Handle | Note |
|---|---|---|
| **Lal Pen Wali Ma'am** | `@LalPenWaliMaam` | Same idea in Hindi; warmer, but longer and "X wali Ma'am" is a crowded pattern |
| **Red Pen Ma'am** | `@RedPenMaam` | Strong "teacher" signal, but English and less warm |
| **Ledger Wali Ma'am** | `@LedgerWaliMaam` | Keyword-rich, but accounts-only |
| **Ma'am Ka Register** | `@MaamKaRegister` | Search results for it are full of "SEBI registered" finance channels |
| **Ma'am ki Notebook** | `@MaamKiNotebook` | Safe, but plain |

### Handle rules
Handles are 3–30 characters: letters, numbers, `.`, `_` and `-`. Keep it identical to the name: `@MaamKiCopy`. If it gets taken before you claim it, the fallbacks are `@MaamKiCopy.Official` and `@MaamKiCopyClasses`. **Claim the matching Instagram username (`maamkicopy`) the same day**, even if Reels start later.

---

## 2. Profile picture (logo)

- **File:** `branding/UPLOAD_profile_800x800.png` (800×800). Re-render with `node branding/render_brand.js "Name"`.
- **Design (since Dec 2026):** Ma'am's 3D cartoon avatar (red bindi, glasses, gold jhumkas, saree), full bleed on a soft blue background. Source files: `branding/avatar_square_800.png` (square, for upload) and `branding/avatar_round_800.png` (circle with transparent corners). They were cropped from a phone screenshot, so replace them with the original image file when it's available; it will be sharper.
- **Where it appears:** the profile picture, the badge on the banner, and the top-right corner of every video (`pipeline/engine/brand/avatar.png`, drawn next to the channel name). The video watermark should be this same image.
- The earlier "M + red ✓" monogram can still be rendered with `node branding/render_brand.js --no-avatar`.

## 3. Banner

- **File:** `branding/UPLOAD_banner_2560x1440.png` (2560×1440). `preview_phone_view_DO_NOT_UPLOAD.png` shows exactly what phones display. It is only a check image: YouTube rejects it, because banners must be at least 1024×576 and this strip is 1546×423.
- **Safe area:** everything important sits inside the centre **1546×423 px** strip. That is the area visible on every device; TVs show the full image and phones crop hard.
- **What's on it:** the logo, the name, *what you get* ("Accounts • Business Studies • Economics • Maths | Class 11-12") and *why this channel* ("25+ saal ka teaching experience, ab aapke phone par. Hinglish mein, aasaan bhasha mein.").
- Research advice for banners: say **what and who it's for in under 5 seconds**, and don't put an upload schedule on it unless you'll keep to it. A missed "New video every Monday" hurts trust.
- **Optional:** I can rebuild both in Canva (now connected) if you want to tweak them by hand.

---

## 4. Channel description (paste-ready)

The first ~100–150 characters show in search results and on the channel page before "more", so they carry the keywords and the promise. The full text is about 1,000 characters.

```
Class 11-12 Accountancy, Business Studies, Economics aur Maths — 25+ saal ke teaching experience ke saath, aasaan Hinglish mein. 📒

Namaste bachcho! Main ek school teacher hoon. 25+ saal se classroom mein Commerce aur Maths padha rahi hoon — ab wahi padhai aapke phone par, bilkul class jaisi.

Is channel par aapko milega:
📒 Accountancy — Journal, Ledger, Cash Book, Trial Balance, Partnership, Company Accounts — step-by-step solved questions
📊 Economics & Business Studies — concepts simple bhasha mein, real-life examples ke saath
➗ Maths — Class 11-12 ke tricky sawaal, aasaan tareeke se
🎯 Board exam ke important questions, marking tips aur common mistakes
💛 "Ma'am ki Diary" — padhai, stress, career aur life par dil se baatein

CBSE aur State Boards, Hindi aur English medium — sabke liye. Har video mein: concept → solved example → Ma'am ka tip.

Notebook saath rakhiye, video pause karke khud solve kariye, aur doubt comment mein likhiye — main padhti hoon. 🙏

Subscribe karein aur bell 🔔 dabayein taaki naya lesson miss na ho.

📩 Business / feedback: <add a channel email here>
```

> Use a **separate email for the channel** (for example a new Gmail), not a personal one, because it becomes public.

## 5. Channel keywords (Studio → Settings → Channel → Basic info)

```
class 11 accountancy, class 12 accountancy, accounts in hindi, accountancy hinglish, cash book, journal entry, ledger, partnership class 12, business studies class 12, economics class 12, class 11 maths, cbse commerce, board exam 2027, commerce classes, accounts by maam, maam ki copy
```

Channel keywords are a minor signal, but they're free and help YouTube classify a brand-new channel faster.

---

## 6. Settings checklist (one-time)

**Studio → Settings → Upload defaults**
- **Category:** Education
- **Video language:** Hindi. The search audience is Hindi/Hinglish; this also routes auto-captions correctly.
- **Title/description language:** Hindi
- **License:** Standard YouTube License
- **Comments:** On. Set *Hold potentially inappropriate comments for review*.
- **Audience:** **No, it's not made for kids.** The audience is 15–18 and older. Marking a video "made for kids" disables comments, notifications and end-screen features.
- **Description template:** paste the footer from section 9 so every upload starts with it.

**Studio → Settings → Channel → Advanced**
- **Country:** India. This matters for local discovery and payments later.

**Studio → Customization**
- **Layout:** set the trailer (Ep02) for non-subscribers, a featured video for returning viewers, and featured sections: playlists in order (Class 11 Accounts, Class 12 Accounts, …).
- **Branding:** profile picture, banner, watermark.
- **Basic info:** name, handle, description, links (Instagram later), contact email.

**Per-video habits (every upload)**
- Upload `captions.srt`. Real captions beat auto-captions for Hinglish and help search.
- Add **chapters** (timestamps starting at `00:00`, at least 3 of them, each at least 10 s long). They're already in each `youtube_metadata.md`.
- **End screen:** "Best for viewer" video, plus the playlist, plus subscribe. Ask for it out loud in the last 15 s ("agla sawaal is video mein hai 👉").
- **Pinned comment:** a question that invites answers ("Q.2 khud try karo — total kitna aaya? Comment karo 👇").
- **Altered/synthetic content disclosure:** **No.** This is her real voice, and the diagrams are animated graphics; the disclosure is only for *realistic* AI-generated people, events or places. If we ever use an AI-generated voice, answer **Yes**.

---

## 7. Content strategy

### What the research says works for education channels in 2026
- **Search-driven content compounds.** "Cash book class 11"-type videos keep getting views for years. The top video in this exact topic has about 1.1M views (Rajat Arora). Students search **chapter + question type**, so we title for that.
- **Series beat one-offs.** Playlists in textbook order raise session watch time, and YouTube rewards a viewer watching three of our videos in a row far more than three strangers watching one each.
- **Satisfaction beats clickbait.** YouTube now weighs viewer surveys ("Was this video worth your time?") and long-term return visits, not just CTR. An honest title that delivers wins over time.
- **Every new video gets a small test audience first.** It's normal for videos to start slowly; good retention unlocks wider distribution later, even weeks after upload.
- **Subscriber count is a weak signal now.** Don't obsess over it early; watch *average view duration*, *returning viewers* and *search traffic*.

### What doesn't work (avoid)
- **Mass-produced or templated uploads.** YouTube's July 2025 "inauthentic content" update demonetizes repetitive, low-effort videos, especially AI-voiced ones with minimal variation. Our defence is built in: her **real voice**, real teaching, a unique solution per question, and her approval on every video. Never batch-generate.
- **Clickbait that the video doesn't pay off.** It raises CTR but hurts satisfaction and retention, so YouTube stops recommending.
- **Re-uploading other people's material:** textbook scans as the whole video, or other teachers' clips. Use the *question* as a reference only, then solve it in our own visuals.
- **Long intros.** Get to the question within 15–20 s; Ep02 already does this.

### Priority: Class 12 board season (now → March 2027)
CBSE Class 12 boards run about **16 Feb – 9 Apr 2027**. Search interest in Class 12 Accountancy peaks December–March. Plan:
- **Now to February:** Class 12 Accounts, the board-important chapters (Partnership, Goodwill, Admission/Retirement, Shares, Debentures, Ratio Analysis, Cash Flow), plus "important questions" and "common mistakes" videos.
- **Keep a Class 11 series going in parallel** (Ep01–02 are Class 11). It's evergreen and the new session starts in April.
- **March–April:** short "last-minute revision" videos and Shorts (section 12).

### Cadence
**2 long videos per week** that she can sustain, plus Shorts later. Consistency beats volume, and YouTube's guidance is that quality and satisfaction matter more than frequency. Recording 3 and publishing 2 gives a buffer for sick days.

### Content pillars and playlists to create
| Playlist | Example videos |
|---|---|
| **Class 11 Accountancy (in order)** | Ep01 Intro, Ep02 Simple Cash Book Q.1, Journal entries, Ledger, Trial Balance, BRS, Depreciation |
| **Class 12 Accountancy (Board 2027)** | Partnership basics, Goodwill, Admission, Retirement, Shares, Debentures, Ratios, Cash Flow |
| **Board Exam 2027 — Important Questions** | "5 questions jo har saal aate hain", "Common mistakes jo marks katwate hain" |
| **Economics / Business Studies** | Demand & Supply, Principles of Management, … |
| **Ma'am ki Diary 💛** | "Board exam ka darr kaise kam karein", "Commerce lene ka sahi reason", "Accounts mein kamzor ho? Yeh karo" |

---

## 8. Video titles

### The formula (from the top-ranking competitors for these exact searches)
```
<Exact search phrase> <hook / promise> | <Q / part> | Class XX <Subject>
```
- **Put the search phrase first.** Mobile truncates titles at about 40–60 characters, so the first words must be what the student typed.
- **Hinglish question form works:** "Kaise Banate Hain?" or "Kaise Calculate Karein?" match how students search.
- **One promise:** "Easy Trick", "Step by Step", "Sirf 10 Minute Mein", "Board Important". Pick one, not three.
- **Length:** studies conflict. Some find 50–60 characters best, others find longer titles fine. Our rule: **keep the important part in the first 50 characters, total ≤ 70.**
- **One emoji at most**, and never in the first word.
- **Test & Compare:** YouTube lets you A/B test up to 3 titles and thumbnails per video. It picks the winner by *watch time*, not clicks, and needs desktop Studio with advanced features. Use it on every video once the channel is verified.

### Ready-to-use titles
| Video | Title |
|---|---|
| Ep01 | Accountancy Kya Hai? Basics Ekdum Shuru Se 📒 \| Class 11 Accountancy Chapter 1 |
| Ep02 | Simple Cash Book Kaise Banate Hain? Q.1 Solved \| Class 11 Accountancy (the final title; see `ep02/youtube_metadata.md`) |
| Next | Journal Entry Kaise Karein? Dr/Cr Ka Easy Rule \| Class 11 Accountancy |
| Next | Ledger Posting Step by Step \| Journal se Ledger \| Class 11 Accounts |
| Next | Goodwill Kaise Calculate Karein? Super Profit Method \| Class 12 Accountancy |
| Next | Sacrificing Ratio vs Gaining Ratio — Ek Trick Se Yaad Karo \| Class 12 Accounts |
| Next | Issue of Shares Journal Entries \| Board 2027 Important \| Class 12 Accountancy |
| Next | Cash Flow Statement Kaise Banayein? Easy Format \| Class 12 Accounts |
| Next | Accounts Mein 5 Galtiyan Jo Board Mein Marks Kaatti Hain \| Class 12 |
| Diary | Board Exam Ka Darr? Ek Teacher Ki Sachchi Salah 💛 \| Ma'am ki Diary |

---

## 9. Video description template

YouTube treats the description as a **context signal**: it helps classify the video and appear in Google search. The first 2 lines show above the fold, so they repeat the search phrase naturally. Aim for **150–300 words**.

```
<Search phrase> — <one-line promise>. <Class/board line>.
Is video mein Ma'am step by step <what> samjhaengi, ek solved question ke saath.

📌 Is video mein:
00:00 <chapter>
00:22 <chapter>
...

✅ Answer check: <final answer / balance> — aapka bhi yahi aaya? Comment karo!
📝 Practice: <next question> khud try karo, solution agle video mein.

▶️ Poori playlist (order mein): <playlist link>
▶️ Pichhla video: <link>  |  Agla video: <link>

──────────
Ma'am ki Copy — Class 11-12 Accountancy, Business Studies, Economics & Maths, aasaan Hinglish mein. 25+ saal ka teaching experience, ab aapke phone par.
Subscribe 🔔 | Doubts comment mein likhiye.

#Class11Accountancy #CashBook #Accountancy
```
- **Hashtags:** 2–3. The first 3 show above the title. Don't overdo it: YouTube ignores *all* hashtags on a video that has more than 60.
- **No keyword stuffing** or tag lists in the description; that counts as spam under YouTube policy.
- Use **tags** (the separate field) for spelling variants: "cash book", "cashbook", "cash book class 11 in hindi", "simple cash book".

---

## 10. Thumbnails

Rules that keep showing up in the research for faceless education channels:
- **3–4 words maximum**, huge and readable on a phone. Don't repeat the title; *complement* it ("Q.1 SOLVED ✓" next to a title that names the topic).
- **One focal object:** the cash book table, a big "Dr | Cr", the formula.
- **High contrast:** dark text on light paper, plus one accent colour (our red). Keep the same style on every video so the channel is recognisable in a grid.
- **Keep the bottom-right corner empty**, because the video length badge covers it.
- **Show the class/chapter tag** ("CLASS 11") in a corner pill, since students filter by class.
- No misleading arrows or shocked faces; they don't fit the brand and hurt satisfaction.
- Use **Test & Compare** with 2–3 variants. The current `thumbnail.jpg` files follow these rules and get the same notebook style.

---

## 11. Monetization timeline (realistic)

- **Fan funding / Super Thanks / memberships** (expanded YPP) need **500 subscribers + 3 public uploads in 90 days + 3,000 watch hours in 12 months** (or 3M Shorts views in 90 days).
- **Ad revenue** today needs **1,000 subscribers + 4,000 watch hours** (or 10M Shorts views in 90 days).
  - ⚠️ A **reported** change from **February 2027** raises the watch-hour bar to **8,000** for new applicants, and existing partners are reportedly unaffected. **Confirm in YouTube Studio → Earn**; this comes from news reports, not a YouTube help page.
- India education RPM is low per view (roughly ₹20–80 per 1,000 views, varying a lot). The real value of the channel is **reach and purpose for Mom**. Later income can come from notes PDFs, memberships or live doubt sessions, not just ads.
- Applying earlier is better: long-form watch hours from board season count toward the 12-month window.

---

## 12. Later: Shorts (YouTube) and Reels (Instagram)

**Why bother:** Shorts earn little directly (RPM is roughly 3–14% of long-form), but education channels that **mix Shorts with long-form grew about 31–41% faster** in 2025–26 studies. Their job is **discovery**, sending viewers to the long videos.

**Format (from our existing videos, little extra work):**
- **20–45 s vertical clips** cut from each long video: one trick, one rule, or one common mistake. Example: "Dr. = Cash aaya, Cr. = Cash gaya ✅".
- **Hook in the first second:** text on screen plus her voice saying the punchline.
- **Link each Short to its long video** using the "Related video" field, and pin a comment pointing to it.
- 3–5 Shorts per long video, spaced over the week.

**Instagram Reels (rules changed in 2026):**
- Since **30 April 2026**, accounts that post **mostly non-original/reposted content lose recommendations**, and **watermarked cross-posts (e.g. with a YouTube or other app logo) are suppressed.** Export a **clean, watermark-free** file for Instagram; I'll render a separate version.
- **Original audio is favoured.** Her voice is the asset; avoid trending songs over her teaching.
- Use **Trial Reels** (shown to non-followers first) to test hooks without hurting the main grid.
- Bio link → YouTube channel; story-share each new long video.

---

## 13. What to watch weekly (Studio → Analytics)

| Metric | Healthy early target | If low |
|---|---|---|
| **Average % viewed** | ≥ 40% on a 6–10 min video | Tighten the intro, add visuals at drop-off points (the retention graph shows exactly where) |
| **CTR (impressions click-through)** | 4–8% | Test & Compare a new thumbnail and title |
| **Traffic source: YouTube search** | Growing week over week | Titles aren't matching how students search; rewrite with the exact phrase |
| **Returning viewers** | Rising | Playlists and end screens aren't pulling viewers to the next video |
| **Comments with doubts** | Any! | Reply to every one in the first 48 h; each doubt is a future video idea |

---

## Sources

**YouTube official**
- [YouTube channel monetization policies (YPP)](https://support.google.com/youtube/answer/1311392)
- [Overview of the expanded YouTube Partner Program](https://support.google.com/youtube/answer/13429240)
- [A/B test titles & thumbnails (Test & Compare)](https://support.google.com/youtube/answer/16391400)
- [Disclosing use of GenAI / altered content](https://support.google.com/youtube/answer/14328491)
- [Understanding "How this content was made" disclosures](https://support.google.com/youtube/answer/15447836)
- [YouTube blog: disclosing AI-generated content](https://blog.youtube/news-and-events/disclosing-ai-generated-content)

**Policy and news**
- [Tubefilter: YouTube inauthentic-content monetization update](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/)
- [TechCrunch: YouTube clarifies policies around AI slop](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)
- [Tubefilter: Test & Compare for titles and thumbnails](https://www.tubefilter.com/2025/07/16/youtube-feature-test-and-compare-titles-thumbnails/)
- [Search Engine Journal: title A/B testing rolls out globally](https://www.searchenginejournal.com/youtube-title-a-b-testing-rolls-out-globally-to-creators/562571/)
- [IndianTelevision: YouTube raises YPP bar, new Shorts revenue rules](https://indiantelevision.com/iworld/youtube-raises-ypp-bar-as-shorts-creators-face-new-revenue-rules/)
- [Viibeo: faceless channels and the inauthentic-content policy](https://www.viibeo.com/blog/faceless-youtube-inauthentic-content-policy-2026)

**Algorithm, titles, descriptions, thumbnails**
- [Shopify: how the YouTube algorithm works](https://www.shopify.com/blog/youtube-algorithm)
- [Weaveaura: YouTube distribution signals 2026](https://www.weaveaura.studio/insights/youtube-distribution-signals-2026)
- [YTGrowth: title length](https://ytgrowth.io/blog/youtube-title-length) · [YTZolo: title length best practices 2026](https://ytzolo.com/blog/youtube-title-length-best-practices-2026/)
- [Wavevision: high-CTR titles without clickbait](https://www.wavevision.io/blog/how-to-write-youtube-titles-that-get-a-high-ctr-without-clickbait)
- [vidIQ: YouTube video descriptions](https://www.vidiq.com/blog/post/youtube-video-descriptions) · [Search Engine Land: video descriptions guide](https://searchengineland.com/guide/youtube-video-descriptions)
- [YouMind: thumbnails for faceless and educational channels](https://youmind.com/blog/youtube-thumbnail-ideas-and-examples-for-faceless-and-educational-channels)
- [Toptal: thumbnail A/B testing](https://www.toptal.com/creator/post/youtube-thumbnail-ab-testing)
- [Social Media Examiner: playlists for views and retention](https://www.socialmediaexaminer.com/boosting-your-youtube-views-and-retention-with-playlists/)
- [TubeBuddy: choosing a channel name](https://www.tubebuddy.com/blog/youtube-channel-name/)
- [Shopify: YouTube banner size](https://www.shopify.com/ie/blog/youtube-banner-size)

**Shorts and Instagram**
- [YTGrowth: Shorts vs long-form](https://ytgrowth.io/blog/shorts-vs-long-form) · [Alan Spicer: using Shorts to grow long-form](https://alanspicer.com/youtube-shorts-to-grow-long-form-channel/)
- [Fluxnote: Shorts RPM in the education niche](https://fluxnote.io/guides/youtube-shorts-rpm-education-niche)
- [iShort: Instagram Reels original-content rules](https://ishort.pro/instagram-reels-original-content-rules.html) · [SocialPilot: Reels algorithm](https://www.socialpilot.co/blog/instagram-reels-algorithm)

**India / exam / earnings**
- [PW: CBSE Class 12 Commerce date sheet 2027](https://www.pw.live/commerce/exams/cbse-class-12-commerce-date-sheet-2027)
- [Careers360: CBSE 2027 Class 12 date sheet](https://news.careers360.com/cbse-board-exam-2027-class-12-date-sheet-out-cbse-gov-in-timetable-schedule-subject-wise)
- [Fluxnote: YouTube RPM India education niche 2026](https://fluxnote.io/guides/youtube-rpm-india-education-niche-2026) · [Upgrowth: YouTube CPM India 2026](https://upgrowth.in/youtube-cpm-india-guide-2026/)

**Competitor and name research:** NexLev YouTube search, December 2026. Top "cash book class 11" results: Rajat Arora (1.1M views), Next Toppers one-shot (1.1M), Mann Ki Accountancy (257K), PW Commerce Wallah, CA Parag Gupta, Accounts Funda.
