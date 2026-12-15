"""Step 1b: tighten a cleaned recording: remove mistakes/retakes, shorten long pauses, optional tempo.

Usage: python pipeline/edit_audio.py <voice_clean.wav> <transcript.json> <edit.json> <out_dir>

edit.json (all times are in the ORIGINAL recording's seconds, as in transcript.json):
{
  "cuts": [[12.4, 15.1, "retake: she restarts the sentence"], ...],   # removed entirely
  "max_pause": 0.45,        # any silence longer than min_pause is shortened to this
  "min_pause": 0.6,
  "tempo": 1.0,             # >1 speeds up without changing pitch (rubberband); keep <= 1.12
  "silence_below": -24      # dB relative to median speech level that counts as silence
}

Writes <out_dir>/voice_edit.wav, transcript_edit.json (word times remapped to the edited audio,
words inside cuts dropped) and edit_map.json (source -> edited segments), so scenes are written
against the edited timeline.
"""
import json, subprocess, sys, os
import numpy as np

SR = 48000
src, tr_path, spec_path, out_dir = sys.argv[1:5]
spec = json.load(open(spec_path))
tempo = float(spec.get("tempo", 1.0))
max_pause, min_pause = spec.get("max_pause", 0.45), spec.get("min_pause", 0.6)
XF = 0.015  # crossfade at each joint (s)

x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, dtype=np.float32).copy()
dur = len(x) / SR

# --- silence detection on 10 ms frames
hop = SR // 100
fr = x[: len(x) // hop * hop].reshape(-1, hop)
db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
thr = np.median(db[db > -60]) + spec.get("silence_below", -24)
quiet = db < thr
cuts = [(float(a), float(b)) for a, b, *_ in spec.get("cuts", [])]
i = 0
while i < len(quiet):
    if quiet[i]:
        j = i
        while j < len(quiet) and quiet[j]: j += 1
        a, b = i / 100, j / 100
        if b - a >= min_pause and a > 0.05 and b < dur - 0.05:
            cuts.append((a + max_pause / 2, b - max_pause / 2))
        elif a <= 0.05 and b - a > 0.3:            # leading silence -> 0.3 s
            cuts.append((0.0, b - 0.3))
        elif b >= dur - 0.05 and b - a > 0.6:      # trailing silence -> 0.6 s
            cuts.append((a + 0.6, dur))
        i = j
    else:
        i += 1

# --- merge cuts -> keep segments
cuts.sort(); merged = []
for a, b in cuts:
    if merged and a <= merged[-1][1] + 0.02: merged[-1][1] = max(merged[-1][1], b)
    else: merged.append([a, b])
keep, t = [], 0.0
for a, b in merged:
    if a - t > 0.05: keep.append((t, a))
    t = max(t, b)
if dur - t > 0.05: keep.append((t, dur))

# --- splice with equal-power crossfades
n_xf = int(XF * SR); fade = np.sin(np.linspace(0, np.pi / 2, n_xf)) ** 2
out = np.zeros(0, np.float32); seg_map = []
for a, b in keep:
    piece = x[int(a * SR): int(b * SR)].copy()
    if len(out) >= n_xf and len(piece) >= n_xf:
        start = len(out) - n_xf
        out[-n_xf:] = out[-n_xf:] * fade[::-1] + piece[:n_xf] * fade
        out = np.concatenate([out, piece[n_xf:]])
    else:
        start = len(out); out = np.concatenate([out, piece])
    seg_map.append({"src": [round(a, 3), round(b, 3)], "dst": round(start / SR / tempo, 3)})

os.makedirs(out_dir, exist_ok=True)
tmp = os.path.join(out_dir, "_splice.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", tmp], input=out.tobytes(), check=True)
dst = os.path.join(out_dir, "voice_edit.wav")
pre = f"rubberband=tempo={tempo}:pitchq=quality:formant=preserved," if abs(tempo - 1) > 1e-3 else ""
# cuts and tempo change the measured loudness a little: bring it back to -14 LUFS (gain + peak limiter)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", pre + "ebur128", "-f", "null", "-"],
                   capture_output=True, text=True, check=True)
I = float(r.stderr.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
lim = f"volume={-14.0 - I:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=false"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", pre + lim, "-c:a", "pcm_s16le", dst], check=True)
os.remove(tmp)

# --- remap transcript
def remap(t):
    for s in seg_map:
        a, b = s["src"]
        if a - 1e-3 <= t <= b + 1e-3: return round(s["dst"] + (min(max(t, a), b) - a) / tempo, 3)
    return None

tr = json.load(open(tr_path)); segs = []
for s in tr["segments"]:
    words = []
    for w in s["words"]:
        m = remap((w["s"] + w["e"]) / 2)
        if m is None: continue
        ns, ne = remap(w["s"]), remap(w["e"])
        words.append({"w": w["w"], "s": ns if ns is not None else m, "e": ne if ne is not None else m, "src": w["s"]})
    if words:
        segs.append({"start": words[0]["s"], "end": words[-1]["e"], "text": " ".join(w["w"] for w in words), "words": words})
new_dur = len(out) / SR / tempo
json.dump({"duration": new_dur, "segments": segs}, open(os.path.join(out_dir, "transcript_edit.json"), "w"), ensure_ascii=False, indent=1)
json.dump({"tempo": tempo, "segments": seg_map}, open(os.path.join(out_dir, "edit_map.json"), "w"), indent=1)
removed = dur - len(out) / SR
print(f"{dur:.1f}s -> {new_dur:.1f}s  (removed {removed:.1f}s of pauses/mistakes in {len(merged)} cuts, tempo x{tempo})")
