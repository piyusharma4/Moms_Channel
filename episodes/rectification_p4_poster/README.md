# Part 4: Knowledge Poster version (experiment)

This is the same lesson, the same voice and the same timings as `../rectification_p4/rectification_p4_FINAL.mp4` (v2, 8:02). Only the look is different: the **"Subject Map & Knowledge Poster"** style from [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) (`styles/domain-knowledge-poster`).

**How it looks**
- One illustrated sheet. Each example is a pastel region: Ex 1 Preeti, Ex 2 Mohan, Ex 3 Piyush, Ex 4 Ayushi, plus a Types region and a title plate.
- The camera flies along a red pencil route and settles on a region while Ma'am teaches it.
- Entries are written on cream ledger slips. Common lines get a red pencil strike, and every Suspense amount is circled in red pencil.
- At the end the camera pulls back to the whole sheet, with all four answers circled. Then it settles on the recap, with the right half left free for the YouTube end screen.

**Narration** is Ma'am's own recording (`../rectification_p4/voice_final.wav`). The skill's text-to-speech and background music are not used: the channel rule is her voice only.

## Rebuild

1. Install the engine once:

```bash
git clone --depth 1 https://github.com/doorlessai/explainer-video.git ~/.cache/doorlessai/explainer-video
```

```bash
npm --prefix ~/.cache/doorlessai/explainer-video install --ignore-scripts
```

2. Run these from this folder:

```bash
python3 build_data.py
```

```bash
node preview.mjs /tmp/stills 3,120,470
```

```bash
node preview.mjs /tmp/stills scan
```

```bash
node render_par.mjs ../rectification_p4/voice_final.wav rectification_p4_poster.mp4 4
```

What each step does:
- `build_data.py` copies the Part 4 timeline (`scenes.json`) into `data.js`.
- `preview.mjs` with times saves stills. With `scan`, it checks every 0.5 s for clipped or overlapping text: 964 frames, 0 issues.
- `render_par.mjs` renders with 4 headless pages in parallel (about 11 min).

After rendering, re-encode so the file stays under GitHub's 100 MB limit:

```bash
ffmpeg -i rectification_p4_poster.mp4 -c:v libx264 -preset slow -crf 28 -c:a copy -movflags +faststart out.mp4
```

The files:
- `index.html`: the poster renderer. It draws the scenes.json item types (question, jbox, text, stamp, card) in poster style.
- `fonts/`, `avatar.png`: the channel's fonts (Kalam, Poppins, Hind) and brand avatar.
