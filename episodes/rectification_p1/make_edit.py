"""Writes edit.json for edit_audio.py. Cuts are listed in voice_clean.wav (source) seconds, as in
transcript_merged.json, and converted to the reordered timeline (voice_ordered.wav) via order_map.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OM = json.load(open(os.path.join(HERE, 'order_map.json')))['sections']

def O(t):
    for s in OM:
        a, b = s['src']
        if a - 0.01 <= t <= b + 0.01: return round(s['dst'] + t - a, 3)
    raise ValueError(f'{t} is not in any kept section')

CUTS = [  # (src start, src end, why)
    (79.72, 82.36, "slip: 'correct entry banegi... rectified, sorry' - keep 'rectified entry banegi'"),
    (235.68, 236.84, "slip: 'trade expenses credit debit ho rahe' - drop 'credit'"),
    (303.20, 305.12, "slip: '5000 debit bhi ho raha hai credit'"),
    (336.72, 339.88, "unfinished: 'wo galti ko su...' - next sentence says it cleanly"),
    (420.65, 422.24, "retake: 'Mahesh account debit, Mahesh's account debit'"),
]
spec = {"cuts": [[O(a), O(b), why] for a, b, why in CUTS],
        "max_pause": 0.4, "min_pause": 0.55, "tempo": 1.04, "silence_below": -24}
json.dump(spec, open(os.path.join(HERE, 'edit.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(spec['cuts'], ensure_ascii=False, indent=0))
