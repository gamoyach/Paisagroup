---
name: paisagroup-taste
description: Criterio de gusto visual para la web de Paisagroup (paisajismo y riego eficiente): paleta bosque/arena/crema, Montserrat liviana en títulos, fotos reales de obras, mucho aire y un solo llamado a WhatsApp. Úsala antes de diseñar o retocar cualquier sección de paisagroup.cl, o cuando pidan "más fino", "más profesional", "taste" o "con la marca de Paisagroup".
---

# Taste · Paisagroup

Sitio sobrio y editorial: el protagonista son los jardines (fotos reales), no la interfaz. No mezclar con la marca de JustIA Comunidad ni de otros clientes.

## Tokens (en `web/estilo.css` `:root`)
| Token | Valor | Uso |
|---|---|---|
| `--bosque` / `--bosque2` | #14231C / #1C3027 | Cabecera, cierre, botón principal |
| `--arena` | #C9B183 | Acento: subrayados, foco, botón sobre fondo oscuro |
| `--arena-osc` | #7A6440 | Etiquetas (kicker) sobre fondo claro |
| `--crema` / `--papel` | #F1EDE6 / #FAF8F4 | Fondos |
| `--tinta` / `--suave` | #1E2A23 / #58615B | Texto principal / secundario |
| `--linea` | #DCD4C5 | Separadores |
| `.mark` | #FFF1C9 / #6B4A00 | Solo datos por confirmar |

## Principios
1. **Un solo llamado a la acción**: «Envía fotos de tu jardín por WhatsApp». Ningún otro botón compite; los demás son enlaces (`.enlace`).
2. **Tipografía**: Montserrat; títulos en peso 300 grandes, h3 en 600; etiquetas en mayúsculas con tracking .14em. No sumar otra familia.
3. **Aire**: secciones con mucho espacio vertical (`.sec`), separadas por líneas finas; ancho de lectura ≤ 58–65 caracteres.
4. **Fotos reales** de obras, proporción 4:5 en grilla, esquinas casi rectas (4 px). Sin stock ni renders sin confirmar; lo ajeno, rotulado «Imagen referencial».
5. **Detalles**: subrayados arena en enlaces, separadores `--linea`, sin sombras ni degradés.
6. **Contenido**: valores y letra chica textuales; nada inventado (especies, cifras, testimonios).

## Antipatrones
- Colores nuevos (azules, verdes saturados), sombras pesadas, tarjetas con borde y sombra a la vez.
- Más de un botón relleno por pantalla; formularios.
- Iconos decorativos de varias familias; textos centrados largos.
