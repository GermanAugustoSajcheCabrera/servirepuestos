"""Genera el sitio de Servi-Repuestos, S.A. (páginas estáticas con CSS/JS compartidos)."""
import pathlib, html

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent  # la raíz del repo es lo que publica GitHub Pages
# Ruta base del sitio: '/servirepuestos/' mientras se usa el enlace de github.io; '/' con el dominio propio
BASE = '/'
SITE = 'https://servirepuestos.com.gt'
SCHEMA = ''
RUTAS = {'Inicio': '/', 'Repuestos': '/repuestos/', 'Promociones': '/promociones/', 'Nosotros': '/nosotros/'}
esc = html.escape

# ======================= DATOS =======================
SUCURSALES = [
  ("Petapa Central", "Avenida Petapa 4-29 Zona 12, Guatemala", ["2307-0107", "4158-3903", "3180-4485", "5553-6690"]),
  ("El Castaño", "Calzada San Juan, Centro Comercial El Castaño, Local 35, Zona 3 de Mixco", ["5491-3916", "5862-5915", "5553-5530"]),
  ("Aguilar Batres", "Calzada Aguilar Batres 26-39 Zona 12, Guatemala", ["4290-0927", "3003-8887", "3003-8188"]),
  ("Calle Martí", "Calle Martí 12-58 Zona 2, Guatemala", ["5374-0817", "3003-2322", "3003-5434"]),
  ("Metaterminal", "Centro Comercial Metaterminal, Local 9, Zona 18, Guatemala", ["4878-8092", "5553-6670", "3004-0825"]),
  ("Atanasio", "Centro Comercial Plaza Atanasio, Local 149, Zona 12, Guatemala", ["5626-9076", "3599-4745", "3004-2597"]),
]
# Foto de fachada de cada sucursal (img/sucursales/)
FOTOS_SUCURSAL = {
  "Petapa Central": "petapa-central.webp", "El Castaño": "el-castano.webp", "Aguilar Batres": "aguilar-batres.webp",
  "Calle Martí": "calle-marti.webp", "Metaterminal": "metaterminal.webp", "Atanasio": "atanasio.webp",
}
CATEGORIAS = [
  ("Frenos", "Pastillas, discos, calipers, líquido de frenos", "frenos"),
  ("Suspensión", "Amortiguadores, resortes, bujes, rótulas", "suspension"),
  ("Dirección", "Cremalleras, terminales, bombas, rótulas", "direccion"),
  ("Motor", "Pistones, anillos, válvulas, sellos, bomba de aceite", "motor"),
  ("Transmisión", "Sincronizadores, engranajes, retenes, sellos", "transmision"),
  ("Clutch", "Discos, platos, collarines, cables", "clutch"),
  ("Sistema eléctrico", "Baterías, alternadores, starters, sensores", "electrico"),
  ("Encendido", "Bujías, cables, bobinas, distribuidores", "encendido"),
]
# Imágenes que corren en el banner de cada categoría: (archivo en img/, nombre del producto)
PRODUCTOS = {
  "frenos": [("frenos.webp", "Discos y calipers"), ("p-pastillas.webp", "Pastillas de freno")],
  "suspension": [("suspension.webp", "Amortiguadores y resortes"), ("p-amortiguador.webp", "Amortiguadores"), ("promo-bujes-rogue.jpg", "Bujes de puente Nissan Rogue 2008–2018")],
  "direccion": [("direccion.webp", "Cremalleras y terminales")],
  "motor": [("motor.webp", "Partes de motor"), ("p-filtro.webp", "Filtros de aceite"), ("p-termostato.webp", "Termostatos")],
  "transmision": [("transmision.webp", "Engranajes y sincronizadores"), ("p-rodamiento.webp", "Rodamientos")],
  "clutch": [("clutch.webp", "Kits de clutch"), ("p-clutch.webp", "Discos y platos de clutch")],
  "electrico": [("electrico.webp", "Alternadores y starters"), ("p-bateria.webp", "Baterías")],
  "encendido": [("encendido.webp", "Bujías y bobinas"), ("p-bujias.webp", "Bujías")],
}
OTRAS = ["Enfriamiento", "Filtros", "Rodamientos", "Retenedores", "Lubricantes", "Accesorios"]
MARCAS = ["Toyota", "Honda", "Nissan", "Mazda", "Hyundai", "Kia", "Mitsubishi", "Ford", "Chevrolet", "Volkswagen", "Suzuki", "Isuzu"]
PROMOS = [("Pastillas de freno", "p-pastillas"), ("Filtros de aceite", "p-filtro"), ("Bujías", "p-bujias"), ("Baterías", "p-bateria")]
HORARIO = "Lun – Vie 8:00 a 17:00 · Sáb 8:00 a 13:00"

# ======================= ICONOS =======================
SVG_DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="wa" viewBox="0 0 24 24"><path fill="currentColor" d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.490.71.31 1.26.49 1.7.63.71.23 1.36.2 1.87.12.57-.08 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35ZM12.05 21.5h-.01a9.43 9.43 0 0 1-4.8-1.32l-.35-.2-3.57.93.96-3.48-.23-.36a9.4 9.4 0 0 1-1.44-5.02c0-5.2 4.24-9.44 9.45-9.44 2.52 0 4.89.99 6.67 2.77a9.37 9.37 0 0 1 2.76 6.68c0 5.2-4.24 9.44-9.44 9.44Zm8.04-17.48A11.3 11.3 0 0 0 12.04.7C5.78.7.68 5.8.68 12.06c0 2 .52 3.95 1.52 5.67L.58 23.62l6.03-1.58a11.33 11.33 0 0 0 5.430 1.38h.01c6.26 0 11.36-5.1 11.36-11.36 0-3.03-1.18-5.89-3.33-8.03Z"/></symbol>
  <symbol id="pin" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s-7-6.2-7-11.5a7 7 0 1 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></g></symbol>
  <symbol id="phone" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.8" d="M5 3h3l2 5-2.5 1.5a11 11 0 0 0 7 7L16 14l5 2v3a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2Z"/></symbol>
  <symbol id="clock" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></g></symbol>
  <symbol id="check" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" d="m5 12.5 4.5 4.5L19 7.5"/></symbol>
  <symbol id="arrow" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M5 12h14M13 6l6 6-6 6"/></symbol>
  <symbol id="car" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M3 16v-4l2-5h14l2 5v4"/><path d="M3 16h18v2H3z"/><circle cx="7" cy="18.5" r="1.5"/><circle cx="17" cy="18.5" r="1.5"/><path d="M5 12h14"/></g></symbol>
  <symbol id="gear" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1 7 17M17 7l2.1-2.1"/></g></symbol>
  <symbol id="camera" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 7h3l2-2h6l2 2h3v12H4z"/><circle cx="12" cy="13" r="3.5"/></g></symbol>
  <symbol id="chat" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12h5"/></g></symbol>
</svg>'''
SVG_DEFS = SVG_DEFS.replace('4.490.71', '4.49.71').replace('5.430 1.38', '5.43 1.38')

# ======================= PLANTILLA =======================
NAV = [("Inicio", ""), ("Repuestos", "repuestos/"), ("Promociones", "promociones/"), ("Nosotros", "nosotros/"), ("Sucursales", "#sucursales")]

def nav_links(r, active):
    out = []
    for label, href in NAV:
        url = (r + 'index.html' if href == '' else (r + href if not href.startswith('#') else r + href))
        if href.startswith('#'):
            url = (r if r else './') + href
        if href == '':
            url = r if r else './'
        cls = ' class="on"' if label == active else ''
        out.append(f'<a href="{url}"{cls}>{label}</a>')
    return '\n      '.join(out)

def _schema():
    import json
    tel = lambda t: '+502-' + t
    data = {
        "@context": "https://schema.org",
        "@type": "AutoPartsStore",
        "name": "Servi-Repuestos, S.A.",
        "slogan": "Nuestro servicio hace la diferencia",
        "url": SITE + "/",
        "logo": SITE + "/img/logo-white.png",
        "image": SITE + "/img/og-image.jpg",
        "telephone": tel(SUCURSALES[0][2][0]),
        "areaServed": "Guatemala",
        "openingHours": ["Mo-Fr 08:00-17:00", "Sa 08:00-13:00"],
        "sameAs": ["https://www.facebook.com/share/1A8jEdq4pQ/", "https://www.tiktok.com/@servirepuestos39"],
        "department": [{
            "@type": "AutoPartsStore",
            "name": "Servi-Repuestos " + n,
            "address": {"@type": "PostalAddress", "streetAddress": d, "addressCountry": "GT"},
            "telephone": tel(ts[0]),
            **({"image": SITE + "/img/sucursales/" + FOTOS_SUCURSAL[n]} if n in FOTOS_SUCURSAL else {}),
            "openingHours": ["Mo-Fr 08:00-17:00", "Sa 08:00-13:00"],
        } for n, d, ts in SUCURSALES],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'

def page(r, active, title, desc, body, extra_js=''):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#03265E">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_GT">
<meta property="og:site_name" content="Servi-Repuestos, S.A.">
<meta property="og:image" content="{SITE}/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
{f'<link rel="canonical" href="{SITE}{RUTAS[active]}">' + chr(10) + f'<meta property="og:url" content="{SITE}{RUTAS[active]}">' if active in RUTAS else ''}
{SCHEMA if active == 'Inicio' else ''}
<link rel="icon" href="{r}img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}css/site.css">
</head>
<body>
{SVG_DEFS}
<div class="topbar">
  <div class="wrap">
    <div class="items">
      <span><svg><use href="#check"/></svg> Repuestos para las principales marcas</span>
      <span><svg><use href="#check"/></svg> Asesoría para encontrar la pieza correcta</span>
      <span><svg><use href="#pin"/></svg> 6 sucursales en Guatemala</span>
    </div>
    <span><svg><use href="#clock"/></svg> {HORARIO}</span>
  </div>
</div>
<header>
  <div class="wrap">
    <a href="{r if r else './'}" class="brand" aria-label="Servi-Repuestos, S.A. — inicio"><img src="{r}img/logo-white.png" alt="Servi-Repuestos, S.A. — Nuestro servicio hace la diferencia"></a>
    <nav class="main">
      {nav_links(r, active)}
    </nav>
    <a class="btn btn-wa head-cta" data-wa="Hola Servi-Repuestos, quisiera cotizar un repuesto." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar</a>
    <button class="menu-btn" aria-label="Abrir menú" onclick="drawer(true)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button>
  </div>
  <div class="stripes" aria-hidden="true"><i></i><i></i></div>
</header>
<div class="drawer" id="drawer">
  <div class="top"><img src="{r}img/logo-white.png" alt="Servi-Repuestos"><button class="menu-btn" style="display:grid;margin:0" aria-label="Cerrar menú" onclick="drawer(false)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div>
  <nav onclick="drawer(false)">
      {nav_links(r, active)}
  </nav>
  <a class="btn btn-wa" data-wa="Hola Servi-Repuestos, quisiera cotizar un repuesto." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar por WhatsApp</a>
</div>
<main>
{body}
</main>
<footer>
  <div class="stripes" aria-hidden="true"><i></i><i></i></div>
  <div class="wrap">
    <div class="f-grid">
      <div>
        <img src="{r}img/logo-white.png" alt="Servi-Repuestos, S.A.">
        <p>Repuestos automotrices para las principales marcas de vehículos en Guatemala. Nuestro servicio hace la diferencia.</p>
        <div class="social" id="social"></div>
      </div>
      <div><h4>Navegación</h4><nav>
      {nav_links(r, '')}
      </nav></div>
      <div><h4>Horario</h4><p>Lunes a viernes<br>8:00 a 17:00</p><p style="margin-top:8px">Sábado<br>8:00 a 13:00</p>
        <a class="btn btn-wa" style="margin-top:18px" data-wa="Hola Servi-Repuestos, quisiera cotizar un repuesto." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> WhatsApp</a></div>
    </div>
    <div class="f-bottom"><span>© <span id="yr"></span> Servi-Repuestos, S.A. Todos los derechos reservados.</span><span>Guatemala</span></div>
  </div>
</footer>
<a class="wa-float" data-wa="Hola Servi-Repuestos, quisiera cotizar un repuesto." target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp"><svg><use href="#wa"/></svg><span>Cotizar</span></a>
<script src="{r}js/site.js"></script>
{extra_js}
</body>
</html>
'''

# ======================= BLOQUES =======================
def page_hero(r, kicker, title, sub, img, pos='center'):
    return f'''<section class="page-hero">
  <img src="{r}img/{img}" alt="" style="object-position:{pos}">
  <div class="wrap">
    <p class="crumbs"><a href="{r if r else './'}">Inicio</a> › {esc(kicker)}</p>
    <h1>{title}</h1>
    <p>{esc(sub)}</p>
  </div>
  <div class="stripes" aria-hidden="true"><i></i><i></i></div>
</section>'''

def sucursales_html(r=''):
    from urllib.parse import quote_plus
    def tels(ts): return ''.join(f'<a href="tel:+502{t.replace("-","")}">{t}</a>' for t in ts)
    cards = ''.join(f'''
      <div class="br reveal">
        {f'<a class="br-foto" href="{r}img/sucursales/{FOTOS_SUCURSAL[n]}" target="_blank" rel="noopener"><img src="{r}img/sucursales/{FOTOS_SUCURSAL[n]}" alt="Fachada de Servi-Repuestos {esc(n)}" loading="lazy" width="800" height="1067"></a>' if n in FOTOS_SUCURSAL else ''}
        <h3><svg><use href="#pin"/></svg> {esc(n)}</h3>
        <p>{esc(d)}</p>
        <p class="tels"><svg><use href="#phone"/></svg> {tels(ts)}</p>
        <div class="row">
          <a href="https://www.google.com/maps/search/?api=1&amp;query={quote_plus('Servirepuestos ' + d)}" target="_blank" rel="noopener"><svg><use href="#pin"/></svg> Cómo llegar</a>
          <a href="tel:+502{ts[0].replace("-","")}"><svg><use href="#phone"/></svg> Llamar</a>
        </div>
      </div>''' for n, d, ts in SUCURSALES)
    return f'''<section id="sucursales" class="sucursales">
  <div class="wrap">
    <div class="head reveal"><div><span class="kicker">Nuestras sucursales</span><h2>Visítanos en la sucursal <span class="hl">más cercana</span></h2></div>
    <p class="lead">Seis sucursales en la Ciudad de Guatemala y Mixco. Recoge tu repuesto en tienda o escríbenos antes para confirmar existencias.</p></div>
    <div class="branches">{cards}
    </div>
    <p class="hours reveal"><svg><use href="#clock"/></svg> Horario de todas las sucursales: <b>{HORARIO}</b></p>
  </div>
</section>'''

def cotizar_html():
    steps = [
      ("chat", "Escríbenos por WhatsApp", "Toca el botón y se abre el chat con un asesor de Servi-Repuestos."),
      ("car", "Cuéntanos de tu vehículo", "Marca, modelo, año y motor. Si puedes, envía foto de la tarjeta de circulación."),
      ("camera", "Dinos qué repuesto necesitas", "El nombre de la pieza, el número de parte o una foto de la pieza usada."),
      ("check", "Recibe tu cotización", "Te confirmamos compatibilidad, precio, existencia y la sucursal donde recogerlo."),
    ]
    cards = ''.join(f'<div class="step reveal"><span class="n">{i+1}</span><div class="ic"><svg><use href="#{ic}"/></svg></div><h3>{t}</h3><p>{d}</p></div>' for i, (ic, t, d) in enumerate(steps))
    return f'''<section class="cotizar" id="cotizar">
  <div class="wrap">
    <div class="cot-head reveal">
      <div>
        <span class="kicker light">Cotiza por WhatsApp</span>
        <h2>Cotizar tu repuesto es <span class="hl2">así de fácil</span></h2>
        <p>Te atendemos directo por WhatsApp, sin formularios. Mientras más datos nos des, más rápido te confirmamos la pieza correcta.</p>
      </div>
      <a class="btn btn-wa big" data-wa="Hola Servi-Repuestos 👋 Quisiera cotizar un repuesto.\n\nVehículo (marca, modelo, año):\nMotor:\nRepuesto que necesito:" target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar por WhatsApp</a>
    </div>
    <div class="steps">{cards}</div>
    <div class="example reveal">
      <b>Ejemplo de mensaje:</b>
      <span>“Hola, necesito <u>pastillas de freno delanteras</u> para un <u>Toyota Corolla 2018, motor 1.8</u>.”</span>
    </div>
  </div>
</section>'''

def why_html():
    items = [
      ('<path d="M4 18v-2a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v2"/><circle cx="12" cy="6" r="3"/><path d="M8 21h8"/>', "Asesoría experta", "Te ayudamos a confirmar la pieza exacta para tu vehículo antes de comprar."),
      ('<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6l8-3Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>', "Compra segura", "Repuestos de marcas reconocidas y compatibilidad verificada."),
      ('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M9 4v16"/>', "Amplia variedad", "Frenos, suspensión, motor, clutch, eléctrico y más para las marcas más comunes del país."),
      ('<path d="M12 21s-7-6.2-7-11.5a7 7 0 1 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>', "6 sucursales", "En la Ciudad de Guatemala y Mixco. Recoge en la más cercana."),
    ]
    cards = ''.join(f'<div class="why reveal"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">{p}</svg></div><h3>{t}</h3><p>{d}</p></div>' for p, t, d in items)
    brands = ''.join(f'<span>{m}</span>' for m in MARCAS)
    return f'''<section id="porque">
  <div class="wrap">
    <div class="head reveal"><div><span class="kicker">Por qué elegirnos</span><h2>Nuestro servicio <span class="hl">hace la diferencia</span></h2></div></div>
    <div class="why-grid">{cards}</div>
    <div class="brands reveal"><h3>Repuestos para las marcas que más circulan en Guatemala</h3><div class="brand-row">{brands}</div></div>
  </div>
</section>'''

def explore_html(r):
    cards = [
      ("repuestos/", "suspension.webp", "Repuestos", "Frenos, suspensión, motor, clutch, eléctrico y más."),
      ("promociones/", "frenos.webp", "Promociones", "Ofertas de temporada y productos destacados."),
      ("nosotros/", "transmision.webp", "Nosotros", "Conoce a Servi-Repuestos y la atención para talleres."),
    ]
    c = ''.join(f'<a class="ex reveal" href="{r}{h}"><img src="{r}img/{im}" alt="" loading="lazy"><span><b>{t}</b><small>{d}</small><i>Ver más <svg><use href="#arrow"/></svg></i></span></a>' for h, im, t, d in cards)
    return f'''<section class="explore">
  <div class="wrap">
    <div class="ex-grid">{c}</div>
  </div>
</section>'''

def cta_band(text='¿No encuentras lo que buscas?', sub='Escríbenos: si no lo tenemos en existencia, lo conseguimos.'):
    return f'''<section class="cta-band">
  <div class="wrap">
    <div><h2>{text}</h2><p>{sub}</p></div>
    <a class="btn btn-wa big" data-wa="Hola Servi-Repuestos, quisiera cotizar un repuesto." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar por WhatsApp</a>
  </div>
</section>'''

# ======================= PÁGINAS =======================
def slider_html():
    S = '''
    <div class="slide">
      <img class="bg" src="img/hero.webp" alt="Repuestos automotrices: frenos, filtros, amortiguadores y bujías" style="object-position:right center">
      <div class="shade"></div><div class="stripe"></div><div class="stripe2"></div>
      <div class="wrap" style="width:100%"><div class="content">
        <div class="tag"><span>SERVI-REPUESTOS, S.A.</span></div>
        <h1>El repuesto <em>correcto</em> para tu vehículo</h1>
        <p>Dinos marca, modelo y año, y un asesor te confirma la pieza exacta, disponibilidad y precio por WhatsApp.</p>
        <div class="ctas"><a class="btn btn-wa" data-wa="Hola Servi-Repuestos, quisiera cotizar un repuesto." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar mi repuesto</a><a href="#sucursales" class="btn btn-outline">Ver sucursales</a></div>
      </div></div>
    </div>
    <div class="slide feature" data-promo>
      <div class="shade"></div>
      <img class="feat-img" src="img/promo-bujes-rogue.jpg" alt="Bujes de puente para Nissan Rogue 2008 a 2018">
      <div class="wrap" style="width:100%"><div class="content">
        <div class="tag red"><span>PRODUCTO DESTACADO</span></div>
        <h2>Bujes de puente <em>Nissan Rogue</em></h2>
        <p class="years">2008 – 2018</p>
        <p>Pregunta por existencias y precio en tu sucursal más cercana.</p>
        <div class="ctas"><a class="btn btn-wa" data-wa="Hola Servi-Repuestos, quisiera cotizar los bujes de puente para Nissan Rogue." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar bujes</a><a href="promociones/" class="btn btn-outline">Ver promociones</a></div>
      </div></div>
    </div>
    <div class="slide promo" data-promo>
      <div class="shade"></div>
      <div class="promo-products"><div><img src="img/p-pastillas.webp" alt="Pastillas de freno"></div><div><img src="img/p-filtro.webp" alt="Filtro de aceite"></div><div><img src="img/p-bujias.webp" alt="Bujías"></div><div><img src="img/p-bateria.webp" alt="Batería"></div></div>
      <div class="wrap" style="width:100%"><div class="content">
        <div class="tag red"><span>OFERTAS DE TEMPORADA</span></div>
        <h2>Precios especiales en <em>mantenimiento</em></h2>
        <div class="big-off">20%<small>HASTA<br>DE DESCUENTO</small></div>
        <p>Pastillas de freno, filtros, bujías y baterías en productos seleccionados.</p>
        <div class="ctas"><a href="promociones/" class="btn btn-light">Ver ofertas</a><a class="btn btn-wa" data-wa="Hola Servi-Repuestos, quisiera información de las ofertas de mantenimiento." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar</a></div>
      </div></div>
    </div>
    <div class="slide">
      <img class="bg" src="img/frenos.webp" alt="Sistema de frenos: disco y caliper" style="object-position:70% center">
      <div class="shade"></div><div class="stripe"></div><div class="stripe2"></div>
      <div class="wrap" style="width:100%"><div class="content">
        <div class="tag"><span>FRENOS</span></div>
        <h2>Tu seguridad <em>empieza</em> en los frenos</h2>
        <p>Pastillas, discos, calipers y líquido de frenos para las principales marcas que circulan en Guatemala.</p>
        <div class="ctas"><a class="btn btn-wa" data-wa="Hola Servi-Repuestos, quisiera cotizar repuestos de frenos para mi vehículo." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar frenos</a></div>
      </div></div>
    </div>
    <div class="slide">
      <img class="bg" src="img/suspension.webp" alt="Suspensión: amortiguador y resorte" style="object-position:70% center">
      <div class="shade"></div><div class="stripe"></div><div class="stripe2"></div>
      <div class="wrap" style="width:100%"><div class="content">
        <div class="tag"><span>SUSPENSIÓN Y DIRECCIÓN</span></div>
        <h2>Maneja <em>firme</em> en cualquier camino</h2>
        <p>Amortiguadores, resortes, bujes, rótulas, terminales y cremalleras con la compatibilidad confirmada.</p>
        <div class="ctas"><a class="btn btn-wa" data-wa="Hola Servi-Repuestos, quisiera cotizar repuestos de suspensión o dirección." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar suspensión</a></div>
      </div></div>
    </div>'''
    return f'''<section class="slider" id="inicio" aria-roledescription="carrusel" aria-label="Destacados">
  <div class="track" id="track">{S}
  </div>
  <button class="arrow prev" aria-label="Anterior"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M15 6l-6 6 6 6"/></svg></button>
  <button class="arrow next" aria-label="Siguiente"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M9 6l6 6-6 6"/></svg></button>
  <div class="dots" id="dots"></div>
</section>'''

def build():
    global SCHEMA
    SCHEMA = _schema()
    (OUT / 'css').mkdir(exist_ok=True); (OUT / 'js').mkdir(exist_ok=True)
    (OUT / 'css' / 'site.css').write_text((SRC / 'site.css').read_text())
    (OUT / 'js' / 'site.js').write_text((SRC / 'site.js').read_text())
    (OUT / 'img' / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#03265E"/><rect y="46" width="64" height="5" fill="#E31B1B"/><rect y="53" width="64" height="5" fill="#0450A0"/><text x="32" y="38" font-family="Arial Black,Arial" font-weight="900" font-size="26" text-anchor="middle" fill="#fff" font-style="italic">SR</text></svg>')

    # ---- Inicio
    home = slider_html() + '\n' + sucursales_html() + '\n' + cotizar_html()
    (OUT / 'index.html').write_text(page('', 'Inicio', 'Servi-Repuestos, S.A. | Repuestos automotrices en Guatemala',
        'Repuestos automotrices en Guatemala: frenos, suspensión, motor, clutch, sistema eléctrico y más. 6 sucursales. Cotiza por WhatsApp. Nuestro servicio hace la diferencia.', home))

    # ---- Repuestos
    r = '../'
    def mini(key, n):
        slides = ''.join(f'<figure class="ms{" prod" if im.startswith(("p-", "promo")) else ""}"><img src="{r}img/{im}" alt="{esc(t)} — {esc(n)}" loading="lazy"><figcaption>{esc(t)}</figcaption></figure>' for im, t in PRODUCTOS[key])
        return f'<div class="mini"><div class="mtrack">{slides}</div><div class="mdots"></div></div>'
    nav = ''.join(f'<a href="#{img}">{esc(n)}</a>' for n, d, img in CATEGORIAS)
    secs = ''.join(f'''
<section class="rcat{" flip" if i % 2 else ""}" id="{img}">
  <div class="wrap">
    <div class="rtxt reveal">
      <span class="num">{i+1:02d}</span>
      <h2>{esc(n)}</h2>
      <p class="lead">{esc(d)}.</p>
      <div class="ptags">{''.join(f'<span>{esc(x.strip().capitalize())}</span>' for x in d.split(','))}</div>
      <a class="btn btn-wa" data-wa="Hola Servi-Repuestos, quisiera cotizar repuestos de {n.lower()} para mi vehículo." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar {esc(n.lower())}</a>
    </div>
    <div class="reveal">{mini(img, n)}</div>
  </div>
</section>''' for i, (n, d, img) in enumerate(CATEGORIAS))
    chips = ''.join(f'<a data-wa="Hola Servi-Repuestos, quisiera cotizar repuestos de {o.lower()}." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> {o}</a>' for o in OTRAS)
    rep_body = page_hero(r, 'Repuestos', 'Repuestos para <span class="hl">tu vehículo</span>', 'Elige una categoría, mira lo que tenemos y cotiza directo con un asesor por WhatsApp.', 'motor.webp', '70% center') + f'''
<nav class="catnav"><div class="wrap">{nav}</div></nav>''' + secs + f'''
<section class="otras">
  <div class="wrap">
    <h3 class="sub-h reveal" style="margin-top:0">Otras líneas</h3>
    <div class="chips reveal">{chips}</div>
    <div class="brands reveal" style="margin-top:50px"><h3>Trabajamos repuestos para</h3><div class="brand-row">{''.join(f'<span>{m}</span>' for m in MARCAS)}</div></div>
  </div>
</section>''' + cta_band()
    (OUT / 'repuestos').mkdir(exist_ok=True)
    (OUT / 'repuestos' / 'index.html').write_text(page(r, 'Repuestos', 'Repuestos automotrices | Servi-Repuestos, S.A.',
        'Frenos, suspensión, dirección, motor, transmisión, clutch, sistema eléctrico y encendido para las principales marcas en Guatemala. Cotiza por WhatsApp.', rep_body))

    # ---- Promociones
    items = ''.join(f'<div class="pi reveal"><img src="{r}img/{img}.webp" alt="{esc(n)} en oferta" loading="lazy"><b>{esc(n)}</b><a data-wa="Hola Servi-Repuestos, quisiera cotizar la oferta de {n.lower()}." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar</a></div>' for n, img in PROMOS)
    promo_body = page_hero(r, 'Promociones', 'Promociones de <span class="hl">temporada</span>', 'Ofertas y productos destacados por tiempo limitado.', 'frenos.webp', '70% center') + f'''
<section data-promo>
  <div class="wrap">
    <div class="featured reveal">
      <img src="{r}img/promo-bujes-rogue.jpg" alt="Bujes de puente para Nissan Rogue 2008 a 2018">
      <div>
        <span class="kicker">Producto destacado</span>
        <h2>Bujes de puente <span class="hl">Nissan Rogue</span> 2008 – 2018</h2>
        <p class="lead">Juego de bujes de puente para Nissan Rogue de los años 2008 a 2018. Pregunta por existencias y precio en tu sucursal más cercana.</p>
        <a class="btn btn-wa" style="margin-top:22px" data-wa="Hola Servi-Repuestos, quisiera cotizar los bujes de puente para Nissan Rogue." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar bujes</a>
      </div>
    </div>
    <div class="promo-band reveal">
      <div class="txt">
        <span class="kicker light">Ofertas de temporada</span>
        <h2>Precios especiales en mantenimiento</h2>
        <p>Descuentos de hasta 20% en pastillas de freno, filtros, bujías y baterías seleccionadas. Existencias limitadas por sucursal.</p>
        <a class="btn btn-wa" data-wa="Hola Servi-Repuestos, quisiera cotizar las ofertas de mantenimiento de temporada." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Cotizar ofertas</a>
        <p class="valid"><svg width="16" height="16"><use href="#clock"/></svg> Válido hasta el 31 de diciembre de 2026 o hasta agotar existencias.</p>
      </div>
      <div class="promo-items">{items}</div>
    </div>
  </div>
</section>
<section class="no-promo" hidden>
  <div class="wrap" style="text-align:center">
    <h2>Pronto tendremos <span class="hl">nuevas promociones</span></h2>
    <p class="lead" style="margin:14px auto 24px">Mientras tanto, escríbenos y te cotizamos al mejor precio.</p>
  </div>
</section>''' + cta_band('¿Te interesa alguna oferta?', 'Escríbenos y te confirmamos precio y existencia en tu sucursal.')
    (OUT / 'promociones').mkdir(exist_ok=True)
    (OUT / 'promociones' / 'index.html').write_text(page(r, 'Promociones', 'Promociones | Servi-Repuestos, S.A.',
        'Ofertas de temporada y productos destacados en repuestos automotrices: frenos, filtros, bujías, baterías y bujes. Cotiza por WhatsApp.', promo_body))

    # ---- Nosotros
    nos_body = page_hero(r, 'Nosotros', 'Nuestro servicio <span class="hl">hace la diferencia</span>', 'Repuestos con el respaldo de un equipo que conoce tu carro.', 'transmision.webp', 'center') + f'''
<section class="about">
  <div class="wrap">
    <div class="reveal">
      <span class="kicker">Quiénes somos</span>
      <h2>Servi-Repuestos, S.A.</h2>
      <p class="lead">En Servi-Repuestos no solo vendemos piezas: te ayudamos a encontrar la correcta para que tu vehículo vuelva a la calle rápido y seguro. Atendemos a conductores particulares, talleres mecánicos y flotillas en toda Guatemala desde nuestras seis sucursales.</p>
      <ul>
        <li><svg><use href="#check"/></svg><span>Asesores que verifican la compatibilidad antes de vender.</span></li>
        <li><svg><use href="#check"/></svg><span>Repuestos de marcas reconocidas para los vehículos que más circulan en el país.</span></li>
        <li><svg><use href="#check"/></svg><span>Seis sucursales para que tengas tu repuesto cerca.</span></li>
      </ul>
    </div>
    <div class="photo reveal">
      <img src="{r}img/transmision.webp" alt="Repuestos de transmisión y engranajes" loading="lazy">
      <div class="slogan"><b>Nuestro servicio hace la diferencia</b><span>Servi-Repuestos, S.A.</span></div>
    </div>
  </div>
</section>
<section class="talleres">
  <div class="wrap">
    <div class="reveal">
      <span class="kicker light">Talleres y flotillas</span>
      <h2>¿Compras repuestos para tu negocio?</h2>
      <p>Atención preferencial para talleres mecánicos, flotillas y empresas: cotizaciones por lista de repuestos y un asesor para tus compras recurrentes.</p>
    </div>
    <a class="btn btn-wa big reveal" data-wa="Hola Servi-Repuestos, tengo un taller / flotilla y quisiera información para compras recurrentes." target="_blank" rel="noopener"><svg><use href="#wa"/></svg> Atención empresarial</a>
  </div>
</section>''' + why_html().replace('id="porque"', 'id="porque" style="padding-top:70px"')
    (OUT / 'nosotros').mkdir(exist_ok=True)
    (OUT / 'nosotros' / 'index.html').write_text(page(r, 'Nosotros', 'Nosotros | Servi-Repuestos, S.A.',
        'Servi-Repuestos, S.A.: repuestos automotrices con asesoría experta, seis sucursales en Guatemala y atención para talleres y flotillas.', nos_body))

    # ---- 404
    r4 = BASE
    nf = page_hero('', 'Página no encontrada', 'Esta página <span class="hl">no existe</span>', 'Es posible que el enlace haya cambiado.', 'hero.webp', 'right center').replace('src="img/', f'src="{r4}img/').replace('href="./"', f'href="{r4}"') + cta_band('¿Buscas un repuesto?', 'Escríbenos y te ayudamos.')
    from datetime import date
    hoy = date.today().isoformat()
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{hoy}</lastmod></url>\n' for u in RUTAS.values()) + '</urlset>\n')
    (OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    (OUT / 'CNAME').write_text(SITE.split('//')[1] + '\n')
    (OUT / '404.html').write_text(page(r4, '', 'Página no encontrada | Servi-Repuestos, S.A.', 'La página que buscas no existe.', nf).replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="theme-color"'))

build()
print('ok')
