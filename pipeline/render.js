// Step 3: render scenes.json + voice audio into an MP4.
// Usage: node pipeline/render.js <scenes.json> <audio> <out.mp4> [--fps 30] [--workers 3] [--preview 12.5,50,91] [--no-clean]
//   --no-clean: audio was already cleaned by clean_audio.py; just encode it.
//   --preview takes still PNGs at the given seconds instead of a full render (fast layout check).
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : d; };
const [scenesPath, audioPath, outPath] = args;
const FPS = +opt('fps', 30), WORKERS = +opt('workers', 3), PREVIEW = opt('preview');
const NO_CLEAN = args.includes('--no-clean'); // audio already processed by clean_audio.py
const S = JSON.parse(fs.readFileSync(scenesPath, 'utf8'));
const W = S.width || 1920, H = S.height || 1080;
const stageUrl = 'file://' + path.join(__dirname, 'engine', 'stage.html');
const duration = S.duration || +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', audioPath]).toString();
S.duration = duration;

async function openPage(browser) {
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.addInitScript(s => { window.SCENES = s; }, S);
  page.on('pageerror', e => { console.error('page error:', e.message); process.exit(1); });
  await page.goto(stageUrl);
  await page.evaluate(() => window.__ready);
  return page;
}

async function renderRange(browser, f0, f1, file) {
  const page = await openPage(browser);
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), file], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = f0; f < f1; f++) {
    await page.evaluate(t => window.seek(t), f / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 300 === 0) console.log(`  frame ${f} / ${f1}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await page.close();
}

(async () => {
  const browser = await chromium.launch();
  if (PREVIEW) {
    const page = await openPage(browser);
    for (const t of PREVIEW.split(',').map(Number)) {
      await page.evaluate(t => window.seek(t), t);
      const f = outPath.replace(/\.mp4$/, '') + `_t${t}.png`; await page.screenshot({ path: f }); console.log(f);
    }
    await browser.close(); return;
  }
  const total = Math.ceil(duration * FPS), per = Math.ceil(total / WORKERS);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'render-'));
  const parts = [...Array(WORKERS).keys()].map(i => path.join(tmp, `part${i}.mp4`));
  console.log(`rendering ${total} frames @${FPS}fps with ${WORKERS} workers`);
  const t0 = Date.now();
  await Promise.all(parts.map((f, i) => renderRange(browser, i * per, Math.min(total, (i + 1) * per), f)));
  await browser.close();
  fs.writeFileSync(path.join(tmp, 'list.txt'), parts.map(p => `file '${p}'`).join('\n'));
  // quick voice clean-up for raw audio (use clean_audio.py + --no-clean for real recordings)
  execFileSync('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'list.txt'), '-i', audioPath,
    '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
    ...(NO_CLEAN ? [] : ['-af', 'highpass=f=70,afftdn=nf=-28,loudnorm=I=-14:TP=-1.5:LRA=11']), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
    '-shortest', '-movflags', '+faststart', outPath], { stdio: 'inherit' });
  fs.rmSync(tmp, { recursive: true });
  console.log(`done: ${outPath} in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
})();
