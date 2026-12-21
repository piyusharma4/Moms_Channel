import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
EM = json.load(open(os.path.join(HERE, 'edit_map.json')))
def D(t):
    """voice_clean.wav seconds -> voice_edit.wav seconds (snaps forward out of cuts)."""
    segs = EM['segments']
    for sg in segs:
        a, b = sg['src']
        if a <= t <= b: return round(sg['dst'] + (t - a) / EM['tempo'], 2)
    nxt = [sg for sg in segs if sg['src'][0] > t]
    return round(nxt[0]['dst'] if nxt else segs[-1]['dst'] + (segs[-1]['src'][1] - segs[-1]['src'][0]) / EM['tempo'], 2)
