# Alfombras de África

Web catálogo (sin tienda online) de alfombras de piel africana, publicada con GitHub Pages.

- `index.html`: portada con slider y colección
- `hogar/`, `oficina/`, `decoracion/`: categorías
- `alfombras/<especie>/`: una página por piel
- `src/`: generador. Para cambiar precios o textos, edita `src/data.py` y ejecuta `python3 src/build.py .`

## Dominio

- `CNAME` publica la web en https://alfombrasdeafrica.com (GitHub Pages).
- Las fotos se copian de la web antigua a `assets/img/` con la acción **Copiar fotos de la web antigua** (pestaña Actions → Run workflow). Hay que ejecutarla **antes** de cambiar el DNS, mientras la tienda antigua sigue en línea.
