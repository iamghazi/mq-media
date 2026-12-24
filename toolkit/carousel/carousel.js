// Usage: node carousel.js <slides.json> <out_dir>
// Word limits (printed as WORDY): cover/photo 14 words, chat 30, other slides 25. Keep slides 6-8.
// "theme": "xmas" (top level) = green Christmas look with snow + ornaments; a slide with "art": true also gets a tree and gifts at the bottom.
// A slide with "img" (path relative to slides.json, or https) gets the photo look. Add "credit" for stock photos.
// Renders each slide of slides.json ({"slides":[...]}) to <out_dir>/01.jpg, 02.jpg ... (1080 x 1350).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const spec = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  p.on('pageerror', e => console.log('PAGEERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'carousel.html')); await p.evaluate(() => document.fonts.ready);
  const n = spec.slides.length; const base = path.dirname(path.resolve(process.argv[2])); let wordy = 0;
  for (const s of spec.slides) if (s.img && !/^https?:/.test(s.img)) s.img = 'file://' + path.resolve(base, s.img);
  for (let i = 0; i < n; i++) {
    await p.evaluate(([s, i, n, th]) => window.render(s, i, n, th), [spec.slides[i], i, n, spec.theme || '']);
    await p.waitForTimeout(80);
    const over = await p.evaluate(() => { const b = document.getElementById('body'); return b.scrollHeight > b.clientHeight + 2; });
    if (over) console.log('OVERFLOW slide', i + 1);
    const words = await p.evaluate(() => { const c = document.getElementById('body').cloneNode(true); c.querySelectorAll('.kick,.who').forEach(e => e.remove());
      return c.innerHTML.replace(/<br>/g, ' ').replace(/<[^>]+>/g, ' ').split(/\s+/).filter(w => /[A-Za-z0-9]/.test(w)).length; });
    const t = spec.slides[i].type, lim = (t === 'cover' || t === 'photo') ? 14 : t === 'chat' ? 30 : 25;
    if (words > lim) { wordy++; console.log(`WORDY slide ${i + 1}: ${words} words (limit ${lim})`); }
    await (await p.$('#s')).screenshot({ path: path.join(out, String(i + 1).padStart(2, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await b.close(); console.log('done', n, wordy ? `- ${wordy} slide(s) too wordy, cut them` : '- word limits OK');
})();
