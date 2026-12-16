// Renders the channel's profile picture (800x800) and banner (2560x1440) from branding/brand.html.
// Usage: node branding/render_brand.js ["Channel *Name*"]  (*stars* = red words) [--debug]   (writes branding/UPLOAD_profile_800x800.png, UPLOAD_banner_2560x1440.png and preview_phone_view_DO_NOT_UPLOAD.png)
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const args = process.argv.slice(2);
  const name = args.find(a => !a.startsWith('--')) || "Ma'am ki *Copy*";
  const debug = args.includes('--debug');
  const dir = __dirname;
  const url = (extra) => 'file://' + path.join(dir, 'brand.html') + '?name=' + encodeURIComponent(name) + extra;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 2600, height: 2400 } });

  await page.goto(url(''));
  await page.evaluate(() => document.fonts.ready);
  await page.locator('#logo').screenshot({ path: path.join(dir, 'UPLOAD_profile_800x800.png') });

  // the banner shows the logo inside its badge
  const badge = 'file://' + path.join(dir, 'UPLOAD_profile_800x800.png');
  await page.goto(url('&badge=' + encodeURIComponent(badge) + (debug ? '&debug=1' : '')));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(200);
  await page.evaluate(() => window.fit());
  await page.locator('#banner').screenshot({ path: path.join(dir, 'UPLOAD_banner_2560x1440.png') });
  // what a phone shows: only the centre 1546x423 strip
  await page.locator('#banner .safe').screenshot({ path: path.join(dir, 'preview_phone_view_DO_NOT_UPLOAD.png') });
  await browser.close();
  console.log('wrote UPLOAD_profile_800x800.png, UPLOAD_banner_2560x1440.png, preview_phone_view_DO_NOT_UPLOAD.png for', name.replace(/\*/g, ''));
})();
