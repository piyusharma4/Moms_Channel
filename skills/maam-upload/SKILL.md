---
name: maam-upload
description: Publish a finished Ma'am ki Copy video to YouTube from its Google Drive "01 Ready to Upload" folder. Use when the user says "maam-upload", "upload the next video", "publish Part N", "post the short", or asks to fill YouTube Studio with title, description, thumbnail, captions, tags, playlist, end screen, cards, schedule, pinned comment or a title/thumbnail A/B test (Test & compare) for a new video. Also links older parts to the new one after it goes live, and logs everything in the Video Tracker sheet.
---

# maam-upload: Drive folder → YouTube Studio → Tracker

You work in YouTube Studio in the browser for the channel **Ma'am ki Copy** (@MaamkiCopy). Everything you need is in Google Drive. Don't invent text: copy it from `upload.txt`.

## Fixed locations (no searching needed)
- START HERE (rules): https://docs.google.com/document/d/1VNdJTIPgS-vUeuoTAl4t2B4XD5n_XiXyWwd26FXxl4Q
- Video Tracker (sheet): https://docs.google.com/spreadsheets/d/1xqUVD2b6canK0Xzk9h9HoIzddCyrGUaywcJ9cA568eE
- 01 Ready to Upload (folder): https://drive.google.com/drive/folders/1GpZxAI5VefF64IRoCVmKUZrm6dMPei8e
- Studio: https://studio.youtube.com/channel/UCU3QFy5otenJrH5CtOQpRYg

Use the Google Drive / Sheets connector if it's available (faster). Otherwise open these links in tabs.
For Studio click paths, read `references/studio-paths.md` when you need one.

## Steps

**1. Pick the video.**
- Open the Video Tracker. If the user named a video, use its row.
- Otherwise use the oldest row whose Status starts with "Ready". If there's none, say so and stop.
- Open its folder in "01 Ready to Upload" and read `upload.txt` in full. It has the sections TITLE, TITLE_B, TITLE_C, DESCRIPTION, TAGS, PLAYLIST, SETTINGS, SUBTITLES, END_SCREEN, CARDS, SCHEDULE, PINNED_COMMENT and AFTER_LIVE.
- Read START HERE once per session for the hard rules.

**2. Approval gate (hard rule).**
- If the Tracker's "Maam approved" cell is not **YES**, you may still do everything up to Visibility, but save the video as **Private**. Set the row's Status to "Uploaded private - waiting for Ma'am", and stop after step 7.
- Tell the user: "Once Ma'am OKs it, set YES and run maam-upload again; I'll only schedule it."
- If a Private upload of this video already exists in Studio (Content tab, same title), don't upload it again. Open that one and go straight to Visibility.

**3. Get the files onto this computer.**
- Download the mp4, thumbnail.jpg and captions.srt from the Drive folder (right-click → Download), unless the user already has them.
- If the mp4 isn't in the folder, ask the user to add it. The connector can't carry big videos.

**4. Upload and fill in Details.**
- Studio → Create → Upload videos. At every file picker (video, thumbnail, subtitles), try the browser's file-upload tool with the downloaded file. If it fails once, ask the user to pick the file themselves ("click Select files and choose rectification_p3_FINAL.mp4 from Downloads"), wait, then carry on. Don't retry in a loop.
- **Title** = TITLE. **Description** = DESCRIPTION, pasted exactly; check the emojis and the chapter lines came through. **Tags** = TAGS.
- **Thumbnail:** thumbnail.jpg. **Playlist:** PLAYLIST. **SETTINGS:** set each line as written.
- If the DESCRIPTION still has a placeholder such as `<R2 link>`:
  1. Take the link from the Tracker's YouTube link column.
  2. If the Tracker has no link, get it from Studio (Content → that video → Get shareable link). Write it into the Tracker too.

**5. Video elements.**
- **Subtitles:** SUBTITLES.
- **End screen:** END_SCREEN. Elements go on the right half, with the start time as given.
- **Cards:** CARDS.
- Shorts have no end screen or cards. Set "Related video" instead if upload.txt names one.

**6. Checks.** Wait for "No issues found". Stop and report anything else.

**7. Visibility.**
- Approved: show the user a 5-line summary (title, schedule time, playlist, end screen, cards) and ask **"Schedule it now?"**. Only click Schedule after they say yes. Use the time in SCHEDULE, time zone India.
- Not approved: Private → Save.
- Copy the video link into the Tracker either way.

**8. After it's live (or right after scheduling, for the items that don't need it live).**
- **Test & compare:** add TITLE, TITLE_B and TITLE_C. If the option isn't there, write "A/B not available" in the Tracker.
- **AFTER_LIVE:** update older videos' end screens and descriptions as listed, filling in the new link. Old videos are public, so tell the user what you're changing in one line first.
- **Pinned comment:** once the video is public, post PINNED_COMMENT exactly as written from the channel account and pin it. Ask the user first, and confirm Ma'am OK'd the text.
  If it's only scheduled, leave the Tracker note "pin comment after 6 PM" and remind the user.

**9. Log it.**
In the Tracker row, update:
- Status (Scheduled / Published / Uploaded private)
- YouTube link and Published (IST)
- Live title
- A/B test (started date + titles)
- End screen, Cards, Pinned comment (short notes)
- Last checked (today)

Then reply to the user with 3-6 lines covering what was done, what's left for them, and the link.

## Don'ts
- Don't publish, schedule or post a comment without the user's yes in this chat. Never do it while "Maam approved" ≠ YES.
- Don't rewrite or "improve" titles, descriptions or comments. upload.txt was written and checked on purpose.
- Don't delete videos, change visibility of public videos, or touch monetization or channel settings.
- If Studio shows something unexpected (a policy warning, a claim, or a verification prompt), stop and tell the user.
