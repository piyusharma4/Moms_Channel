"""Writes edit.json for edit_audio.py. Cuts are in voice_clean.wav (source) seconds, mapped onto the reordered
timeline (voice_ordered.wav) through order_map.json. Source times inside the teaser range exist twice (teaser + lesson);
O() maps them to the lesson ("all") unless sec="teaser"."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OM = json.load(open(os.path.join(HERE, 'order_map.json')))['sections']


def O(t, sec="all"):
    for s in OM:
        a, b = s['src']
        if s['name'] == sec and a - 0.05 <= t <= b + 0.05: return round(s['dst'] + min(max(t, a), b) - a, 3)
    raise ValueError(f'{t} is not in section {sec}')


# She numbers the examples 1, 3, 4, 5 (no Example 2 was recorded). The screen numbers them 1-4, so her
# "Example 3/4/5" labels are cut; the question text follows straight on. "Example 1" stays (it matches the screen).
CUTS = [  # (src start, src end, why)
    (175.10, 176.50, "label 'Example 3,' (screen says Ex. 2) - next words 'a sale of...'"),
    (256.60, 258.06, "label 'Example 4,' (screen says Ex. 3) - next words 'discount allowed...'"),
    (383.30, 384.66, "label 'Example 5' at the start of WA0010 (screen says Ex. 4) - next words 'rupees 15,000...'"),
]
if __name__ == '__main__':
    spec = {"cuts": [[O(a), O(b), why] for a, b, why in CUTS],
            "max_pause": 0.4, "min_pause": 0.55, "tempo": 1.04, "silence_below": -24}
    json.dump(spec, open(os.path.join(HERE, 'edit.json'), 'w'), indent=1, ensure_ascii=False)
    print(json.dumps(spec['cuts'], ensure_ascii=False, indent=0))
