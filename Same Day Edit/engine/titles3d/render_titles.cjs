// node render_titles.cjs <webroot with full.html> <frame dir with spec.json> <frames> [N subframes]
// Reuses video-standard/pipeline/full.html (frontier 3D type). Writes f_0000.png ... (front layer, RGBA).
// Browser: CHROME_PATH (any Chrome/Chromium) or Playwright's bundled Chromium.
let pw;
try { pw = require('playwright'); } catch (e) { pw = require('playwright-core'); }
const http = require('http'); const fs = require('fs'); const path = require('path');
const [D, K, F] = [process.argv[2], process.argv[3], +process.argv[4]];
const N = +(process.argv[5] || 8); const FPS = 30;
const spec = JSON.parse(fs.readFileSync(path.join(K, 'spec.json')));
const types = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  const f = path.join(D, decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
});
(async () => {
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const port = srv.address().port;
  const opts = { args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] };
  if (process.env.CHROME_PATH) opts.executablePath = process.env.CHROME_PATH;
  const b = await pw.chromium.launch(opts);
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  pg.on('pageerror', e => console.error('pageerror:', e.message));
  await pg.addInitScript('window.SPEC=' + JSON.stringify({ items: spec.items }));
  await pg.goto(`http://127.0.0.1:${port}/full.html`);
  await pg.waitForFunction('window.READY === true', null, { timeout: 120000 });
  const t0 = Date.now();
  for (let n = 0; n < F; n++) {
    const k = spec.fmap[String(n)]; if (!k) continue;
    const out = path.join(K, `f_${String(n).padStart(4, '0')}.png`);
    if (fs.existsSync(out)) continue;
    const url = await pg.evaluate(([t, k, n]) => window.renderLayer(t, k, 'front', n), [n / FPS, k, N]);
    if (url) fs.writeFileSync(out, Buffer.from(url.split(',')[1], 'base64'));
  }
  console.log('FINISHED', F, ((Date.now() - t0) / 1000 / F).toFixed(2) + 's/frame');
  await b.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
