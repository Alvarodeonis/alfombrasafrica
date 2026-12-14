import sys, os, json, html, shutil
sys.path.insert(0, os.path.dirname(__file__))
from data import P, IMG

OUT = sys.argv[1]
BASE = 'https://alfombrasdeafrica.com/'
TEL = '+34 910 607 261'; TELH = '+34910607261'; MAIL = 'info@alfombrasdeafrica.com'
esc = html.escape
BY = {x['slug']: x for x in P}

def eur(v): return f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + ' €'
def price_html(x, cls='price'):
    if x['st'] == 'sold': return f'<span class="{cls} gone">{"<s>"+eur(x["pr"])+"</s> " if x["pr"] else ""}Agotado</span>'
    if x['pr'] is None: return f'<span class="{cls} ask">Precio a consultar</span>'
    return f'<span class="{cls}">{eur(x["pr"])}</span>'
STAT = {'ok': '', 'order': '<span class="chip">Bajo encargo</span>', 'sold': '<span class="chip sold">Agotado</span>'}
CATS = [('hogar', 'Hogar', 'Alfombras de piel para casa', 'Alfombras de piel africana originales para el salón, el dormitorio o la entrada. Piezas únicas que aportan calidez y carácter a cualquier hogar.', lambda x: x['slug'] != 'sable'),
        ('oficina', 'Oficina', 'Alfombras de piel para oficina', 'Pieles africanas auténticas para despachos, recepciones y salas de reuniones. Una forma elegante de dar personalidad a tu espacio de trabajo.', lambda x: x['slug'] not in ('sable', 'cebra')),
        ('decoracion', 'Decoración', 'Pieles para decoración', 'Pieles naturales para vestir sofás, butacas, bancos o paredes, al más puro estilo africano.', lambda x: x['slug'] not in ('sable', 'cebra'))]
def pic(path):
    # Usa la copia local en assets/img/ si existe; si no, la foto de la web antigua.
    if os.path.exists(os.path.join(OUT, 'assets', 'img', path)): return '/assets/img/' + path
    return IMG + path
def abs_pic(path):
    u = pic(path)
    return BASE.rstrip('/') + u if u.startswith('/') else u
LOGO = pic('img/logo-1640944631.jpg')
SLIDES = ['3e29d1d6851eb69631b15864cab07606190eb76b_kudu.png', '48adecb5dd1b4642d14a516bd8f2fc76b5fb5525_oryx_v2.png', 'bee105bef7f01f6f1282f828e8fb420e77875c92_kudu_v2.png', 'f5f923f73b962be88cbcf3787a59b7bfee9be85c_oryx_d.png', '7de07655462b41839f7a83aac5fc523ccdb2d745_cebra_v2.png']
if OUT == '--list-images':
    # Fotos (ruta relativa) que el workflow copia de la web antigua a assets/img/
    print('\n'.join(['img/logo-1640944631.jpg'] + ['modules/soyresponsiveslider/images/' + f for f in SLIDES] + [i for x in P for i in x['img']]))
    sys.exit()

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
    src = pic(x['img'][k])
    lz = '' if eager else ' loading="lazy"'
    return f'<img src="{esc(src)}" alt="Alfombra de piel de {esc(x["n"])} ({esc(x["sci"])})"{lz} onerror="this.remove()">'

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&display=swap" rel="stylesheet">'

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
<meta name="theme-color" content="#222222">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{r}assets/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>'''

def header(r, cur=''):
    menu = ''.join(f'<a href="{r}{c[0]}/"{" class=on" if cur==c[0] else ""}>{c[1]}</a>' for c in CATS)
    return f'''<div class="topbar"><div class="in"><span>Envío gratis a toda la UE · 10 años de garantía</span><span class="tb-r"><a href="tel:{TELH}">{TEL}</a><a href="{r}#contacto">Contacte con nosotros</a></span></div></div>
<header class="hd"><div class="in">
<a class="logo" href="{r}"><img src="{LOGO}" alt="Alfombras de África" onerror="this.replaceWith(Object.assign(document.createElement('span'),{{className:'logo-t',innerHTML:'Alfombras <b>de África</b>'}}))"></a>
<form class="search" action="{r}" role="search"><input name="q" type="search" placeholder="Buscar una piel: kudu, oryx, impala..." aria-label="Buscar"><button aria-label="Buscar"><svg viewBox="0 0 24 24" width="18" height="18"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2"/></svg></button></form>
<a class="hd-contact" href="{r}#contacto"><svg viewBox="0 0 24 24" width="26" height="26"><path d="M4 6h16v12H4z M4 6l8 7 8-7" fill="none" stroke="currentColor" stroke-width="1.6"/></svg><span><small>¿Te interesa una piel?</small>Pide información</span></a>
</div></header>
<nav class="menu" aria-label="Categorías"><div class="in"><a href="{r}"{" class=on" if cur=="home" else ""}>Inicio</a>{menu}<a href="{r}#contacto">Contacto</a></div></nav>'''

def footer(r):
    return f'''<section class="promos"><div class="in">
<div><svg viewBox="0 0 48 48" width="44" height="44"><path d="M4 14h26v20H4zM30 20h8l6 7v7H30z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="36" r="4" fill="var(--bg)" stroke="currentColor" stroke-width="2"/><circle cx="36" cy="36" r="4" fill="var(--bg)" stroke="currentColor" stroke-width="2"/></svg><b>Envío gratis</b><span>Entrega en 24 a 48 horas en todos los países de la UE.</span></div>
<div><svg viewBox="0 0 48 48" width="44" height="44"><path d="M24 4l16 6v12c0 10-7 18-16 22C15 40 8 32 8 22V10z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M17 24l5 5 9-10" fill="none" stroke="currentColor" stroke-width="2"/></svg><b>10 años de garantía</b><span>Todas nuestras pieles son originales.</span></div>
<div><svg viewBox="0 0 48 48" width="44" height="44"><path d="M10 18a15 15 0 0 1 27-5M38 30a15 15 0 0 1-27 5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M37 5v8h-8M11 43v-8h8" fill="none" stroke="currentColor" stroke-width="2"/></svg><b>Cambios y devoluciones gratis</b><span>Si quieres cambiarla, no te costará nada.</span></div>
</div></section>
<footer class="ft"><div class="in">
<div><img class="ft-logo" src="{LOGO}" alt="Alfombras de África" onerror="this.remove()"><p><b>Alfombras de África</b><br>Plaza Ciudad de Viena, 6<br>28040 Madrid, España</p><p><a href="tel:{TELH}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div><h4>Productos</h4>{"".join(f'<a href="{r}{c[0]}/">{c[2]}</a>' for c in CATS)}</div>
<div><h4>Nuestras pieles</h4><div class="ft-2">{"".join(f'<a href="{r}alfombras/{x["slug"]}/">{esc(x["n"])}</a>' for x in P)}</div></div>
<div><h4>Nuestra empresa</h4><a href="{r}#filosofia">Sobre nosotros</a><a href="{r}#preguntas">Envíos, cambios y devoluciones</a><a href="{r}#preguntas">Preguntas frecuentes</a><a href="{r}#contacto">Contacte con nosotros</a></div>
</div><div class="in ft-legal"><span>Alfombrasdeafrica.com® Copyright 2026© · Femwagen Motor Madrid S.L. · CIF ESB87956645</span><span>Atención telefónica: lunes a viernes, 9:00–14:00 y 15:00–18:00</span></div></footer>
<script src="{r}assets/app.js"></script>
</body>
</html>'''

def card(x, r):
    sec = photo(x, 1).replace('<img ', '<img class="alt" ') if len(x['img']) > 1 else ''
    return f'''<article class="card" data-st="{x["st"]}" data-q="{esc((x["n"]+" "+x["sci"]).lower())}">
<a class="ph" href="{r}alfombras/{x["slug"]}/">{swatch(x["p"])}{photo(x)}{sec}{STAT[x["st"]]}</a>
<h3><a href="{r}alfombras/{x["slug"]}/">Alfombra piel de {esc(x["n"])}</a></h3><i>{esc(x["sci"])}</i>
{price_html(x)}
<a class="btn" href="{r}alfombras/{x["slug"]}/">{"Avísame" if x["st"]=="sold" else "Ver y consultar"}</a></article>'''

def form(r, sel=None, msg=''):
    opts = '<option value="">Quiero asesoramiento</option>' + ''.join(
        f'<option{" selected" if sel and x["slug"]==sel else ""}>{esc(x["n"])}{" (agotada)" if x["st"]=="sold" else ""}</option>' for x in P)
    return f'''<form class="enq" data-mail="{MAIL}" novalidate>
<div class="two-f"><label>Nombre<input name="n" required autocomplete="name"></label><label>Email o teléfono<input name="c" required></label></div>
<label>Alfombra<select name="p">{opts}</select></label>
<label>Mensaje<textarea name="m" rows="4">{esc(msg)}</textarea></label>
<button class="btn solid" type="submit">Enviar consulta</button>
<p class="ok" hidden></p></form>'''

CONTACT_LINES = f'''<dl class="cl"><dt>Teléfono</dt><dd><a href="tel:{TELH}">{TEL}</a></dd><dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd><dt>Dirección</dt><dd>Plaza Ciudad de Viena, 6 · 28040 Madrid</dd><dt>Horario</dt><dd>Lunes a viernes, 9:00–14:00 y 15:00–18:00</dd></dl>'''

ORG = {"@type": "Store", "name": "Alfombras de África", "legalName": "Femwagen Motor Madrid S.L.", "url": BASE,
       "telephone": TEL, "email": MAIL,
       "address": {"@type": "PostalAddress", "streetAddress": "Plaza Ciudad de Viena, 6", "postalCode": "28040", "addressLocality": "Madrid", "addressCountry": "ES"},
       "openingHours": ["Mo-Fr 09:00-14:00", "Mo-Fr 15:00-18:00"]}

def grid(items, r): return f'<div class="grid">{"".join(card(x, r) for x in items)}</div>'

FAQ = """<details open><summary>¿Las pieles son originales?</summary><p>Sí. Todas son pieles naturales y originales, curtidas artesanalmente, con 10 años de garantía.</p></details>
<details><summary>¿Cómo compro una alfombra?</summary><p>Pulsa en la piel que te guste y envíanos tu consulta, o llámanos. Te enviamos fotos reales de las piezas disponibles con sus medidas, y cuando elijas, confirmamos el pedido contigo.</p></details>
<details><summary>¿Qué es la opción con fieltro?</summary><p>Puedes pedir la piel sola, curtida, o con fieltro: un protector cosido en el reverso, con flecos negros, que protege el suelo y evita que la alfombra se deslice.</p></details>
<details><summary>¿Cuánto tarda el envío?</summary><p>El envío es gratuito a todos los países de la Unión Europea, con entrega en 24 a 48 horas.</p></details>
<details><summary>¿Puedo cambiarla o devolverla?</summary><p>Sí. Si quieres hacer un cambio o una devolución, no tendrá ningún coste para ti.</p></details>
<details><summary>¿Qué hago si la piel que quiero está agotada?</summary><p>Pulsa «Avísame» en su ficha y déjanos tus datos. Te escribimos en cuanto llegue la próxima remesa.</p></details>"""

def contact_block(r, sel=None, msg='', title='Contacte con nosotros'):
    return f"""<section class="box contact" id="contacto"><h2 class="tt">{title}</h2><div class="cgrid">
<div><p>Cuéntanos qué piel te interesa y dónde la quieres poner. Te respondemos con fotos reales, medidas y disponibilidad.</p>{CONTACT_LINES}</div>
{form(r, sel, msg)}</div></section>"""

def home():
    r = ''
    ld = {"@context": "https://schema.org", "@graph": [ORG, {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": k+1, "url": f'{BASE}alfombras/{x["slug"]}/', "name": f'Alfombra de piel de {x["n"]}'} for k, x in enumerate(P)]}]}
    s = head('Alfombras de piel africana originales | Alfombras de África', 'Alfombras de piel africana originales para casa u oficina: kudu, oryx, ñu, impala, springbok y más. 10 años de garantía y envío gratis en la UE.', '', r, ld, abs_pic(P[0]['img'][0]))
    s += header(r, 'home')
    slides = ''.join(f'<div class="slide"><img src="{pic("modules/soyresponsiveslider/images/" + f)}" alt="" {"" if k==0 else "loading=lazy"} onerror="this.parentNode.classList.add(\'noimg\');this.remove()">{swatch(BY[["kudu","oryx","kudu","oryx","cebra"][k]]["p"])}<div class="cap-s"><b>{["Kudu","Oryx","Kudu","Oryx","Cebra"][k]}</b><span>{["Desde 150,00 €","150,00 €","La piel más elegante de la sabana","Sobria y versátil","Agotada · consulta la próxima remesa"][k]}</span></div></div>' for k, f in enumerate(SLIDES))
    n_ok = sum(x['st'] == 'ok' for x in P); n_or = sum(x['st'] == 'order' for x in P); n_so = sum(x['st'] == 'sold' for x in P)
    s += f"""<main class="in">
<div class="slider" aria-label="Destacados"><div class="track">{slides}</div><button class="sp prev" aria-label="Anterior">‹</button><button class="sp next" aria-label="Siguiente">›</button><div class="dots"></div></div>
<section class="box" id="coleccion"><div class="bar"><div><h1 class="tt">Alfombras de piel africana</h1><p class="intro">Alfombras de piel originales para casa u oficina. Precios con IVA incluido. Para comprar, consúltanos sin compromiso.</p></div>
<div class="filters" role="group" aria-label="Filtrar"><button data-f="all" aria-pressed="true">Todas ({len(P)})</button><button data-f="ok" aria-pressed="false">Disponibles ({n_ok})</button>{f'<button data-f="order" aria-pressed="false">Bajo encargo ({n_or})</button>' if n_or else ''}<button data-f="sold" aria-pressed="false">Agotadas ({n_so})</button></div></div>
<p class="noresults" hidden>No encontramos ninguna piel con ese nombre. <a href="#contacto">Pregúntanos</a> y te ayudamos.</p>
{grid(P, r)}</section>
<section class="box philo" id="filosofia"><h2 class="tt">Nuestra filosofía</h2><div class="pgrid">
<div><p>Bienvenido a alfombrasdeafrica.com. Nacimos con una idea sencilla: aprovechar las pieles que en muchos lugares de África se desechan a diario porque allí no se les da valor. Una vez curtidas, se convierten en piezas que dan estilo y calidez a cualquier hogar u oficina.</p>
<p>Las pieles proceden de animales cuya carne sirve de alimento a la población local, y parte de cada venta se destina a apoyar a las personas de los poblados con los que trabajamos. Detrás está Femwagen Motor Madrid S.L., pionera en la venta de pieles y accesorios traídos de África.</p></div>
<div class="faq" id="preguntas">{FAQ}</div></div></section>
{contact_block(r)}
</main>"""
    return s + footer(r)

def category(c):
    slug, name, h1, intro, f = c
    r = '../'; items = [x for x in P if f(x)]
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": h1, "url": f'{BASE}{slug}/'}
    s = head(f'{h1} | Alfombras de África', f'{intro} Envío gratis en la UE y 10 años de garantía.', f'{slug}/', r, ld)
    s += header(r, slug)
    s += f"""<main class="in"><nav class="crumbs" aria-label="Ruta"><a href="{r}">Inicio</a><span>›</span><span>{name}</span></nav>
<section class="box"><h1 class="tt">{h1}</h1><p class="intro">{intro}</p>{grid(items, r)}</section>
{contact_block(r)}</main>"""
    return s + footer(r)

def product(x):
    r = '../../'
    path = f'alfombras/{x["slug"]}/'
    offer = {"@type": "Offer", "priceCurrency": "EUR", "url": BASE + path,
             "availability": {"ok": "https://schema.org/InStock", "order": "https://schema.org/PreOrder", "sold": "https://schema.org/OutOfStock"}[x['st']]}
    if x['pr']: offer["price"] = x['pr']
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": f'Alfombra de piel de {x["n"]} ({x["sci"]})', "description": ' '.join(x['long']),
         "image": [abs_pic(i) for i in x['img']], "brand": {"@type": "Brand", "name": "Alfombras de África"}, "material": "Piel natural curtida", "offers": offer},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": x['n'], "item": BASE + path}]}]}
    pr_txt = 'agotada' if x['st'] == 'sold' else ('bajo encargo' if x['pr'] is None else eur(x['pr']))
    s = head(f'Alfombra de piel de {x["n"]} ({x["sci"]}) | Alfombras de África', f'Alfombra de piel de {x["n"]} original, {pr_txt}. {x["short"]} 10 años de garantía y envío gratis en la UE.', path, r, ld, abs_pic(x['img'][0]))
    s += header(r)
    slides = ''.join(f'<figure class="sl" data-k="{k}">{swatch(x["p"])}{photo(x, k, k==0)}</figure>' for k in range(len(x['img'])))
    thumbs = ''.join(f'<button class="th" data-k="{k}" aria-label="Ver imagen {k+1}">{swatch(x["p"])}{photo(x, k)}</button>' for k in range(len(x['img'])))
    if x['st'] == 'sold':
        cta = 'Avísame cuando vuelva'; msg = f'Hola, me gustaría que me avisarais cuando volváis a tener la alfombra de piel de {x["n"]}.'; avail = 'Agotado temporalmente'
    elif x['st'] == 'order':
        cta = 'Pedir precio y plazo'; msg = f'Hola, me interesa la alfombra de piel de {x["n"]} bajo encargo. ¿Podéis indicarme precio, medidas y plazo?'; avail = 'Producto bajo encargo, consúltenos'
    else:
        cta = 'Consultar disponibilidad'; msg = f'Hola, me interesa la alfombra de piel de {x["n"]}. ¿Podéis enviarme fotos de las piezas disponibles y sus medidas?'; avail = 'Disponible'
    rel = [y for y in P if y['slug'] != x['slug'] and y['st'] != 'sold']
    k = P.index(x); rel = (rel[k % len(rel):] + rel)[:4]
    s += f"""<main class="in"><nav class="crumbs" aria-label="Ruta"><a href="{r}">Inicio</a><span>›</span><a href="{r}#coleccion">Alfombras</a><span>›</span><span aria-current="page">{esc(x["n"])}</span></nav>
<section class="box pdp">
<div class="gal"><div class="stage">{slides}{STAT[x["st"]]}</div>{f'<div class="thumbs">{thumbs}</div>' if len(x['img'])>1 else ''}</div>
<div class="info">
<h1>Alfombra piel de {esc(x["n"])}</h1><p class="sci">{esc(x["sci"])}</p>
<div class="pp">{price_html(x, "price big")}{'<small>IVA incluido</small>' if x["pr"] and x["st"]!="sold" else ''}</div>
<p class="avail st-{x["st"]}">{avail}</p>
<p>{esc(x["short"])}</p>
<div class="opts"><b>Acabado</b><span>Sin fieltro (solo la piel curtida)</span><span>Con fieltro (piel curtida + protector con flecos negros)</span></div>
<div class="btns"><a class="btn big" href="#contacto">{cta}</a><a class="btn line big" href="tel:{TELH}">Llamar {TEL}</a></div>
<ul class="ticks"><li>Envío gratis en 24 a 48 horas a toda la UE</li><li>10 años de garantía. Piel 100 % original</li><li>Cambios y devoluciones sin coste</li></ul>
</div></section>
<section class="box"><h2 class="tt">Descripción</h2><div class="desc">{"".join(f"<p>{esc(t)}</p>" for t in x["long"])}
<p>Cada piel es única: el dibujo, el tono y las medidas varían de una pieza a otra. Al consultarnos te enviamos fotos reales y las medidas exactas de las unidades disponibles.</p></div>
<table class="specs"><tr><th>Especie</th><td>{esc(x["n"])} (<i>{esc(x["sci"])}</i>)</td></tr><tr><th>Material</th><td>Piel natural original, curtida artesanalmente</td></tr><tr><th>Acabado</th><td>Sin fieltro o con fieltro y flecos negros</td></tr><tr><th>Garantía</th><td>10 años</td></tr><tr><th>Envío</th><td>Gratis a toda la UE, 24 a 48 horas</td></tr></table></section>
{contact_block(r, x["slug"], msg, cta)}
<section class="box"><h2 class="tt">También te puede interesar</h2>{grid(rel, r)}</section>
</main>"""
    return s + footer(r)

CSS = open(os.path.join(os.path.dirname(__file__), 'style.css')).read()
JS = open(os.path.join(os.path.dirname(__file__), 'app.js')).read()
os.makedirs(OUT + '/assets', exist_ok=True)
open(OUT + '/assets/style.css', 'w').write(CSS)
open(OUT + '/assets/app.js', 'w').write(JS)
open(OUT + '/assets/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#222"/><text x="16" y="23" font-family="Arial,sans-serif" font-weight="700" font-size="18" text-anchor="middle" fill="#fff">A</text></svg>')
open(OUT + '/index.html', 'w').write(home())
for c in CATS:
    os.makedirs(f'{OUT}/{c[0]}', exist_ok=True)
    open(f'{OUT}/{c[0]}/index.html', 'w').write(category(c))
for x in P:
    os.makedirs(f'{OUT}/alfombras/{x["slug"]}', exist_ok=True)
    open(f'{OUT}/alfombras/{x["slug"]}/index.html', 'w').write(product(x))
urls = [BASE] + [f'{BASE}{c[0]}/' for c in CATS] + [f'{BASE}alfombras/{x["slug"]}/' for x in P]
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc><lastmod>2026-12-02</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(OUT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
R4 = '/'
nf = head('Página no encontrada | Alfombras de África', 'La página que buscas no existe.', '404.html', R4, {"@context": "https://schema.org", **ORG})
nf += header(R4) + f'<main class="in"><section class="box"><h1 class="tt">Esta página no existe</h1><p class="intro">Puede que la piel que buscas haya cambiado de dirección.</p><a class="btn big" href="{R4}#coleccion">Ver todas las alfombras</a></section></main>' + footer(R4)
open(OUT + '/404.html', 'w').write(nf)
open(OUT + '/.nojekyll', 'w').write('')
print('ok', len(P))
