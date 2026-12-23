// node render.mjs --out DIR [--n 12] [--w 1920] [--workers 2] (--frames a:b | --at 1,2.5（拍）)
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
import { execFileSync } from 'node:child_process'; import { createRequire } from 'node:module';
const require = createRequire(import.meta.url), ROOT = import.meta.dirname;
const { chromium } = require(path.join(execFileSync('npm', ['root', '-g']).toString().trim(), 'playwright'));
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const OUT = path.resolve(arg('out', 'frames')), n = +arg('n', 12), w = +arg('w', 1920), workers = +arg('workers', 2);
fs.mkdirSync(OUT, { recursive: true });
const at = arg('at'); const [a, b] = arg('frames', '0:900').split(':').map(Number);
let list = at ? at.split(',').map(x => Math.round(+x * 60 / 128 * 60)) : Array.from({ length: b - a }, (_, i) => a + i);
const file = f => path.join(OUT, `f${String(f).padStart(4, '0')}.png`);
if (!at) list = list.filter(f => !fs.existsSync(file(f)));   // 途中から再開できる
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const p = path.join(ROOT, new URL(q.url, 'http://x').pathname); if (!p.startsWith(ROOT) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': MIME[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0, '127.0.0.1');
await new Promise(r => srv.on('listening', r));
const t0 = Date.now(); let done = 0, next = 0;
await Promise.all(Array.from({ length: workers }, async () => {
  const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await br.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', e => { console.error('ERR', e.message); process.exitCode = 1; }); p.on('console', m => m.type() === 'error' && console.error('ERR', m.text()));
  await p.goto(`http://127.0.0.1:${srv.address().port}/index.html?capture=1&n=${n}&w=${w}`);
  await p.waitForFunction(() => window.__ready, null, { timeout: 120000 });
  while (next < list.length) {
    const f = list[next++]; const s = await p.evaluate(f => { Reel.draw(f); return Reel.png(); }, f);
    fs.writeFileSync(file(f) + '.tmp', Buffer.from(s, 'base64')); fs.renameSync(file(f) + '.tmp', file(f));
    if (++done % 25 === 0 || at) console.log(`${done}/${list.length} ${((Date.now() - t0) / done).toFixed(0)}ms/frame`);
  }
  await br.close();
}));
srv.close(); console.log('done');
