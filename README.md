# Servi-Repuestos, S.A. — sitio web

Sitio estático de **Servi-Repuestos, S.A.** (repuestos automotrices, Guatemala), publicado con GitHub Pages.

| | |
|---|---|
| Demo actual | https://germanaugustosajchecabrera.github.io/servirepuestos/ |
| Dominio | `servirepuestos.com.gt`: registrado en registro.gt (www.gt), vence el 15-dic-2027 |
| DNS | Cloudflare (plan Free); los servidores NS se configuran en registro.gt |
| Titular del dominio | SERVI REPUESTOS S A · contacto administrativo y técnico: German Sajche |
| Cliente | Sebastián Pineda |
| WhatsApp de cotizaciones | +502 4158-3903 |

## Estructura

```
index.html            Inicio: banner, sucursales y cotizar por WhatsApp
repuestos/            Un banner con imágenes por cada categoría
promociones/          Producto destacado y ofertas (se ocultan solas al vencer)
nosotros/             Quiénes somos, atención a talleres y por qué elegirnos
404.html              Página de error
css/ js/ img/         Estilos, scripts e imágenes (generados o copiados por el build)
fuente/               Código fuente: aquí se edita todo
  build.py            Datos del negocio y plantillas de cada página
  site.css            Estilos (colores de marca, tipografía)
  site.js             WhatsApp, fecha de fin de promociones, redes sociales, banners
```

**No edites los `.html` a mano:** se sobrescriben. Cambia lo que necesites en `fuente/` y regenera el sitio.

## Cambios frecuentes

| Quiero cambiar… | Dónde |
|---|---|
| Número de WhatsApp, redes sociales | `fuente/site.js` → `CONFIG` |
| Fecha en que se ocultan las promociones | `fuente/site.js` → `CONFIG.promoHasta` |
| Sucursales, teléfonos, horario | `fuente/build.py` → `SUCURSALES`, `HORARIO` |
| Fotos que rotan en cada categoría | `fuente/build.py` → `PRODUCTOS` (las fotos van en `img/`) |
| Categorías, otras líneas, marcas | `fuente/build.py` → `CATEGORIAS`, `OTRAS`, `MARCAS` |
| Ofertas de temporada | `fuente/build.py` → `PROMOS` |
| Colores | `fuente/site.css` → `:root` |

## Regenerar y publicar

```bash
python3 fuente/build.py     # regenera los .html, css/ y js/
python3 -m http.server      # vista previa en http://localhost:8000
git add -A && git commit -m "Descripción del cambio" && git push
```

GitHub Pages publica automáticamente en 1 o 2 minutos.

## Cambio al dominio propio (pendiente)

1. Agregar `servirepuestos.com.gt` en Cloudflare y poner sus 2 servidores NS en www.gt (Procedimientos → Cambio de Datos).
2. En Cloudflare, crear 4 registros `A` para `@` apuntando a `185.199.108.153`, `185.199.109.153`, `185.199.110.153` y `185.199.111.153`, y un `CNAME` para `www` apuntando a `germanaugustosajchecabrera.github.io`. Todos en modo **DNS only** (nube gris).
3. En `fuente/build.py`, cambiar `BASE = '/'`, regenerar y crear el archivo `CNAME` con `servirepuestos.com.gt`.
4. En Settings → Pages del repo, poner el dominio propio y activar **Enforce HTTPS**.
