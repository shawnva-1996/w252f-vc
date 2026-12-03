// node drive.js spec.json outdir port   -> outdir/NNNN.png (straight alpha) for spec.frames
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path');
const [SPECF, OUT, port] = [process.argv[2], process.argv[3], +process.argv[4]];
const spec = JSON.parse(fs.readFileSync(SPECF)); const D = __dirname; const FPS = 30, N = spec.N || 9;
fs.mkdirSync(OUT, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf' };
const srv = http.createServer((q, r) => { const f = path.join(D, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(port);
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await b.newPage({ viewport: { width: spec.W, height: spec.H } });
  pg.on('pageerror', e => console.log('pageerror:', e.message));
  await pg.addInitScript('window.SPEC=' + JSON.stringify({ W: spec.W, H: spec.H, items: { k: spec.items } }));
  await pg.goto(`http://127.0.0.1:${port}/word.html`); await pg.waitForFunction('window.READY === true', null, { timeout: 120000 });
  const t0 = Date.now(); let n = 0;
  for (const f of spec.frames) {
    const url = await pg.evaluate(([t, N]) => window.renderLayer(t, 'k', 'front', N), [f / FPS, N]);
    if (url) fs.writeFileSync(path.join(OUT, `${String(f).padStart(4, '0')}.png`), Buffer.from(url.split(',')[1], 'base64'));
    n++;
  }
  console.log('done', n, ((Date.now() - t0) / n / 1000).toFixed(2), 's/frame'); await b.close(); srv.close();
})();
