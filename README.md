# Paisagroup · Sitio web

Paisajismo y riego eficiente. Sitio de captación: todo lleva al WhatsApp con un solo llamado a la acción, «Envía fotos de tu jardín por WhatsApp» (`https://wa.me/56974707416`).

| Carpeta | Contenido |
|---|---|
| `web/` | Sitio estático: `index.html`, `galeria.html` e `img/`. Es la raíz del proyecto `paisagroup` en Vercel. |

- Dominio: `paisagroup.cl` (titular Javier Moya Chelén, NIC Chile). `www.paisagroup.cl` redirige a `paisagroup.cl`.
- Vercel: proyecto `paisagroup`; producción se despliega sola desde la rama `claude/sitio-v0.2` (repositorio `gamoyach/Paisagroup` conectado el 21-12-2026, Root Directory `web`). Dirección pública mientras el dominio no responda: https://paisagroup.vercel.app Servidores de nombre en NIC Chile ya apuntan a `ns1.vercel-dns.com` y `ns2.vercel-dns.com`.
- Contacto: Javier Moya, Ingeniero Agrónomo UC · WhatsApp +56 9 7470 7416 · jmoya@paisagroup.cl.

## Reglas de trabajo
- Mantener los valores y la letra chica tal como están publicados.
- Un solo llamado a la acción (WhatsApp). No agregar formularios ni otros llamados sin consultarlo.
- No inventar fotos, especies ni testimonios. Las imágenes que no son obras de Paisagroup van marcadas como «Imagen referencial».
- No mezclar con la marca ni los archivos de JustIA Comunidad.

## Historial
- v0.3.1 (2026-12-20): canonical, vista previa al compartir (og:image absoluta), `sitemap.xml` y `robots.txt` generados por `construir.py`.
- v0.2 (2026-12-18): un solo llamado a WhatsApp, sin formulario; letra chica textual; pendientes marcados en amarillo; `terrazas.jpg` y `pastos.jpg` marcadas como imágenes referenciales.

## Estructura v0.3 (editar en `sitio/`, no en `web/`)
- `sitio/paginas/*.html`: contenido de cada página (inicio, paisajismo, riego, costa, valores, nosotros, galería).
- `sitio/construir.py`: agrega cabecera, cierre de contacto y pie comunes, y escribe `web/*.html`. Ejecutar `python3 sitio/construir.py` tras cada cambio.
- `web/estilo.css`: hoja de estilo compartida.
