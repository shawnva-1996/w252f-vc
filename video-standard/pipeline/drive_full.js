// node drive_full.js <webroot> <k3d dir> <port> <frameFrom> <frameTo> [N]
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path');
const [D, K, port, f0, f1] = [process.argv[2], process.argv[3], +process.argv[4], +process.argv[5], +process.argv[6]];
const N = +(process.argv[7] || 8); const FPS = 30;
const spec = { fmap: {}, items: {} };
for (const f of fs.readdirSync(K).filter(f => /^spec_\d+\.json$/.test(f))) { const j = JSON.parse(fs.readFileSync(path.join(K, f))); Object.assign(spec.fmap, j.fmap); Object.assign(spec.items, j.items); }
fs.mkdirSync(path.join(K, 'txt'), { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(D, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(port);
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  pg.on('pageerror', e => console.log('pageerror:', e.message));
  await pg.addInitScript('window.SPEC=' + JSON.stringify({ items: spec.items }));
  await pg.goto(`http://127.0.0.1:${port}/full.html`); await pg.waitForFunction('window.READY === true', null, { timeout: 120000 });
  let done = 0; const t0 = Date.now();
  for (let n = f0; n < f1; n++) {
    const k = spec.fmap[String(n)]; if (!k) continue;
    for (const layer of ['back', 'front']) {
      const out = path.join(K, 'txt', `${layer}_${String(n).padStart(4, '0')}.png`);
      if (fs.existsSync(out)) continue;
      const url = await pg.evaluate(([t, k, l, n]) => window.renderLayer(t, k, l, n), [n / FPS, k, layer, N]);
      if (url) fs.writeFileSync(out, Buffer.from(url.split(',')[1], 'base64'));
    }
    if (++done % 50 === 0) console.log(`frame ${n} done=${done} ${((Date.now() - t0) / done / 1000).toFixed(2)}s/frame`);
  }
  console.log('FINISHED', f0, f1); await b.close(); srv.close();
})();
