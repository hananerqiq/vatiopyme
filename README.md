# Web pública de Vatio Pyme

Web comercial para cliente final (pymes, autónomos y hogares) con comparador de facturas de luz.

- Páginas estáticas generadas con `python3 tools/build.py` (cabecera, pie, SEO, sitemap y robots comunes). Edita los textos en `tools/build.py` y vuelve a ejecutarlo.
- Comparador: `assets/comparador.js` llama a la API pública `/api/web` de la app de canales (`vatiopyme-canales`), que lee la factura con IA, calcula en el servidor y guarda las solicitudes en la bandeja de backoffice.
- Dominio: cambia `SITE_URL` (variable de entorno al construir) cuando haya dominio propio y añade ese dominio a `WEB_ORIGINS` en la app de canales.
