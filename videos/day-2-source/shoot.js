// node shoot.js png <html> <out.png> <w> <h>   |   node shoot.js pdf <html> <out.pdf>
const { chromium } = require('playwright');
(async () => {
  const [mode, html, out, w, h] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: parseInt(w || 1920), height: parseInt(h || 1080) } });
  p.on('pageerror', e => console.error('PAGEERR', e.message));
  await p.goto('file://' + html);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  if (mode === 'png') await p.screenshot({ path: out, type: 'png' });
  else await p.pdf({ path: out, format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await b.close();
})();
