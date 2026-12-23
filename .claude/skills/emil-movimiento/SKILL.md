---
name: emil-movimiento
description: Curvas y duraciones reales para animaciones e interacciones web, al estilo de Emil Kowalski: easing correcto según el tipo de movimiento, duraciones cortas, transform/opacity, retroalimentación al presionar y respeto por prefers-reduced-motion. Úsala al agregar o revisar transiciones, hovers, menús, modales, apariciones al hacer scroll o cualquier animación en la web de Paisagroup, o cuando algo "se sienta lento", "brusco" o "barato".
---

# Movimiento: curvas y duraciones reales

Regla de oro: **la animación sirve a la interacción, no al adorno**. Si no explica un cambio de estado o da respuesta a una acción, se quita.

## Curvas (variables `--ease-out` y `--ease-in-out` en `web/estilo.css`)
- `--ease-out: cubic-bezier(.23, 1, .32, 1)` → para todo lo que **entra o responde** a la persona (aparecer, abrir menú, hover, presionar). Arranca rápido: se siente inmediato.
- `--ease-in-out: cubic-bezier(.77, 0, .175, 1)` → para lo que **se mueve dentro de la pantalla** de un lugar a otro (carrusel, reordenar).
- `ease-in` casi nunca: hace que la interfaz se sienta lenta al empezar. Solo para algo que sale y no vuelve.
- `linear` solo para progreso continuo o animaciones atadas al scroll.

## Duraciones
| Qué | Duración |
|---|---|
| Presionar botón (scale .97), cambio de color, hover | 100–180 ms |
| Tooltip, menú desplegable, foco | 150–200 ms |
| Modal, panel lateral, acordeón | 200–300 ms |
| Aparición de bloque al entrar en pantalla | 300–500 ms, una sola vez |
| Nada de interfaz | > 500 ms (salvo transiciones de página o ilustración) |

Salida más rápida que entrada (≈ 75 %). Interacciones frecuentes (menú, teclado) más cortas o sin animación.

## Reglas
1. Animar solo `transform` y `opacity` (y `clip-path`/`filter` con cuidado); nunca `width`, `height`, `top`, `left` ni `margin`.
2. Presionar: `:active { transform: scale(.97) }` con 100–150 ms `--ease-out`. Nunca escalar a 0: aparecer desde `scale(.95)` + `opacity: 0`.
3. Hover solo en dispositivos con puntero: `@media (hover: hover) and (pointer: fine)`.
4. Origen coherente: menús y popovers crecen desde su disparador (`transform-origin`).
5. Escalonado (stagger) corto: 30–80 ms entre elementos, máximo ~6 elementos.
6. Interrumpible: preferir transiciones CSS (se pueden revertir a mitad) a keyframes para estados.
7. `prefers-reduced-motion: reduce` → sin desplazamientos ni escalas; se mantiene solo opacidad o nada. El contenido debe verse completo aunque la animación no corra (nunca dejar `opacity: 0` sin alternativa: si la animación no corre, el contenido debe quedar visible).
8. Nada de animación en el primer pintado del contenido principal (LCP): el héroe se ve de inmediato.

## Revisión
- Buscar en el CSS `transition:` y `animation:`; comprobar curva, duración y propiedades.
- Probar en Playwright con `reducedMotion: 'reduce'` que todo el contenido sea visible.
