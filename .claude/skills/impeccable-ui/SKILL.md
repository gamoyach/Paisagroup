---
name: impeccable-ui
description: Auditoría y criterio de interfaz para dejar la web de Paisagroup impecable: jerarquía, alineación, espaciado, contraste, estados, accesibilidad, celular y detalles finos. Úsala cuando pidan "audita la página", "revisa la UI", "qué está mal", "pulir", "dejarla impecable", antes de publicar un cambio visual o tras un rediseño.
---

# Impeccable · criterio y auditoría UI

Objetivo: encontrar y corregir todo lo que hace que la página se sienta descuidada. Se audita con evidencia (capturas y mediciones de `playwright-revisar`), no de memoria.

## Flujo
1. **Capturar**: todas las páginas en 1440, 768 y 390 px (`playwright-revisar`).
2. **Auditar** con la lista de abajo; cada hallazgo con página, sección, severidad y evidencia.
3. **Priorizar**: Crítico (rompe uso o accesibilidad) → Alto (se nota a primera vista) → Medio → Detalle.
4. **Corregir** en la fuente (`sitio/paginas/*.html`, `sitio/construir.py` y `web/estilo.css`; nunca solo en `web/*.html`). Regenerar con `python3 sitio/construir.py`.
5. **Verificar** con nuevas capturas y repetir la auditoría sobre lo tocado.

## Lista de auditoría
**Jerarquía y lectura**
- Un `h1` por página; títulos que se leen solos; bajadas de 1–2 líneas; ancho de párrafo ≤ 75 caracteres.
- Un CTA principal por bloque, visible sin buscarlo.

**Alineación y espaciado**
- Bordes izquierdos alineados en una misma columna; nada "casi" alineado.
- Espaciados de una escala (4/8); separación entre secciones mayor que dentro.
- Alturas iguales en tarjetas de una misma fila; textos que no empujan botones a distintas alturas.

**Contraste y color**
- Texto ≥ 4,5:1 (≥ 3:1 en texto grande e íconos). Nada de gris claro sobre fondo claro.
- Colores solo de la paleta de Paisagroup (`paisagroup-taste`).

**Estados e interacción**
- Hover, foco visible (`:focus-visible` con contorno), activo y deshabilitado en botones, enlaces y campos.
- Áreas táctiles ≥ 44×44 px en celular.
- Formularios con etiqueta, mensajes de error cerca del campo y estados de envío.

**Celular**
- Sin desborde horizontal; menú usable; botones al ancho cómodo; textos ≥ 16 px en campos (evita zoom en iOS).

**Detalles finos**
- Comillas y tildes correctas, sin viudas en títulos (`text-wrap: balance`), números con formato chileno.
- Imágenes nítidas, proporción correcta, `alt` útil, `width`/`height` para evitar saltos (CLS).
- Íconos de una sola familia y del mismo tamaño óptico.
- Movimiento solo con propósito y respetando `prefers-reduced-motion` (`emil-movimiento`).

**Técnico**
- Sin errores de consola ni recursos 404; enlaces internos válidos; `title`, `description` y `og:image` absolutos.

## Entrega
Tabla de hallazgos (severidad · página · problema · corrección), cambios hechos y capturas antes/después. Lo que requiera decisión del usuario (marca, valores, letra chica, especies) se lista aparte, sin cambiarlo.
