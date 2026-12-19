import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
from make_edit import O
EM = json.load(open(os.path.join(HERE, 'edit_map.json')))
def D(t):
    segs = EM['segments']
    for sg in segs:
        a, b = sg['src']
        if a <= t <= b: return sg['dst'] + (t - a) / EM['tempo']
    nxt = [sg for sg in segs if sg['src'][0] > t]
    return nxt[0]['dst'] if nxt else segs[-1]['dst'] + (segs[-1]['src'][1] - segs[-1]['src'][0]) / EM['tempo']
def T(t, sec="all"): return round(D(O(t, sec)), 2)
