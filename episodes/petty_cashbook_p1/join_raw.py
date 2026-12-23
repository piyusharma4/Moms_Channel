"""Join Ma'am's recordings in teaching order (0.5 s gaps) -> raw_joined.wav + raw_parts.json."""
import json, subprocess, numpy as np
SR = 48000
ORDER = ["WA0003", "WA0002", "WA0004", "WA0005", "WA0006"]
rd = lambda f: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, dtype=np.float32)
out, parts, t = [], [], 0.0
for i, n in enumerate(ORDER):
    if i: out.append(np.zeros(SR // 2, np.float32)); t += 0.5
    x = rd(f'raw/{n}.m4a'); parts.append({"file": n, "start": round(t, 3), "end": round(t + len(x) / SR, 3)}); t += len(x) / SR; out.append(x)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', 'raw_joined.wav'], input=np.concatenate(out).tobytes(), check=True)
json.dump(parts, open('raw_parts.json', 'w'), indent=1); print(parts)
