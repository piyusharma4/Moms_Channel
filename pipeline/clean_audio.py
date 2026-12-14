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
  loudnorm (2-pass)     -14 LUFS, -1.5 dBTP: YouTube's playback level

Timing is untouched (no tempo change, no pause removal) except an optional trim of the
leading silence, so word timings from the transcript stay valid if you transcribe the output.
"""
import argparse, json, subprocess

ap = argparse.ArgumentParser()
ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--trim-start", type=float, default=0.0, help="seconds of leading silence to cut")
a = ap.parse_args()

chain = ",".join([
    "highpass=f=85:poles=2",
    "afftdn=nr=8:nf=-55:tn=1",
    "equalizer=f=300:t=q:w=1.0:g=-3",
    "equalizer=f=3200:t=q:w=0.9:g=4",
    "treble=g=2.5:f=7000",
    "deesser=i=0.4:m=0.5:f=0.5",
    "acompressor=threshold=0.1:ratio=2.5:attack=10:release=180:makeup=1.5",
    "agate=threshold=0.0035:ratio=3:range=0.12:attack=3:release=300:knee=4",
    "lowpass=f=13000",
])

def run(args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-y", "-ss", str(a.trim_start), "-i", a.inp] + args,
                          capture_output=True, text=True, check=True)

# pass 1: measure loudness after the chain
r = run(["-af", chain + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
# pass 2: apply with measured values (linear normalisation, no pumping)
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
run(["-af", chain + "," + ln, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", a.out])
print(f"cleaned -> {a.out}  (input {m['input_i']} LUFS before normalisation)")
