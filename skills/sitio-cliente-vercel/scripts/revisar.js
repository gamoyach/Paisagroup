// Revisa cada página en escritorio y celular: imágenes rotas (lazy puede dar falso positivo), alt, desborde, h1, enlaces, errores de consola.
const { chromium } = require('playwright');
// Uso: node revisar.js <carpeta web/> <carpeta de capturas>
const fs=require('fs');
const path=require('path').resolve(process.argv[2]||'web')+'/';
const out=process.argv[3]||'capturas'; fs.mkdirSync(out,{recursive:true});
const pages=fs.readdirSync(path).filter(f=>f.endsWith('.html')).map(f=>f.slice(0,-5));
(async()=>{
  const b=await chromium.launch();
  for (const [name,vp] of [['desk',{width:1366,height:900}],['movil',{width:390,height:844}]]){
    const ctx=await b.newContext({viewport:vp});
    for(const p of pages){
      const pg=await ctx.newPage(); const errs=[];
      pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
      pg.on('requestfailed',r=>errs.push('FAIL '+r.url()));
      await pg.goto('file://'+path+p+'.html',{waitUntil:'load'});
      const r=await pg.evaluate(()=>{
        const broken=[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.getAttribute('src'));
        const noalt=[...document.images].filter(i=>!i.hasAttribute('alt')).map(i=>i.getAttribute('src'));
        const links=[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href'));
        const overflow=document.documentElement.scrollWidth>window.innerWidth;
        return {title:document.title, desc:document.querySelector('meta[name=description]')?.content, broken, noalt, links:[...new Set(links)], overflow, h1:document.querySelectorAll('h1').length};
      });
      console.log(name,p,JSON.stringify(r),errs.join(' | '));
      await pg.screenshot({path:`${out}/${name}-${p}.png`,fullPage:true});
      await pg.close();
    }
  }
  await b.close();
})();
