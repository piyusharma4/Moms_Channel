"""Export the corrected Hinglish captions in scenes.json as an .srt file.

Upload this to YouTube as the subtitle track: it is searchable text YouTube
indexes, and it is far more accurate than YouTube's auto-captions for Hinglish.

Usage: python pipeline/make_srt.py <scenes.json> <out.srt>
"""
import json, re, sys

def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

scenes = json.load(open(sys.argv[1]))
with open(sys.argv[2], "w") as f:
    for i, c in enumerate(scenes["captions"], 1):
        text = re.sub(r"\*\*|__", "", c["text"])
        f.write(f"{i}\n{ts(c['s'])} --> {ts(c['e'])}\n{text}\n\n")
print("wrote", sys.argv[2])
