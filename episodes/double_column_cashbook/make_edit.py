"""Writes edit.json for edit_audio.py. Cuts are in voice_clean.wav seconds (raw_parts.json: WA0018 + WA0019 + WA0020
joined with 0.5 s gaps, already in teaching order, so no reorder step).

Ma'am flagged (via Piyush, 21 Dec): "Bolne mein Jan 26 mein kuchh gadbad hui thi" - she stopped and restarted the
Jan 26 transaction after a pause. Only the restart is kept.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
CUTS = [  # (src start, src end, why)
    (482.35, 498.95, "Jan 26 false start ('January 26, paid salaries 2500 in cash ... toh hum kahan likhenge?') + pause; "
                     "her clean retake starts at 499.0 ('January 26, paid salary rupees 2500 in cash')"),
]
if __name__ == '__main__':
    spec = {"cuts": [[a, b, why] for a, b, why in CUTS], "max_pause": 0.4, "min_pause": 0.55, "tempo": 1.04, "silence_below": -24}
    json.dump(spec, open(os.path.join(HERE, 'edit.json'), 'w'), indent=1, ensure_ascii=False)
