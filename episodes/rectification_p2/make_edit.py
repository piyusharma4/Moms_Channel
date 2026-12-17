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
    (431.82, 433.80, "slip: 'lekin credit wala, debit wala, Mohan...' - keep 'Mohan jo hamara wrong entry mein tha'"),
]
spec = {"cuts": [[O(a), O(b), why] for a, b, why in CUTS],
        "max_pause": 0.4, "min_pause": 0.55, "tempo": 1.04, "silence_below": -24}
json.dump(spec, open(os.path.join(HERE, 'edit.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(spec['cuts'], ensure_ascii=False, indent=0))
