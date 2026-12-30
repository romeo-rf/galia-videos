// node engine/render.js <frames.json> <outdir> <start> <end> [port]
// Renders frames with headless Chrome (software WebGL) as JPEG screenshots.
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const fs = require('fs'); const [cfg, outdir, a, b, port = '8123'] = process.argv.slice(2);
(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined,
    args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--proxy-server=direct://', '--proxy-bypass-list=*'] });
  const p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('PAGEERR', e.message));
  await p.goto(`http://localhost:${port}/toon.html`); await p.waitForFunction('window.ready===true', null, { timeout: 60000 });
  await p.evaluate(() => document.fonts.ready);
  const F = JSON.parse(fs.readFileSync(cfg)); fs.mkdirSync(outdir, { recursive: true });
  for (let i = +a; i < Math.min(+b, F.length); i++) {
    await p.evaluate(P => window.renderFrame(P), F[i]);
    await p.waitForFunction(() => [...document.images].every(im => im.complete && im.naturalWidth > 0), null, { timeout: 10000 });
    await p.screenshot({ path: `${outdir}/f${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 90 });
  }
  await br.close();
})();
