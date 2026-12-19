# Channel skills (for Claude in Chrome)

There are two skills. Both names start with **maam-**, so typing "maam" finds them.

| Skill | Say | What it does |
|---|---|---|
| **maam-upload** | "maam-upload" / "upload the next video" | Takes the oldest "Ready" video from Drive → 01 Ready to Upload and puts it on YouTube: title, description, tags, thumbnail, playlist, settings, Hindi subtitles, end screen and cards. It schedules for 6 PM after you say yes, then sets up the Test & compare titles, links the older parts, posts the pinned comment and updates the Video Tracker. It will **not** schedule or publish unless the Tracker says Ma'am approved = YES; until then it saves the video as Private. |
| **maam-analytics** | "maam-analytics" / "weekly review" | Reads Studio analytics in about 6 screens and appends them to the Analytics Log sheet. It writes a dated Strategy Log entry: what the numbers say, 3 actions, and the next topic to ask Ma'am for. Then it fixes upkeep on older videos (end screens, cards, links, playlist) after one yes from you. Run it on Sundays, and 48 h after each upload. |

## Install (once)
1. claude.ai → **Settings → Capabilities → Skills** → **Upload skill**. Upload `dist/maam-upload.zip`, then `dist/maam-analytics.zip`. The same zips are in Drive → Mom's Channel → 00 Channel HQ → Skills.
2. In the Claude in Chrome side panel, make sure skills are on, and that the **Google Drive** connector is connected. Then it reads Drive directly instead of through tabs.
3. Be logged in to YouTube Studio as the channel in that Chrome profile.

## How the files flow
1. Ma'am's recording goes in Drive → Raw Audio.
2. Claude Code makes the video, and you send it to Ma'am for review.
3. Claude Code puts the release folder in Drive → **01 Ready to Upload/YYYY-MM-DD Name/**: `upload.txt`, `thumbnail.jpg` and `captions.srt`, and adds a Tracker row with Status "Ready - waiting for Ma'am".
   You drop the **mp4** into that folder yourself: the Drive connector only carries files up to about 7 MB.
4. Ma'am OKs it, and you type YES in the Tracker's "Maam approved" cell.
5. In Chrome: "maam-upload".

## Known limits
- File pickers (video, thumbnail, SRT): the skill tries Chrome's file-upload tool first. If that doesn't work on your setup, it asks you to pick the file, which is one click each.
- YouTube Studio's layout changes from time to time. The skills describe buttons by their words, not their positions, and stop to ask instead of guessing on anything that publishes.

## Changing a skill
Edit `skills/<name>/SKILL.md` and re-zip (`cd skills && zip -qr dist/<name>.zip <name>`). Then upload the new zip in claude.ai over the old one. Rules that change often (settings, playlists, publish slot) live in the Drive page **START HERE - Channel HQ**, so you can edit them there without re-uploading anything.
