---
name: sitio-cliente-vercel
description: Crear y publicar el sitio web de un cliente nuevo (pyme chilena de servicios) como sitio estático en GitHub + Vercel con dominio .cl de NIC Chile y un solo llamado a WhatsApp. Usar cuando se pida "hacer la página web de un cliente", "crear el sitio de <marca>", "publicar en Vercel", "conectar el dominio .cl", o al revisar un sitio armado con esta plantilla (sitio/paginas + construir.py → web/). Incluye plantilla, revisión con Playwright y los errores ya conocidos de Vercel y NIC Chile.
---

# Sitio de cliente: de los datos al dominio .cl

Flujo probado con Paisagroup (dic. 2026). Seguir en orden; cada fase termina con una comprobación. Detalle y diagnósticos: `referencias/guia-completa.md`.

## Reglas que no se negocian
- **Un solo llamado a la acción**: WhatsApp (`https://wa.me/56…`). Sin formularios ni otros botones salvo que el usuario lo pida.
- **No inventar** fotos, especies, testimonios, cifras ni valores. Lo no confirmado va como `<span class="mark">… por confirmar</span>` y se anota en `PENDIENTES.md`. Imágenes que no son del cliente: rotular «Imagen referencial».
- Valores y letra chica **textuales**, tal como los da el cliente.
- Cada cliente en su propio repositorio; no mezclar con JustIA Comunidad ni con otros clientes.
- Hablar con el usuario en español, sin jerga técnica innecesaria.

## Fase 1. Datos del cliente
Pedir (o leer de lo que el usuario entregue) y anotar en `README.md`:
marca, dominio, titular en NIC Chile, WhatsApp, correo, horario, cobertura, servicios, valores y letra chica, logo (y versión oscura para favicon), fotos propias, foto del responsable. Lo que falte → `PENDIENTES.md`.

## Fase 2. Repositorio
1. Crear el repositorio privado: `gh api user/repos -f name=<Cliente> -F private=true`; adjuntarlo a la sesión con `add_repo` y clonarlo.
2. Copiar la plantilla de esta skill:
   - `plantilla/sitio/` → `sitio/` (`construir.py` + `paginas/`)
   - `plantilla/estilo.css` → `web/estilo.css`
   - Crear `web/img/` con logo y fotos optimizadas (ancho máx. ~1600 px y versión `-640` para miniaturas).
3. Editar **solo el bloque "Datos del cliente"** al inicio de `sitio/construir.py` y la lista `SERVICIOS` (una página por servicio).
4. Escribir el contenido en `sitio/paginas/*.html` (metadatos `titulo`, `descripcion`, `activo`, `cierre: no` en comentarios; `{{CTA}}` inserta el botón de WhatsApp). Ajustar colores y tipografía en `estilo.css` a la marca.
5. `python3 sitio/construir.py` → genera `web/*.html`, `sitemap.xml`, `robots.txt`, con canonical y `og:image` absoluta.
6. Commit y push a la rama que será producción.

## Fase 3. Revisión
- `node scripts/revisar.js web <carpeta-capturas>`: capturas en escritorio y celular de todas las páginas; revisa imágenes, `alt`, desborde, `h1`, enlaces y consola. (Con `loading="lazy"` una imagen puede salir «rota» sin estarlo.)
- Mirar las capturas. Comprobar que el único llamado sea WhatsApp y que los placeholders estén en amarillo.
- Señalar al usuario: secciones vacías, datos contradictorios y placeholders que el público verá.

## Fase 4. Vercel (equipo `gamoyach-7895`, `team_HkW8xUNf2wZD6iN4hioVwZ0T`)
1. ⚠️ Crear el proyecto **desde el repositorio**: `create_git_project` con `repo: gamoyach/<Cliente>`, `rootDirectory: web`, `teamId`. (Un proyecto creado sin repositorio no publica con `git push`, y no se puede conectar por API: hay que hacerlo en el panel, Settings → Git.)
2. Ajustes: Root Directory `web`, Framework Other, sin build; rama de producción en Settings → Environments → Production → Branch Tracking.
3. ⚠️ Protección: por defecto `<proyecto>.vercel.app` pide iniciar sesión. Para que el cliente revise sin cuenta: `update_project` con `ssoProtection: {deploymentType: "preview"}` (requiere la aprobación del usuario).
4. Comprobar: commit pequeño → `list_deployments` muestra uno nuevo de producción en estado READY. Mostrar con `open_deployments`.
5. Para abrir el sitio desde la sesión, pedir con `update_environment` que se permitan `<proyecto>.vercel.app` y `<dominio>.cl`.

## Fase 5. Dominio .cl
⚠️ Orden obligatorio. Si se agrega en Vercel por el método A/CNAME y después se cambian los servidores de nombre, Vercel queda sin zona DNS: los DNS responden REFUSED y el panel dice «DNS zone not enabled for <dominio>. Cannot solve dns-01 ACME cert challenge». No se arregla por API (`invalid_zone`): hay que quitar el dominio del proyecto y del equipo y volver a agregarlo.

1. En Vercel: proyecto → Settings → Domains → Add `<dominio>.cl` (con `www` → raíz, 308) y elegir **Nameservers / Vercel DNS**.
2. En clientes.nic.cl: servidores de nombre `ns1.vercel-dns.com` y `ns2.vercel-dns.com`.
3. Comprobar:
   - Whois: `curl -s "https://www.nic.cl/registry/Whois.do?d=<dominio>.cl"` → «Servidor de Nombre».
   - DNS: `curl -s "https://dns.google/resolve?name=<dominio>.cl&type=A"` → `Status 0` con IPs. `Status 2` + «refused» = zona no activada.
   - Vercel: `get_domain` → `zone: true`; `get_domain_config` → `misconfigured: false`.
   - `curl -I https://<dominio>.cl` → 200, y `www` → 308 a la raíz.
4. Al funcionar el dominio, la vista previa con foto en WhatsApp empieza a funcionar (usa `og:image` del dominio).

## Fase 6. Entrega
- Actualizar `README.md` (datos, IDs de Vercel, ramas, historial), `PENDIENTES.md` y un `CLAUDE.md` con el contexto del cliente.
- Dar al usuario: dirección pública, enlace del panel de Vercel y lista de pendientes para el cliente.

### Manuales para el cliente (NIC.cl)
1. Generar el manual personalizado a partir de `plantilla/manuales/manual-nic-cl.md`, reemplazando `{{DOMINIO}}`, `{{TITULAR}}`, `{{MARCA}}`, `{{FECHA}}`, `{{URL_VERCEL}}`, `{{VENCIMIENTO}}` (del whois de NIC) y `{{CONTACTO_SOPORTE}}`. Guardarlo en el repositorio del cliente como `docs/manual-nic-cl.md` y comprobar que no queden `{{…}}`.
2. Si el cliente ya cambió los servidores de nombre, omitir el paso 2 del manual o marcarlo como hecho.
3. Convertirlo a PDF o Word para enviarlo (skills `pdf` o `docx`), con un lenguaje sin tecnicismos.
4. Preparar el correo al cliente como **borrador** (Gmail `create_draft`) con el manual adjunto, la dirección del sitio y la lista de pendientes que el cliente debe confirmar.
5. **Antes de enviar, mostrar el borrador al usuario y pedir confirmación explícita.** Enviar solo con su aprobación; nunca pedir ni guardar contraseñas del cliente.

## Archivos de la skill
- `plantilla/sitio/construir.py`: arma las páginas; datos del cliente en un bloque al inicio.
- `plantilla/sitio/paginas/`: páginas de partida con placeholders.
- `plantilla/estilo.css`: estilos base (origen: Paisagroup), para adaptar a cada marca.
- `plantilla/manuales/manual-nic-cl.md`: manual para el titular del dominio (servidores de nombre, comprobación y qué hacer si falla).
- `scripts/revisar.js`: revisión con Playwright.
- `referencias/guia-completa.md`: guía detallada con el caso Paisagroup.
