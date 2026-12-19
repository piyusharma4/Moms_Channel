// node render_par.mjs <voice.wav> <out.mp4> [workers=4]
// Parallel version of explainer-video's render-video.mjs: N headless pages each capture a slice of frames
// (seekTo(t) -> JPEG -> ffmpeg), then the slices are joined and Ma'am's voice is muxed in (no music, no TTS).
import path from "node:path";
import fs from "node:fs";
import { spawn, execFileSync } from "node:child_process";
const ROOT = process.env.EXPLAINER_ROOT || path.join(process.env.HOME, ".cache/doorlessai/explainer-video");
const { startStaticServer } = await import(path.join(ROOT, "core/render/server.mjs"));
const { launchHeadlessBrowser } = await import(path.join(ROOT, "core/render/browser.mjs"));
const here = path.dirname(new URL(import.meta.url).pathname);
const [voice, out, nArg] = process.argv.slice(2);
const N = Number(nArg || 4), FPS = 30;
const srv = await startStaticServer({ rootDir: ROOT, extraMount: here });
const browser = await launchHeadlessBrowser();
const url = `${srv.baseUrl}/external/index.html?aspect=16:9&capture=1`;
const probe = await (await browser.newContext({ viewport: { width: 1920, height: 1080 } })).newPage();
await probe.goto(url, { waitUntil: "networkidle" }); await probe.waitForFunction(() => window.READY === true, null, { timeout: 20000 });
const dur = await probe.evaluate(() => window.DUR);
const total = Math.round(dur * FPS), per = Math.ceil(total / N);
const tmp = fs.mkdtempSync(path.join(path.dirname(path.resolve(out)), ".poster-parts-"));
const t0 = Date.now();
async function worker(w) {
  const f0 = w * per, f1 = Math.min(total, f0 + per), part = path.join(tmp, `part${w}.mp4`);
  const page = await (await browser.newContext({ viewport: { width: 1920, height: 1080 } })).newPage();
  await page.goto(url, { waitUntil: "networkidle" }); await page.waitForFunction(() => window.READY === true, null, { timeout: 20000 });
  const ff = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", String(FPS), "-i", "-",
    "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", part], { stdio: ["pipe", "ignore", "inherit"] });
  const done = new Promise((res, rej) => ff.on("close", (c) => (c === 0 ? res() : rej(new Error("ffmpeg " + c)))));
  for (let f = f0; f < f1; f++) {
    await page.evaluate((s) => window.seekTo(s), f / FPS);
    const buf = await page.screenshot({ type: "jpeg", quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
    if ((f - f0) % 600 === 0) console.log(`worker ${w}: frame ${f - f0}/${f1 - f0} (${Math.round((Date.now() - t0) / 1000)}s)`);
  }
  ff.stdin.end(); await done; return part;
}
const parts = await Promise.all(Array.from({ length: N }, (_, w) => worker(w)));
await browser.close(); await srv.close();
fs.writeFileSync(path.join(tmp, "list.txt"), parts.map((p) => `file '${p}'`).join("\n"));
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", path.join(tmp, "list.txt"), "-i", voice,
  "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]);
fs.rmSync(tmp, { recursive: true, force: true });
console.log(`done: ${out} (${total} frames, ${Math.round((Date.now() - t0) / 1000)}s)`);
