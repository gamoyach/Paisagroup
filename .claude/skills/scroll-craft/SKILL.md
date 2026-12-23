---
name: scroll-craft
description: Capas vivas al hacer scroll en la web de Paisagroup: parallax sutil de planos (fotos de obras en el héroe), apariciones al entrar en pantalla y progreso ligado al scroll, con CSS scroll-driven animations y sin dañar rendimiento ni accesibilidad. Úsala cuando pidan "que la página tenga vida al bajar", "parallax", "capas al hacer scroll", "efecto de profundidad" o al revisar animaciones atadas al scroll.
---

# Scroll Craft · capas vivas al bajar

La página debe sentirse con profundidad, no mareadora. El texto nunca se mueve con el scroll: se mueven los **planos de fondo**.

## Técnica preferida: CSS scroll-driven animations
```css
@media (prefers-reduced-motion: no-preference) and (min-width: 768px) {
  @supports (animation-timeline: scroll()) {
    .capa { animation: capa linear both; animation-timeline: scroll(root); animation-range: 0 640px; }
  }
}
@keyframes capa { to { transform: translateY(var(--capa)); } }
```
- `scroll(root)` para el héroe; `view()` para elementos que se animan al cruzar la pantalla (`animation-range: entry 0% cover 40%`).
- Sin `@supports`, la página queda estática y correcta (mejora progresiva). JS solo si es imprescindible, con `requestAnimationFrame` y `passive: true`.

## Reglas de capas
1. **2–3 planos como máximo**, cada uno con distinta velocidad: fondo lento (desplazamiento 20–40 px), frente en sentido contrario o más rápido. En la portada: las dos fotos del héroe (`.portada .fotos`) se mueven a distinta velocidad.
2. Desplazamientos pequeños (≤ 60 px) y curva `linear` (el scroll ya es la curva).
3. Solo `transform` y `opacity`; capas con `pointer-events: none` y `will-change` solo en lo que se anima.
4. Apariciones al entrar: preferir **solo desplazamiento** (≤ 18 px), sin `opacity: 0`: con `view()` lo que está fuera de pantalla queda transparente y sale en blanco en capturas de página completa, al imprimir o en vistas previas. Si se usa opacidad, que parta de ≥ 0,6. El contenido debe ser visible sin JS y con movimiento reducido; agregar `@media print` sin animaciones.
5. Desactivar en celular (< 768 px) si cuesta rendimiento o tapa contenido.
6. Nunca secuestrar el scroll (scroll-jacking), ni "pin" largos, ni snap forzado en páginas de contenido.
7. Nada de capas decorativas inventadas: solo fotos reales de obras o elementos de la paleta (`paisagroup-taste`).

## Verificación
- Playwright: capturas a scroll 0, 320 y 640 px en 1440 px; comparar que las capas se desplacen y el texto no.
- Con `reducedMotion: 'reduce'`: capas quietas y todo visible.
- Sin desborde horizontal ni saltos de diseño (CLS).
