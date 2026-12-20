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

DOMINIO = "https://paisagroup.cl"
WA = "https://wa.me/56974707416"
CTA = "Envía fotos de tu jardín por WhatsApp"
ICONO_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a9 9 0 0 1-13.5 7.8L3 21l1.3-4.4A9 9 0 1 1 21 12z"/></svg>'

MENU = [
    ("servicios", "index.html#servicios", "Servicios"),
    ("proyectos", "galeria.html", "Proyectos"),
    ("valores", "valores.html", "Valores"),
    ("nosotros", "nosotros.html", "Nosotros"),
]
MENU_MOVIL = [
    ("index.html", "Inicio"),
    ("paisajismo.html", "Paisajismo"),
    ("riego.html", "Riego eficiente"),
    ("costa.html", "Jardines de costa"),
    ("galeria.html", "Proyectos"),
    ("valores.html", "Valores y preguntas"),
    ("nosotros.html", "Nosotros"),
]


def boton(clase="btn", corto=False):
    texto = f'<span class="largo">{CTA}</span><span class="corto">WhatsApp</span>' if corto else CTA
    return f'<a class="{clase}" href="{WA}" aria-label="{CTA}">{ICONO_WA}{texto}</a>'


def cabecera(activo):
    actual = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{actual if k == activo else ""}>{t}</a>' for k, h, t in MENU)
    movil = "".join(f'<a href="{h}">{t}</a>' for h, t in MENU_MOVIL)
    return f"""<header class="cab">
  <div class="wrap">
    <a class="logo" href="index.html"><img src="img/logo_blanco.png" alt="" width="40" height="36"><span>PAISAGROUP</span></a>
    <nav aria-label="Principal">{nav}</nav>
    <details class="menu"><summary>Menú</summary><div>{movil}</div></details>
    {boton("btn claro", corto=True)}
  </div>
</header>"""


CIERRE = f"""<section class="cierre" id="contacto">
  <div class="wrap">
    <div>
      <h2>Empieza con unas fotos</h2>
      <p>Envíanos fotos de tu jardín, con medidas aproximadas si las tienes. Te respondemos con un informe y una cotización preliminar, y agendamos la visita.</p>
      {boton("btn claro")}
    </div>
    <dl>
      <div><dt>Horario</dt><dd>Lunes a viernes 9:00–18:00 · Sábado 9:30–15:00</dd></div>
      <div><dt>Cobertura</dt><dd>Región Metropolitana, Coquimbo, Valparaíso y O’Higgins (Pichilemu y Puertecillo)</dd></div>
      <div><dt>Correo</dt><dd>jmoya@paisagroup.cl</dd></div>
    </dl>
  </div>
</section>"""

PIE = """<footer class="pie">
  <div class="wrap">
    <span>Paisajismo sustentable y riego eficiente con criterio agronómico.</span>
    <nav aria-label="Pie"><a href="paisajismo.html">Paisajismo</a><a href="riego.html">Riego eficiente</a><a href="costa.html">Costa</a><a href="galeria.html">Proyectos</a><a href="valores.html">Valores</a><a href="nosotros.html">Nosotros</a></nav>
    <div class="base"><span>© 2026 Paisagroup</span><span>Fotos: obras de Paisagroup</span></div>
  </div>
</footer>"""


def meta(fuente, clave, defecto=""):
    m = re.search(rf"<!--\s*{clave}:\s*(.*?)\s*-->", fuente)
    return m.group(1) if m else defecto


def armar(ruta):
    fuente = ruta.read_text(encoding="utf-8")
    titulo = meta(fuente, "titulo", "Paisagroup")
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
<meta property="og:site_name" content="Paisagroup">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descripcion}">
<meta property="og:image" content="{DOMINIO}/img/obras/prado-terraza.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/logo_blanco.png">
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
