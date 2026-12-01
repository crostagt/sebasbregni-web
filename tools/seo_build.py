#!/usr/bin/env python3
"""Builds one static, indexable page per category for sebasbregni.com.
Usage: python3 seo_build.py <repo-dir>
Reads content.js (via node) and writes <slug>/index.html, sitemap.xml and robots.txt.
The 3D gallery (index.html) is not modified except the JSON-LD block in <head>."""
import json, os, subprocess, sys, html, datetime

REPO = sys.argv[1]
BASE = "https://sebasbregni.com"
TODAY = datetime.date.today().isoformat()

ROOMS = json.loads(subprocess.check_output(["node", "-e", """
global.window={};require(process.argv[1]);
console.log(JSON.stringify({rooms:window.ROOMS}))""", os.path.join(REPO, "content.js")]))["rooms"]
IMGS = json.loads(subprocess.check_output(["node", "-e", """
global.window={};require(process.argv[1]);console.log(JSON.stringify(window.IMAGES))""",
    os.path.join(REPO, "images/manifest.js")]))

# Category copy (Spanish first: the audience searches from Guatemala)
CAT = {
 "objects": dict(slug="fotografia-de-producto", h1="Fotografía de producto",
   title="Fotografía de producto en Guatemala | Sebas Bregni Photography",
   desc="Fotografía de producto en estudio en Guatemala: fondo blanco o de color, bodegón y fotos para e-commerce. Paquetes desde Q900 + IVA. Sebas Bregni.",
   intro="Fotografía de producto y bodegón en estudio, en Guatemala. Luz, reflejo, textura y color para marcas, catálogos, e-commerce y redes sociales. Paquetes desde Q900 + IVA."),
 "jewelry": dict(slug="fotografia-de-joyeria-y-relojes", h1="Fotografía de joyería y relojes",
   title="Fotografía de joyería y relojes en Guatemala | Sebas Bregni Photography",
   desc="Fotógrafo de joyería y relojes en Guatemala: macro, detalle y campañas en estudio para joyerías y marcas de relojes. Sebas Bregni Photography.",
   intro="Joyería y relojes, de cerca. Macro, detalle y campañas en estudio en Guatemala para joyerías y marcas de relojes."),
 "food": dict(slug="fotografia-de-comida", h1="Fotografía de comida y gastronomía",
   title="Fotografía de comida y gastronómica en Guatemala | Sebas Bregni",
   desc="Fotógrafo de comida en Guatemala: fotografía gastronómica para restaurantes, hoteles y menús, del huerto a la mesa. Platos, bebidas y ambiente.",
   intro="Fotografía de comida para restaurantes y hoteles en Guatemala, del huerto a la mesa: platos, bebidas, cocineros y ambiente."),
 "motion": dict(slug="fotografia-de-motos", h1="Fotografía de motos y automotriz",
   title="Fotografía de motos y automotriz en Guatemala | Sebas Bregni Photography",
   desc="Fotografía automotriz y de motocicletas en estudio en Guatemala: máquinas iluminadas como escultura. Fotos y video. Sebas Bregni Photography.",
   intro="Fotografía automotriz en estudio en Guatemala. Motocicletas iluminadas como escultura, en foto y video."),
 "people": dict(slug="fotografia-de-moda", h1="Fotografía de moda, belleza y retrato",
   title="Fotógrafo de moda en Guatemala: moda, belleza y retrato | Sebas Bregni",
   desc="Fotógrafo de moda en Guatemala: fotografía de moda, belleza, accesorios y retrato con modelos en estudio, para marcas, catálogos y editoriales.",
   intro="Moda, belleza, accesorios y retrato con modelos en estudio en Guatemala, para marcas, catálogos y editoriales."),
 "animals": dict(slug="fotografia-de-mascotas", h1="Fotografía de mascotas",
   title="Fotografía de mascotas en Guatemala | Sebas Bregni Photography",
   desc="Fotografía de perros y gatos en estudio en Guatemala: paciencia, luz y expresiones reales. Sesiones de mascotas y marcas pet. Sebas Bregni Photography.",
   intro="Perros y gatos en estudio, en Guatemala. Paciencia, luz y expresiones reales, para familias y marcas de mascotas."),
 "nature": dict(slug="fotografia-de-naturaleza", h1="Fotografía de naturaleza",
   title="Fotografía de naturaleza y macro en Guatemala | Sebas Bregni Photography",
   desc="Fotografía de naturaleza y macro en Guatemala: serpientes, insectos y arañas, de cerca y con su propia luz. Sebas Bregni Photography.",
   intro="Fotografía de naturaleza y macro en Guatemala: serpientes, insectos y arañas, de cerca y con su propia luz."),
 "weddings": dict(slug="fotografia-de-bodas", h1="Fotografía de bodas",
   title="Fotógrafo de bodas en Guatemala | Sebas Bregni Photography",
   desc="Fotografía de bodas en Guatemala, del vestido al primer baile: preparativos, ceremonia, detalles y fiesta. Sebas Bregni Photography.",
   intro="Fotografía de bodas en Guatemala, del vestido al primer baile: preparativos, ceremonia, detalles y fiesta."),
 "moving-image": dict(slug="video-comercial", h1="Video comercial y reels",
   title="Video comercial en Guatemala: reels y films para marcas | Sebas Bregni",
   desc="Producción de video comercial y reels para marcas en Guatemala: producto, moda, relojes, motos y comida, en vertical y horizontal. Sebas Bregni.",
   intro="Video comercial y reels para marcas en Guatemala: producto, moda, relojes y motos, en vertical para redes y en horizontal para la web."),
}

# Spanish alt text, written after looking at every photograph
ALT = {
 "cover-products": "Lata de refresco roja sobre hielo picado",
 "coke-red": "Lata de refresco con gotas de agua sobre fondo rojo",
 "g0a3455": "Detalle de la tapa de una lata de refresco con gotas sobre fondo negro",
 "g0a3428": "Lata de refresco roja con reflejo sobre fondo blanco",
 "mg-1864": "Dispositivo negro sobre fondo azul, fotografía de producto",
 "mg-1965": "Dispositivo negro y verde sobre fondo verde, fotografía de producto",
 "mg-1991": "Dispositivo negro y dorado sobre fondo mostaza, fotografía de producto",
 "mg-6168": "Bodegón con florero de vidrio, flores blancas y pedestal de madera sobre fondo beige",
 "mg-6318": "Bodegón con dos floreros blancos y flores lilas sobre fondo beige",
 "cover-jewelry": "Reloj cronógrafo con correa de tela sobre fondo negro",
 "citizen-1": "Cronógrafo Citizen con taquímetro, vista lateral sobre negro",
 "citizen-3": "Detalle de la esfera de un reloj Citizen Eco-Drive",
 "g0a0005": "Esfera de un cronógrafo Citizen Eco-Drive en macro",
 "g0a0187": "Aretes, pulsera y anillo sobre flores de ave del paraíso",
 "g0a0177": "Anillo y dije sobre un tallo de ave del paraíso",
 "g0a3474": "Reloj en su estuche abierto sobre fondo oscuro",
 "0g0a3431": "Anillo en un estuche de madera junto a rosas blancas",
 "mg-1456": "Sándwich con aguacate, queso y cebolla morada en primer plano",
 "mg-1381": "Desayuno servido en una terraza frente al lago de Atitlán y el volcán",
 "mg-1584": "Plato de pollo con verduras y una copa de vino blanco junto a la piscina",
 "mg-0786": "Mesero sosteniendo un plato de ensalada fresca en el jardín",
 "mg-0993": "Salsa de chocolate vertida sobre un pastel de chocolate con fresas",
 "mg-1055": "Crème brûlée con frutos rojos sobre un plato decorado",
 "mg-1788": "Cocinero con una canasta de verduras recién cosechadas en el huerto",
 "mg-1736": "Manos cosechando rábanos en el huerto",
 "mg-5954": "Ceviche con chips y copa de vino blanco en la barra de un restaurante",
 "mg-6033": "Tacos dorados con guacamole y una bebida roja sobre tabla de madera",
 "g0a7916": "Pizza margarita con albahaca y queso rallado, vista cenital",
 "g0a8002": "Pizza con embutido, alcaparras y microbrotes, vista cenital",
 "g0a8036": "Pizza con anchoas, chiles encurtidos y albahaca, vista cenital",
 "g0a7955": "Masa de pizza estirada entre dos manos sobre una mesa enharinada",
 "g0a7942": "Manos enharinadas aplaudiendo sobre un bollo de masa",
 "g0a7854": "Mano doblando masa de pizza sobre una mesa enharinada",
 "mg-1123": "Retrato en blanco y negro de un hombre con lentes y audífonos al cuello",
 "mg-1150": "Retrato de perfil con audífonos en clave baja",
 "mg-1151": "Retrato en tres cuartos con audífonos y lentes en clave baja",
 "mg-1949": "Hombre con sombrero y chaleco exhalando humo en clave baja",
 "mg-1947": "Hombre con sombrero mirando una voluta de humo",
 "mg-9340": "Modelo con top negro y jeans mirando sobre el hombro",
 "mg-9276": "Retrato de belleza con la mano en el hombro sobre fondo gris",
 "mg-9315": "Modelo sentada en un banco vestida de negro sobre fondo gris",
 "mg-8464": "Modelo enmarcada por manos con gorra Hola Guatemala y blusa típica",
 "mg-8574": "Modelo con sombrero verde Hola Guatemala en ángulo selfie",
 "g0a8517": "Retrato de cuerpo entero vestida de negro, mano en la cadera",
 "triumph-34": "Motocicleta Triumph Speed Twin 1200 en tres cuartos sobre fondo negro",
 "triumph-front": "Motocicleta Triumph Speed Twin 1200 de frente, iluminada en estudio",
 "stark-side": "Motocicleta eléctrica Stark Varg de perfil sobre fondo negro",
 "stark-front": "Motocicleta Stark Varg de frente iluminada en estudio",
 "mg-2366": "Detalle del manubrio y el asiento de una Stark Varg",
 "mg-2270": "Detalle de la horquilla y el guardabarros de una Stark Varg",
 "mg-2348": "Detalle del motor eléctrico de una Stark Varg",
 "g0a7515": "Modelo con kimono floral y abanico junto a una puerta de madera",
 "g0a7542": "Kimono, abanico y combinación de encaje sobre fondo rojo",
 "g0a7549": "Modelo con kimono y abanico, una rodilla levantada, sobre fondo rojo",
 "g0a7646": "Modelo con vestido metálico y brazos en alto sobre fondo rosado",
 "g0a7662": "Vestido metálico y viento en el cabello sobre fondo rosado",
 "g0a7655": "Retrato cercano con vestido metálico sobre fondo rosado",
 "g0a3507": "Modelo sosteniendo un frasco de perfume rojo, fotografía de belleza",
 "g0a3507a": "Manos con uñas rojas sosteniendo un frasco de perfume junto a los labios",
 "g0a3513b": "Retrato de belleza de medio rostro con arete dorado en forma de flor",
 "g0a4649": "Modelo recostada con una bolsa de cuero café",
 "g0a4791": "Manos sosteniendo una cartera tejida rosada",
 "g0a5085": "Modelo con blazer negro sosteniendo una cartera roja",
 "g0a4974": "Bolso blanco con monograma de colores en la mano de una modelo",
 "mg-6710": "Modelo con vestido de encaje y lentes de sol sobre fondo rosado",
 "mg-6651": "Retrato de modelo con blusa de encaje sobre fondo rosado",
 "mg-6547": "Modelo con sombrero de paja y chaleco floral sobre fondo beige",
 "mg-6375": "Bolso de rafia al hombro sobre fondo beige",
 "mg-8319": "Retrato en blanco y negro de modelo con la mano en el rostro",
 "mg-8506": "Retrato en blanco y negro de modelo de cabello rizado",
 "mg-8239": "Modelo sentada en el piso, retrato en blanco y negro",
 "cover-models": "Modelo de cuerpo entero con top y leggings negros en estudio blanco",
 "mg-4143": "Modelo sentada con chaqueta camel y pantalón rojo en estudio",
 "g0a8231": "Retrato de modelo de cabello rizado con brazos cruzados en estudio",
 "mg-1022": "Modelo en movimiento lanzando una chaqueta de cuero en estudio",
 "g0a4179-2": "Retrato de un perro pitbull atigrado sobre fondo negro",
 "g0a4282": "Retrato de un perro collie sonriendo sobre fondo negro",
 "g0a4443": "Perro pastor mirando hacia arriba sobre fondo negro",
 "g0a4218": "Perfil de un perro pitbull atigrado sobre fondo negro",
 "g0a8317": "Perro acostado con arnés y correa rosados sobre fondo beige",
 "mg-9230": "Gatito atigrado mirando hacia arriba sobre fondo blanco",
 "mg-9113": "Gatito saltando tras un juguete de plumas sobre fondo blanco",
 "mg-9084": "Gatito atigrado caminando de perfil sobre fondo blanco",
 "mg-9076": "Gatito atigrado sentado mirando a la cámara sobre fondo blanco",
 "img-8774": "Víbora enroscada entre hojas, con luz lateral",
 "img-8813": "Víbora verde sacando la lengua sobre una hoja enroscada",
 "img-8815": "Víbora verde extendida sobre helechos",
 "img-8817": "Víbora verde descansando sobre un helecho",
 "img-8820": "Ojo de una víbora verde en macro",
 "img-8820-v": "Víbora verde, ojo y escamas de cerca",
 "mg-5129": "Culebra bejuquilla extendida sobre fondo negro, de la cola a la cabeza",
 "g0a2055": "Saltamontes hoja sobre una hoja seca, vista de frente",
 "g0a2060": "Saltamontes hoja de perfil sobre una hoja seca",
 "mg-01384": "Cabeza de un insecto palo sobre fondo negro",
 "insecto-palo": "Insecto palo caminando sobre corteza",
 "g0a4261": "Araña tejedora en su telaraña",
 "g0a4289": "Araña tejedora oscura colgando de su hilo",
 "g0a4319": "Patas y rostro de una araña tejedora en macro",
 "0g0a3694": "Novia en bata tocando su vestido colgado de un árbol",
 "0g0a3682": "Vestido de novia colgado de la rama de un árbol",
 "0g0a3548": "Novio y padrinos en el jardín antes de la ceremonia",
 "0g0a5123": "Novios tomados de las manos frente a una ventana de arco",
 "0g0a5155": "Retrato de los novios entre flores en el jardín",
 "0g0a5171": "Novios abrazados frente a una casa de estilo europeo",
 "g0a5341": "Iniciales de los novios y una vela, en blanco y negro",
 "0g0a4989": "Mesa número uno con menú y centro de flores blancas",
 "0g0a5443": "Primer baile de los novios bajo la carpa",
}
FILM_ALT = {
 "film-citizen": "Video del reloj Citizen", "film-triumph": "Video de la Triumph Speed Twin 1200",
 "film-editorial": "Video editorial de moda", "film-environment": "Video de ambiente",
 "film-portrait": "Video de retrato", "film-jungle": "Video de selva, lago y ruinas mayas", "film-handbags-1": "Video de carteras",
}

PT = {"Cold light":"Luz fría","Colour study":"Estudio de color","Still life":"Bodegón","Bird of paradise":"Ave del paraíso",
 "Jewelry":"Joyería","Lake Atitlán":"Lago de Atitlán","After dark":"De noche","Silver on pink":"Plata sobre rosa",
 "Beauty":"Belleza","Handbags":"Carteras","Rose":"Rosa","Linen and straw":"Lino y paja","Monochrome":"Blanco y negro",
 "Studio":"Estudio","Snakes":"Serpientes","Insects":"Insectos","Spiders":"Arañas","Dogs":"Perros","Kittens":"Gatitos","Wedding day":"El día de la boda",
 "Polaroids":"Polaroids","Wood-fired":"Horno de leña","Low key":"Clave baja","Smoke":"Humo","Black on grey":"Negro sobre gris","Hola, Guatemala":"Hola, Guatemala"}
esc = lambda s: html.escape(s or "", quote=True)

def img_url(i, size=1600):
    m = IMGS[i]; s = size if size in m["sizes"] else m["sizes"][-1]
    return f"/images/{i}-{s}.webp"

def alt_for(w):
    return ALT.get(w.get("img")) or w.get("alt") or ""

CSS = """
:root{--obsidian:#050505;--ivory:#FFFFFF;--sage:#A3A3A3;--bronze:#FFFFFF;--stone:#A3A3A3;
--serif:"Instrument Serif",Georgia,serif;--sans:"Manrope","Helvetica Neue",Arial,sans-serif}
*{box-sizing:border-box;margin:0}
html,body{background:var(--obsidian);color:var(--ivory)}
body{font-family:var(--sans);font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit}
:focus-visible{outline:1px solid var(--bronze);outline-offset:4px}
.wrap{max-width:1280px;margin:0 auto;padding:0 clamp(20px,4vw,48px)}
header{display:flex;justify-content:space-between;align-items:center;padding:28px 0}
.brand{font-family:var(--serif);font-size:22px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none}
.nav{font-weight:500;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--sage)}
.nav a{text-decoration:none;margin-left:22px}
.hero{padding:clamp(48px,10vw,120px) 0 40px;max-width:820px}
h1{font-family:var(--serif);font-weight:400;font-size:clamp(44px,7vw,96px);line-height:.95;letter-spacing:-.01em}
.lead{margin-top:24px;color:var(--sage);font-size:18px;max-width:60ch}
.cta{display:inline-block;margin-top:32px;font-family:var(--serif);font-size:28px;text-decoration:none;border-bottom:1px solid var(--bronze);padding-bottom:3px}
h2{font-family:var(--serif);font-weight:400;font-size:36px;margin:72px 0 24px}
.grid{columns:3 300px;column-gap:16px}
.grid figure{break-inside:avoid;margin:0 0 16px}
.grid img,.grid video{display:block;width:100%;height:auto;background:#181818}
.grid figcaption{font-size:13px;color:var(--stone);padding:8px 0 4px}
.more{border-top:1px solid #262626;margin-top:96px;padding:48px 0}
.more h2{margin-top:0;font-size:28px}
.more ul{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:12px 28px}
.more a{text-decoration:none;color:var(--sage)}
.more a:hover,.nav a:hover{color:var(--ivory)}
.sec{font-size:clamp(28px,3vw,40px);margin:24px 0 32px;padding-top:32px;border-top:1px solid #262626}
.cards{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:48px 24px;margin-bottom:96px}
.cards a{display:block;text-decoration:none}
.cards img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;background:#181818}
.cards h2{font-size:30px;margin:18px 0 8px;line-height:1.05}
.cards p{color:var(--sage);font-size:15px}
.cards .go{display:inline-block;margin-top:12px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--ivory);border-bottom:1px solid var(--ivory);padding-bottom:2px}
.cards a:hover .go,.cards a:focus-visible .go{color:var(--sage);border-color:var(--sage)}
footer{padding:32px 0 48px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--stone)}
@media (max-width:640px){.nav a:not(:last-child){display:none}}
"""

def page(r):
    c = CAT[r["id"]]; X = CATX.get(r["id"], {}); url = f"{BASE}/{c['slug']}/"
    parts, images, videos = [], [], []
    for p in r["projects"]:
        if p.get("title"): parts.append(f'<h2>{esc(PT.get(p["title"], p["title"]))}</h2>')
        parts.append('<div class="grid">')
        for w in p["works"]:
            if w.get("film"):
                v = w["video"]; a = FILM_ALT.get(v, "Video")
                parts.append(f'<figure><video controls preload="none" playsinline poster="/videos/{v}-poster.jpg" '
                             f'aria-label="{esc(a)}"><source src="/videos/{v}-720.mp4" type="video/mp4"></video>'
                             f'<figcaption>{esc(a)}</figcaption></figure>')
                videos.append((v, a, w.get("title") or a))
                continue
            i = w["img"]; m = IMGS[i]; a = alt_for(w)
            h = round(m["h"] * 1600 / m["w"]) if m["w"] > 1600 else m["h"]
            wd = min(m["w"], 1600)
            parts.append(f'<figure><img src="{img_url(i)}" srcset="{img_url(i,800)} 800w, {img_url(i)} 1600w" '
                         f'sizes="(max-width:700px) 100vw, 33vw" width="{wd}" height="{h}" loading="lazy" decoding="async" '
                         f'alt="{esc(a)}"><figcaption>{esc(a)}</figcaption></figure>')
            images.append((img_url(i), a))
        parts.append('</div>')
    others = "".join(f'<li><a href="/{CAT[o["id"]]["slug"]}/">{esc(CAT[o["id"]]["h1"])}</a></li>'
                     for o in ROOMS if o["id"] != r["id"])
    gidx = {g["path"]: g for g in GUIDES}
    reads = [g for g in GUIDES if r["id"] in g.get("rooms", [])]
    reads_html = ("<h2 style=\"margin-top:48px\">Para leer</h2><ul class=\"cats\">" + "".join(
        f'<li><a href="{g["path"]}">{esc(g["h1"])}</a></li>' for g in reads) + "</ul>") if reads else ""
    first = images[0][0] if images else "/videos/film-environment-poster.jpg"
    long_html, faq = render_long(X, IMGS, ALT, gidx) if X.get("sections") else ("", None)
    related = [p for p in X.get("related", []) if p in gidx][:3]
    related_html = "".join(_gcard(gidx[p], IMGS, ALT, "300px") for p in related)
    words = len((c["intro"] + " " + " ".join(a for _, a in images)).split()) + (words_of(X) if X.get("sections") else 0)
    mins = max(3, round(words / 210))
    upd = X.get("updated", TODAY)
    image_ld = [{"@type": "ImageObject", "contentUrl": BASE + u, "description": a,
                 "creator": {"@id": BASE + "/#sebastian"}, "creditText": "Sebas Bregni Photography",
                 "copyrightNotice": "© Sebas Bregni Photography"} for u, a in images]
    video_ld = [{"@type": "VideoObject", "@id": f"{url}#{v}", "name": a, "alternateName": t, "description": a,
                 "thumbnailUrl": f"{BASE}/videos/{v}-poster.jpg", "contentUrl": f"{BASE}/videos/{v}-720.mp4",
                 "uploadDate": VIDEO_DATE, "duration": f"PT{int(round(VIDS[v]['duration']))}S",
                 "width": VIDS[v]["w"], "height": VIDS[v]["h"],
                 "creator": {"@id": BASE + "/#sebastian"}, "publisher": {"@id": BASE + "/#studio"}}
                for v, a, t in videos if v in VIDS]
    graph = [
        {"@type": "Service", "@id": url + "#service", "name": c["h1"], "serviceType": X.get("serviceType", c["h1"]),
         "description": c["desc"], "url": url, "provider": {"@id": BASE + "/#studio"},
         "areaServed": {"@type": "Country", "name": "Guatemala"}, "image": [BASE + u for u, _ in images[:12]] or [BASE + first]},
        {"@type": "CollectionPage", "@id": url, "url": url, "name": c["title"], "description": c["desc"],
         "inLanguage": "es", "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": url + "#service"},
         "mainEntity": {"@id": url + "#service"}, "dateModified": upd,
         "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": BASE + first},
         "author": {"@id": BASE + "/#sebastian"},
         "hasPart": image_ld + video_ld},
        {"@type": "Person", "@id": BASE + "/#sebastian", "name": "Sebastián Bregni", "jobTitle": "Fotógrafo y filmmaker",
         "url": BASE + "/", "sameAs": ["https://www.instagram.com/sebasbregni_photography/"]},
    ]
    if X.get("offers"):
        graph[0]["offers"] = {"@type": "AggregateOffer", "priceCurrency": "GTQ", "lowPrice": PACKS[0][1],
                              "highPrice": PACKS[-1][1], "offerCount": len(PACKS)}
        graph[0]["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "Sesión de producto en estudio", "itemListElement": [
            {"@type": "Offer", "name": f"{n} fotos de producto en estudio", "price": q, "priceCurrency": "GTQ",
             "priceSpecification": {"@type": "UnitPriceSpecification", "price": q, "priceCurrency": "GTQ", "valueAddedTaxIncluded": False},
             "url": BASE + "/fotografia-de-producto/precios/"} for n, q in PACKS]}
    if faq:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": faq})
    graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Sebas Bregni Photography", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": c["h1"], "item": url}]})
    ld = {"@context": "https://schema.org", "@graph": graph}
    end_t, end_p = X.get("end", ("Hablemos de tu próxima foto.", "Cuéntame qué necesitas, cuántas fotos y para cuándo. Te respondo con una cotización clara."))
    guide_link = f'<a class="btn ghost" href="#guia">{esc(X.get("guide_btn", "Leer la guía"))}</a>' if long_html else ""
    doc = f"""<!DOCTYPE html>
<html lang="es" class="no-js">
<head>
<!-- Google tag -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WMLQPLCK"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(c['title'])}</title>
<meta name="description" content="{esc(c['desc'])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(c['title'])}">
<meta property="og:description" content="{esc(c['desc'])}">
<meta property="og:image" content="{BASE + first}">
<meta property="og:locale" content="es_GT">
<meta property="og:site_name" content="Sebas Bregni Photography">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#050505">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Manrope:wght@400;500&display=swap" rel="stylesheet">
<style>{GCSS}{CAT_CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<div class="wrap">
<header class="top"><a class="brand" href="/">Sebas Bregni</a>
<nav class="nav" aria-label="Principal"><a href="/#work">Galería</a><a href="/#about">Acerca de</a><a href="/articulos/">Artículos</a><a href="/#contact">Cotizar</a></nav></header>
<nav class="crumbs" aria-label="Ruta"><a href="/">Inicio</a><span>/</span><a href="{url}" aria-current="page">{esc(c['h1'])}</a></nav>
<main id="contenido">
<section class="hero cat"><span class="kicker">{esc(X.get('kicker', 'Portafolio · Guatemala'))}</span><h1>{esc(c['h1'])}</h1><p class="lead">{esc(c['intro'])}</p>
<div class="meta"><span>Sebastián Bregni</span><span>{len(images) or len(videos)} {'piezas' if videos and not images else 'fotos'} · {mins} min de lectura</span><span>Actualizado <time datetime="{upd}">{_date(upd)}</time></span></div>
<div class="hero-cta"><a class="btn" href="/#{r['id']}" data-cta="room">Entrar a la galería 3D</a><a class="btn ghost" href="/#contact" data-cta="hero">{esc(X.get('hero_btn', 'Pedir cotización'))}</a>{guide_link}</div></section>
<div class="gal">{''.join(parts)}</div>
{f'<div class="guide-start" id="guia"><span class="kicker">La guía</span><h2>{X.get("guide_h", c["h1"])}</h2></div>' if long_html else ''}
{long_html}
{f'<section class="more"><h2>Sigue leyendo</h2><ul class="glinks">{related_html}</ul></section>' if related_html else ''}
<section class="end rv"><span class="kicker">Light, built for brands.</span><h2>{end_t}</h2><p>{end_p}</p>
<div class="row"><a class="btn" href="/#contact" data-cta="end">Pedir cotización</a><a class="btn ghost" href="/#{r['id']}">Ver la sala en 3D</a></div></section>
<section class="more"><h2>Otras categorías</h2><ul class="cats">{others}</ul>{reads_html}</section>
</main>
<footer>Sebas Bregni Photography · Guatemala · <a href="https://www.instagram.com/sebasbregni_photography/" rel="noopener">Instagram</a> · <a href="/articulos/">Artículos</a></footer>
</div>
<a class="btn fab" href="/#contact" data-cta="fab">Cotizar</a>
<script>{GJS}</script>
</body>
</html>
"""
    d = os.path.join(REPO, c["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(doc)
    return url, images

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo_content import GUIDES
from seo_content_servicios import SERVICIOS  # páginas nuevas de servicio en español (tandas 2+)
from seo_content_en import EN  # páginas en inglés (/en/...)
GUIDES = GUIDES + SERVICIOS + EN
from seo_articles import ARTICLES  # artículos del blog (tanda 2 en adelante)
GUIDES = GUIDES + [g for g in ARTICLES if g["path"] not in {x["path"] for x in GUIDES}]
from seo_guides import render_guides, guide_cards, render_long, words_of, _gcard, _date, PACKS, CAT_CSS
from seo_guides import CSS as GCSS, JS as GJS
from seo_categories import CATX
VIDS = json.loads(subprocess.check_output(["node", "-e", """
global.window={};require(process.argv[1]);console.log(JSON.stringify(window.VIDEOS))""",
    os.path.join(REPO, "videos/manifest.js")]))
VIDEO_DATE = "2026-11-16"  # films published on the site (first commit of videos/manifest.js)

# sitemap with image entries
entries = []
home_imgs = []
for r in ROOMS:
    url, images = page(r)
    home_imgs.append(img_url(r["cover"]["img"]) if r.get("cover", {}).get("img") in IMGS else None)
    entries.append((url, images, "0.8"))

# index of every category page: /articulos/
def card_img(r):
    for p in r["projects"]:
        for w in p["works"]:
            if w.get("img") in IMGS:
                i = w["img"]; m = IMGS[i]
                return (f'<img src="{img_url(i, 800)}" srcset="{img_url(i,800)} 800w, {img_url(i)} 1600w" '
                        f'sizes="(max-width:700px) 100vw, 33vw" width="800" height="1000" loading="lazy" decoding="async" '
                        f'alt="{esc(alt_for(w))}">'), img_url(i), alt_for(w)
            if w.get("film"):
                v = w["video"]; a = FILM_ALT.get(v, "Video")
                return (f'<img src="/videos/{v}-poster.jpg" width="800" height="1000" loading="lazy" decoding="async" '
                        f'alt="{esc(a)}">'), f"/videos/{v}-poster.jpg", a
    return "", None, ""
IDX = dict(slug="articulos", h1="Artículos",
   title="Artículos: fotografía y video por categoría en Guatemala | Sebas Bregni Photography",
   desc="Guías, precios y servicios de fotografía y video para marcas en Guatemala, más cada categoría del portafolio de Sebas Bregni Photography.",
   intro="Precios reales, guías para marcas y servicios de fotografía y video en Guatemala. Abajo, cada categoría del portafolio.")
def index_page():
    url = f"{BASE}/{IDX['slug']}/"; cards, imgs, items = [], [], []
    for n, r in enumerate(ROOMS, 1):
        c = CAT[r["id"]]; tag, src, a = card_img(r)
        if src: imgs.append((src, a))
        cards.append(f'<li><a href="/{c["slug"]}/">{tag}<h2>{esc(c["h1"])}</h2><p>{esc(c["intro"])}</p>'
                     f'<span class="go" aria-hidden="true">Ver la página</span></a></li>')
        items.append({"@type": "ListItem", "position": n, "url": f"{BASE}/{c['slug']}/", "name": c["h1"]})
    gcards, gitems = guide_cards(GUIDES, IMGS, ALT)
    items = gitems + [dict(it, position=len(gitems) + it["position"]) for it in items]
    first = imgs[0][0] if imgs else "/videos/film-environment-poster.jpg"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": IDX["title"], "description": IDX["desc"],
         "inLanguage": "es", "isPartOf": {"@id": BASE + "/#website"}, "primaryImageOfPage": BASE + first,
         "author": {"@type": "Person", "@id": BASE + "/#sebastian", "name": "Sebastián Bregni", "jobTitle": "Fotógrafo y filmmaker",
                    "sameAs": ["https://www.instagram.com/sebasbregni_photography/"]},
         "publisher": {"@id": BASE + "/#studio"}, "dateModified": TODAY,
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Sebas Bregni Photography", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": IDX["h1"], "item": url}]}]}
    doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
<!-- Google tag -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WMLQPLCK"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(IDX['title'])}</title>
<meta name="description" content="{esc(IDX['desc'])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:site_name" content="Sebas Bregni Photography">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(IDX['title'])}">
<meta property="og:description" content="{esc(IDX['desc'])}">
<meta property="og:image" content="{BASE + first}">
<meta property="og:locale" content="es_GT">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#050505">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Manrope:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<header><a class="brand" href="/">Sebas Bregni</a>
<nav class="nav" aria-label="Principal"><a href="/#work">Galería</a><a href="/#about">Acerca de</a><a href="/precios/">Precios</a><a href="/#contact">Cotizar</a></nav></header>
<main>
<section class="hero"><p class="nav" style="color:var(--sage)">Guías · Precios · Servicios</p><h1 style="margin-top:14px">{esc(IDX['h1'])}</h1><p class="lead">{esc(IDX['intro'])}</p>
<p class="lead" style="font-size:14px;letter-spacing:.08em;text-transform:uppercase">{len(GUIDES)} guías y servicios · {len(ROOMS)} categorías · Sebastián Bregni</p>
<p style="display:flex;flex-wrap:wrap;gap:12px 32px;margin-top:28px"><a class="cta" style="margin:0;font-size:24px" href="/precios/">Ver precios</a><a class="cta" style="margin:0;font-size:24px" href="/#contact">Pedir una cotización</a></p></section>
<h2 class="sec">Guías, precios y servicios</h2>
<ul class="cards">{gcards}</ul>
<h2 class="sec">Por categoría</h2>
<ul class="cards">{''.join(cards)}</ul>
<section class="more"><h2>¿No encuentras lo que buscas?</h2><p style="color:var(--sage);max-width:60ch">Escríbeme qué necesitas fotografiar o grabar, cuántas fotos y para cuándo. Te respondo con una cotización clara. Las sesiones de producto en estudio van de Q900 a Q1,500 + IVA.</p>
<p style="display:flex;flex-wrap:wrap;gap:12px 32px;margin-top:24px"><a class="cta" style="margin:0;font-size:24px" href="/#contact">Pedir una cotización</a><a class="cta" style="margin:0;font-size:24px" href="https://www.instagram.com/sebasbregni_photography/" rel="noopener">Escribir por Instagram</a></p></section>
</main>
<footer>Sebas Bregni Photography · Guatemala · <a href="https://www.instagram.com/sebasbregni_photography/" rel="noopener">Instagram</a></footer>
</div>
</body>
</html>
"""
    d = os.path.join(REPO, IDX["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(doc)
    return url, imgs
entries.insert(0, (*index_page(), "0.9"))
entries += render_guides(GUIDES, REPO, IMGS, ALT, TODAY)
def urlxml(u, imgs, pr):
    im = "".join(f"\n    <image:image><image:loc>{BASE}{esc(i)}</image:loc></image:image>" for i, _ in imgs)
    return f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{pr}</priority>{im}\n  </url>\n"
sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
      'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n')
sm += urlxml(BASE + "/", [(i, "") for i in home_imgs if i], "1.0")
sm += "".join(urlxml(*e) for e in entries) + "</urlset>\n"
open(os.path.join(REPO, "sitemap.xml"), "w").write(sm)
print("guides:", [g["path"] for g in GUIDES])
print("pages:", ["articulos"] + [CAT[r["id"]]["slug"] for r in ROOMS])
print("images in sitemap:", sum(len(e[1]) for e in entries))
missing = [w["img"] for r in ROOMS for p in r["projects"] for w in p["works"] if w.get("img") and not alt_for(w)]
print("missing alt:", missing)
