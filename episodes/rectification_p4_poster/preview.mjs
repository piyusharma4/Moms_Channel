// node preview.mjs <outdir> t1,t2,...  -> PNG stills of index.html (via the explainer-video static server)
// Also prints readcheck issues (text clipped at frame edges / text-on-text collisions) at each time.
import path from "node:path";
import fs from "node:fs";
const ROOT = process.env.EXPLAINER_ROOT || path.join(process.env.HOME, ".cache/doorlessai/explainer-video");
const { startStaticServer } = await import(path.join(ROOT, "core/render/server.mjs"));
const { launchHeadlessBrowser } = await import(path.join(ROOT, "core/render/browser.mjs"));
const here = path.dirname(new URL(import.meta.url).pathname);
const [outDir, times] = process.argv.slice(2);
fs.mkdirSync(outDir, { recursive: true });
const srv = await startStaticServer({ rootDir: ROOT, extraMount: here });
const browser = await launchHeadlessBrowser();
const page = await (await browser.newContext({ viewport: { width: 1920, height: 1080 } })).newPage();
page.on("pageerror", (e) => console.error("PAGE ERROR", e.message));
await page.goto(`${srv.baseUrl}/external/index.html?aspect=16:9&capture=1`, { waitUntil: "networkidle" });
await page.waitForFunction(() => window.READY === true, null, { timeout: 20000 });
const ts = times === "scan" ? Array.from({ length: Math.floor(await page.evaluate(() => window.DUR) * 2) }, (_, i) => i / 2) : times.split(",").map(Number);
let issues = 0;
for (const t of ts) {
  const rc = await page.evaluate((s) => window.__EXPLAINER_READCHECK__(s), t);
  const tx = rc.texts.filter((x) => x.alpha >= 0.25);
  for (const a of tx) if (a.x0 < 0 || a.y0 < 0 || a.x1 > 1920 || a.y1 > 1080) { issues++; console.log(`t=${t} CLIP "${a.text.slice(0, 30)}"`, a.x0, a.y0, a.x1, a.y1); }
  for (let i = 0; i < tx.length; i++) for (let j = i + 1; j < tx.length; j++) {
    const a = tx[i], b = tx[j];
    const ix = Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0), iy = Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0);
    if (ix <= 0 || iy <= 0) continue;
    const r = (ix * iy) / Math.min((a.x1 - a.x0) * (a.y1 - a.y0), (b.x1 - b.x0) * (b.y1 - b.y0));
    if (r > 0.32) { issues++; console.log(`t=${t} OVERLAP ${Math.round(r * 100)}% "${a.text.slice(0, 24)}" / "${b.text.slice(0, 24)}"`); }
  }
  if (times !== "scan") await page.screenshot({ path: path.join(outDir, `poster_t${t}.png`) });
}
console.log(`checked ${ts.length} frames, ${issues} issue(s)`);
await browser.close(); await srv.close();
