---
name: playwright-revisar
description: Abre la web de Paisagroup en un navegador real con Playwright, la revisa (capturas en computador, tablet y celular, errores de consola, recursos rotos, enlaces internos, desborde, contraste básico, movimiento reducido) y guía la corrección hasta que la revisión pase. Úsala cuando pidan "abre la página", "revisa la web", "saca capturas", "prueba en celular", "verifica que quedó bien" o después de cualquier cambio visual.
---

# Playwright · abre, revisa y arregla

Chromium y Playwright ya vienen instalados en el entorno de Claude Code en la nube (`require('playwright')`). No ejecutar `playwright install`.

## Flujo
1. **Servir el sitio local** (estático, con URLs limpias como en Vercel):
   `node .claude/skills/playwright-revisar/scripts/servir.js 8080 web &`
2. **Revisar**:
   `node .claude/skills/playwright-revisar/scripts/revisar.js http://localhost:8080 <carpeta-capturas>`
   - Recorre todas las páginas de `sitemap.xml` (o las rutas que se pasen después de la carpeta).
   - Anchos 1440, 768 y 390; capturas de página completa; también una pasada con `reducedMotion: 'reduce'`.
   - Informa por página: errores de consola, solicitudes fallidas o 4xx/5xx, imágenes sin cargar o sin `alt`, desborde horizontal, número de `h1`, elementos invisibles (`opacity: 0` tras el scroll), áreas táctiles < 24 px en celular (mínimo WCAG 2.2; para botones se recomienda 44 px) y enlaces internos rotos.
   - Escribe `informe.json` en la carpeta de capturas.
3. **Mirar las capturas** (leerlas con la herramienta de lectura de imágenes, reducidas si son muy altas) y cruzarlas con `impeccable-ui`, `paisagroup-taste`, `emil-movimiento` y `scroll-craft`.
4. **Arreglar en la fuente** (`sitio/paginas/*.html`, `sitio/construir.py`, `web/estilo.css`), regenerar con `python3 sitio/construir.py` y **volver al paso 2** hasta que no queden hallazgos críticos o altos.
5. **Entregar**: resumen de hallazgos y correcciones, y capturas antes/después de lo cambiado. Para enseñar al usuario, capturas con `deviceScaleFactor: 2`.

## Notas
- Para revisar la versión publicada, pasar la URL de Vercel en vez de localhost (el host debe estar permitido en la red del entorno).
- Las imágenes con `loading="lazy"` pueden aparecer como no cargadas en capturas de página completa: el script hace scroll antes de medir para evitar falsos positivos.
