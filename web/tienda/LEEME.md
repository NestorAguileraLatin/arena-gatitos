# Tienda "lujo claro"

- `fuente.html`: código de la tienda. Las imágenes van como {{LOGO}}, {{EASY}}, {{TURBO}}.
- `build.py`: arma `index.html` con las imágenes incluidas.
- `index.html`: tienda lista para publicar.

La tienda lee la planilla "Tienda Arena de gatitos" (pestañas Productos y Configuración,
publicadas como CSV). Si la planilla no responde, usa los precios guardados en el código.
La pestaña Costos nunca se publica.
