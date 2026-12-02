// usage: node render.js stills <outdir> t1 t2 ...   |   node render.js video <out.mp4> <startFrame> <endFrame> [fps]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const BUILD = path.join(__dirname, 'index.html');
(async () => {
  const [mode, out, ...rest] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('PAGEERR', e.message));
  await page.goto('file://' + BUILD);
  await page.evaluate(() => window.prepare());
  await page.waitForTimeout(300);
  if (mode === 'stills') {
    for (const ts of rest) {
      await page.evaluate(t => window.renderAt(t), parseFloat(ts));
      await page.screenshot({ path: path.join(out, `s_${String(ts).padStart(6, '0')}.jpg`), type: 'jpeg', quality: 85 });
    }
  } else {
    const [sf, ef, fpsS] = rest; const fps = parseInt(fpsS || '30');
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-vcodec', 'mjpeg', '-r', String(fps), '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = parseInt(sf); f < parseInt(ef); f++) {
      await page.evaluate(t => window.renderAt(t), f / fps);
      const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (f % 150 === 0) console.log(out, 'frame', f);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await browser.close();
})();
