// node shoot.js <htmlDir> <outPostsDir>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  const jobs = JSON.parse(fs.readFileSync(path.join(src, 'jobs.json')));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const j of jobs) {
    await page.goto('file://' + j.html);
    await page.evaluate(() => document.fonts.ready);
    // garde-fou : texte qui déborde du cadre
    const over = await page.evaluate(() => {
      const bad = [];
      const note = document.querySelector('.note,.foot');
      const limit = note ? note.getBoundingClientRect().top - 24 : 1200;
      for (const el of document.querySelectorAll('.p,.li,.src p,.q .txt,.q .role,.bigtxt,.lede,h1,h2,.big,.line,.cta,.pill,.bar,.ctab'))
        { const r = el.getBoundingClientRect(); if (r.bottom > limit || r.right > 1000) bad.push(el.className + ':' + Math.round(r.bottom) + '>' + Math.round(limit)); }
      return bad;
    });
    if (over.length) console.log('OVERFLOW', j.dir, j.i, over.join(' '));
    const d = path.join(out, j.dir); fs.mkdirSync(d, { recursive: true });
    await page.screenshot({ path: path.join(d, `slide${j.i}.jpg`), type: 'jpeg', quality: 92 });
  }
  await browser.close();
})();
