#!/usr/bin/env python3
"""Genera las páginas estáticas de la web de Vatio Pyme (cabecera, pie y SEO comunes).
Uso: python3 tools/build.py   (escribe los .html en la raíz del repo)"""
import json, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get('SITE_URL', 'https://vatiopyme.vercel.app')
API = os.environ.get('VP_API', 'https://vatiopyme-canales.vercel.app/api/web')
TEL, TEL_TXT = '+34663322127', '663 32 21 27'
EMAIL = 'vatiopyme@haglobalpartners.com'
EMPRESA, CIF = 'VATIO PYME SL', 'B05986864'
WA = 'https://wa.me/34663322127?text=' + 'Hola%2C%20quiero%20un%20estudio%20de%20mi%20factura%20de%20luz'

def ic(name, s=24):
    p = {
     'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
     'plug': '<path d="M9 2v6M15 2v6M6 8h12v4a6 6 0 0 1-12 0z"/><path d="M12 18v4"/>',
     'doc': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
     'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
     'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
     'bolt': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
     'gauge': '<path d="M12 14l4-4"/><path d="M3.5 18a10 10 0 1 1 17 0"/>',
     'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
     'wave': '<path d="M2 12c2.5-5 5-5 7.5 0s5 5 7.5 0 3.5-3 5-2"/>',
     'eye': '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
     'euro': '<path d="M18 6.5A7 7 0 1 0 18 17.5"/><path d="M4 10h9M4 14h9"/>',
     'lock': '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
     'store': '<path d="M3 9l1.5-5h15L21 9M3 9v11h18V9M3 9h18"/><path d="M9 20v-6h6v6"/>',
     'cup': '<path d="M4 8h13v5a6 6 0 0 1-12 0z"/><path d="M17 9h2a2 2 0 0 1 0 4h-2M7 2v3M11 2v3"/>',
     'factory': '<path d="M2 21V10l6 4V10l6 4V4h8v17z"/><path d="M6 17h2M11 17h2M17 17h2"/>',
     'building': '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>',
     'brief': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
     'home': '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
     'phone': '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
     'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
     'pin': '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
     'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    }[name]
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

WA_ICON = '<svg width="30" height="30" viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.2-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.4z"/></svg>'

NAV = [('/comparador-luz-empresas/', 'Luz'), ('/gas-empresas/', 'Gas'), ('/eficiencia-energetica/', 'Eficiencia energética'), ('/quienes-somos/', 'Quiénes somos'), ('/#preguntas', 'Preguntas'), ('/contacto/', 'Contacto')]

ORG = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Vatio Pyme", "legalName": EMPRESA, "taxID": CIF,
       "url": SITE + '/', "logo": SITE + '/assets/logo.svg', "image": SITE + '/assets/og.png', "email": EMAIL, "telephone": TEL,
       "slogan": "Energía · Eficiencia", "areaServed": "ES",
       "address": {"@type": "PostalAddress", "addressLocality": "Zaragoza", "addressRegion": "Aragón", "addressCountry": "ES"},
       "description": "Especialistas en conseguir el mejor precio de luz y gas para empresas, autónomos y hogares. Comparamos las principales comercializadoras y gestionamos el cambio sin coste."}

def page(path, title, desc, body, extra_ld=None, comparador=False, noindex=False):
    url = SITE + path
    ld = [ORG] + (extra_ld or [])
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a>' for h, t in NAV)
    html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'}
<meta name="theme-color" content="#0B2545">
<meta property="og:type" content="website"><meta property="og:locale" content="es_ES"><meta property="og:site_name" content="Vatio Pyme">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="vp-api" content="{API}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="{API.split('/api')[0]}">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{json.dumps(ld if len(ld) > 1 else ORG, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="/" aria-label="Vatio Pyme, inicio"><img src="/assets/logo.svg" alt="Vatio Pyme · Energía y eficiencia" width="183" height="40"></a>
<nav class="nav" aria-label="Principal">{nav}</nav>
<a class="tel" href="tel:{TEL}">{ic('phone', 18)} {TEL_TXT}</a>
<a class="btn btn-pri" href="/comparador-luz-empresas/#comparador">Calcular mi ahorro</a>
<button class="burger" aria-label="Menú" aria-expanded="false">{ic('menu', 28)}</button>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="cols">
<div><img class="logo" src="/assets/logo.svg" alt="Vatio Pyme" width="192" height="42"><p>Especialistas en conseguir el mejor precio de luz y gas para empresas, autónomos y hogares. Comparamos, negociamos y gestionamos tu contrato para que pagues lo justo.</p></div>
<div><h4>Servicios</h4><ul><li><a href="/comparador-luz-empresas/">Luz para empresas</a></li><li><a href="/gas-empresas/">Gas para empresas</a></li><li><a href="/eficiencia-energetica/">Optimización de potencia</a></li><li><a href="/eficiencia-energetica/#reactiva">Energía reactiva</a></li><li><a href="/eficiencia-energetica/#autoconsumo">Autoconsumo solar</a></li></ul></div>
<div><h4>Vatio Pyme</h4><ul><li><a href="/quienes-somos/">Quiénes somos</a></li><li><a href="/#como-funciona">Cómo funciona</a></li><li><a href="/#preguntas">Preguntas frecuentes</a></li><li><a href="/contacto/">Contacto</a></li></ul></div>
<div><h4>Contacto</h4><ul><li><a href="tel:{TEL}">{TEL_TXT}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Zaragoza · Atendemos en toda España</li></ul></div>
</div>
<div class="legal"><span>© <span id="y">{datetime.date.today().year}</span> {EMPRESA} · CIF {CIF}</span><span><a href="/aviso-legal/">Aviso legal</a> · <a href="/privacidad/">Privacidad</a> · <a href="/cookies/">Cookies</a></span></div>
</div></footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WA_ICON}</a>
<script src="/assets/site.js" defer></script>
{'<script src="/assets/comparador.js?v=2" defer></script>' if comparador else ''}
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path.endswith('/') else os.path.join(ROOT, path.strip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(html)
    return path

CMP = '<div class="cmp" id="comparador" data-comparador data-origen="{o}"><noscript>Activa JavaScript para usar el comparador o llámanos al ' + TEL_TXT + '.</noscript></div>'

TRUST = f'''<div class="trust"><div class="wrap">
<div>{ic('euro')}<span>Estudio gratuito<small>Nos paga la comercializadora</small></span></div>
<div>{ic('plug')}<span>Sin cortes de luz<small>Mismo contador e instalación</small></span></div>
<div>{ic('doc')}<span>Cero papeleo<small>Gestionamos todo el cambio</small></span></div>
<div>{ic('user')}<span>Asesor personal<small>Una persona, no un call center</small></span></div>
</div></div>'''

FAQ = [
 ('¿De verdad es gratis?', 'Sí. El estudio y la gestión del cambio no te cuestan nada. A Vatio Pyme nos paga la comercializadora cuando contratas a través de nosotros, igual que a cualquier distribuidor oficial. Tú pagas solo tus facturas de luz y gas, que serán más bajas.'),
 ('¿Me voy a quedar sin luz con el cambio?', 'No. El cambio de comercializadora es un trámite administrativo: la red, el contador y la instalación son los mismos. El suministro está garantizado por ley y no hay cortes ni visitas técnicas.'),
 ('¿Qué necesito para el cambio?', 'Solo tu última factura, el DNI o CIF del titular y el IBAN donde quieres domiciliar los recibos. Nosotros preparamos el contrato, te lo enviamos para firmar desde el móvil y avisamos a tu comercializadora actual.'),
 ('¿Cuánto se tarda?', 'El estudio, un minuto con nuestro comparador. El cambio suele estar activo en 2 a 4 semanas, según la distribuidora de tu zona. Mientras tanto sigues con tu compañía actual con total normalidad.'),
 ('¿Y si ya tengo la mejor tarifa?', 'Te lo diremos con total transparencia. A veces el ahorro no está en el precio sino en la potencia contratada, en la energía reactiva o en el autoconsumo: lo revisamos contigo sin compromiso.'),
 ('¿Qué tarifas comparáis?', 'En electricidad, tarifas para hogares y negocios (2.0TD) y para empresas con más potencia (3.0TD y 6.1TD). En gas natural, todas las tarifas de acceso (RL.1 a RL.6). Siempre de las principales comercializadoras del mercado libre y con sus precios actualizados.'),
 ('¿También me ayudáis con el gas?', 'Sí. Somos especialistas en luz y gas. Sube tu factura de gas en el comparador o déjanos tu teléfono: un asesor la estudia y te llama con la mejor oferta para tu consumo, normalmente en el mismo día.'),
 ('¿Tengo permanencia?', 'Depende de la oferta. Antes de firmar te indicamos siempre si tiene permanencia y sus condiciones, para que decidas con toda la información.'),
]
FAQ_LD = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
def faq_html(items=FAQ):
    return '<div class="faq">' + ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items)) + '</div>'

CTA = f'''<section class="s"><div class="wrap"><div class="cta reveal">
<div><h2>Tu próxima factura de luz y gas puede ser más baja.</h2><p>Sube tu factura y en un minuto sabrás cuánto ahorras. Si te convence, nosotros hacemos el resto.</p></div>
<div class="acts"><a class="btn btn-pri" href="/comparador-luz-empresas/#comparador">Calcular mi ahorro</a><a class="btn btn-ghost" href="tel:{TEL}">Llamar al {TEL_TXT}</a></div>
</div></div></section>'''

pages = []
# ---------------- INICIO
home = f'''
<section class="hero"><div class="wrap">
<div>
<span class="eyebrow">Especialistas en luz y gas · Zaragoza</span>
<h1>El mejor precio de luz y gas para tu empresa. <em>Sin pagar de más.</em></h1>
<p class="lead">Somos especialistas en conseguir a empresas y autónomos el mejor precio de electricidad y gas. Sube tu factura, te enseñamos al momento cuánto ahorras y, si te convence, gestionamos el cambio por ti: sin papeleo, sin cortes y sin coste.</p>
<ul class="checks"><li>Electricidad y gas natural</li><li>Comparamos las principales comercializadoras</li><li>Estudio gratis y sin compromiso</li><li>Un asesor personal de principio a fin</li></ul>
</div>
{CMP.format(o='inicio')}
</div></section>
{TRUST}
<section class="s" id="como-funciona"><div class="wrap">
<div class="s-head reveal"><span class="eyebrow">Cómo funciona</span><h2>Tres pasos. Ningún trámite para ti.</h2><p class="lead">Hemos convertido algo tan farragoso como cambiar de compañía de luz en un proceso de minutos.</p></div>
<div class="how">
<article class="reveal"><h3>Sube tu factura</h3><p>Una foto con el móvil o el PDF. Nuestro sistema lee tu potencia, tu consumo por periodos y lo que pagas hoy. No tienes que rellenar nada.</p></article>
<article class="reveal"><h3>Mira tu ahorro</h3><p>Calculamos tu misma factura con las tarifas vigentes y te enseñamos lo que pagarías, en euros y en porcentaje, con el desglose completo.</p></article>
<article class="reveal"><h3>Nosotros lo cambiamos</h3><p>Un asesor te confirma la oferta, prepara el contrato para firmar desde el móvil y se encarga de todo. Sigues con la luz como siempre.</p></article>
</div></div></section>
<section class="s alt"><div class="wrap grid2">
<div class="reveal"><span class="eyebrow">Así verás tu resultado</span><h2>Claridad total: lo que pagas hoy y lo que pagarías.</h2>
<p class="lead">Nada de letra pequeña. Te enseñamos tu factura recalculada concepto a concepto, con los mismos impuestos, el mismo alquiler de contador y sin servicios añadidos que no necesitas.</p>
<ul class="ticks"><li><b>Mismo consumo, mismo contador.</b> Solo cambia el precio que pagas por la energía.</li><li><b>Precios actualizados.</b> Trabajamos con las tarifas vigentes de cada comercializadora.</li><li><b>Te lo decimos claro.</b> Si hoy ya pagas un buen precio, también te lo diremos.</li></ul>
<a class="btn btn-pri" href="/comparador-luz-empresas/#comparador">Calcular mi ahorro</a></div>
<div class="example reveal" aria-label="Ejemplo ilustrativo de resultado">
<span class="eyebrow">Ejemplo ilustrativo · comercio 3.0TD</span>
<div class="row"><span>Factura actual (30 días)</span><b>612,40 €</b></div>
<div class="row"><span>Misma factura con la nueva tarifa</span><b>498,15 €</b></div>
<div class="row"><span>Servicios añadidos eliminados</span><b>−9,90 €</b></div>
<div class="tot"><span>Ahorro estimado al año</span><span>≈ 1.390 €</span></div>
<p class="note">Ejemplo orientativo. Tu ahorro depende de tu consumo, tu potencia y tu tarifa actual.</p>
</div></div></section>
<section class="s"><div class="wrap">
<div class="s-head c reveal"><span class="eyebrow">Por qué Vatio Pyme</span><h2>Especialistas en el precio de tu energía.</h2><p class="lead">No somos una comercializadora: trabajamos con varias, conocemos sus precios y condiciones, y te conseguimos la mejor oferta de luz y gas para tu consumo.</p></div>
<div class="grid3">
<div class="card reveal"><div class="ic">{ic('chart')}</div><h3>Luz y gas, en un solo asesor</h3><p>Analizamos tus facturas de electricidad y de gas con las tarifas vigentes de las principales comercializadoras, no con promociones genéricas.</p></div>
<div class="card reveal"><div class="ic">{ic('euro')}</div><h3>Sin coste para ti</h3><p>Nuestro trabajo lo paga la comercializadora. Tú no pagas ni el estudio ni la gestión.</p></div>
<div class="card reveal"><div class="ic">{ic('shield')}</div><h3>Transparencia</h3><p>Te contamos las condiciones de cada oferta, incluida la permanencia, antes de firmar nada.</p></div>
<div class="card reveal"><div class="ic">{ic('doc')}</div><h3>Gestión integral</h3><p>Contrato, firma digital, baja con tu compañía actual y seguimiento hasta que el cambio esté activo.</p></div>
<div class="card reveal"><div class="ic">{ic('gauge')}</div><h3>Más allá del precio</h3><p>Revisamos tu potencia contratada, los excesos y la energía reactiva: ahí suele haber un ahorro escondido.</p></div>
<div class="card reveal"><div class="ic">{ic('user')}</div><h3>Siempre la misma persona</h3><p>Tu asesor te acompaña antes, durante y después del cambio. Le llamas y te atiende quien conoce tu caso.</p></div>
</div></div></section>
<section class="s dark"><div class="wrap grid2">
<div class="reveal"><span class="eyebrow" style="color:#7fe0c9">Quiénes somos</span><h2>Una empresa de luz y gas en busca continua de la mejor gestión de tu energía.</h2></div>
<div class="reveal"><p class="lead" style="color:#c3d2df">Vatio Pyme nace en Zaragoza con una idea sencilla: que ninguna empresa pague por su energía más de lo que debe. Revisamos el mercado de electricidad y gas cada día, negociamos con las comercializadoras y acompañamos a cada cliente para que su contrato siga siendo el mejor mes a mes, no solo el día que firma.</p>
<a class="btn btn-ghost" href="/quienes-somos/">Conócenos</a></div>
</div></section>
<section class="s alt"><div class="wrap">
<div class="s-head reveal"><span class="eyebrow">Para quién</span><h2>Especialistas en la energía de las pymes.</h2><p class="lead">Cada negocio consume distinto. Por eso no hay una tarifa mejor para todos, sino una mejor para ti.</p></div>
<div class="sectors reveal">
<div>{ic('store')}<span>Comercios y tiendas<small>Horario comercial, 2.0TD y 3.0TD</small></span></div>
<div>{ic('cup')}<span>Hostelería<small>Bares, restaurantes y hoteles</small></span></div>
<div>{ic('factory')}<span>Industria y talleres<small>3.0TD y 6.1TD, maquinaria</small></span></div>
<div>{ic('building')}<span>Comunidades y oficinas<small>Zonas comunes, despachos</small></span></div>
<div>{ic('brief')}<span>Autónomos<small>Local y vivienda</small></span></div>
<div>{ic('home')}<span>Hogares<small>También para tu casa</small></span></div>
</div></div></section>
<section class="s dark"><div class="wrap">
<div class="s-head reveal"><span class="eyebrow" style="color:#7fe0c9">Eficiencia energética</span><h2>Pagar menos también es consumir mejor.</h2><p class="lead" style="color:#c3d2df">Además de la tarifa, te ayudamos a reducir la factura desde dentro.</p></div>
<div class="grid3">
<div class="card reveal"><div class="ic">{ic('gauge')}</div><h3>Optimización de potencia</h3><p>Ajustamos la potencia contratada a lo que realmente necesitas, periodo a periodo, para no pagar de más ni tener excesos.</p><a class="more" href="/eficiencia-energetica/#potencia">Saber más →</a></div>
<div class="card reveal"><div class="ic">{ic('wave')}</div><h3>Energía reactiva</h3><p>Si tu factura tiene recargos por reactiva, una batería de condensadores los elimina y suele amortizarse en pocos meses.</p><a class="more" href="/eficiencia-energetica/#reactiva">Saber más →</a></div>
<div class="card reveal"><div class="ic">{ic('sun')}</div><h3>Autoconsumo solar</h3><p>Estudiamos si te compensa producir tu propia energía con placas solares y cuánto tardarías en recuperar la inversión.</p><a class="more" href="/eficiencia-energetica/#autoconsumo">Saber más →</a></div>
</div></div></section>
<section class="s" id="preguntas"><div class="wrap">
<div class="s-head c reveal"><span class="eyebrow">Preguntas frecuentes</span><h2>Lo que nos preguntan antes de cambiar</h2></div>
{faq_html()}
</div></section>
{CTA}
'''
pages.append(page('/', 'Vatio Pyme · El mejor precio de luz y gas para tu empresa', 'Especialistas en conseguir el mejor precio de luz y gas para empresas y autónomos. Sube tu factura, descubre tu ahorro en un minuto y gestionamos el cambio gratis.', home, [FAQ_LD], comparador=True))

# ---------------- COMPARADOR
cmp_faq = FAQ[:4]
cmp = f'''
<section class="hero"><div class="wrap">
<div><span class="eyebrow">Comparador de tarifas de luz</span>
<h1>Comparador de luz para empresas y autónomos</h1>
<p class="lead">Sube tu última factura y nuestro comparador calcula, con tu consumo real, cuánto pagarías con las tarifas vigentes de las principales comercializadoras. Gratis, en un minuto y sin dar tus datos para ver el resultado.</p>
<ul class="checks"><li>Tarifas 2.0TD, 3.0TD y 6.1TD</li><li>Con tu consumo real por periodos</li><li>Resultado en euros, no en promesas</li><li>Sin registrarte para ver tu ahorro</li></ul></div>
{CMP.format(o='comparador')}
</div></section>
{TRUST}
<section class="s"><div class="wrap grid2">
<div class="prose reveal"><span class="eyebrow">Cómo compara</span><h2>Tu misma factura, con otro precio</h2>
<p>Un comparador de luz fiable no puede trabajar con medias. El nuestro lee de tu factura la <b>potencia contratada</b> y el <b>consumo de cada periodo</b> (punta, llano y valle o P1 a P6) y recalcula la factura completa con cada tarifa:</p>
<ul><li>Término de potencia: kW contratados × días × precio de la tarifa.</li><li>Término de energía: kWh de cada periodo × precio de la tarifa.</li><li>Mismos excesos, mismo alquiler de contador, impuesto eléctrico e IVA.</li><li>Sin los servicios añadidos (seguros, mantenimientos) que muchas compañías incluyen en la factura.</li></ul>
<p>El resultado es lo que habrías pagado este mes con la nueva tarifa. Así el ahorro es real y comparable.</p></div>
<div class="prose reveal"><span class="eyebrow">Tarifas de acceso</span><h2>¿Qué tarifa tiene tu negocio?</h2>
<table class="t"><tr><th>Tarifa</th><th>Para quién</th><th>Periodos</th></tr>
<tr><td><b>2.0TD</b></td><td>Hogares, autónomos y pequeños comercios hasta 15 kW</td><td>2 de potencia · 3 de energía</td></tr>
<tr><td><b>3.0TD</b></td><td>Negocios y pymes de más de 15 kW en baja tensión</td><td>6 de potencia · 6 de energía</td></tr>
<tr><td><b>6.1TD</b></td><td>Industria y grandes consumos en alta tensión</td><td>6 de potencia · 6 de energía</td></tr></table>
<p>La encontrarás en tu factura como «peaje de acceso» o «tarifa de acceso». No te preocupes si no la ves: nuestro comparador la detecta solo.</p></div>
</div></section>
<section class="s alt"><div class="wrap"><div class="s-head c reveal"><span class="eyebrow">Dudas</span><h2>Preguntas sobre el comparador</h2></div>{faq_html(cmp_faq)}</div></section>
{CTA}
'''
pages.append(page('/comparador-luz-empresas/', 'Comparador de tarifas de luz para empresas y autónomos | Vatio Pyme', 'Compara tu factura de luz con las tarifas de las principales comercializadoras. Sube tu factura y ve tu ahorro real en un minuto. 2.0TD, 3.0TD y 6.1TD. Gratis.', cmp,
  [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in cmp_faq]},
   {"@context": "https://schema.org", "@type": "Service", "name": "Comparador de tarifas de luz para empresas", "provider": {"@type": "Organization", "name": "Vatio Pyme"}, "areaServed": "ES", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}], comparador=True))

# ---------------- EFICIENCIA
ef = f'''
<section class="page-hero"><div class="wrap"><span class="eyebrow" style="color:#7fe0c9">Eficiencia energética</span>
<h1>Reduce tu factura desde dentro de tu negocio</h1><p class="lead">La tarifa es solo una parte. Revisamos cómo y cuándo consumes para que dejes de pagar por potencia que no usas, por recargos evitables o por energía que podrías producir tú.</p>
<p><a class="btn btn-pri" href="/contacto/">Pedir un estudio de eficiencia</a></p></div></section>
<section class="s" id="potencia"><div class="wrap grid2">
<div class="prose reveal"><span class="eyebrow">Optimización de potencia</span><h2>¿Pagas por kW que no necesitas?</h2>
<p>El término de potencia se paga aunque no consumas. Muchas empresas tienen contratada más potencia de la que usan, o al revés: se quedan cortas y pagan <b>excesos de potencia</b> cada mes.</p>
<p>Analizamos tus curvas de carga (los datos de tu contador) y te proponemos la potencia óptima para cada periodo. La solicitud a la distribuidora la gestionamos nosotros.</p></div>
<div class="card reveal"><div class="ic">{ic('gauge')}</div><h3>Ideal si…</h3><ul class="ticks"><li>Tienes tarifa 3.0TD o 6.1TD</li><li>Ves «excesos de potencia» en tu factura</li><li>Tu actividad ha cambiado (menos maquinaria, horarios)</li></ul></div>
</div></section>
<section class="s alt" id="reactiva"><div class="wrap grid2">
<div class="card reveal"><div class="ic">{ic('wave')}</div><h3>Ideal si…</h3><ul class="ticks"><li>Tu factura incluye «energía reactiva»</li><li>Tienes motores, compresores, frío industrial o iluminación fluorescente</li><li>Pagas recargos todos los meses</li></ul></div>
<div class="prose reveal"><span class="eyebrow">Energía reactiva</span><h2>Elimina los recargos por reactiva</h2>
<p>La energía reactiva es la que generan motores y equipos inductivos. Por encima de cierto nivel, la distribuidora la penaliza en tu factura.</p>
<p>Una <b>batería de condensadores</b> correctamente dimensionada la compensa y elimina el recargo. Te indicamos cuánto pagas hoy por reactiva y en cuántos meses se amortiza la batería.</p></div>
</div></section>
<section class="s" id="autoconsumo"><div class="wrap grid2">
<div class="prose reveal"><span class="eyebrow">Autoconsumo solar</span><h2>Produce tu propia energía</h2>
<p>Si tu negocio consume de día, las placas solares pueden cubrir una parte importante de tu consumo. Estudiamos tu tejado, tu consumo horario y las ayudas disponibles para decirte con números si te compensa y en cuánto tiempo recuperas la inversión.</p>
<p>Y combinamos el autoconsumo con la tarifa que mejor paga tus excedentes.</p></div>
<div class="card reveal"><div class="ic">{ic('sun')}</div><h3>Ideal si…</h3><ul class="ticks"><li>Tu consumo es mayoritariamente diurno</li><li>Tienes cubierta o terreno disponible</li><li>Quieres protegerte de las subidas de precio</li></ul></div>
</div></section>
{CTA}
'''
pages.append(page('/eficiencia-energetica/', 'Eficiencia energética para empresas: potencia, reactiva y autoconsumo | Vatio Pyme', 'Optimiza la potencia contratada, elimina recargos por energía reactiva y estudia el autoconsumo solar. Asesoría de eficiencia energética para pymes en Zaragoza y toda España.', ef))


# ---------------- GAS
gas_faq = [
 ('¿Qué tarifa de gas tengo?', 'Depende de tu consumo anual: RL.1 hasta 5.000 kWh/año, RL.2 hasta 15.000, RL.3 hasta 50.000, RL.4 hasta 300.000 y RL.5 y RL.6 para grandes consumos. Aparece en tu factura como «peaje» o «tarifa de acceso».'),
 ('¿Puedo tener la luz y el gas con compañías distintas?', 'Sí. Buscamos el mejor precio para cada suministro por separado y, si te compensa, también ofertas conjuntas.'),
 ('¿Hay que cambiar algo en la instalación?', 'No. El gas llega por la misma red y con el mismo contador. Solo cambia la empresa que te factura y el precio que pagas.'),
]
gs = f"""
<section class="hero"><div class="wrap">
<div><span class="eyebrow">Gas natural para empresas</span>
<h1>Gas para empresas al mejor precio</h1>
<p class="lead">Hostelería, industria, talleres, comunidades y negocios con calefacción o agua caliente: el gas es una parte importante de tus costes. Nuestros especialistas comparan tu factura de gas con las tarifas vigentes y te consiguen el mejor precio por kWh y por término fijo.</p>
<ul class="checks"><li>Tarifas RL.1 a RL.6</li><li>Precio fijo o indexado, según te convenga</li><li>Estudio gratis en el mismo día</li><li>Gestionamos el cambio sin cortes</li></ul></div>
{CMP.format(o='gas')}
</div></section>
{TRUST}
<section class="s"><div class="wrap grid2">
<div class="prose reveal"><span class="eyebrow">Cómo trabajamos</span><h2>Dónde está el ahorro en tu factura de gas</h2>
<p>La factura de gas tiene dos partes que se negocian: el <b>término fijo</b> (lo que pagas cada día aunque no consumas) y el <b>término variable</b> (el precio de cada kWh). Revisamos los dos, junto con el alquiler del contador y los servicios añadidos, para calcular lo que pagarías con cada comercializadora.</p>
<ul><li>Precio fijo durante 12 meses para que sepas lo que vas a pagar.</li><li>O precio indexado al mercado si tu consumo y tu perfil lo aconsejan.</li><li>Sin servicios de mantenimiento ni seguros que no necesitas.</li></ul></div>
<div class="prose reveal"><span class="eyebrow">Tarifas de acceso</span><h2>¿Qué tarifa de gas tiene tu negocio?</h2>
<table class="t"><tr><th>Tarifa</th><th>Consumo anual</th><th>Habitual en</th></tr>
<tr><td><b>RL.1</b></td><td>Hasta 5.000 kWh</td><td>Hogares y pequeños locales</td></tr>
<tr><td><b>RL.2</b></td><td>5.000 a 15.000 kWh</td><td>Viviendas con calefacción, comercios</td></tr>
<tr><td><b>RL.3</b></td><td>15.000 a 50.000 kWh</td><td>Bares, restaurantes, oficinas</td></tr>
<tr><td><b>RL.4</b></td><td>50.000 a 300.000 kWh</td><td>Hoteles, comunidades, talleres</td></tr>
<tr><td><b>RL.5 – RL.6</b></td><td>Más de 300.000 kWh</td><td>Industria y grandes consumos</td></tr></table></div>
</div></section>
<section class="s alt"><div class="wrap"><div class="s-head c reveal"><span class="eyebrow">Dudas</span><h2>Preguntas sobre el gas</h2></div>{faq_html(gas_faq)}</div></section>
{CTA}
"""
pages.append(page('/gas-empresas/', 'Tarifas de gas para empresas y autónomos al mejor precio | Vatio Pyme', 'Especialistas en conseguir el mejor precio de gas natural para empresas: tarifas RL.1 a RL.6, precio fijo o indexado. Estudio gratis de tu factura de gas y cambio sin cortes.', gs,
  [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in gas_faq]}], comparador=True))


# ---------------- QUIÉNES SOMOS
qs = f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow" style="color:#7fe0c9">Quiénes somos</span>
<h1>Especialistas en luz y gas, en busca continua de la mejor gestión de tu energía</h1>
<p class="lead">Somos Vatio Pyme, una empresa de Zaragoza dedicada a conseguir el mejor precio de electricidad y gas para empresas, autónomos y hogares, y a que lo sigan teniendo con el tiempo.</p></div></section>
<section class="s"><div class="wrap grid2">
<div class="prose reveal"><span class="eyebrow">Nuestra historia</span><h2>Nacimos para que las pymes paguen lo justo</h2>
<p>La factura de luz y gas es uno de los costes que más pesa en un negocio y, a la vez, uno de los que menos tiempo se le dedica. Tarifas que cambian, condiciones difíciles de comparar, servicios añadidos que nadie pidió… Vatio Pyme nace para ocuparse de todo eso por ti.</p>
<p>No somos una comercializadora: somos tu <b>gestor energético</b>. Trabajamos con varias compañías, conocemos sus precios y condiciones, y elegimos para cada cliente la oferta que mejor encaja con su consumo.</p></div>
<div class="prose reveal"><span class="eyebrow">Nuestra forma de trabajar</span><h2>Gestión continua, no una venta puntual</h2>
<p>El mercado energético se mueve cada mes. Por eso no desaparecemos después de firmar: seguimos revisando tus facturas, vigilamos el final de tus condiciones y te avisamos cuando hay una opción mejor o cuando conviene ajustar la potencia.</p>
<ul class="ticks"><li><b>Revisión periódica</b> de tus contratos de luz y gas.</li><li><b>Aviso antes de que acaben</b> tus precios o tu permanencia.</li><li><b>Un único interlocutor</b> para todos tus suministros.</li></ul></div>
</div></section>
<section class="s alt"><div class="wrap">
<div class="s-head c reveal"><span class="eyebrow">Nuestros valores</span><h2>Energía · Eficiencia</h2><p class="lead">Nuestro lema resume lo que hacemos: conseguirte la mejor energía y ayudarte a usarla mejor.</p></div>
<div class="grid3">
<div class="card reveal"><div class="ic">{ic('shield')}</div><h3>Transparencia</h3><p>Te explicamos cada oferta con sus condiciones reales, incluida la permanencia. Si ya tienes un buen precio, te lo decimos.</p></div>
<div class="card reveal"><div class="ic">{ic('chart')}</div><h3>Búsqueda continua</h3><p>Seguimos el mercado de luz y gas día a día para que tu contrato siga siendo competitivo.</p></div>
<div class="card reveal"><div class="ic">{ic('user')}</div><h3>Cercanía</h3><p>Un asesor de Zaragoza que conoce tu caso y te atiende por teléfono, WhatsApp o en persona.</p></div>
</div></div></section>
{CTA}
"""
pages.append(page('/quienes-somos/', 'Quiénes somos | Vatio Pyme, especialistas en luz y gas en Zaragoza', 'Vatio Pyme es una empresa de Zaragoza especialista en conseguir el mejor precio de luz y gas para empresas y autónomos, con una gestión continua de tu energía.', qs))

# ---------------- CONTACTO
ct = f'''
<section class="hero"><div class="wrap">
<div><span class="eyebrow">Contacto</span><h1>Hablemos de tu factura</h1>
<p class="lead">Déjanos tu teléfono y te llamamos, o sube tu factura de luz o de gas y te enseñamos tu ahorro. Atendemos a empresas, autónomos y hogares de toda España desde Zaragoza.</p>
<ul class="checks" style="grid-template-columns:1fr"><li><a style="color:#fff;text-decoration:none" href="tel:{TEL}">{TEL_TXT}</a></li><li><a style="color:#fff;text-decoration:none" href="mailto:{EMAIL}">{EMAIL}</a></li><li><a style="color:#fff;text-decoration:none" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li></ul></div>
{CMP.format(o='contacto')}
</div></section>
'''
pages.append(page('/contacto/', 'Contacto | Vatio Pyme, asesoría energética en Zaragoza', 'Contacta con Vatio Pyme: te llamamos gratis para estudiar tu factura de luz. Teléfono, email y WhatsApp. Zaragoza y toda España.', ct, comparador=True))

# ---------------- LEGALES
def legal(path, title, h1, body):
    return page(path, f'{title} | Vatio Pyme', f'{title} de la web de Vatio Pyme.', f'<section class="page-hero"><div class="wrap"><h1>{h1}</h1></div></section><section class="s"><div class="wrap prose">{body}</div></section>')
ID = f'<p><b>Titular:</b> {EMPRESA} · <b>CIF:</b> {CIF} · <b>Domicilio:</b> Zaragoza (España) · <b>Email:</b> <a href="mailto:{EMAIL}">{EMAIL}</a> · <b>Teléfono:</b> {TEL_TXT}</p>'
pages.append(legal('/aviso-legal/', 'Aviso legal', 'Aviso legal', f'''<h2>Identificación</h2>{ID}
<p>En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), se informa de los datos del titular de este sitio web.</p>
<h2>Objeto</h2><p>Esta web informa de los servicios de asesoría energética de Vatio Pyme y permite estimar el ahorro en la factura eléctrica. Vatio Pyme no es una comercializadora de energía: actúa como asesor y canal de venta de distintas comercializadoras, que le retribuyen por los contratos gestionados.</p>
<h2>Carácter orientativo del comparador</h2><p>Los resultados del comparador son estimaciones basadas en los datos de la factura aportada y en los precios vigentes en la fecha de la consulta. La oferta vinculante es la que emite la comercializadora en el contrato.</p>
<h2>Propiedad intelectual</h2><p>Los contenidos, marcas y diseño de esta web pertenecen a {EMPRESA} o a sus legítimos titulares. Queda prohibida su reproducción sin autorización.</p>
<h2>Responsabilidad</h2><p>Vatio Pyme no se responsabiliza de los daños derivados del uso de la web ni de los contenidos de sitios enlazados de terceros.</p>
<h2>Legislación</h2><p>Este aviso se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales de Zaragoza, salvo que la ley disponga otro fuero.</p>'''))
pages.append(legal('/privacidad/', 'Política de privacidad', 'Política de privacidad', f'''<h2>Responsable del tratamiento</h2>{ID}
<h2>Qué datos tratamos</h2><p>Los que nos facilitas en los formularios (nombre, teléfono, email, empresa) y, si la subes, la factura eléctrica con los datos que contiene (titular, CUPS, dirección de suministro, potencias, consumos e importes).</p>
<h2>Para qué</h2><ul><li>Calcular tu ahorro estimado con el comparador. Si no nos dejas tus datos de contacto, no guardamos la factura: solo el cálculo, sin tu nombre, NIF ni dirección y con los 4 últimos caracteres del CUPS.</li><li>Contactarte para presentarte la oferta y, si la aceptas, gestionar la contratación con la comercializadora elegida.</li></ul>
<h2>Legitimación</h2><p>El cálculo del ahorro: medidas previas a un contrato que nos pides al subir la factura. La llamada: tu consentimiento, que puedes retirar cuando quieras. La contratación: la ejecución del contrato. El registro de cálculos: nuestro interés legítimo en comprobar qué se ofreció.</p>
<p>La factura la lee un sistema automático que usa inteligencia artificial. No tomamos decisiones automáticas que te afecten legalmente.</p>
<h2>Destinatarios</h2><p>La comercializadora con la que decidas contratar. La red de comercializadoras a través de la que se tramita el contrato, si nos pides seguir adelante. Los proveedores que alojan la web y la base de datos y el que lee las facturas; algunos están en Estados Unidos o pueden tratar datos allí. No cedemos tus datos a terceros con fines comerciales.</p>
<h2>Conservación</h2><p>Mientras dure la relación y, después, durante los plazos legales. Si no llegas a contratar, los conservamos 12 meses como máximo. Los cálculos sin datos de contacto, 6 meses.</p>
<h2>Tus derechos</h2><p>Puedes acceder, rectificar, suprimir, oponerte, limitar el tratamiento y portar tus datos escribiendo a <a href="mailto:{EMAIL}">{EMAIL}</a>. También puedes reclamar ante la Agencia Española de Protección de Datos (www.aepd.es).</p>'''))
pages.append(legal('/cookies/', 'Política de cookies', 'Política de cookies', '''<p>Esta web no utiliza cookies propias ni de terceros con fines analíticos o publicitarios. Solo puede usar almacenamiento técnico imprescindible para el funcionamiento del comparador.</p>
<p>Si en el futuro incorporamos herramientas de medición o publicidad, te pediremos el consentimiento previo mediante un aviso y actualizaremos esta política.</p>'''))

# ---------------- 404, sitemap, robots
page('/404.html', 'Página no encontrada | Vatio Pyme', 'La página que buscas no existe.', f'<section class="page-hero"><div class="wrap"><h1>Esta página no existe</h1><p class="lead">Pero tu ahorro sí. Vuelve al inicio o calcula cuánto puedes ahorrar en tu factura.</p><p><a class="btn btn-pri" href="/comparador-luz-empresas/#comparador">Calcular mi ahorro</a> <a class="btn btn-ghost" href="/">Ir al inicio</a></p></div></section>', noindex=True)
hoy = datetime.date.today().isoformat()
prio = {'/': '1.0', '/comparador-luz-empresas/': '0.9', '/gas-empresas/': '0.9', '/quienes-somos/': '0.6', '/eficiencia-energetica/': '0.7', '/contacto/': '0.6'}
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  ''.join(f'  <url><loc>{SITE}{p}</loc><lastmod>{hoy}</lastmod><priority>{prio.get(p, "0.3")}</priority></url>\n' for p in pages) + '</urlset>\n')
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('Páginas:', pages)
