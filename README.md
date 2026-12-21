# Menú de 400 Grados

Página del menú de 400 Grados (pizza neonapolitana, San Francisco de Heredia): Comida, Snacks, Café y Bebidas, para celular y escritorio.

- `menu.json`: todos los textos y precios (precio sin impuestos `base` y con IVA y servicio `total`, en colones).
- `build.py`: genera `index.html` desde `menu.json` (`python3 build.py`).
- `styles.css`, `nav.js`: diseño y la barra que marca la sección que se está viendo.
- `img/`: ilustraciones tomadas de los PDF del restaurante.
- `fonts/`: Archivo y Newsreader (SIL Open Font License), servidas desde aquí, sin terceros.

Para cambiar un precio: edita `menu.json` y sube el cambio a `main`; el workflow vuelve a generar y publicar la página en GitHub Pages.
