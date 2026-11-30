# Frutiger Aero

Una web nostálgica que explica qué fue el **Frutiger Aero**, la estética de cristal, agua y cielo azul que dominó las pantallas entre 2004 y 2013.

Toda la página es un escritorio de 2009: pantalla de arranque, ventanas de cristal, barra de tareas con menú Inicio, gadgets, burbujas que se pueden explotar, cronología con scroll horizontal y un laboratorio que compara el estilo Aero con el diseño plano.

## Estructura

- `index.html`: la página final, autocontenida (es la que sirve GitHub Pages).
- `src/page.html`: el código fuente que se edita.
- `vendor/`: GSAP 3.13 (ScrollTrigger, SplitText) y Lenis 1.1.20.
- `build.py`: integra las librerías de `vendor/` dentro de `index.html`.

## Editar

```bash
python3 build.py
```

Después de cambiar `src/page.html`, ejecuta el build y abre `index.html` en el navegador.
