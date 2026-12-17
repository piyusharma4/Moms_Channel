// Layout check: run before every render. Steps through the video and reports
//   - OVERLAP: two visible items (or an item and the caption / topic chip / brand) drawn on top of each other
//   - OVERFLOW: text spilling outside its own card or box
//   - OFFSCREEN: an item running past the edge of the frame
// Usage: node pipeline/check_layout.js <scenes.json> [--step 0.25] [--from 0] [--to <dur>]
// Exits 1 when anything is found, so it can gate a render. An item with "overlapOK": true is skipped for overlaps
// (for overlaps that are on purpose, e.g. a stamp landing on a card).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? +args[i + 1] : d; };
const S = JSON.parse(fs.readFileSync(args[0], 'utf8'));
const W = S.width || 1920, H = S.height || 1080, STEP = opt('step', 0.25);
const FROM = opt('from', 0), TO = opt('to', S.duration);
const PAD = 6;          // px of contact allowed before it counts as an overlap
const MIN_OP = 0.35;    // both items must be at least this visible (ignores the 0.3 s cross-fades)

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  await page.addInitScript(s => { window.SCENES = s; }, S);
  page.on('pageerror', e => { console.error('page error:', e.message); process.exit(2); });
  await page.goto('file://' + path.join(__dirname, 'engine', 'stage.html'));
  await page.evaluate(() => window.__ready);
  const found = new Map(); // key -> {kind, a, b, t0, t1}
  for (let t = FROM; t <= TO; t += STEP) {
    const hits = await page.evaluate(([t, W, H, PAD, MIN_OP]) => {
      window.seek(t);
      const out = [], boxes = [];
      const opOf = n => { let o = 1; for (let e = n; e && e.id !== 'stage'; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none') return 0; o *= +cs.opacity; } return o; };
      for (const root of document.querySelectorAll('.scene')) {
        if (root.style.display === 'none') continue;
        for (const n of root.children) {
          const o = opOf(n); if (o < MIN_OP) continue;
          const r = n.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
          const name = `${root.dataset.id} | ${n.dataset.label}`;
          boxes.push({ name, r, ok: n.dataset.ok === '1' });
          if (r.left < -2 || r.top < -2 || r.right > W + 2 || r.bottom > H + 2) out.push(['OFFSCREEN', name, '']);
          for (const c of n.querySelectorAll('*')) { // text spilling out of its own box
            if (c.matches('.glow, .hlbar, .jb-strike') || c.closest('.glow')) continue;
            if (opOf(c) < MIN_OP) continue;
            const cr = c.getBoundingClientRect(); if (cr.width < 2) continue;
            if (cr.left < r.left - 4 || cr.right > r.right + 4 || cr.top < r.top - 4 || cr.bottom > r.bottom + 4) { out.push(['OVERFLOW', name, (c.textContent || '').trim().slice(0, 40)]); break; }
          }
        }
      }
      for (const id of ['caption', 'chip', 'brand']) { const e = document.getElementById(id); if (e && getComputedStyle(e).display !== 'none' && e.textContent.trim()) boxes.push({ name: id, r: e.getBoundingClientRect(), ok: false }); }
      for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
        const a = boxes[i], b = boxes[j]; if (a.ok || b.ok) continue;
        const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
        if (w > PAD && h > PAD) out.push(['OVERLAP', a.name, b.name]);
      }
      return out;
    }, [t, W, H, PAD, MIN_OP]);
    for (const [kind, a, b] of hits) {
      const k = kind + a + b, f = found.get(k);
      if (f && t - f.t1 <= STEP * 1.5) f.t1 = t; else found.set(k + '@' + t, { kind, a, b, t0: t, t1: t }), found.set(k, found.get(k + '@' + t));
    }
  }
  await browser.close();
  const mmss = s => `${Math.floor(s / 60)}:${(s % 60).toFixed(1).padStart(4, '0')}`;
  const list = [...new Set([...found.entries()].filter(([k]) => k.includes('@')).map(([, v]) => v))].sort((x, y) => x.t0 - y.t0);
  for (const f of list) console.log(`${f.kind.padEnd(9)} ${mmss(f.t0)}-${mmss(f.t1)}  ${f.a}${f.b ? '  <->  ' + f.b : ''}`);
  console.log(list.length ? `\n${list.length} layout problem(s) found` : 'layout OK: no overlaps, overflows or off-screen items');
  process.exit(list.length ? 1 : 0);
})();
