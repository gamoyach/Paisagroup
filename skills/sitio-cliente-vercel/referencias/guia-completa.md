# Guía: sitio de un cliente nuevo, de GitHub a Vercel con dominio .cl

Lo aprendido al publicar Paisagroup (diciembre 2026). Pensada para que Claude (u otra persona) la siga paso a paso con el próximo cliente. Los errores que costaron tiempo están marcados con ⚠️.

## 0. Datos que hay que pedir al cliente antes de empezar
- Nombre de la marca, dominio deseado y titular del dominio en NIC Chile (acceso a clientes.nic.cl).
- WhatsApp y correo de contacto; horario y cobertura.
- Valores y letra chica **textuales** (se publican tal cual).
- Logo (idealmente vectorial y una versión oscura para favicon), fotos propias de obras, foto del responsable.
- Qué datos faltan: se publican como placeholder resaltado (`<span class="mark">…</span>`), nunca inventados.

## 1. Repositorio en GitHub
- Un repositorio por cliente en la cuenta `gamoyach`, por ejemplo `gamoyach/<Cliente>`.
- Desde una sesión de Claude Code en la nube: `gh api user/repos -f name=<Cliente> -F private=true` y luego adjuntarlo a la sesión (`add_repo`).
- Estructura que funcionó en Paisagroup (sitio estático, sin framework):
  - `sitio/paginas/*.html`: contenido de cada página, con metadatos en comentarios (`titulo`, `descripcion`, `activo`, `cierre`).
  - `sitio/construir.py`: agrega cabecera, cierre de contacto y pie comunes; escribe `web/*.html`, `web/sitemap.xml` y `web/robots.txt`. Se ejecuta tras cada cambio: `python3 sitio/construir.py`.
  - `web/`: lo que se publica (HTML, `estilo.css`, `img/`).
  - `README.md` (reglas y datos del cliente) y `PENDIENTES.md` (lo que falta confirmar).
- Copiar `sitio/construir.py` de Paisagroup como punto de partida y cambiar `DOMINIO`, `WA`, `CTA`, menú, cierre y pie.

## 2. Proyecto en Vercel (equipo `gamoyach-7895`, id `team_HkW8xUNf2wZD6iN4hioVwZ0T`)
⚠️ En Paisagroup el proyecto se creó **sin** repositorio conectado: los `git push` no publicaban nada y hubo que conectarlo a mano en el panel. La herramienta de Vercel no conecta un repositorio a un proyecto que ya existe.

Hacerlo así desde el inicio:
1. Subir primero el código a GitHub, en la rama que será producción.
2. Crear el proyecto **desde el repositorio** (herramienta `create_git_project`, con `repo: gamoyach/<Cliente>`, `rootDirectory: web`, `teamId` del equipo), o en el panel con «Add New → Project → Import Git Repository».
3. Ajustes del proyecto:
   - Root Directory: `web`. Framework Preset: Other, sin comando de build.
   - Rama de producción: la rama que se use (Settings → Environments → Production → Branch Tracking).
4. ⚠️ Protección: por defecto Vercel pide iniciar sesión incluso en `<proyecto>.vercel.app` (`ssoProtection: all_except_custom_domains`). Para que el cliente revise antes de tener dominio, dejarla solo para versiones de prueba: `update_project` con `ssoProtection: {deploymentType: "preview"}`. Esa llamada requiere aprobación del usuario.
5. Comprobar con un commit pequeño a la rama de producción que se publica solo (`list_deployments`).

## 3. Dominio .cl (NIC Chile) con DNS de Vercel
⚠️ El error de Paisagroup: el dominio se agregó en Vercel por el método de registros A/CNAME, así que Vercel lo dejó **sin zona DNS** (`zone: false`). Después se cambiaron los servidores de nombre en NIC Chile a Vercel y los DNS de Vercel respondían REFUSED. El panel mostraba: «DNS zone not enabled for <dominio>. Cannot solve dns-01 ACME cert challenge». No se puede arreglar por API (crear registros falla con `invalid_zone`); hay que quitar el dominio del proyecto y del equipo y agregarlo de nuevo eligiendo **Nameservers / Vercel DNS**.

Orden correcto:
1. En Vercel, proyecto → Settings → Domains → Add: `<dominio>.cl`, con redirección de `www` al dominio sin www (308). Cuando pregunte el método, elegir **Nameservers (Vercel DNS)**.
2. En clientes.nic.cl, en el dominio, cambiar los servidores de nombre a `ns1.vercel-dns.com` y `ns2.vercel-dns.com`.
3. Esperar a que Vercel verifique y emita el certificado (minutos a pocas horas).

Comprobaciones (los hosts `dns.google` y `www.nic.cl` están permitidos en el entorno):
- Whois NIC: `curl -s "https://www.nic.cl/registry/Whois.do?d=<dominio>.cl"` y buscar «Servidor de Nombre».
- Resolución: `curl -s "https://dns.google/resolve?name=<dominio>.cl&type=A"`. `Status 0` con IPs = bien; `Status 2` + «Name servers refused query» = zona no activada en Vercel.
- Vercel: `get_domain` → `zone` debe ser `true`; `get_domain_config` → `misconfigured: false`.
- Para abrir el sitio desde la sesión, agregar `<dominio>.cl` y `<proyecto>.vercel.app` a los hosts permitidos del entorno (`update_environment`).

## 4. Revisión antes de entregar
- Playwright (ya instalado): capturas de cada página en escritorio (1366) y celular (390); revisar imágenes rotas, `alt`, desborde horizontal y un solo `h1`. Las imágenes con `loading="lazy"` pueden salir como «rotas» sin estarlo.
- `og:image` con URL **absoluta** (`https://<dominio>/img/...`): si es relativa, WhatsApp no muestra la foto al compartir el enlace. La vista previa funciona recién cuando el dominio responde.
- `canonical`, `sitemap.xml` y `robots.txt` (los genera `construir.py`).
- Recorrer `PENDIENTES.md` con el cliente: placeholders visibles, secciones vacías (en Paisagroup, Australia) y datos contradictorios (en Paisagroup, «4 UF/mes» con «periodicidad por confirmar»).

## 5. Reglas de contenido que se mantienen entre clientes
- Un solo llamado a la acción (WhatsApp, `https://wa.me/<número>`); sin formularios salvo que el cliente lo pida.
- No inventar fotos, especies, testimonios ni cifras. Lo no confirmado va como placeholder resaltado; las imágenes ajenas, marcadas «Imagen referencial».
- Valores y letra chica textuales.
- No mezclar con la marca ni los archivos de JustIA Comunidad.
