# Rectification of Errors, Part 4: upload sheet

**⚠️ Ma'am's OK first.** Her review questions are in `REVIEW.md`. Upload only when the Video Tracker says **Maam approved = YES** for R4.

Everything to paste into YouTube Studio is in **`upload.txt`**: title, A/B titles, description with chapters, tags, playlist, settings, subtitles, end screen, card, schedule and pinned comment. The `maam-upload` skill reads that same file from Drive, so there's one source of truth.

**Files** (in `episodes/rectification_p4/` and Drive → 01 Ready to Upload → `2026-12-20 Rectification P4`)
| What | File |
|---|---|
| Video (8:10, 1080p, −14 LUFS) | `rectification_p4_FINAL.mp4` (too big for the Drive connector; drop it into the Drive folder by hand) |
| Thumbnail (1280×720) | `thumbnail.jpg` |
| Subtitles (Hindi, 95 lines) | `captions.srt` |

## The short version

- **Title:** `Rectification of Errors Class 11 | Two-Sided Errors Part 4 in Hindi` (67 characters; search phrase first, the same pattern as Parts 1–3)
- **A/B titles (Test & Compare):** a hook title (`Galti ₹15,000, Entry ₹30,000? …`) and a method title (`Suspense A/c 4-Step Trick …`)
- **Chapters:** 00:00 • 00:43 • 00:57 • 02:51 • 04:05 • 06:02 • 07:54 (each ≥ 10 s, first at 00:00, so YouTube shows them)
- **End screen (7:54–8:10):** a **playlist** element plus Subscribe, right half only. This is the last part, so the playlist sends viewers back to Part 1.
- **Card (0:20):** playlist, "Type 1, 2, 3 yahan", while she recaps the earlier types
- **Schedule:** **Sun 20 Dec 2026, 6:00 PM IST**. Part 3 went live on Saturday 19 Dec; the next evening keeps the series momentum, and Sunday 6 PM is weekend study time.
- **Pinned comment:** a practice question in the same pattern as Example 1 (the answer is in `upload.txt`, for replying to students)

## After it's live (also in `upload.txt` → AFTER_LIVE)

1. Part 3: end screen → add Part 4; description → Part 4 link and "Series complete".
2. Parts 1 and 2: description → add the Part 4 link.
3. Part 4: Test & Compare with the 3 titles.
4. 48 hours later, run `maam-analytics`.
