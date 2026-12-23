// Revisión con Playwright. Uso: node revisar.js <url-base> <carpeta> [ruta1 ruta2 ...]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const base = (process.argv[2] || 'http://localhost:8080').replace(/\/$/, '');
const out = path.resolve(process.argv[3] || 'capturas'); fs.mkdirSync(out, { recursive: true });
const ANCHOS = [['escritorio', 1440, 900], ['tablet', 768, 1024], ['celular', 390, 844]];

(async () => {
  const b = await chromium.launch();
  let rutas = process.argv.slice(4);
  if (!rutas.length) {
    const pg = await b.newPage();
    const r = await pg.goto(base + '/sitemap.xml').catch(() => null);
    const xml = r && r.ok() ? await r.text() : '';
    rutas = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => new URL(m[1]).pathname);
    if (!rutas.length) rutas = ['/'];
    await pg.close();
  }
  const informe = [], internos = new Set(), externos = new Set();
  const pasadas = [...ANCHOS.map(a => [...a, 'no-preference']), ['reducido', 1440, 900, 'reduce']];
  for (const [nombre, w, h, motion] of pasadas) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, reducedMotion: motion });
    for (const ruta of rutas) {
      const pg = await ctx.newPage(); const errores = [];
      pg.on('console', m => { if (m.type() === 'error' && !/ERR_TUNNEL|ERR_PROXY|net::ERR_/.test(m.text())) errores.push('consola: ' + m.text()); });
      pg.on('pageerror', e => errores.push('js: ' + e.message));
      pg.on('response', r => { if (r.status() >= 400 && r.url().startsWith(base)) errores.push(r.status() + ' ' + r.url().slice(base.length)); });
      pg.on('requestfailed', r => { const u = r.url(); if (u.startsWith(base)) errores.push('falló ' + u); else externos.add(new URL(u).host); });
      await pg.goto(base + ruta, { waitUntil: 'networkidle' }).catch(e => errores.push('carga: ' + e.message));
      // bajar por la página para disparar lazy-load y animaciones de entrada
      await pg.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo({ top: y, behavior: 'instant' }); await new Promise(r => setTimeout(r, 60)); } scrollTo(0, 0); });
      await pg.waitForTimeout(700);
      const r = await pg.evaluate(async (celular) => {
        const vis = el => { const s = getComputedStyle(el), b = el.getBoundingClientRect(); return s.display !== 'none' && s.visibility !== 'hidden' && b.width > 0 && b.height > 0; };
        const propio = s => { try { return new URL(s, location.href).origin === location.origin; } catch (e) { return false; } };
        const imgsRotas = [...document.images].filter(i => vis(i) && propio(i.src) && i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src'));
        const sinAlt = [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.getAttribute('src'));
        const candidatos = [...document.querySelectorAll('main *')].filter(el => vis(el) && getComputedStyle(el).opacity === '0' && (el.textContent.trim().length > 20 || el.querySelector('img')));
        const invisibles = [];
        for (const el of candidatos.slice(0, 40)) { // llevarlo a la vista: si sigue invisible, es un error real
          el.scrollIntoView({ block: 'center', behavior: 'instant' }); await new Promise(r => setTimeout(r, 150));
          if (getComputedStyle(el).opacity === '0') invisibles.push(el.tagName.toLowerCase() + '.' + [...el.classList].join('.'));
          if (invisibles.length >= 5) break;
        }
        scrollTo(0, 0);
        const chicos = celular ? [...document.querySelectorAll('a[href], button, input, select, summary')].filter(el => { if (!vis(el)) return false; if (getComputedStyle(el).opacity === '0' && el.closest('label')) return false; const b = el.getBoundingClientRect(); return (b.width < 24 || b.height < 24) && !el.closest('p'); }).slice(0, 8).map(el => (el.textContent.trim() || el.getAttribute('aria-label') || el.tagName).slice(0, 40)) : [];
        const links = [...document.querySelectorAll('a[href]')].map(a => a.href).filter(h => h.startsWith(location.origin));
        return { titulo: document.title, h1: document.querySelectorAll('h1').length, desborde: document.documentElement.scrollWidth > innerWidth + 1, imgsRotas, sinAlt, invisibles, tactilesChicos: chicos, links };
      }, nombre === 'celular');
      r.links.forEach(l => internos.add(l.split('#')[0])); delete r.links;
      await pg.evaluate(() => scrollTo({ top: 0, behavior: 'instant' })); await pg.waitForTimeout(200);
      const archivo = `${nombre}${ruta === '/' ? '_inicio' : ruta.replace(/\//g, '_')}.png`;
      await pg.screenshot({ path: path.join(out, archivo), fullPage: true });
      informe.push({ pasada: nombre, ruta, ...r, errores: [...new Set(errores)], captura: archivo });
      await pg.close();
    }
    await ctx.close();
  }
  // enlaces internos rotos
  const ctx = await b.newContext(); const rotos = [];
  for (const u of internos) { const r = await ctx.request.get(u).catch(() => null); if (!r || r.status() >= 400) rotos.push(u.slice(base.length) + ' ' + (r ? r.status() : 'error')); }
  await b.close();
  fs.writeFileSync(path.join(out, 'informe.json'), JSON.stringify({ base, informe, enlacesRotos: rotos }, null, 1));
  for (const p of informe) {
    const prob = [];
    if (p.h1 !== 1) prob.push(`h1=${p.h1}`);
    if (p.desborde) prob.push('desborde horizontal');
    if (p.imgsRotas.length) prob.push('imágenes rotas: ' + p.imgsRotas.join(', '));
    if (p.sinAlt.length) prob.push('sin alt: ' + p.sinAlt.length);
    if (p.invisibles.length) prob.push('texto invisible: ' + p.invisibles.join(', '));
    if (p.tactilesChicos.length) prob.push('táctiles < 24px: ' + p.tactilesChicos.join(' | '));
    if (p.errores.length) prob.push('errores: ' + p.errores.join(' | '));
    console.log(`${prob.length ? '✗' : '✓'} ${p.pasada.padEnd(10)} ${p.ruta.padEnd(28)} ${prob.join(' · ')}`);
  }
  if (externos.size) console.log('Hosts externos no alcanzables desde este entorno (no son errores del sitio): ' + [...externos].join(', '));
  console.log(rotos.length ? 'Enlaces internos rotos: ' + rotos.join(', ') : 'Enlaces internos: OK');
  console.log('Capturas e informe en ' + out);
})();
