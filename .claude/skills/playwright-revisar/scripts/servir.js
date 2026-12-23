// Servidor estático mínimo con cleanUrls (como vercel.json). Uso: node servir.js [puerto] [carpeta]
const http = require('http'), fs = require('fs'), path = require('path');
const port = +process.argv[2] || 8080, root = path.resolve(process.argv[3] || '.');
const tipos = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.xml': 'application/xml', '.txt': 'text/plain', '.ico': 'image/x-icon' };
http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0]).replace(/\/+$/, '') || '/';
  const cand = [p, p + '.html', path.join(p, 'index.html')].map(x => path.join(root, x));
  const f = cand.find(x => x.startsWith(root) && fs.existsSync(x) && fs.statSync(x).isFile());
  if (!f) { res.writeHead(404, { 'content-type': 'text/html; charset=utf-8' }); return fs.createReadStream(path.join(root, '404.html')).on('error', () => res.end('404')).pipe(res); }
  res.writeHead(200, { 'content-type': tipos[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
}).listen(port, () => console.log('Sirviendo ' + root + ' en http://localhost:' + port));
