#!/usr/bin/env python3
"""Genera el sitio estático en ./sitio.  Uso: python3 build.py
Cambiar BORRADOR a False antes de publicar."""
import json, pathlib, shutil, re, html

BORRADOR = True
GA_ID = ""  # ID de Google Analytics 4 (G-XXXX) para medir llamadas, WhatsApp y formularios
BASE = "https://www.multiservis.com.pe/"
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "sitio"
TEL, TELV, WA = "+51993114884", "993 114 884", "51993114884"
MAIL = "ventas@multiservis.com.pe"
DIR = "Av. Canta Callao Mz. A Lt6 1, Urb. Arizona II, San Martín de Porres, Lima"
HORARIO = "Lunes a viernes de 8:30 a 19:00 y sábados de 9:00 a 14:00"
MAPA = "https://www.google.com/maps/search/?api=1&query=Av.+Canta+Callao+Urb.+Arizona+II+San+Martin+de+Porres"

# slug, nombre, familia, resumen, incluye, consejo antes de cotizar
S = [
("drywall","Drywall","Drywall y techos","Tabiques, forros y muebles en drywall para casas, locales y oficinas.",
 ["Tabiques divisorios","Forrado de muros","Techos rectos o curvos","Muebles y nichos decorativos"],"Indique el largo y alto del muro, y si el ambiente tiene humedad. Así elegimos la placa correcta."),
("cielo-raso","Cielo raso y baldosas","Drywall y techos","Cielos rasos lisos o con baldosas desmontables, nivelados y listos para iluminar.",
 ["Cielo raso de drywall","Sistema de baldosas desmontables","Preparación para luminarias","Reposición de baldosas"],"Cuéntenos si necesita acceder a tuberías o cables por encima del techo."),
("techos-policarbonato","Techos de policarbonato","Drywall y techos","Coberturas que dejan pasar la luz para patios, terrazas y cocheras.",
 ["Estructura de aluminio o madera","Planchas de policarbonato","Remates y canaletas","Cambio de planchas dañadas"],"Una foto del espacio y sus medidas aproximadas ayuda a definir la estructura."),
("techos-sol-y-sombra","Techos sol y sombra","Drywall y techos","Techos para exteriores que dan sombra sin cerrar el ambiente.",
 ["Estructura a medida","Listones o paneles","Acabado para intemperie","Mantenimiento"],"Indique a qué hora cae más sol en el espacio."),
("remodelaciones","Remodelaciones","Obra y acabados","Remodelación de cocinas, baños, viviendas, locales y oficinas con un solo equipo.",
 ["Sala, cocina, comedor y baños","Departamentos y viviendas","Oficinas y locales comerciales","Centros educativos y agencias bancarias"],"Traiga fotos de referencia y un presupuesto estimado; ordenan mucho la conversación."),
("albanileria","Albañilería","Obra y acabados","Obra húmeda: muros, columnas, techos aligerados, tarrajeo y demoliciones.",
 ["Asentado de ladrillo","Columnas y techos aligerados","Tarrajeo","Demolición y retiro"],"Si tiene planos, envíelos. Los cambios en elementos estructurales requieren revisión profesional."),
("pintura","Pintura","Obra y acabados","Pintado de casas, edificios y locales, con empastado e impermeabilización.",
 ["Obras, edificios y casas","Barandas y puertas de madera o fierro","Empastado","Impermeabilización"],"Mencione si hay salitre, manchas o filtraciones: hay que resolverlas antes de pintar."),
("revestimiento-y-enchape","Revestimiento y enchape","Obra y acabados","Colocación de cerámico, porcelanato y piedra natural en pisos y paredes.",
 ["Cerámico y porcelanato","Piedra natural y laja","Baños resistentes a la humedad","Interiores y exteriores"],"Confirme el formato de la pieza que quiere; influye en la merma y el tiempo."),
("vidrieria","Vidriería","Obra y acabados","Instalación y mantenimiento de vidrios para ventanas, puertas y divisiones.",
 ["Ventanas","Mamparas interiores y exteriores","Vidrio templado para zonas de alto tránsito","Mantenimiento y reparación"],"Indique el piso en que se instalará y el uso de la zona, para definir el tipo de vidrio."),
("carpinteria-y-ebanisteria","Carpintería y ebanistería","Obra y acabados","Muebles a medida, estructuras metálicas y coberturas.",
 ["Muebles de madera y metal","Estructuras de acero, fierro y aluminio","Techos parabólicos, a dos aguas y de calamina","Pisos de madera: instalación y pulido","Divisiones y machimbrado"],"Un boceto a mano con medidas es suficiente para empezar."),
("electricidad","Electricidad","Instalaciones","Cableado, iluminación LED, detectores de humo y puntos de datos.",
 ["Sistemas de conmutación y cableado","Iluminación LED","Detectores de humo","Redes y conexiones HDMI"],"Si algo huele a quemado o saltan las llaves, corte la energía y llámenos."),
("gasfiteria","Gasfitería","Instalaciones","Redes de agua y desagüe, aparatos sanitarios y griferías.",
 ["Agua y desagüe","Aparatos sanitarios","Griferías","Reparación de fugas"],"Ante una fuga, cierre la llave general y tome una foto del punto."),
("aire-acondicionado","Aire acondicionado","Instalaciones","Instalación, mantenimiento y reparación de equipos de aire acondicionado.",
 ["Instalación","Mantenimiento preventivo","Reparación de averías","Optimización del consumo de energía"],"Envíe marca, modelo y una foto de la placa del equipo."),
("camaras-de-seguridad","Cámaras de seguridad","Seguridad y diseño","Videovigilancia para viviendas y negocios, instalada y configurada.",
 ["Ubicación de cámaras","Cableado y grabador","Acceso desde el celular","Mantenimiento"],"Piense qué zonas quiere ver y cuántos días de grabación necesita."),
("cerco-electrico","Cerco eléctrico","Seguridad y diseño","Protección perimétrica para muros de viviendas, locales y almacenes.",
 ["Evaluación del perímetro","Energizador y líneas","Señalización de advertencia","Mantenimiento"],"Indique los metros de perímetro. La instalación debe respetar las normas de seguridad y del municipio."),
("sistema-estructurado","Sistema estructurado","Seguridad y diseño","Cableado de redes y telecomunicaciones ordenado y rotulado.",
 ["Cableado estructurado","Redes de datos","Centros de datos","Mantenimiento de redes"],"Cuente cuántos puestos y equipos conectará, con algo de margen."),
("planos","Planos","Seguridad y diseño","Diseño de planos a medida y asesoría técnica antes de construir.",
 ["Levantamiento de medidas","Distribución","Planos del proyecto","Asesoría técnica"],"Pregunte por los requisitos de su municipalidad si va a tramitar una licencia."),
]
PROY = ["Discovery Inox","Drywall Albo","Ventanas Albo","Protecline","Soprin"]
FAM = list(dict.fromkeys(s[2] for s in S))
e = html.escape

def rel(path, to):
    """Enlace relativo desde la página `path` (ej. 'servicios/drywall/') hacia `to`."""
    up = "../" * path.count("/")
    is_page = to == "" or to.endswith("/")
    return up + to + ("index.html" if BORRADOR and is_page else "") or "./"

NEGOCIO = {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":BASE+"#negocio","name":"Multiservis",
 "url":BASE,"telephone":TEL,"email":MAIL,"image":BASE+"og.png",
 "address":{"@type":"PostalAddress","streetAddress":"Av. Canta Callao Mz. A Lt6 1, Urb. Arizona II","addressLocality":"San Martín de Porres","addressRegion":"Lima","addressCountry":"PE"},
 "openingHours":["Mo-Fr 08:30-19:00","Sa 09:00-14:00"],"areaServed":"Lima",
 "sameAs":["https://www.facebook.com/multiservislima","https://www.instagram.com/multiservisperu"]}
urls = []

def medicion():
    if not GA_ID: return ""
    return f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}")</script>'

def page(path, title, desc, body, crumbs=()):
    r = lambda to: rel(path, to)
    ld = [NEGOCIO]
    trail = ""
    if crumbs:
        items = [("Inicio","")] + list(crumbs)
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]})
        trail = '<nav class="migas w" aria-label="Ruta">' + " / ".join(
            f'<a href="{r(u)}">{n}</a>' for n,u in items[:-1]) + f" / <span>{items[-1][0]}</span></nav>"
    nav = "".join(f'<a href="{r(u)}"{" aria-current=page" if path==u else ""}>{n}</a>' for n,u in
        [("Servicios","servicios/"),("Proyectos","proyectos/"),("Nosotros","nosotros/"),("Contacto","contacto/")])
    aviso = '<p class="borrador">Versión de revisión. Este no es todavía el sitio publicado.</p>' if BORRADOR else ""
    robots = '<meta name="robots" content="noindex, nofollow">' if BORRADOR else ""
    doc = f'''<!doctype html>
<html lang="es-PE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">{robots}
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_PE">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{BASE}og.png">
<link rel="icon" href="{r('favicon.svg')}" type="image/svg+xml">
<link rel="preload" href="{r('assets/archivo.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r('assets/estilo.css')}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script src="{r('assets/lenis.min.js')}" defer></script>
<script src="{r('assets/app.js')}" defer></script>{medicion()}
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>{aviso}
<header class="top"><div class="w">
<a class="marca" href="{r('')}">{img("logo",path,"Multiservis",'width="110" height="48"')}</a>
<button type="button" class="menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span class="oculto">Menú</span></button>
<nav id="nav" aria-label="Principal">{nav}<a class="nav-cta" href="https://wa.me/{WA}">Cotizar ahora</a></nav>
</div></header>
{trail}
<main id="main">
{body}
</main>
<section class="cierre"><div class="w">
<h2>¿Empezamos su proyecto?</h2><p>Visitamos, medimos y cotizamos sin costo.</p>
<p class="acciones"><a class="btn claro" href="{r('contacto/')}">Pedir visita gratis</a> <a class="btn linea" href="tel:{TEL}">Llamar al {TELV}</a></p>
</div></section>
<footer><div class="w cols">
<div><strong>Multiservis</strong><p>Drywall, remodelaciones y mantenimiento en Lima.</p></div>
<div><strong>Contacto</strong><p><a href="tel:{TEL}">{TELV}</a><br><a href="mailto:{MAIL}">{MAIL}</a><br>{DIR}<br>{HORARIO}</p></div>
<div><strong>Más</strong><p><a href="https://www.facebook.com/multiservislima">Facebook</a><br><a href="https://www.instagram.com/multiservisperu">Instagram</a><br><a href="{r('privacidad/')}">Privacidad</a></p></div>
</div></footer>
<div class="barra-movil"><a href="tel:{TEL}">Llamar</a><a href="https://wa.me/{WA}?text=Hola%2C%20quisiera%20una%20cotizaci%C3%B3n.">Cotizar por WhatsApp</a></div>
</body>
</html>
'''
    f = OUT / path / "index.html"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(doc, encoding="utf-8")
    urls.append(path)

def familias(path):
    return '<div class="fam">' + "".join(f'<div><h3>{fam}</h3><ul>' + "".join(
        f'<li><a href="{rel(path,"servicios/"+s[0]+"/")}">{s[1]}</a></li>' for s in S if s[2]==fam) + "</ul></div>" for fam in FAM) + "</div>"

WP = BASE + "wp-content/uploads/"
F = {"logo":"2025/03/Diseno-sin-titulo-13.png.jpg",
 "cielo":"2024/10/24-topaz-enhance-930x1024.jpg",
 "pintando":"2024/10/Imagen-de-WhatsApp-2024-10-06-a-las-23.29.39_df26eac7-768x1024.jpg",
 "cuadrilla":"2024/10/Pintura-b4-topaz-denoise-enhance-sharpen-1024x597.jpg",
 "mamparas":"2024/10/Imagen-de-WhatsApp-2024-10-03-a-las-22.17.07_d5a5192c-1024x576.jpg",
 "cocina":"2024/10/1-topaz-enhance.jpg","drywall":"2024/10/3-topaz-enhance.jpg","edificios":"2024/10/14-topaz-enhance-1.jpg",
 "p1":"2024/10/3.png","p2":"2024/10/imagen_2024-10-04_122801126.png","p3":"2024/10/imagen_2024-10-04_123322241.png",
 "p4":"2024/10/imagen_2024-10-04_124101295.png","p5":"2024/10/imagen_2024-10-04_124449097.png",
 "video":"2024/09/video.mp4","intro":"2024/10/MLS-V.2.mp4"}
T = "elementor/thumbs/"
for i,n in enumerate("""cliente1-quy8vo17zk178vihl04cz2kf6pkc44t02l1rnw7b40.jpg
cliente2-quy8vn3dspzwx9juqhpqeksylboywfp9qgea6m8pa8.jpg
cliente3-quy8vm5jlvymlnl7vzb3u31hzxtloqljebqspca3gg.jpg
cliente4-quy8vm5jlvymlnl7vzb3u31hzxtloqljebqspca3gg.jpg
cliente5-quy8vl7pf1xca1ml1gwh9la1ejy8h1ht273b82bhmo.jpg
cliente6-quy8vk9v87w1yfny6yhup3ikt62v9ce2q2ftqscvsw.jpg
cliente7-quy8vjc11durmtpbcg384lr47s7i1nacdxsc9ie9z4.jpg
c1-qv2kyu1m5q8z4zcylf3aaldydjemcvibmvn48alw5c.jpg
c2-qv2kyqa9ee3tujif7dgs0mc3zzx5i33ead16b6rgu8.jpg
c3-qv2kyngqtvzyvpminu8wb51q7ub1uzs79z2pvcvncw.jpg
c4-qv2kyirjvptj9ntcfa7rgo8f8wy7si9jlbtagz2m80.jpg
c5-qv2kyf074dodz7yt18l96p6kvdgqxpum8t7cjv86ww.png""".split()): F[f"cli{i+1}"] = T+n

from fotos import SERVICIOS as FS, EQUIPO
for slug, lista in FS.items():
    for i, ruta in enumerate(lista): F[f"{slug}:{i}"] = ruta
for k, ruta, *_ in EQUIPO: F[k] = ruta

def m(key, path):
    """Archivo local en media/ si ya se descargó; si no, el del sitio actual."""
    name = F[key].split("/")[-1]
    return rel(path, "media/"+name) if (ROOT/"media"/name).exists() else WP+F[key]

def img(key, path, alt, extra='loading="lazy"'):
    return f'<img src="{m(key,path)}" alt="{e(alt)}" {extra} decoding="async">'

FOTO_SERV = {"drywall":"drywall","cielo-raso":"cielo","pintura":"pintando","remodelaciones":"cocina","vidrieria":"mamparas"}

def con_cartel(foto, texto):
    return f'<figure class="foto-serv">{foto}<figcaption class="cartel"><b>{texto}</b></figcaption></figure>'

def clientes(path):
    row = "".join(img(f"cli{i}",path,"Cliente de Multiservis") for i in range(1,13))
    return f'<section class="blanco clientes" aria-label="Clientes"><div class="w"><h2>Clientes</h2></div><div class="cinta"><div>{row}</div><div aria-hidden="true">{row}</div></div></section>'

def galeria(path):
    fotos=[("cielo","Instalación de baldosas de cielo raso en oficina"),("pintando","Personal pintando el marco de una ventana"),
      ("cuadrilla","Cuadrilla trabajando en pintado industrial"),("mamparas","Mamparas de vidrio instaladas en oficina"),
      ("drywall","Trabajo de drywall"),("cocina","Remodelación de cocina"),("edificios","Pintado de edificio")]
    return "".join(
      f'<button type="button" class="toma">{img(k,path,a)}<span>{a}</span></button>' for k,a in fotos)

def videos(path):
    return f'<div class="videos"><video controls preload="metadata" playsinline src="{m("video",path)}#t=0.5" aria-label="Video de la trayectoria de Multiservis"></video><video controls preload="metadata" playsinline src="{m("intro",path)}#t=0.5" aria-label="Video de presentación"></video></div>'

def proyectos(path="proyectos/"):
    return '<div class="obras">'+"".join(f'<figure class="sube">{img(f"p{i+1}",path,"Obra "+n)}<figcaption>{n}</figcaption></figure>' for i,n in enumerate(PROY))+'</div>'

VENTAJAS = [("Visita técnica gratis","Vamos, medimos y le decimos qué conviene."),("Garantía","En todos nuestros servicios."),
 ("Atención personalizada","Trato directo y cordial."),("Equipo profesional","Supervisión en obra."),
 ("6 cuotas","Financie su proyecto."),("Tarjetas de crédito","Pague como le resulte cómodo.")]
def ventajas():
    return '<div class="ventajas">'+"".join(f'<div class="sube"><h3>{a}</h3><p>{b}</p></div>' for a,b in VENTAJAS)+'</div>'

PREGUNTAS = [("¿La visita tiene costo?","No. La visita técnica es gratis."),
 ("¿Cómo puedo pagar?","Aceptamos tarjetas de crédito y ofrecemos financiamiento en 6 cuotas."),
 ("¿Atienden a empresas y a particulares?","Sí, a ambos."),
 ("¿En qué horario atienden?", HORARIO+"."),
 ("¿Dónde están?", DIR+".")]
def preguntas():
    return '<div class="faq"><h2>Preguntas frecuentes</h2>'+"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in PREGUNTAS)+'</div>'

VISOR = '<dialog id="visor"><img alt=""><button type="button">Cerrar</button></dialog>'

def fotos_servicio(slug, nombre, path):
    n = len(FS.get(slug, []))
    return "".join(f'<button type="button" class="toma">{img(f"{slug}:{i}",path,f"{nombre}: foto {i+1}")}</button>' for i in range(n))

def tarjeta(path, slug, nombre, texto):
    return f'<a class="tarjeta" href="{rel(path,"servicios/"+slug+"/")}">{img(slug+":0",path,nombre)}<h3>{nombre}</h3><p>{texto}</p><span>Cotizar</span></a>'

def equipo(path):
    return '<div class="equipo">'+"".join(f'<figure class="sube">{img(k,path,n)}<figcaption><b>{n}</b>{c}</figcaption></figure>' for k,_,n,c in EQUIPO)+'</div>'

def formulario(sel=""):
    op = "".join(f'<option{" selected" if s[1]==sel else ""}>{s[1]}</option>' for s in S)
    return f'''<form id="cotizar">
<label>Nombre<input name="nombre" autocomplete="name" required></label>
<label>Distrito<input name="distrito" autocomplete="address-level2" required></label>
<label>Servicio<select name="servicio">{op}<option>Otro</option></select></label>
<label>Cuéntenos qué necesita<textarea name="detalle" rows="4" maxlength="600"></textarea></label>
<button class="btn">Enviar por WhatsApp</button>
<p class="chico">Se abrirá WhatsApp con su mensaje escrito. Usted decide si lo envía. También puede escribir a <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<noscript><p>Para cotizar, llame al {TELV}.</p></noscript>
</form>'''

PASOS = '''<ol class="pasos">
<li><b>Nos escribe</b><span>Indique el trabajo y el distrito.</span></li>
<li><b>Visitamos</b><span>Medimos sin costo.</span></li>
<li><b>Cotizamos</b><span>Materiales, mano de obra y plazo.</span></li>
<li><b>Ejecutamos</b><span>Revisamos el acabado con usted.</span></li>
</ol>'''

PARED = '''<div class="pared">
<svg viewBox="0 0 400 320" role="img" aria-label="Capas de una pared de drywall">
<g class="capa"><path d="M150 40l120 30v200l-120-30z" fill="#b9c0c2" stroke="#17232d"/></g>
<g class="capa" fill="#8b99a2" stroke="#17232d"><path d="M140 45l10 3v200l-10-3zM180 55l10 3v200l-10-3zM220 65l10 3v200l-10-3zM258 74l10 3v200l-10-3zM140 45l128 32v10l-128-32zM140 235l128 32v10l-128-32z"/></g>
<g class="capa"><path d="M135 58l116 29v178l-116-29z" fill="#d8c26a" stroke="#17232d"/></g>
<g class="capa"><path id="cara" d="M120 50l120 30v200l-120-30z" fill="#e4e3de" stroke="#17232d" stroke-width="1.5"/></g>
</svg>
<label for="abrir">Abrir la pared</label><input type="range" id="abrir" min="0" max="100" value="55">
<div class="placas" role="group" aria-label="Tipo de placa">
<button type="button" aria-pressed="true" data-c="#e4e3de" data-t="Placa estándar: salas, dormitorios y oficinas secas.">Estándar</button>
<button type="button" aria-pressed="false" data-c="#6fa387" data-t="Placa resistente a la humedad: baños, cocinas y lavanderías.">Humedad</button>
<button type="button" aria-pressed="false" data-c="#d99a92" data-t="Placa resistente al fuego: muros que exigen mayor protección.">Fuego</button>
</div><p id="uso" aria-live="polite">Placa estándar: salas, dormitorios y oficinas secas.</p>
</div>'''

shutil.rmtree(OUT, ignore_errors=True); (OUT/"assets").mkdir(parents=True)
for f in (ROOT/"src").iterdir(): shutil.copy(f, OUT/("assets" if f.suffix in (".css",".js",".woff2") else "")/f.name)
if (ROOT/"media").exists(): shutil.copytree(ROOT/"media", OUT/"media")

def carrusel(nombre, contenido, clase):
    return f'''<div class="carrusel {clase}"><div class="pista" tabindex="0" role="region" aria-label="{nombre}">{contenido}</div>
<div class="flechas w"><button type="button" data-dir="-1" aria-label="Anterior en {nombre}">&#8249;</button><button type="button" data-dir="1" aria-label="Siguiente en {nombre}">&#8250;</button></div></div>'''

TARJ=[("drywall","drywall","Drywall","Tabiques, techos y muebles."),("cielo-raso","cielo","Cielo raso","Liso o con baldosas."),
 ("remodelaciones","cocina","Remodelaciones","Cocinas, baños y oficinas."),("pintura","edificios","Pintura","Fachadas e interiores."),
 ("vidrieria","mamparas","Vidriería","Ventanas y mamparas.")]
tarjetas="".join(tarjeta("",sl,t,d) for sl,k,t,d in TARJ)
obras="".join(f'<figure class="obra">{img(f"p{i+1}","","Obra "+n)}<figcaption class="cartel"><b>{n}</b></figcaption></figure>' for i,n in enumerate(PROY))
ir="contacto/index.html" if BORRADOR else "contacto/"
fondos="".join(f'<div class="pase{" activo" if i==0 else ""}">{img(k,"","",("fetchpriority=high" if i==0 else ""))}<span class="cartel"><b>{t}</b>{d}</span></div>' for i,(k,t,d) in enumerate([("drywall:0","Drywall","Tabiques y cielos rasos"),("cuadrilla","Pintura industrial","Nuestra cuadrilla en obra"),("cielo","Cielo raso","Instalación en oficina"),("cocina","Remodelación","Cocinas y ambientes")]))
puntos="".join(f'<button type="button" aria-label="Foto {i+1}" aria-pressed="{"true" if i==0 else "false"}"></button>' for i in range(4))
reels="".join(f'<figure class="reel r{i}">{img(k,"",t,"fetchpriority=high" if i==1 else "")}<figcaption><b>{t}</b>{d}</figcaption></figure>' for i,(k,t,d) in enumerate([("drywall:0","Drywall","Tabiques y cielos"),("cielo","Cielo raso","Obra en oficina"),("pintando","Pintura","Acabados")]))
def fila(claves, al_reves=""):
    fotos="".join(img(k,"","Trabajo de Multiservis") for k in claves)
    return f'<div class="fila {al_reves}"><div>{fotos}</div><div aria-hidden="true">{fotos}</div></div>'
muro=fila(["cuadrilla","pintura:2","cielo-raso:1","remodelaciones:1","mamparas","carpinteria-y-ebanisteria:0"])+fila(["remodelaciones:3","vidrieria:0","techos-sol-y-sombra:0","aire-acondicionado:0","techos-policarbonato:0","albanileria:1"],"inversa")
PAN=[("remodelaciones","Remodelaciones","Cocinas, baños, oficinas y locales."),("drywall","Drywall","Tabiques, techos y muebles a medida."),("techos-sol-y-sombra","Techos","Sombra y luz para patios y terrazas."),("carpinteria-y-ebanisteria","Carpintería","Muebles y estructuras metálicas.")]
paneles="".join(f'<a class="panel" href="{rel("","servicios/"+sl+"/")}">{img(sl+":0","",t)}<span><b>{t}</b><i>{d}</i></span></a>' for sl,t,d in PAN)
BENTO=[("drywall","Drywall","Tabiques, techos y muebles","g"),("remodelaciones","Remodelaciones","Cocinas, baños y oficinas","a"),("pintura","Pintura","Fachadas e interiores",""),
 ("cielo-raso","Cielo raso","Liso o con baldosas",""),("vidrieria","Vidriería","Mamparas y ventanas","a"),("aire-acondicionado","Aire acondicionado","Instalación y mantenimiento",""),("electricidad","Electricidad","Cableado y luces LED","")]
bento="".join(f'<a class="celda {c} sube" href="{rel("","servicios/"+sl+"/")}">{img(sl+":0","",t)}<span><b>{t}</b>{d}<i>Cotizar</i></span></a>' for sl,t,d,c in BENTO)
franja="".join(f'<span>{t}</span><i></i>' for t in ["Drywall","Remodelaciones","Pintura","Cielo raso","Techos","Vidriería"])
page("", "Drywall y remodelaciones en Lima | Multiservis",
 "Drywall, cielo raso, pintura y remodelaciones en Lima. Visita técnica gratis y pago en 6 cuotas. Cotice por WhatsApp.",
 f'''<section class="heroe"><div class="aurora" aria-hidden="true"></div>
<div class="w heroe-in"><div class="heroe-texto"><h1>Transformamos <span class="rota" data-palabras="su oficina,su casa,su local,su espacio">su espacio</span></h1>
<p>Drywall y remodelaciones en Lima. Vamos a medir y cotizamos gratis.</p>
<p class="acciones"><a class="btn brillo" href="{ir}">Pedir visita gratis</a> <a class="btn linea" href="https://wa.me/{WA}">Escribir por WhatsApp</a></p>
<ul class="vidrio"><li><b>10+</b>años</li><li><b>1000+</b>proyectos</li><li><b>6</b>cuotas</li></ul></div>
<div class="reels">{reels}</div></div></section>
'''+f'''<div class="franja" aria-hidden="true"><div>{franja}{franja}</div><div>{franja}{franja}</div></div>
<section class="noche"><div class="w"><h2 class="grande">Lo que hacemos <em>por usted</em></h2><div class="bento">{bento}</div>
<p class="centro"><a class="btn linea" href="{rel("","servicios/")}">Ver los {len(S)} servicios</a></p></div></section>
<section><div class="w"><h2 class="grande">Obras que <em>hablan solas</em></h2></div>{carrusel("Obras",obras,"portafolio")}</section>
<section class="azul"><div class="w"><dl class="cifras sube"><div><dt>años en el mercado</dt><dd data-n="10">10+</dd></div><div><dt>proyectos entregados</dt><dd data-n="1000">1000+</dd></div><div><dt>servicios en un solo equipo</dt><dd data-n="17">17</dd></div></dl></div></section>
<section class="noche"><div class="w hero"><div class="sube"><h2 class="grande">Mire <em>dentro</em> de su pared</h2><p>Abra las capas y elija la placa según el ambiente.</p></div>{PARED}</div></section>
<section class="muro noche"><div class="w"><h2 class="grande">En obra, <em>todos los días</em></h2></div>{muro}</section>
<section><div class="w"><h2 class="grande">Elija su <em>cambio</em></h2><div class="paneles">{paneles}</div></div></section>
<section class="noche"><div class="w"><h2 class="grande">Véanos <em>en acción</em></h2>{videos("")}</div></section>
<section class="suave"><div class="w"><h2 class="grande">Por qué <em>elegirnos</em></h2>{ventajas()}<h2 class="grande sep">Así de <em>simple</em></h2>{PASOS}</div></section>
{clientes("")}
<section><div class="w">{preguntas()}</div></section>
{VISOR}''')

page("servicios/","Servicios de construcción y remodelación en Lima | Multiservis",
 "Drywall, albañilería, pintura, electricidad, gasfitería, seguridad y más. Vea los servicios de Multiservis en Lima.",
 f'<section class="w"><h1>Servicios</h1><p class="lead">Elija el trabajo que necesita. Si son varios, los coordinamos juntos.</p>'
 + "".join(f'<h2 class="familia">{f}</h2><div class="rejilla">' + "".join(tarjeta("servicios/",x[0],x[1],x[3]) for x in S if x[2]==f) + "</div>" for f in FAM)
 + "</section>", [("Servicios","servicios/")])

for slug,nom,fam,res,inc,tip in S:
    p = f"servicios/{slug}/"
    otros = "".join(f'<li><a href="{rel(p,"servicios/"+s[0]+"/")}">{s[1]}</a></li>' for s in S if s[2]==fam and s[0]!=slug)
    fotos = fotos_servicio(slug, nom, p)
    portada = f'<figure class="foto-serv">{img(slug+":0",p,nom+" por Multiservis",'fetchpriority="high"')}<figcaption class="cartel"><b>{nom}</b>{fam}</figcaption></figure>'
    gal = f'<section class="suave"><div class="w"><h2>Fotos de {nom.lower()}</h2></div><div class="carrusel"><div class="pista" tabindex="0" role="region" aria-label="Fotos de {nom}">{fotos}</div><div class="flechas w"><button type="button" data-dir="-1" aria-label="Anterior">&#8249;</button><button type="button" data-dir="1" aria-label="Siguiente">&#8250;</button></div></div></section>' if len(FS.get(slug,[]))>1 else ""
    page(p, f"{nom} en Lima | Multiservis", f"{res} Visita técnica gratis en Lima.",
     f'''<section class="w hero"><div><h1>{nom} en Lima</h1><p class="lead">{res}</p>
<p class="acciones"><a class="btn" href="#pedir">Pedir cotización</a> <a class="btn sec" href="tel:{TEL}">Llamar</a></p></div>{portada}</section>
{gal}
<section id="pedir"><div class="w dos"><div><h2>Qué incluye</h2><ul class="checks">{"".join(f"<li>{i}</li>" for i in inc)}</ul>
<h2>Antes de cotizar</h2><p>{tip}</p><h2>También le puede servir</h2><ul>{otros}</ul></div>
<div class="caja"><h2>Pida su cotización</h2>{formulario(nom)}</div></div></section>
<section class="suave"><div class="w">{preguntas()}</div></section>{VISOR}''',
     [("Servicios","servicios/"),(nom,p)])

page("proyectos/","Proyectos de drywall y remodelación | Multiservis","Trabajos realizados por Multiservis en drywall, ventanas y obras en Lima.",
 f'<section class="w"><h1>Proyectos</h1><p>Algunos de los trabajos que hemos realizado.</p>{proyectos()}<h2 style="margin-top:40px">Galería</h2><div class="carril" tabindex="0">{galeria("proyectos/")}</div></section><dialog id="visor"><img alt=""><button type="button">Cerrar</button></dialog>',[("Proyectos","proyectos/")])

page("nosotros/","Nosotros | Multiservis, construcción y remodelación en Lima","Conozca al equipo de Multiservis: construcción, remodelación y drywall en Lima, con visita gratis y garantía.",
 f'''<section class="w hero"><div><h1>Un equipo de obra <em>siempre a su servicio</em></h1>
<p class="lead">Somos Multiservis. Hacemos construcción y remodelaciones en Lima para empresas y particulares, cuidando la logística y atendiendo cada pedido de forma cordial y personalizada.</p>
<p class="acciones"><a class="btn" href="{rel("nosotros/","contacto/")}">Pedir visita gratis</a></p></div>
{con_cartel(img("cielo","nosotros/","Técnico instalando un cielo raso",'fetchpriority="high"'),"Trabajo en oficina")}</section>
<section class="suave"><div class="w"><dl class="cifras sube"><div><dt>años en el mercado</dt><dd data-n="10">10+</dd></div><div><dt>proyectos entregados</dt><dd data-n="1000">1000+</dd></div><div><dt>servicios</dt><dd data-n="17">17</dd></div></dl>
<h2>Garantía en todos nuestros servicios</h2>{ventajas()}</div></section>
<section><div class="w"><h2>Quién lo atiende</h2>{equipo("nosotros/")}</div></section>
<section class="suave"><div class="w"><h2>Nuestras especialidades</h2><div class="rejilla">{"".join(tarjeta("nosotros/",x[0],x[1],x[3]) for x in S if x[0] in ("drywall","remodelaciones","albanileria","pintura"))}</div></div></section>
<section><div class="w"><h2>Cómo trabajamos</h2>{PASOS}{con_cartel(img("cuadrilla","nosotros/","Cuadrilla de Multiservis en obra"),"Cuadrilla en pintado industrial")}<h2>En video</h2>{videos("nosotros/")}</div></section>
{clientes("nosotros/")}
<section class="suave"><div class="w">{preguntas()}</div></section>''',[("Nosotros","nosotros/")])

page("contacto/","Contacto y cotizaciones | Multiservis",f"Cotice por WhatsApp o llame al {TELV}. Atendemos en Lima, de lunes a sábado.",
 f'''<section class="w dos"><div><h1>Pida su visita gratis</h1>
<p><b>Teléfono</b><br><a href="tel:{TEL}">{TELV}</a></p><p><b>Correo</b><br><a href="mailto:{MAIL}">{MAIL}</a></p>
<p><b>Horario</b><br>{HORARIO}</p><p><b>Dirección</b><br>{DIR}<br><a href="{MAPA}">Abrir en Google Maps</a></p></div>
<div class="caja">{formulario()}</div></section>''',[("Contacto","contacto/")])

page("privacidad/","Política de privacidad | Multiservis","Cómo trata Multiservis los datos que usted comparte al pedir una cotización.",
 f'''<section class="w"><h1>Privacidad</h1>{"<p><b>Borrador pendiente de revisión legal.</b></p>" if BORRADOR else ""}
<p>El formulario de este sitio no guarda sus datos: prepara un mensaje que usted envía desde WhatsApp. Al enviarlo, Multiservis usa su nombre, teléfono, distrito y detalle del pedido para responder y cotizar.</p>
<p>{"Usamos Google Analytics, que emplea cookies, para medir visitas y contactos. " if GA_ID else ""}WhatsApp es un servicio de un tercero con sus propias condiciones. Puede pedir acceso, corrección o eliminación de sus datos escribiendo a <a href="mailto:{MAIL}">{MAIL}</a>.</p></section>''',[("Privacidad","privacidad/")])

(OUT/"404.html").write_text(f'<!doctype html><html lang="es-PE"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>Página no encontrada | Multiservis</title><h1>No encontramos esa página</h1><p><a href="/">Volver al inicio</a></p>', encoding="utf-8")
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls)+"</urlset>\n")
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
redir = {"home":"", "service":"servicios/", "contact":"contacto/", "drywall":"servicios/drywall/", "remodelaciones":"servicios/remodelaciones/",
 **{x[0]:f"servicios/{x[0]}/" for x in S if x[0] not in ("drywall","remodelaciones")},
 "construccion-de-cielo-raso-y-baldosas":"servicios/cielo-raso/","mantenimiento-de-aire-acondicionado":"servicios/aire-acondicionado/",
 "albanileria":"servicios/albanileria/","camaras-de-seguridad":"servicios/camaras-de-seguridad/","carpinteria-y-ebanisteria":"servicios/carpinteria-y-ebanisteria/","cerco-electrico":"servicios/cerco-electrico/",
 **{n.lower().replace(" ","-"):"proyectos/" for n in PROY}}
(OUT/".htaccess").write_text("ErrorDocument 404 /404.html\nRewriteEngine On\nRewriteCond %{HTTPS} off\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\n"
 + "".join(f"RewriteRule ^{a}/?$ /{b} [L,R=301]\n" for a,b in redir.items())
 + '<IfModule mod_headers.c>\nHeader set X-Content-Type-Options "nosniff"\nHeader set Referrer-Policy "strict-origin-when-cross-origin"\nHeader set X-Frame-Options "SAMEORIGIN"\n</IfModule>\n<IfModule mod_expires.c>\nExpiresActive On\nExpiresByType font/woff2 "access plus 1 year"\nExpiresByType image/webp "access plus 1 month"\nExpiresByType text/css "access plus 1 week"\n</IfModule>\n')
print(len(urls), "páginas generadas")
