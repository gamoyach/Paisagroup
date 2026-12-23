# Paisagroup: contexto para Claude

Sitio de captación de Paisagroup (paisajismo y riego eficiente, Javier Moya Chelén, Ingeniero Agrónomo UC). Leer también `README.md` (reglas de contenido) y `PENDIENTES.md`.

## Cómo se trabaja
- Editar en `sitio/paginas/*.html` y en `sitio/construir.py`; nunca en `web/*.html` directamente. Tras cada cambio: `python3 sitio/construir.py`.
- Un solo llamado a la acción: «Envía fotos de tu jardín por WhatsApp» → `https://wa.me/56974707416`.
- No inventar datos; lo no confirmado va con `<span class="mark">…</span>`.

## Publicación
- GitHub: `gamoyach/Paisagroup`. La rama `claude/sitio-v0.2` es producción y la rama por defecto.
- Vercel: equipo `gamoyach-7895` (`team_HkW8xUNf2wZD6iN4hioVwZ0T`), proyecto `paisagroup` (`prj_bTKo0jjCAzfXsTVn1zz4pEZEYpN0`). Repositorio conectado el 21-12-2026: cada push a `claude/sitio-v0.2` publica solo. Root Directory `web`, sin framework.
- Protección de Vercel solo en versiones de prueba; `https://paisagroup.vercel.app` es pública.
- Dominio `paisagroup.cl` (NIC Chile, titular Javier Moya Chelén, vence 17-12-2028). Servidores de nombre en NIC: `ns1/ns2.vercel-dns.com` (cambiados el 17-12-2026). `www` redirige a la raíz con 308.
- Estado al 21-12-2026: Vercel no tenía activada la zona DNS («DNS zone not enabled… dns-01»); solución: quitar y volver a agregar el dominio en Vercel con el método Nameservers. Comprobar con `curl -s "https://dns.google/resolve?name=paisagroup.cl&type=A"`.

## Para otros clientes
Ver `docs/guia-sitio-cliente-vercel.md`: pasos y errores a evitar (proyecto sin repo conectado, protección en vercel.app, zona DNS sin activar).

## Skills de diseño (`.claude/skills/`)
`paisagroup-taste` (paleta y criterio propios; no mezclar con JustIA), `impeccable-ui`, `emil-movimiento`, `scroll-craft` y `playwright-revisar`.
Revisión: `node .claude/skills/playwright-revisar/scripts/servir.js 8090 web &` y `node .claude/skills/playwright-revisar/scripts/revisar.js http://localhost:8090 <carpeta>`.
