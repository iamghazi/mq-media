// Usage: node carousel.js <slides.json> <out_dir>
// Renders each slide of slides.json ({"slides":[...]}) to <out_dir>/01.jpg, 02.jpg ... (1080 x 1350).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const spec = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  p.on('pageerror', e => console.log('PAGEERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'carousel.html')); await p.evaluate(() => document.fonts.ready);
  const n = spec.slides.length;
  for (let i = 0; i < n; i++) {
    await p.evaluate(([s, i, n]) => window.render(s, i, n), [spec.slides[i], i, n]);
    await p.waitForTimeout(80);
    const over = await p.evaluate(() => { const b = document.getElementById('body'); return b.scrollHeight > b.clientHeight + 2; });
    if (over) console.log('OVERFLOW slide', i + 1);
    await (await p.$('#s')).screenshot({ path: path.join(out, String(i + 1).padStart(2, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await b.close(); console.log('done', n);
})();
