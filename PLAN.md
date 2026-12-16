# Mom's faceless teaching channel: strategy and plan

*Written 14 Dec 2026. Living document: we update it as real data comes in.*

## 1. Bottom line

**Voice-only works.** I built a pipeline that takes a Hinglish voice recording and produces a 1080p
animated "teacher's notebook" video: categories appear as she names them, rules write themselves in,
the journal entry is filled out line by line, captions run underneath. The demo is in
`samples/golden-rules/demo_golden_rules.mp4`. It uses a stand-in synthetic Hindi voice because we
don't have her recording yet. Her real voice will be warmer than this.

What decides quality is **how she explains**, not the tools. A recording that has a hook, one real-life
example, slow clear numbers and a closing trick becomes a great video. A rambling recording becomes a
mediocre one. That's why there's a separate one-page guide for her: `RECORDING_GUIDE.md`.

The sketchpad is a good **phase-2** buy, not a blocker. It helps most for long numericals (ledgers,
balance sheets) where her own handwriting is the visual. For concepts, tricks and stories, voice alone
is enough.

## 2. Why this can work (and where the gap is)

**The space is crowded with big players, all doing the same thing.** Rajat Arora, Sunil Panda,
CA Parag Gupta, PW Commerce and Next Toppers dominate Class 11–12 commerce, mostly with long one-shot
lectures (30 min to 2+ hours) by a presenter on camera.

**What's working that they don't do well:**
- **Short, visual, animated explainers in Hindi.** HinExp's 21-minute 2D-animated "Indian Economy Simplified"
  got ~2.4 lakh views in 6 months, and Sharad Academy's animated Class 12 economics chapter got ~66k in
  4 months. Most "animation" channels in this space are low quality and get a few hundred views, so the bar is beatable.
- **Concept-to-real-life Shorts.** Titles like "Why Blinkit charges ₹5 handling fee (price inelasticity
  explained)" and "Why Indian weddings add ₹5 lakh crore to GDP" turn syllabus into something students share.
- **Exam-anxiety and guidance content** is huge, but most of it is loud "motivation". A calm, experienced
  teacher's voice ("Ghabrana nahi") is rare.

**Her USP:** 25 years of watching where students get stuck, in a warm Hinglish voice, with no face, no
shouting, no clickbait energy. Think "the teacher everyone wishes they had at tuition".
The visuals carry clarity; her voice carries trust.

**YouTube policy works in our favour.** YouTube's July 2026 clarification demonetises "inauthentic"
content: mass-produced, repetitive videos, and AI personas talking about sensitive topics. A real
teacher's real voice with original explanations is exactly what they want to reward. **Rule for us:
never clone her voice with AI, and never mass-produce.** AI does the editing; she does the teaching.

## 3. Timing: we're entering peak season

CBSE Class 12 boards run **16 Feb – 9 Apr 2027** (Accountancy reportedly 23 Feb; confirm on cbse.gov.in).
Search demand for "important questions", "revision", "how to score in accounts" peaks from now to March.

| Window | What students search | What we post |
|---|---|---|
| Dec–Mar (now) | important questions, PYQ, revision, tricks, exam fear | Board-question solves, 1-min tricks, "kal paper hai" calm-down videos |
| Apr–Jun | results, stream choice, CUET, "commerce after 10th/12th" | Ma'am ki Diary, career guidance |
| Jul–Nov | new session: Class 11 basics, chapter concepts | Evergreen concept series (these keep earning views for years) |

Let's not try to win the board season with volume (we can't, the big channels go live daily). We use it
to **test formats cheaply** and learn which of her topics land.

## 4. Content pillars

One channel to start. Splitting her into several channels splits an audience we don't have yet.
Playlists do the separation instead. Spin-offs come later, when a pillar clearly takes off.

| Pillar | Format | Length | Why |
|---|---|---|---|
| **A. Concept in 5 minutes** | Long video | 5–10 min | Searchable for years; builds watch hours |
| **B. Board question, solved** | Long video + Short | 4–8 min | High search intent in Dec–Mar; "90% students make this mistake" hooks |
| **C. 1-minute trick / real-life example** | Shorts (9:16) | 30–60 s | Discovery engine; cheap to make; cut from A and B |
| **D. Ma'am ki Diary** | Long video + Short | 3–6 min | Stories from tuition, exam fear, parent pressure, stream choice. Builds emotional loyalty, which no topper channel has |

Subjects, in order: **Accountancy** (most visual: entries, ledgers, ratios), **Economics** (graphs,
real-life examples), **Business Studies** (theory: works best as stories and memory tricks), **Maths** later.

**Pillar D guardrails:** no student names or identifying details. Use generic advice, not clinical
advice. When a video touches on stress or self-harm, put India's Tele-MANAS helpline (14416) on screen.

## 5. Channel identity

- **Name ideas** (check availability on YouTube and Instagram before deciding): *Ma'am ki Class*,
  *Accounts Wali Ma'am*, *Commerce with Ma'am*, *Ma'am ki Copy*. **Chosen: Ma'am ki Copy (`@MaamKiCopy`)**; see CHANNEL_SETUP.md.
- **Visual identity:** the cream ruled-notebook page with the red margin line, a teacher's red pen, and rubber
  stamps. Every Indian student recognises it instantly. It's already built into the engine.
- **Privacy:** a separate Google account for the channel, no face, no full name, no school name.
  "Ma'am" is enough.

## 6. Weekly workflow

```
Mom: records 2–3 voice notes a week (5–8 min each) → WhatsApp / Drive
 ↓
Claude: transcribe → fix the Hinglish → plan scenes → render long video + Short(s)
        → title, description, chapters, tags, captions (.srt), thumbnail
 ↓
You: 20–30 min review → send to Mom for a quick ✅ (she checks the subject is right)
 ↓
You: upload and schedule (or Claude via the YouTube API once we set it up)
 ↓
Claude: weekly analytics review → what to record next week
```

**Target cadence:** 2 long videos + 4–6 Shorts a week. Consistency beats volume: 2 a week for 6 months
beats 10 a week for 3 weeks. It also has to stay fun for her. That's the actual goal.

## 7. SEO and packaging (every upload)

- **Title pattern:** the problem in Hinglish plus the exact search term in English.
  *"Debit-Credit Kabhi Confuse Nahi Hoga | Golden Rules of Accounting Trick | Class 11 Accountancy"*
- **Thumbnail:** the notebook look, 3–4 huge words, one emoji or arrow, high contrast.
  The same visual family across every video, so it's recognisable in the feed.
- **Description:** two lines of Hinglish summary, chapter timestamps, keywords in both English and Devanagari
  (students search both: "golden rules", "लेखांकन के नियम"), playlist link.
- **Captions:** upload our corrected `.srt`. YouTube's auto-captions are poor for Hinglish, and good captions
  are indexed text.
- **Pinned comment** with a question ("Kaunsa topic next?"). Comments feed next week's topics.
- **Playlists** per subject and class, plus "Board Exam 2027 Revision".

## 8. Tools and budget

The core pipeline runs free in this Claude session. Spend money only where it moves quality.

| Item | Cost (approx.) | When | Verdict |
|---|---|---|---|
| Clip-on lavalier mic for her phone | ₹1,000–2,000 one-time | **Now** | Biggest quality-per-rupee upgrade |
| Better Hinglish speech-to-text (Sarvam Saaras / ElevenLabs Scribe) | a few hundred ₹/month | After first real recording | Test both on her voice against free Whisper; keep the winner |
| Keyword / trend tool (vidIQ, or a NexLev paid plan; the free plan blocks its idea engine) | ~₹1,000–2,500/month | Month 2 | Useful once we have data to compare against |
| Writing pad / tablet for her | ₹3,000–8,000 one-time | Phase 2 | For long numericals; her handwriting on screen |
| AI video / avatar generators (Higgsfield, HeyGen, etc.) | ₹2,000+/month | **Skip for now** | Generic AI b-roll hurts teaching clarity and invites the "inauthentic" label. Maybe later for thumbnails or intros |
| AI voice cloning | — | **Never** | Policy risk, and it would remove the whole point |

## 9. Money: realistic expectations

- **YouTube Partner Program:** 1,000 subscribers plus 4,000 watch hours in 12 months (or 10M Shorts views
  in 90 days). For a new education channel, expect **4–9 months** at 2 videos a week, if the videos are good.
- **Ad revenue (estimates; blogs disagree):** Hindi education long-form is roughly ₹40–120 per 1,000
  views; Shorts pay only a few rupees per 1,000. So **ads alone are small money**: 1 lakh long-form views
  a month ≈ ₹4,000–12,000.
- **The real income later** comes from trust: paid PDF notes or formula sheets, channel memberships,
  small paid doubt sessions or live revision classes, and eventually a course. With 25 years of teaching,
  this is her natural extension. Don't plan to touch this until ~10k subscribers.

Your stated main goal is purpose and engagement for her. On that measure, the channel succeeds from video #1:
comments like "Ma'am aapne itna easy kar diya" are the reward she'll feel.

## 10. 90-day plan

**Week 1 (this week)**
- [ ] Pick the channel name; create a separate Google account plus YouTube channel; reserve the Instagram handle
- [ ] Order a clip-on mic
- [ ] Send her `RECORDING_GUIDE.md`; ask for **3 test recordings**: one concept (Golden Rules), one board
      question, one Ma'am-ki-Diary story
- [ ] Share the recordings here → I turn them into 3 videos plus Shorts, and test transcription quality

**Weeks 2–4: pilot**
- [ ] Publish the first 6 long videos plus 12–15 Shorts, focused on Class 12 Accountancy board revision
      (Partnership: goodwill, sacrificing ratio, admission and retirement; ratios; cash flow)
- [ ] Add engine visuals as needed: ledger / T-account, graphs (economics), and a 9:16 Shorts layout
- [ ] Set up the Drive "inbox" folder so recordings flow in without effort

**Weeks 5–8: learn**
- [ ] Weekly analytics review: CTR (aim for > 5%), average view duration (aim for > 40%), which pillar grows subscribers
- [ ] Double down on the winning pillar; drop or rework the weakest one
- [ ] Board-exam-week special: "Kal Accounts ka paper hai: bas ye 10 cheezein" plus a calm-down video

**Weeks 9–12: scale what works**
- [ ] Economics series (graph-heavy; real-life Shorts)
- [ ] April: Ma'am ki Diary career series ("Commerce lein ya nahi?", "12th ke baad kya?")
- [ ] Decide on phase 2: the sketchpad, an English-captioned version for a wider reach, and the first paid product

## 11. Risks and how we handle them

| Risk | Mitigation |
|---|---|
| Transcription errors put wrong words on screen | Claude corrects against the subject; you review; **she approves every video before it's posted** |
| A wrong fact or entry goes out | Same approval step. Her credibility is the brand |
| Low views early → she loses heart | Set expectations now: the first 3 months are practice. Celebrate comments, not view counts. Share every nice comment with her |
| Burnout / it becomes a chore | Cap it at 2–3 recordings a week. If she misses a week, nothing breaks |
| Copyright | Solve NCERT and textbook questions with her own explanation (fine); never reuse others' videos, music or slides |
| Privacy | No face, no full name, separate account, no student details |

## 12. What's built today

- `pipeline/`: transcribe → scenes → render → captions (see `pipeline/README.md`)
- `samples/golden-rules/`: the full worked example: script, stand-in voice, raw Whisper transcript
  (shows the errors we correct), `scenes.json`, `captions.srt`, and the rendered demo video
- `RECORDING_GUIDE.md`: the one-pager for her, in Hinglish

## Sources

- Competitor landscape: [sahildubey.com: best YouTube channels for Class 12 commerce](https://www.sahildubey.com/2026/06/youtube-channels-for-class-12-cbse-commerce-board-exam.html); YouTube search data pulled 14 Dec 2026 via NexLev (HinExp, Sharad Academy, Next Toppers, Sunil Panda, Rajat Arora uploads)
- YouTube policy: [TechCrunch, Jul 2026](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/); [Tubefilter, Jul 2026](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/); [YouTube Help: YPP policies](https://support.google.com/youtube/answer/1311392)
- Board dates: [Careers360: CBSE Class 12 date sheet 2027](https://news.careers360.com/cbse-board-exam-2027-class-12-date-sheet-out-cbse-gov-in-timetable-schedule-subject-wise); [PW: Class 12 Commerce date sheet 2027](https://www.pw.live/commerce/exams/cbse-class-12-commerce-date-sheet-2027)
- 2026 Accountancy paper pattern: [Careers360 paper analysis](https://news.careers360.com/cbse-class-12-accountancy-paper-analysis-board-exam-2026-moderate-overall-competency-based-mcqs-no-journal-entry-questions-subject/amp)
- RPM estimates: [FluxNote: education RPM India 2026](https://fluxnote.io/guides/youtube-rpm-india-education-niche-2026); [vidIQ Hinglish guide](https://vidiq.com/blog/post/Youtube-par-paise-kaise-milte-hain-india-guide); [upGrowth: YouTube CPM India](https://upgrowth.in/youtube-cpm-india-guide-2026/)
- Speech-to-text for Indian languages: [agent-rush comparison 2026](https://agent-rush.com/blog/speech-to-text-indian-languages-comparison-2026); [Sarvam AI](https://en.wikipedia.org/wiki/Sarvam_AI)
