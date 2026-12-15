"""Step 0: clean a phone / WhatsApp voice recording without changing its pace.

Usage: python pipeline/clean_audio.py <in> <out.wav> [--trim-start 0.6]

Chain (tuned on Mom's first WhatsApp recording: very low noise, muddy low-mids, dull top end):
  highpass 85 Hz        cut rumble / fan hum below her voice
  afftdn (gentle)       light broadband denoise; strong settings make voices sound robotic
  EQ                    -3 dB @ 300 Hz (boxiness), +4 dB @ 3.2 kHz (clarity), +2.5 dB shelf @ 7 kHz (air)
  deesser               tame the "s" sounds the boost brings up
  acompressor 2.5:1     even out loud / soft words, like a radio voice
  agate (soft)          then pull the faint room hum down in pauses only (after compression lifted it)
  lowpass 13 kHz        drop mp3 artefacts above the useful range
  gain + limiter        -14 LUFS, peaks <= -1.5 dBFS: YouTube's playback level

Timing is untouched (no tempo change, no pause removal) except an optional trim of the
leading silence, so word timings from the transcript stay valid if you transcribe the output.
"""
import argparse, json, subprocess

ap = argparse.ArgumentParser()
ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--trim-start", type=float, default=0.0, help="seconds of leading silence to cut")
ap.add_argument("--profile", choices=["quiet", "noisy"], default="quiet",
                help="noisy: fan/cooler hum is auto-detected and notched, steeper low cut, firmer denoise")
a = ap.parse_args()

def hum_peaks(path, n_peaks=3):
    """Find steady low-frequency hum (40-250 Hz) in the quietest 8% of the recording."""
    import numpy as np
    sr = 16000
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, dtype=np.float32)
    n, hop = 8192, 4096
    fr = np.lib.stride_tricks.sliding_window_view(x, n)[::hop]
    lv = (fr ** 2).mean(1); q = fr[lv < np.percentile(lv, 8)]
    spec = 20 * np.log10(np.abs(np.fft.rfft(q * np.hanning(n))).mean(0) + 1e-9); f = np.fft.rfftfreq(n, 1 / sr)
    m = (f > 40) & (f < 250); fs, ss = f[m], spec[m]; med = np.median(ss); out = []
    for i in np.argsort(ss)[::-1]:
        if ss[i] - med < 12: break
        if all(abs(fs[i] - o) > 8 for o in out): out.append(round(float(fs[i]), 1))
        if len(out) == n_peaks: break
    return out

pre = ["highpass=f=85:poles=2", "afftdn=nr=8:nf=-55:tn=1"]; gate = 0.0035
if a.profile == "noisy":
    hums = hum_peaks(a.inp)
    print("hum peaks notched:", hums)
    pre = ["highpass=f=120:poles=2"] + [f"bandreject=f={h}:width_type=h:w=6" for h in hums] + ["afftdn=nr=14:nf=-45:tn=1"]
    gate = 0.007

chain = ",".join(pre + [
    "equalizer=f=300:t=q:w=1.0:g=-3",
    "equalizer=f=3200:t=q:w=0.9:g=4",
    "treble=g=2.5:f=7000",
    "deesser=i=0.4:m=0.5:f=0.5",
    "acompressor=threshold=0.1:ratio=2.5:attack=10:release=180:makeup=1.5",
    f"agate=threshold={gate}:ratio=3:range=0.12:attack=3:release=300:knee=4",
    "lowpass=f=13000",
])

def run(args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-y", "-ss", str(a.trim_start), "-i", a.inp] + args,
                          capture_output=True, text=True, check=True)

# pass 1: measure loudness after the chain
r = run(["-af", chain + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
# pass 2: one fixed gain to -14 LUFS, then a peak limiter at -1.5 dBFS. (loudnorm's linear mode silently
# gives up and stops short when the peaks are too high: ep02 came out at -18.9 LUFS that way.)
gain = -14.0 - float(m['input_i'])
run(["-af", chain + f",volume={gain:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=false",
     "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", a.out])
print(f"cleaned -> {a.out}  (input {m['input_i']} LUFS before normalisation)")
