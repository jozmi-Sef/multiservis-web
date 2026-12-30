#!/usr/bin/env python3
"""Genera el sitio estático en ./sitio.  Uso: python3 build.py
Cambiar BORRADOR a False antes de publicar."""
import json, pathlib, shutil, re, html
from datetime import date

BORRADOR = True
GA_ID = ""  # ID de Google Analytics 4 (G-XXXX) para medir llamadas, WhatsApp y formularios
BASE = "https://www.multiservis.com.pe/"
RAIZ_WEB = "/multiservis-web/" if BORRADOR else "/"  # carpeta donde vive el sitio (GitHub Pages o dominio propio)
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "sitio"
TEL, TELV, WA = "+51993114884", "993 114 884", "51993114884"
MAIL = "ventas@multiservis.com.pe"
MAIL2 = "informes@multiservis.com.pe"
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
# archivo (informes/X.pdf y fotos_propias/obra-X.jpg), nombre, qué se hizo según el informe
PROY = [
("soprin","Soprin","Planta Huachipa. Caseta completa: muro de ladrillo, drywall, fibrocemento, techo de aluzinc, baldosas, ventanas e iluminación."),
("discovery-inox","Discovery Inox","Tabiquería y cielo raso en drywall, techo de aluzinc, baño enchapado con sanitarios, escalera metálica y puertas."),
("drywall-albo","Drywall Albo","Ambiente en drywall con estructura metálica, lana de vidrio, ventanas insuladas y puerta."),
("protecline","Protecline","Subestación INEN. Techo con plancha de drywall RF, cierre de rejillas con drywall RH y pintado de piso."),
("ventanas-albo","Ventanas Albo","Cambio de ventanas y puertas: estructura metálica y vidrio templado."),
]
for x in PROY: assert (ROOT/"informes"/(x[0]+".pdf")).exists(), f"Falta informes/{x[0]}.pdf"
# Descripción en la página de cada servicio (adaptada de la web original)
INFO = {
"drywall":"Construimos muros, cielos rasos y techos en drywall, rectos o curvos. También hacemos acabados decorativos para dar un toque personalizado a sus espacios.",
"cielo-raso":"Construimos cielos rasos y colocamos baldosas con acabados duraderos. Manejamos distintos materiales y diseños según lo que necesite cada espacio.",
"techos-policarbonato":"Instalamos techos de policarbonato con estructura de aluminio o madera: resistentes, ligeros y de acabado moderno para proteger sus ambientes.",
"techos-sol-y-sombra":"Instalamos techos sol y sombra para crear ambientes protegidos y confortables en patios, terrazas y otras áreas exteriores.",
"remodelaciones":"Remodelación integral con arquitectos, diseñadores e ingenieros. Transformamos espacios residenciales, comerciales y corporativos, cuidando cada detalle.",
"albanileria":"Soluciones completas de albañilería: asentado de ladrillo, vaciado de columnas, techos aligerados, tarrajeos y demoliciones.",
"pintura":"Pintamos edificios, casas, barandas y puertas de madera o fierro. También empastamos e impermeabilizamos para proteger las superficies por más tiempo.",
"revestimiento-y-enchape":"Revestimos todo tipo de superficies con cerámicos, porcelanatos y piedras naturales, en interiores y exteriores, con acabados duraderos.",
"vidrieria":"Instalamos y damos mantenimiento a vidrios para todo tipo de proyectos, cuidando la seguridad y el acabado.",
"carpinteria-y-ebanisteria":"Fabricamos y damos mantenimiento a estructuras metálicas y todo tipo de mobiliario, incluidos techos parabólicos, a dos aguas y de calamina.",
"electricidad":"Instalaciones eléctricas completas: cableado y conmutación, luces LED, detectores de humo, redes y sistemas HDMI.",
"gasfiteria":"Instalaciones sanitarias, sistemas internos de agua y desagüe, y colocación de griferías para su hogar o proyecto.",
"aire-acondicionado":"Instalamos, mantenemos y reparamos sistemas de aire acondicionado para todo tipo de proyectos, cuidando la eficiencia energética y la durabilidad.",
"camaras-de-seguridad":"Instalamos sistemas de cámaras de seguridad con soluciones integrales para la protección y vigilancia de cada proyecto.",
"cerco-electrico":"Protegemos el perímetro de viviendas, locales y almacenes: evaluamos el muro, instalamos el energizador y las líneas, y damos mantenimiento.",
"sistema-estructurado":"Instalamos sistemas de cableado estructurado para asegurar la conectividad y ordenar sus redes y telecomunicaciones.",
"planos":"Diseñamos planos personalizados que aprovechan mejor el espacio, con asesoría técnica para que su proyecto sea viable.",
}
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
PIE = ("drywall","cielo-raso","remodelaciones","pintura","vidrieria","electricidad")  # servicios del pie de página
ICONO = {
 "whatsapp":'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>',
 "telefono":'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.600 10.800a15 15 0 0 0 6.600 6.600l2.200-2.200a1 1 0 0 1 1-.25 11.400 11.400 0 0 0 3.600.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.500a1 1 0 0 1 1 1c0 1.250.2 2.450.57 3.570a1 1 0 0 1-.25 1z"/></svg>',
 "correo":'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.500 7l8.500 6 8.500-6"/></svg>',
 "reloj":'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "facebook":'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14 8h3V4h-3c-2.8 0-4.5 1.800-4.500 4.500V11H7v4h2.500v7h4v-7h3l.6-4h-3.600V8.800c0-.5.2-.8.5-.8z"/></svg>',
 "instagram":'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17 7h.01" stroke-linecap="round"/></svg>'}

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
        [("Inicio",""),("Servicios","servicios/"),("Proyectos","proyectos/"),("Nosotros","nosotros/"),("Contacto","contacto/")])
    aviso = '<p class="borrador">Versión de revisión. Este no es todavía el sitio publicado.</p>' if BORRADOR else ""
    robots = '<meta name="robots" content="noindex, nofollow">' if BORRADOR else ""
    pie_serv = "".join(f'<li><a href="{r("servicios/"+s[0]+"/")}">{s[1]}</a></li>' for s in S if s[0] in PIE)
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
<div class="topbar"><div class="w">
<a href="tel:{TEL}">{ICONO["telefono"]}+51 {TELV}</a><a href="mailto:{MAIL2}">{ICONO["correo"]}{MAIL2}</a><a class="tb-ventas" href="mailto:{MAIL}">{ICONO["correo"]}{MAIL}</a>
<span class="tb-hora">{ICONO["reloj"]}Lun a vie 8:30–19:00 · Sáb 9:00–14:00</span>
<span class="tb-redes"><a href="https://www.facebook.com/multiservislima" aria-label="Facebook">{ICONO["facebook"]}</a><a href="https://www.instagram.com/multiservisperu" aria-label="Instagram">{ICONO["instagram"]}</a></span>
</div></div>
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
<footer><div class="w">
<div class="pie">
<div class="pie-marca"><a class="marca" href="{r('')}">{img("logo",path,"Multiservis, inicio",'loading="lazy" width="110" height="48"')}</a>
<p>Drywall, remodelaciones y mantenimiento en Lima, para empresas y particulares.</p>
<p class="redes"><a href="https://www.facebook.com/multiservislima">{ICONO["facebook"]}Facebook</a><a href="https://www.instagram.com/multiservisperu">{ICONO["instagram"]}Instagram</a></p></div>
<nav aria-labelledby="pie-serv"><h2 id="pie-serv">Servicios</h2><ul>{pie_serv}<li><a class="mas" href="{r('servicios/')}">Ver los {len(S)} servicios</a></li></ul></nav>
<nav aria-labelledby="pie-emp"><h2 id="pie-emp">Empresa</h2><ul><li><a href="{r('proyectos/')}">Proyectos</a></li><li><a href="{r('nosotros/')}">Nosotros</a></li><li><a href="{r('contacto/')}">Contacto</a></li></ul></nav>
<div><h2>Contacto</h2><ul class="pie-datos">
<li><a class="tel" href="tel:{TEL}">{TELV}</a></li>
<li><a class="con-icono" href="https://wa.me/{WA}">{ICONO["whatsapp"]}Escribir por WhatsApp</a></li>
<li><a href="mailto:{MAIL2}">{MAIL2}</a></li>
<li><a href="mailto:{MAIL}">{MAIL}</a></li>
<li>{DIR}<br><a class="mas" href="{MAPA}">Cómo llegar</a></li>
<li>{HORARIO}</li></ul></div>
</div>
<div class="pie-fin"><span>© {date.today().year} Multiservis</span><a href="{r('privacidad/')}">Política de privacidad</a></div>
</div></footer>
<div class="barra-movil"><a class="llamar" href="tel:{TEL}">{ICONO["telefono"]}Llamar</a>
<a class="wsp" href="https://wa.me/{WA}?text=Hola%2C%20quisiera%20una%20cotizaci%C3%B3n."><span class="wsp-texto"><b>¿Necesita una cotización?</b> <span>Escríbanos por WhatsApp</span></span><span class="wsp-logo">{ICONO["whatsapp"]}</span></a></div>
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

for x in ("soprin","discovery-inox","drywall-albo","protecline","ventanas-albo"): F["obra-"+x] = f"obra-{x}.jpg"
for i in (1,2,3): F[f"etapa{i}"] = f"etapa-{i}.jpg"
MEDIA = ROOT/"media"
MEDIDAS = json.loads((MEDIA/"medidas.json").read_text(encoding="utf-8")) if (MEDIA/"medidas.json").exists() else {}

def m(key, path):
    """Archivo ligero en media/ si ya se descargó; si no, el del sitio actual."""
    ruta = pathlib.PurePosixPath(F[key])
    name = ruta.name if ruta.suffix == ".mp4" else ruta.stem + ".webp"
    return rel(path, "media/"+name) if (MEDIA/name).exists() else WP+F[key]

CHICA = "(max-width:640px) 80vw, 420px"
MEDIANA = "(max-width:860px) 94vw, 640px"
def img(key, path, alt, extra='loading="lazy"', sizes=CHICA):
    stem = pathlib.PurePosixPath(F[key]).stem
    g, p = MEDIDAS.get(stem+".webp"), MEDIDAS.get(stem+"-p.webp")
    if g and "width=" not in extra: extra += f' width="{g[0]}" height="{g[1]}"'
    if g and p: extra += f' srcset="{rel(path,"media/"+stem)}-p.webp {p[0]}w, {m(key,path)} {g[0]}w" sizes="{sizes}"'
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
    def uno(key, texto):
        portada = pathlib.PurePosixPath(F[key]).stem + "-portada.webp"
        carga = f'preload="none" poster="{rel(path,"media/"+portada)}"' if (MEDIA/portada).exists() else 'preload="metadata"'
        return f'<video controls {carga} playsinline src="{m(key,path)}" aria-label="{texto}"></video>'
    return f'<div class="videos">{uno("video","Video de la trayectoria de Multiservis")}{uno("intro","Video de presentación")}</div>'

def obra(path, x, sizes=CHICA):
    """Tarjeta de proyecto: abre el informe en PDF (app.js lo muestra en una ventana dentro de la página)."""
    slug, n, d = x
    return (f'<a class="obra informe" href="{rel(path,"informes/"+slug+".pdf")}" target="_blank" rel="noopener" data-titulo="Informe de obra: {e(n)}">'
        f'{img("obra-"+slug,path,"Obra terminada: "+n,sizes=sizes)}<span class="obra-texto"><b>{n}</b><span>{d}</span><i>Ver informe (PDF)</i></span></a>')
LECTOR = '<dialog id="lector" aria-labelledby="lector-t"><div class="lector-barra"><b id="lector-t"></b><a target="_blank" rel="noopener">Abrir en otra pestaña</a><button type="button">Cerrar</button></div><iframe title="Informe de obra en PDF"></iframe></dialog>'
def proyectos(path="proyectos/"):
    return '<div class="obras">'+"".join(obra(path,x) for x in PROY)+'</div>'+LECTOR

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

PUNTOS = {s[0]: s[4][:3] for s in S}
def mas_info(slug, nombre):
    """Al pasar el mouse: tres puntos cortos sobre la foto."""
    return f'<span class="info" aria-hidden="true"><b>{nombre}</b>' + "".join(f'<span>{x}</span>' for x in PUNTOS[slug]) + '<i>Ver servicio</i></span>'

def tarjeta(path, slug, nombre, texto):
    return f'<a class="tarjeta" href="{rel(path,"servicios/"+slug+"/")}">{img(slug+":0",path,nombre)}<h3>{nombre}</h3><p>{texto}</p><span class="ir">Cotizar</span>{mas_info(slug,nombre)}</a>'

TAREA = {"equipo1":"Dirige y revisa el trabajo en obra.","equipo2":"Atiende su pedido y su cotización."}
def equipo(path):
    fichas = "".join(f'<figure class="persona {k} sube"><div>{img(k,path,n,sizes="(max-width:900px) 46vw, 400px")}</div><figcaption><i>{c}</i><b>{n}</b><span>{TAREA[k]}</span></figcaption></figure>' for k,_,n,c in EQUIPO)
    return f'''<section class="noche"><div class="w equipo"><div class="equipo-texto"><h2 class="grande">Quién lo <em>atiende</em></h2>
<p>Personas con nombre y rostro, desde la primera llamada hasta la entrega de su obra.</p>
<p><a class="btn brillo con-icono" href="https://wa.me/{WA}?text=Hola%2C%20quisiera%20una%20cotizaci%C3%B3n.">{ICONO["whatsapp"]}Conversemos de su proyecto</a></p></div>{fichas}</div></section>'''

def formulario(sel=""):
    op = "".join(f'<option{" selected" if s[1]==sel else ""}>{s[1]}</option>' for s in S)
    if not sel: op = '<option value="" disabled selected>Elija un servicio</option>' + op
    return f'''<form id="cotizar">
<label>Nombre<input name="nombre" autocomplete="name" required></label>
<label>Distrito<input name="distrito" autocomplete="address-level2" required></label>
<label>Servicio<select name="servicio" required>{op}<option>Otro</option></select></label>
<label>Cuéntenos qué necesita<textarea name="detalle" rows="4" maxlength="600"></textarea></label>
<button class="btn con-icono">{ICONO["whatsapp"]}Enviar por WhatsApp</button>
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
<label for="abrir">Abrir la pared</label><input type="range" id="abrir" min="0" max="100" step="any" value="55">
<div class="placas" role="group" aria-label="Tipo de placa">
<button type="button" aria-pressed="true" data-c="#e4e3de" data-t="Placa estándar: salas, dormitorios y oficinas secas.">Estándar</button>
<button type="button" aria-pressed="false" data-c="#6fa387" data-t="Placa resistente a la humedad: baños, cocinas y lavanderías.">Humedad</button>
<button type="button" aria-pressed="false" data-c="#d99a92" data-t="Placa resistente al fuego: muros que exigen mayor protección.">Fuego</button>
</div><p id="uso" aria-live="polite">Placa estándar: salas, dormitorios y oficinas secas.</p>
</div>'''

shutil.rmtree(OUT, ignore_errors=True); (OUT/"assets").mkdir(parents=True)
for f in (ROOT/"src").iterdir(): shutil.copy(f, OUT/("assets" if f.suffix in (".css",".js",".woff2") else "")/f.name)
shutil.copytree(ROOT/"informes", OUT/"informes")
if (ROOT/"media").exists(): shutil.copytree(ROOT/"media", OUT/"media")

PAUSA = '<button type="button" class="pausa" aria-label="Pausar movimiento" hidden></button>'
def carrusel(nombre, contenido, clase):
    return f'''<div class="carrusel {clase}"><div class="pista" tabindex="0" role="region" aria-label="{nombre}">{contenido}</div>
<div class="flechas w"><button type="button" data-dir="-1" aria-label="Anterior en {nombre}">&#8249;</button><button type="button" data-dir="1" aria-label="Siguiente en {nombre}">&#8250;</button>{PAUSA if clase == "portafolio" else ""}</div></div>'''

TARJ=[("drywall","drywall","Drywall","Tabiques, techos y muebles."),("cielo-raso","cielo","Cielo raso","Liso o con baldosas."),
 ("remodelaciones","cocina","Remodelaciones","Cocinas, baños y oficinas."),("pintura","edificios","Pintura","Fachadas e interiores."),
 ("vidrieria","mamparas","Vidriería","Ventanas y mamparas.")]
tarjetas="".join(tarjeta("",sl,t,d) for sl,k,t,d in TARJ)
obras="".join(obra("",x,"(max-width:560px) 82vw, 460px") for x in PROY)
ir="contacto/index.html" if BORRADOR else "contacto/"
fondos="".join(f'<div class="pase{" activo" if i==0 else ""}">{img(k,"","",("fetchpriority=high" if i==0 else ""))}<span class="cartel"><b>{t}</b>{d}</span></div>' for i,(k,t,d) in enumerate([("drywall:0","Drywall","Tabiques y cielos rasos"),("cuadrilla","Pintura industrial","Nuestra cuadrilla en obra"),("cielo","Cielo raso","Instalación en oficina"),("cocina","Remodelación","Cocinas y ambientes")]))
puntos="".join(f'<button type="button" aria-label="Foto {i+1}" aria-pressed="{"true" if i==0 else "false"}"></button>' for i in range(4))
# Portada: una obra real, de la estructura al acabado (fotos del informe de Soprin)
ETAPAS=[("etapa1","Estructura"),("etapa2","Cerramiento"),("etapa3","Ventanas"),("obra-soprin","Terminado")]
etapas='<figure class="etapas"><div class="etapas-fotos">'+"".join(img(k,"",f"Caseta de Soprin, etapa {i+1}: {n.lower()}",('class="activa" fetchpriority="high"' if i==3 else 'class=""'),MEDIANA) for i,(k,n) in enumerate(ETAPAS))
etapas+='<figcaption><b>Obra real, paso a paso</b>Caseta para Soprin, planta Huachipa</figcaption></div><div class="etapas-pasos" role="group" aria-label="Etapas de la obra">'
etapas+="".join(f'<button type="button" aria-pressed="{"true" if i==3 else "false"}"><i></i>{n}</button>' for i,(k,n) in enumerate(ETAPAS))+'</div></figure>'
def fila(claves, al_reves=""):
    fotos="".join(img(k,"","Trabajo de Multiservis") for k in claves)
    return f'<div class="fila {al_reves}"><div>{fotos}</div><div aria-hidden="true">{fotos}</div></div>'
muro=fila(["cuadrilla","pintura:2","cielo-raso:1","techos-policarbonato:1","mamparas","carpinteria-y-ebanisteria:0"])+fila(["remodelaciones:3","vidrieria:0","techos-sol-y-sombra:0","aire-acondicionado:0","techos-policarbonato:0","albanileria:1"],"inversa")
BENTO=[("drywall","Drywall","Tabiques, techos y muebles","g"),("remodelaciones","Remodelaciones","Cocinas, baños y oficinas","a"),("pintura","Pintura","Fachadas e interiores",""),
 ("cielo-raso","Cielo raso","Liso o con baldosas",""),("vidrieria","Vidriería","Mamparas y ventanas","a"),("aire-acondicionado","Aire acondicionado","Instalación y mantenimiento",""),("electricidad","Electricidad","Cableado y luces LED","")]
bento="".join(f'<a class="celda {c} sube" href="{rel("","servicios/"+sl+"/")}">{img("drywall:1" if sl=="drywall" else sl+":0","",t,sizes=MEDIANA if c else CHICA)}<span><b>{t}</b>{d}<i>Cotizar</i></span>{mas_info(sl,t)}</a>' for sl,t,d,c in BENTO)
FICHAS=[("drywall",1,"Drywall"),("remodelaciones",0,"Remodelaciones"),("pintura",0,"Pintura"),("cielo-raso",0,"Cielo raso"),("techos-sol-y-sombra",3,"Techos"),("vidrieria",0,"Vidriería"),("electricidad",0,"Electricidad"),("aire-acondicionado",0,"Aire acondicionado"),("carpinteria-y-ebanisteria",0,"Carpintería")]
def fichas(copia=False):
    return "".join(f'<a class="ficha" href="{rel("","servicios/"+sl+"/")}"{" tabindex=-1" if copia else ""}>{img(f"{sl}:{n}","","",sizes="68px")}{t}</a>' for sl,n,t in FICHAS)
franja=f'<nav class="franja" aria-label="Servicios destacados"><div>{fichas()}</div>' + f'<div aria-hidden="true">{fichas(True)}</div>'*2 + "</nav>"
page("", "Drywall y remodelaciones en Lima | Multiservis",
 "Drywall, cielo raso, pintura y remodelaciones en Lima. Visita técnica gratis y pago en 6 cuotas. Cotice por WhatsApp.",
 f'''<section class="heroe"><div class="aurora" aria-hidden="true"></div>
<div class="w heroe-in"><div class="heroe-texto"><h1>Transformamos <span class="rota" data-palabras="su oficina,su casa,su local,su espacio">su espacio</span></h1>
<p>Drywall y remodelaciones en Lima. Vamos a medir y cotizamos gratis.</p>
<p class="acciones"><a class="btn brillo" href="{ir}">Pedir visita gratis</a> <a class="btn linea con-icono" href="https://wa.me/{WA}">{ICONO["whatsapp"]}Escribir por WhatsApp</a></p>
<ul class="vidrio"><li><b>10+</b>años</li><li><b>1000+</b>proyectos</li><li><b>6</b>cuotas</li></ul></div>
{etapas}</div></section>
'''+f'''{franja}
<section class="noche"><div class="w"><h2 class="grande">Lo que hacemos <em>por usted</em></h2><div class="bento">{bento}</div>
<p class="centro"><a class="btn linea" href="{rel("","servicios/")}">Ver los {len(S)} servicios</a></p></div></section>
<section><div class="w"><h2 class="grande">Obras que <em>hablan solas</em></h2></div>{carrusel("Obras",obras,"portafolio")}{LECTOR}</section>
<section class="noche"><div class="w hero"><div class="sube"><h2 class="grande">Mire <em>dentro</em> de su pared</h2><p>Abra las capas y elija la placa según el ambiente.</p></div>{PARED}</div></section>
<section class="muro"><div class="w"><h2 class="grande">En obra, <em>todos los días</em></h2></div>{muro}</section>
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
    portada = f'<figure class="foto-serv">{img(slug+":0",p,nom+" por Multiservis",'fetchpriority="high"',MEDIANA)}<figcaption class="cartel"><b>{nom}</b>{fam}</figcaption></figure>'
    gal = f'<section class="suave"><div class="w"><h2>Fotos de {nom.lower()}</h2></div><div class="carrusel"><div class="pista" tabindex="0" role="region" aria-label="Fotos de {nom}">{fotos}</div><div class="flechas w"><button type="button" data-dir="-1" aria-label="Anterior">&#8249;</button><button type="button" data-dir="1" aria-label="Siguiente">&#8250;</button></div></div></section>' if len(FS.get(slug,[]))>1 else ""
    page(p, f"{nom} en Lima | Multiservis", f"{res} Visita técnica gratis en Lima.",
     f'''<section class="w hero"><div><h1>{nom} en Lima</h1><p class="lead">{INFO[slug]}</p>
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
{con_cartel(img("cielo","nosotros/","Técnico instalando un cielo raso",'fetchpriority="high"',MEDIANA),"Trabajo en oficina")}</section>
<section class="suave"><div class="w"><dl class="cifras sube"><div><dt>años en el mercado</dt><dd data-n="10">10+</dd></div><div><dt>proyectos entregados</dt><dd data-n="1000">1000+</dd></div><div><dt>servicios</dt><dd data-n="17">17</dd></div></dl>
<h2>Garantía en todos nuestros servicios</h2>{ventajas()}</div></section>
{equipo("nosotros/")}
<section class="suave"><div class="w"><h2>Nuestras especialidades</h2><div class="rejilla">{"".join(tarjeta("nosotros/",x[0],x[1],x[3]) for x in S if x[0] in ("drywall","remodelaciones","albanileria","pintura"))}</div></div></section>
<section><div class="w"><h2>Cómo trabajamos</h2>{PASOS}{con_cartel(img("cuadrilla","nosotros/","Cuadrilla de Multiservis en obra",sizes="(max-width:1320px) 94vw, 1240px"),"Cuadrilla en pintado industrial")}<h2>En video</h2>{videos("nosotros/")}</div></section>
{clientes("nosotros/")}
<section class="suave"><div class="w">{preguntas()}</div></section>''',[("Nosotros","nosotros/")])

page("contacto/","Contacto y cotizaciones | Multiservis",f"Cotice por WhatsApp o llame al {TELV}. Atendemos en Lima, de lunes a sábado.",
 f'''<section class="w contacto"><h1>Pida su visita gratis</h1>
<div class="datos"><p><b>Teléfono</b><br><a href="tel:{TEL}">{TELV}</a></p><p><b>Correo</b><br><a href="mailto:{MAIL2}">{MAIL2}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p>
<p><b>Horario</b><br>{HORARIO}</p><p><b>Dirección</b><br>{DIR}<br><a href="{MAPA}">Abrir en Google Maps</a></p></div>
<div class="caja">{formulario()}</div></section>''',[("Contacto","contacto/")])

page("privacidad/","Política de privacidad | Multiservis","Cómo trata Multiservis los datos que usted comparte al pedir una cotización.",
 f'''<section class="w"><h1>Privacidad</h1>{"<p><b>Borrador pendiente de revisión legal.</b></p>" if BORRADOR else ""}
<p>El formulario de este sitio no guarda sus datos: prepara un mensaje que usted envía desde WhatsApp. Al enviarlo, Multiservis usa su nombre, teléfono, distrito y detalle del pedido para responder y cotizar.</p>
<p>{"Usamos Google Analytics, que emplea cookies, para medir visitas y contactos. " if GA_ID else ""}WhatsApp es un servicio de un tercero con sus propias condiciones. Puede pedir acceso, corrección o eliminación de sus datos escribiendo a <a href="mailto:{MAIL}">{MAIL}</a>.</p></section>''',[("Privacidad","privacidad/")])

(OUT/"404.html").write_text(f'<!doctype html><html lang="es-PE"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>Página no encontrada | Multiservis</title><link rel="stylesheet" href="{RAIZ_WEB}assets/estilo.css"><body class="noche perdida"><main><h1>No encontramos esa página</h1><p>Puede que el enlace haya cambiado.</p><p><a class="btn" href="{RAIZ_WEB}">Volver al inicio</a> <a class="btn linea" href="https://wa.me/{WA}">Escribir por WhatsApp</a></p></main></body></html>', encoding="utf-8")
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls)+"</urlset>\n")
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
redir = {"home":"", "service":"servicios/", "contact":"contacto/", "drywall":"servicios/drywall/", "remodelaciones":"servicios/remodelaciones/",
 **{x[0]:f"servicios/{x[0]}/" for x in S if x[0] not in ("drywall","remodelaciones")},
 "construccion-de-cielo-raso-y-baldosas":"servicios/cielo-raso/","mantenimiento-de-aire-acondicionado":"servicios/aire-acondicionado/",
 "albanileria":"servicios/albanileria/","camaras-de-seguridad":"servicios/camaras-de-seguridad/","carpinteria-y-ebanisteria":"servicios/carpinteria-y-ebanisteria/","cerco-electrico":"servicios/cerco-electrico/",
 **{n.lower().replace(" ","-"):"proyectos/" for _,n,_d in PROY}}
(OUT/".htaccess").write_text("ErrorDocument 404 /404.html\nRewriteEngine On\nRewriteCond %{HTTPS} off\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\n"
 + "".join(f"RewriteRule ^{a}/?$ /{b} [L,R=301]\n" for a,b in redir.items())
 + '<IfModule mod_headers.c>\nHeader set X-Content-Type-Options "nosniff"\nHeader set Referrer-Policy "strict-origin-when-cross-origin"\nHeader set X-Frame-Options "SAMEORIGIN"\n</IfModule>\n<IfModule mod_expires.c>\nExpiresActive On\nExpiresByType font/woff2 "access plus 1 year"\nExpiresByType image/webp "access plus 1 month"\nExpiresByType text/css "access plus 1 week"\n</IfModule>\n')
print(len(urls), "páginas generadas")
