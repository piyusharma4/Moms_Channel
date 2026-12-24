"""Ma'am's correction (24 Dec): in WA0004 she said "Amount 8" for "April 8". Her re-recording (raw/april8_retake.m4a)
replaces those words in raw_joined.wav. They stand alone between two pauses, so the file length and every later timing stay
the same. Her take is read 1.1x faster (pitch kept) to match the lines around it; the recording's own
room tone fills the slot. Run after join_raw.py, before clean_audio.py.
"""
import subprocess, numpy as np
SR = 48000
rd = lambda f, af='anull': np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-af', af, '-f', 'f32le', '-'], capture_output=True, check=True).stdout, dtype=np.float32).copy()
x = rd('raw_joined.wav')
A, B = 179.62, 181.10                 # pause before "Amount" .. pause after "8"
new = rd('raw/april8_retake.m4a', 'atrim=0.90:1.97,asetpts=N/SR/TB,rubberband=tempo=1.1:pitchq=quality:formant=preserved')
f = int(0.012 * SR); new[:f] *= np.linspace(0, 1, f); new[-f:] *= np.linspace(1, 0, f)
i, j = int(A * SR), int(B * SR)
room = x[int(184.42 * SR):int(184.82 * SR)]                      # her room tone, from the next pause
h = int(0.05 * SR); bed = room.copy(); w = np.sqrt(np.linspace(0, 1, h, dtype=np.float32))
while len(bed) < j - i: bed = np.concatenate([bed[:-h], bed[-h:] * w[::-1] + room[:h] * w, room[h:]])
bed = bed[:j - i].copy()
g = np.linspace(0, 1, h, dtype=np.float32)
bed[:h] = bed[:h] * g + x[i:i + h] * (1 - g); bed[-h:] = bed[-h:] * (1 - g) + x[j - h:j] * g
at = int((179.93 - A) * SR); bed[at:at + len(new)] += new
x[i:j] = bed
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', 'raw_patched.wav'], input=x.tobytes(), check=True)
print('April 8 at', 179.93, '-', round(179.93 + len(new) / SR, 2), 'slot', A, B)
