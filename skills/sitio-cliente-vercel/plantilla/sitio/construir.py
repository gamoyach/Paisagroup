#!/usr/bin/env python3
"""Arma las páginas de web/ a partir de sitio/paginas/*.html.

Cada página fuente empieza con metadatos en comentarios:
  <!-- titulo: ... -->       título de la pestaña
  <!-- descripcion: ... -->  meta description
  <!-- activo: valores -->   ítem del menú marcado (opcional)
  <!-- cierre: no -->        omite el bloque final de contacto (opcional)
El resto es el contenido de <main>. Cabecera, cierre y pie son comunes.

Uso: python3 sitio/construir.py
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FUENTE = RAIZ / "sitio" / "paginas"
SALIDA = RAIZ / "web"

# ---- Datos del cliente: cambiar solo este bloque -------------------------
MARCA = "NombreMarca"                      # como se escribe en textos
MARCA_LOGO = "NOMBREMARCA"                 # texto junto al logo
DOMINIO = "https://dominio.cl"             # sin barra final
WA = "https://wa.me/569XXXXXXXX"           # solo dígitos, con 56
CTA = "Escríbenos por WhatsApp"            # el único llamado a la acción
CORREO = "contacto@dominio.cl"
HORARIO = "Lunes a viernes 9:00–18:00"
COBERTURA = "Región Metropolitana"
CIERRE_TITULO = "Conversemos"
CIERRE_TEXTO = "Cuéntanos qué necesitas y te respondemos con una cotización preliminar."
OG_IMAGEN = "img/portada.jpg"              # ruta dentro de web/, se publica absoluta
LOGO = "img/logo.png"
PIE_LEMA = "Lema corto de la marca."
PIE_CREDITO = f"Fotos: trabajos de {MARCA}"
# ---------------------------------------------------------------------------
ICONO_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a9 9 0 0 1-13.5 7.8L3 21l1.3-4.4A9 9 0 1 1 21 12z"/></svg>'

MENU = [
    ("servicios", "index.html#servicios", "Servicios"),
    ("proyectos", "galeria.html", "Proyectos"),
    ("valores", "valores.html", "Valores"),
    ("nosotros", "nosotros.html", "Nosotros"),
]
# Una página por servicio: (archivo, nombre). Debe existir sitio/paginas/<archivo>.
SERVICIOS = [
    ("servicio-1.html", "Servicio 1"),
    ("servicio-2.html", "Servicio 2"),
]
MENU_MOVIL = [("index.html", "Inicio"), *SERVICIOS,
              ("galeria.html", "Proyectos"), ("valores.html", "Valores y preguntas"), ("nosotros.html", "Nosotros")]


def boton(clase="btn", corto=False):
    texto = f'<span class="largo">{CTA}</span><span class="corto">WhatsApp</span>' if corto else CTA
    return f'<a class="{clase}" href="{WA}" aria-label="{CTA}">{ICONO_WA}{texto}</a>'


def cabecera(activo):
    actual = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{actual if k == activo else ""}>{t}</a>' for k, h, t in MENU)
    movil = "".join(f'<a href="{h}">{t}</a>' for h, t in MENU_MOVIL)
    return f"""<header class="cab">
  <div class="wrap">
    <a class="logo" href="index.html"><img src="{LOGO}" alt="" width="40" height="36"><span>{MARCA_LOGO}</span></a>
    <nav aria-label="Principal">{nav}</nav>
    <details class="menu"><summary>Menú</summary><div>{movil}</div></details>
    {boton("btn claro", corto=True)}
  </div>
</header>"""


CIERRE = f"""<section class="cierre" id="contacto">
  <div class="wrap">
    <div>
      <h2>{CIERRE_TITULO}</h2>
      <p>{CIERRE_TEXTO}</p>
      {boton("btn claro")}
    </div>
    <dl>
      <div><dt>Horario</dt><dd>{HORARIO}</dd></div>
      <div><dt>Cobertura</dt><dd>{COBERTURA}</dd></div>
      <div><dt>Correo</dt><dd>{CORREO}</dd></div>
    </dl>
  </div>
</section>"""

PIE = f"""<footer class="pie">
  <div class="wrap">
    <span>{PIE_LEMA}</span>
    <nav aria-label="Pie">{"".join(f'<a href="{h}">{t}</a>' for h, t in MENU_MOVIL[1:])}</nav>
    <div class="base"><span>© 2026 {MARCA}</span><span>{PIE_CREDITO}</span></div>
  </div>
</footer>"""


def meta(fuente, clave, defecto=""):
    m = re.search(rf"<!--\s*{clave}:\s*(.*?)\s*-->", fuente)
    return m.group(1) if m else defecto


def armar(ruta):
    fuente = ruta.read_text(encoding="utf-8")
    titulo = meta(fuente, "titulo", MARCA)
    descripcion = meta(fuente, "descripcion")
    activo = meta(fuente, "activo")
    cuerpo = re.sub(r"^\s*(<!--\s*\w+:.*?-->\s*)+", "", fuente).strip()
    cuerpo = cuerpo.replace("{{CTA}}", boton()).replace("{{WA}}", WA)
    url = DOMINIO + "/" + ("" if ruta.name == "index.html" else ruta.name)
    cierre = "" if meta(fuente, "cierre") == "no" else CIERRE
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descripcion}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_CL">
<meta property="og:site_name" content="{MARCA}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descripcion}">
<meta property="og:image" content="{DOMINIO}/{OG_IMAGEN}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="estilo.css">
</head>
<body>
<!-- Generado por sitio/construir.py desde sitio/paginas/{ruta.name}. No editar aquí. -->
{cabecera(activo)}
<main>
{cuerpo}
</main>
{cierre}
{PIE}
</body>
</html>
"""


def main():
    rutas = sorted(FUENTE.glob("*.html"))
    for ruta in rutas:
        (SALIDA / ruta.name).write_text(armar(ruta), encoding="utf-8")
        print("web/" + ruta.name)
    urls = "".join(
        f"  <url><loc>{DOMINIO}/{'' if r.name == 'index.html' else r.name}</loc></url>\n" for r in rutas
    )
    (SALIDA / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n",
        encoding="utf-8",
    )
    (SALIDA / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n", encoding="utf-8")
    print("web/sitemap.xml\nweb/robots.txt")


if __name__ == "__main__":
    main()
