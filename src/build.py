import sys, os, json, html, shutil
sys.path.insert(0, os.path.dirname(__file__))
from data import P, IMG

OUT = sys.argv[1]
BASE = 'https://alvarodeonis.github.io/alfombrasafrica/'
TEL = '+34 910 607 261'; TELH = '+34910607261'; MAIL = 'info@alfombrasdeafrica.com'
esc = html.escape
BY = {x['slug']: x for x in P}

def eur(v): return f'{v:,.0f}'.replace(',', '.') + ' €'
def price_html(x, cls='price'):
    if x['st'] == 'sold': return f'<span class="{cls} gone"><s>{eur(x["pr"])}</s> Agotado</span>'
    if x['pr'] is None: return f'<span class="{cls} ask">Precio a consultar</span>'
    return f'<span class="{cls}">{eur(x["pr"])}</span>'
STAT = {'ok': '', 'order': '<span class="chip">Bajo encargo</span>', 'sold': '<span class="chip sold">Agotado</span>'}

_u = [0]
def swatch(p):
    _u[0] += 1; i = f's{_u[0]}'
    g = [f'<rect width="400" height="500" fill="url(#{i}g)"/>']
    if p.get('d'): g.append(f'<ellipse cx="200" cy="250" rx="62" ry="330" fill="{p["d"]}" opacity=".6" filter="url(#{i}b)"/>')
    if p.get('dots'):
        g.append(f'<ellipse cx="200" cy="250" rx="95" ry="330" fill="{p["d"]}" filter="url(#{i}b)"/><ellipse cx="200" cy="250" rx="90" ry="330" fill="url(#{i}d)" opacity=".7"/>')
    if p.get('fl'):
        for x in (105, 295): g.append(f'<path d="M{x} -10C{x-10} 160 {x-10} 340 {x} 510" stroke="{p["fl"]}" stroke-width="18" fill="none" filter="url(#{i}c)"/>')
    if p.get('s'):
        c, n, w = p['s']
        for k in range(n):
            y = -20 + k * (540 / n)
            if p.get('w'):
                g.append(f'<path d="M-20 {y:.0f}C80 {y+26:.0f} 140 {y-18:.0f} 200 {y+6:.0f}S330 {y+30:.0f} 420 {y-4:.0f}" stroke="{c}" stroke-width="{w*3.2:.1f}" fill="none"/>')
            else:
                g.append(f'<path d="M70 {y+40:.0f}Q135 {y:.0f} 200 {y:.0f}T330 {y+40:.0f}" stroke="{c}" stroke-width="{w*1.6:.1f}" fill="none" opacity=".85" filter="url(#{i}c)"/>')
    g.append(f'<rect width="400" height="500" filter="url(#{i}f)" opacity=".22"/>')
    return (f'<svg class="sw" viewBox="0 0 400 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>'
            f'<linearGradient id="{i}g"><stop offset="0" stop-color="{p["e"]}"/><stop offset=".3" stop-color="{p["b"]}"/><stop offset=".7" stop-color="{p["b"]}"/><stop offset="1" stop-color="{p["e"]}"/></linearGradient>'
            f'<filter id="{i}b"><feGaussianBlur stdDeviation="22"/></filter><filter id="{i}c"><feGaussianBlur stdDeviation="1.6"/></filter>'
            f'<filter id="{i}f"><feTurbulence type="fractalNoise" baseFrequency=".9 .045" numOctaves="2" seed="{_u[0]}"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.2 -.35"/></filter>'
            f'<pattern id="{i}d" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4.5" cy="4.5" r="1.1" fill="#d6d0c8"/></pattern></defs>{"".join(g)}</svg>')

def photo(x, k=0, eager=False):
    src = IMG + x['img'][k]
    lz = '' if eager else ' loading="lazy"'
    return f'<img src="{esc(src)}" alt="Alfombra de piel de {esc(x["n"])} ({esc(x["sci"])})"{lz} onerror="this.remove()">'

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600&display=swap" rel="stylesheet">'

def head(title, desc, path, r, ld, img=None):
    url = BASE + path
    og = f'<meta property="og:image" content="{esc(img)}">' if img else ''
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="Alfombras de África">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">{og}
<meta name="theme-color" content="#14110e">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{r}assets/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>'''

def header(r, dark=False):
    return f'''<header class="hd{' on-dark' if dark else ''}"><div class="in">
<a class="brand" href="{r}">Alfombras <em>de África</em></a>
<nav aria-label="Principal"><a href="{r}#coleccion">Colección</a><a href="{r}#filosofia">Filosofía</a><a href="{r}#comprar">Cómo comprar</a><a class="cta" href="{r}#contacto">Contacto</a></nav>
</div></header>'''

def footer(r):
    links = ''.join(f'<a href="{r}alfombras/{x["slug"]}/">{esc(x["n"])}</a>' for x in P)
    return f'''<footer class="ft"><div class="in">
<div class="ft-a"><a class="brand" href="{r}">Alfombras <em>de África</em></a><p>Pieles africanas originales, curtidas artesanalmente, para casa y oficina.</p>
<p>Plaza Ciudad de Viena, 6<br>28040 Madrid<br><a href="tel:{TELH}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div class="ft-b"><h4>La colección</h4><div class="ft-links">{links}</div></div>
<div class="ft-c"><h4>Información</h4><a href="{r}#comprar">Envíos y cambios</a><a href="{r}#filosofia">Sobre nosotros</a><a href="{r}#preguntas">Preguntas frecuentes</a><a href="{r}#contacto">Contacto</a></div>
</div><div class="in ft-legal"><span>© 2026 Alfombrasdeafrica.com · Femwagen Motor Madrid S.L. · CIF ESB87956645</span><span>Lunes a viernes, 9:00–14:00 y 15:00–18:00</span></div></footer>
<script src="{r}assets/app.js"></script>
</body>
</html>'''

def card(x, r):
    return f'''<a class="card" href="{r}alfombras/{x["slug"]}/" data-st="{x["st"]}">
<div class="ph">{swatch(x["p"])}{photo(x)}{STAT[x["st"]]}</div>
<div class="cap"><div><h3>{esc(x["n"])}</h3><i>{esc(x["sci"])}</i></div>{price_html(x)}</div>
<p>{esc(x["short"])}</p></a>'''

def form(r, sel=None, msg=''):
    opts = '<option value="">Quiero asesoramiento</option>' + ''.join(
        f'<option{" selected" if sel and x["slug"]==sel else ""}>{esc(x["n"])}{" (agotada)" if x["st"]=="sold" else ""}</option>' for x in P)
    return f'''<form class="enq" data-mail="{MAIL}" novalidate>
<div class="two-f"><label>Nombre<input name="n" required autocomplete="name"></label><label>Email o teléfono<input name="c" required></label></div>
<label>Alfombra<select name="p">{opts}</select></label>
<label>Mensaje<textarea name="m" rows="4">{esc(msg)}</textarea></label>
<button class="btn solid" type="submit">Enviar consulta</button>
<p class="ok" hidden></p></form>'''

CONTACT_LINES = f'''<dl class="cl"><dt>Teléfono</dt><dd><a href="tel:{TELH}">{TEL}</a></dd><dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd><dt>Showroom</dt><dd>Plaza Ciudad de Viena, 6 · 28040 Madrid</dd><dt>Horario</dt><dd>Lunes a viernes, 9:00–14:00 y 15:00–18:00</dd></dl>'''

ORG = {"@type": "Store", "name": "Alfombras de África", "legalName": "Femwagen Motor Madrid S.L.", "url": BASE,
       "telephone": TEL, "email": MAIL,
       "address": {"@type": "PostalAddress", "streetAddress": "Plaza Ciudad de Viena, 6", "postalCode": "28040", "addressLocality": "Madrid", "addressCountry": "ES"},
       "openingHours": ["Mo-Fr 09:00-14:00", "Mo-Fr 15:00-18:00"]}

def home():
    r = ''
    ld = {"@context": "https://schema.org", "@graph": [ORG, {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": k+1, "url": f'{BASE}alfombras/{x["slug"]}/', "name": f'Alfombra de piel de {x["n"]}'} for k, x in enumerate(P)]}]}
    feat = BY['kudu']
    n_ok = sum(x['st'] == 'ok' for x in P); n_or = sum(x['st'] == 'order' for x in P); n_so = sum(x['st'] == 'sold' for x in P)
    s = head('Alfombras de piel africana auténtica | Alfombras de África', 'Alfombras de piel africana originales: kudu, oryx, ñu, impala, springbok y más. Curtido artesanal, 10 años de garantía y envío gratuito en la UE. Showroom en Madrid.', '', r, ld, IMG + feat['img'][0])
    s += header(r, dark=True)
    s += f'''<main>
<section class="hero"><div class="in hero-g">
<div class="hero-t">
<h1>Pieles africanas auténticas, curtidas para toda una vida</h1>
<p>Cada alfombra es una pieza única, con el dibujo y el tono que la naturaleza le dio. Seleccionamos y curtimos a mano pieles originales de África para salones, dormitorios y despachos con carácter.</p>
<div class="btns"><a class="btn solid" href="#coleccion">Descubrir la colección</a><a class="btn line" href="#contacto">Hablar con nosotros</a></div>
</div>
<a class="hero-p" href="alfombras/kudu/">{swatch(feat["p"])}<img src="{IMG}modules/soyresponsiveslider/images/3e29d1d6851eb69631b15864cab07606190eb76b_kudu.png" alt="Alfombra de piel de kudu" onerror="this.remove()"><span class="hero-tag">Kudu · <b>150 €</b></span></a>
</div>
<div class="in perks"><div><b>Envío gratuito</b><span>A toda la UE, en 24 a 48 horas</span></div><div><b>10 años de garantía</b><span>Pieles 100 % originales</span></div><div><b>Cambios sin coste</b><span>Si no encaja, la cambiamos</span></div></div>
</section>

<section class="sec" id="coleccion"><div class="in">
<div class="sec-h"><div><h2>La colección</h2><p>{len(P)} especies. Cada piel es única: el dibujo, el tono y las medidas cambian de una pieza a otra, así que te enviamos fotos reales de las unidades disponibles antes de que decidas.</p></div>
<div class="filters" role="group" aria-label="Filtrar colección"><button data-f="all" aria-pressed="true">Todas <span>{len(P)}</span></button><button data-f="ok" aria-pressed="false">Disponibles <span>{n_ok}</span></button><button data-f="order" aria-pressed="false">Bajo encargo <span>{n_or}</span></button><button data-f="sold" aria-pressed="false">Agotadas <span>{n_so}</span></button></div></div>
<div class="grid">{"".join(card(x, r) for x in P)}</div>
<p class="fine">Precios con IVA incluido. Todas las pieles se sirven sin forro o con forro de fieltro en el reverso.</p>
</div></section>

<section class="sec dark" id="filosofia"><div class="in split">
<h2>Una segunda vida para cada piel</h2>
<div><p class="big">Alfombras de África nace con una idea sencilla: aprovechar pieles que en muchas comunidades africanas se desechan a diario.</p>
<p>Proceden de animales cuya carne alimenta a la población local. Gracias a un curtido artesanal de alta calidad, se transforman en piezas duraderas y llenas de personalidad, y parte de cada venta vuelve a los poblados con los que trabajamos.</p>
<p>Detrás está Femwagen Motor Madrid S.L., pionera en la importación de pieles y accesorios traídos de África.</p></div>
</div></section>

<section class="sec" id="comprar"><div class="in">
<h2>Cómo comprar tu alfombra</h2>
<ol class="steps"><li><b>Elige tu piel</b><p>Explora la colección y abre la ficha de la especie que te guste.</p></li><li><b>Te asesoramos</b><p>Te enviamos fotos reales de las piezas disponibles, sus medidas y las opciones de acabado.</p></li><li><b>La recibes en casa</b><p>Confirmamos el pedido contigo y la recibes en 24 a 48 horas, con envío gratuito en la UE.</p></li></ol>
</div></section>

<section class="sec soft" id="preguntas"><div class="in split">
<h2>Preguntas frecuentes</h2>
<div class="faq">
<details open><summary>¿Las pieles son originales?</summary><p>Sí. Todas son pieles naturales y originales, curtidas artesanalmente, con 10 años de garantía.</p></details>
<details><summary>¿Qué medidas tienen?</summary><p>Cada piel tiene su propio tamaño según el animal. Al consultarnos te indicamos las medidas exactas de cada pieza disponible.</p></details>
<details><summary>¿Qué es el forro de fieltro?</summary><p>Un forro cosido en el reverso que protege el suelo, evita que la alfombra se deslice y le da más cuerpo. También puedes pedirla sin forro.</p></details>
<details><summary>¿Qué significa «bajo encargo»?</summary><p>Son especies que traemos por pedido. Te indicamos precio, medidas y plazo sin compromiso.</p></details>
<details><summary>¿Cómo se cuida?</summary><p>Basta con sacudirla de vez en cuando y cepillar el pelo en su dirección natural. Evita mojarla y el sol directo prolongado.</p></details>
</div></div></section>

<section class="sec" id="contacto"><div class="in split">
<div><h2>Hablemos de tu espacio</h2><p class="lead">Cuéntanos qué piel te interesa y dónde la quieres poner. Te respondemos con fotos, medidas y disponibilidad.</p>{CONTACT_LINES}</div>
{form(r)}
</div></section>
</main>'''
    return s + footer(r)

def product(x):
    r = '../../'
    path = f'alfombras/{x["slug"]}/'
    offer = {"@type": "Offer", "priceCurrency": "EUR", "url": BASE + path,
             "availability": {"ok": "https://schema.org/InStock", "order": "https://schema.org/PreOrder", "sold": "https://schema.org/OutOfStock"}[x['st']]}
    if x['pr']: offer["price"] = x['pr']
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": f'Alfombra de piel de {x["n"]} ({x["sci"]})', "description": ' '.join(x['long']),
         "image": [IMG + i for i in x['img']], "brand": {"@type": "Brand", "name": "Alfombras de África"}, "material": "Piel natural curtida", "offers": offer},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Colección", "item": BASE + '#coleccion'},
            {"@type": "ListItem", "position": 3, "name": x['n'], "item": BASE + path}]}]}
    pr_txt = 'agotada' if x['st'] == 'sold' else ('bajo encargo' if x['pr'] is None else eur(x['pr']))
    title = f'Alfombra de piel de {x["n"]} ({x["sci"]}) | Alfombras de África'
    desc = f'Alfombra de piel de {x["n"]} original, {pr_txt}. {x["short"]} Curtido artesanal, 10 años de garantía y envío gratuito en la UE.'
    s = head(title, desc, path, r, ld, IMG + x['img'][0])
    s += header(r)
    slides = ''.join(f'<figure class="sl" data-k="{k}">{swatch(x["p"])}{photo(x, k, k==0)}</figure>' for k in range(len(x['img'])))
    slides += f'<figure class="sl tex" data-k="{len(x["img"])}">{swatch(x["p"])}<figcaption>Detalle del pelo</figcaption></figure>'
    thumbs = ''.join(f'<button class="th" data-k="{k}" aria-label="Ver imagen {k+1}">{swatch(x["p"])}{photo(x, k)}</button>' for k in range(len(x['img'])))
    thumbs += f'<button class="th" data-k="{len(x["img"])}" aria-label="Ver detalle del pelo">{swatch(x["p"])}</button>'
    if x['st'] == 'sold':
        cta = 'Avísame cuando vuelva'; msg = f'Hola, me gustaría que me avisarais cuando volváis a tener la alfombra de {x["n"]}.'
        avail = 'Agotada. Te avisamos cuando llegue la próxima remesa.'
    elif x['st'] == 'order':
        cta = 'Pedir precio y plazo'; msg = f'Hola, me interesa la alfombra de {x["n"]} bajo encargo. ¿Podéis indicarme precio, medidas y plazo?'
        avail = 'Bajo encargo. Consúltanos precio, medidas y plazo.'
    else:
        cta = 'Solicitar fotos y medidas'; msg = f'Hola, me interesa la alfombra de {x["n"]}. ¿Podéis enviarme fotos de las piezas disponibles y sus medidas?'
        avail = 'Disponible. Te enviamos fotos reales de cada pieza.'
    rel = [y for y in P if y['slug'] != x['slug'] and y['st'] != 'sold']
    k = P.index(x); rel = (rel[k % len(rel):] + rel)[:3]
    s += f'''<main>
<nav class="crumbs in" aria-label="Ruta"><a href="{r}">Inicio</a><span>/</span><a href="{r}#coleccion">Colección</a><span>/</span><span aria-current="page">{esc(x["n"])}</span></nav>
<section class="in pdp">
<div class="gal"><div class="stage">{slides}{STAT[x["st"]]}</div><div class="thumbs">{thumbs}</div></div>
<div class="info">
<p class="sci">{esc(x["sci"])}</p>
<h1>Alfombra de piel de {esc(x["n"])}</h1>
<div class="pp">{price_html(x, "price big")}<small>{"IVA incluido" if x["pr"] and x["st"]!="sold" else ""}</small></div>
<p class="avail st-{x["st"]}">{avail}</p>
<p class="lead">{esc(x["short"])}</p>
<div class="btns"><a class="btn solid" href="#consulta">{cta}</a><a class="btn line" href="tel:{TELH}">Llamar · {TEL}</a></div>
<dl class="specs"><dt>Material</dt><dd>Piel natural original, curtida artesanalmente</dd><dt>Medidas</dt><dd>Cada pieza es única; te indicamos las medidas exactas</dd><dt>Acabado</dt><dd>Sin forro o con forro de fieltro</dd><dt>Garantía</dt><dd>10 años</dd><dt>Envío</dt><dd>Gratuito a toda la UE, 24 a 48 horas</dd><dt>Cambios</dt><dd>Sin coste</dd></dl>
</div>
</section>
<section class="sec soft"><div class="in split">
<h2>Sobre esta piel</h2>
<div>{"".join(f"<p>{esc(t)}</p>" for t in x["long"])}</div>
</div></section>
<section class="sec" id="consulta"><div class="in split">
<div><h2>{cta}</h2><p class="lead">Escríbenos sin compromiso. Te respondemos en horario de atención, normalmente el mismo día.</p>{CONTACT_LINES}</div>
{form(r, x["slug"], msg)}
</div></section>
<section class="sec soft"><div class="in"><h2>También te puede gustar</h2><div class="grid">{"".join(card(y, r) for y in rel)}</div></div></section>
</main>'''
    return s + footer(r)

CSS = open(os.path.join(os.path.dirname(__file__), 'style.css')).read()
JS = open(os.path.join(os.path.dirname(__file__), 'app.js')).read()

os.makedirs(OUT + '/assets', exist_ok=True)
open(OUT + '/assets/style.css', 'w').write(CSS)
open(OUT + '/assets/app.js', 'w').write(JS)
open(OUT + '/assets/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#14110e"/><text x="16" y="23" font-family="Georgia,serif" font-size="20" text-anchor="middle" fill="#c99a5b">A</text></svg>')
open(OUT + '/index.html', 'w').write(home())
for x in P:
    os.makedirs(f'{OUT}/alfombras/{x["slug"]}', exist_ok=True)
    open(f'{OUT}/alfombras/{x["slug"]}/index.html', 'w').write(product(x))
urls = [BASE] + [f'{BASE}alfombras/{x["slug"]}/' for x in P]
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc><lastmod>2026-12-02</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
nf = head('Página no encontrada | Alfombras de África', 'La página que buscas no existe.', '404.html', '/alfombrasafrica/', {"@context": "https://schema.org", **ORG})
nf += header('/alfombrasafrica/') + '<main class="sec"><div class="in"><h1>Esta página no existe</h1><p class="lead">Puede que la piel que buscas haya cambiado de dirección.</p><a class="btn solid" href="/alfombrasafrica/#coleccion">Ver la colección</a></div></main>' + footer('/alfombrasafrica/')
open(OUT + '/404.html', 'w').write(nf)
open(OUT + '/.nojekyll', 'w').write('')
print('ok', len(P))
