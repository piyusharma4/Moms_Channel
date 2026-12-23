"""Writes edit.json + transcript_chunks.json for pipeline/edit_audio.py. Times are voice_clean.wav seconds
(join_raw.py: WA0003 + WA0002 + WA0004 + WA0005 + WA0006, the teaching order; the WhatsApp numbers are not in order).

Ma'am's note (via Piyush, 23 Dec): in WA0004 cut everything from April 30 on, her retake is the next recording (WA0005).
"""
import json
from cap import CAP
CUTS = [
    (210.6, 294.1, "Ma'am's note: April 30 onwards of WA0004 replaced by her retake, WA0005"),
    (326.4, 330.5, "gap + a click at the end of WA0005, before WA0006"),
    (74.35, 77.3, "gap between WA0003 and WA0002: one sentence carries on across the two recordings"),
]
spec = {"cuts": [list(c) for c in sorted(CUTS)], "max_pause": 0.4, "min_pause": 0.55, "tempo": 1.04, "silence_below": -24}
json.dump(spec, open('edit.json', 'w'), indent=1, ensure_ascii=False)
json.dump({"segments": [{"start": a, "end": b, "text": t, "words": [{"w": t, "s": a, "e": b}]} for a, b, t in CAP]}, open('transcript_chunks.json', 'w'), ensure_ascii=False, indent=1)
