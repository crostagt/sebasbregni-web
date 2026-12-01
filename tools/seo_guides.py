"""Long-form SEO pages (services, prices and articles) for sebasbregni.com.

Used by seo_build.py. The copy lives in seo_content.py (GUIDES); this file is the template:
reading-progress index (sticky column on desktop, collapsible bar on mobile), quotes,
quote CTAs spread through the text, real photos, price cards, steps, FAQ and full JSON-LD.

Block types inside a section's "blocks":
  ("p", html)                     paragraph (inline <a>, <strong>, <em> allowed)
  ("quote", text[, cite])         pull quote; cite only for real brand phrases
  ("cta", title, text[, button])  call to action to the quote form
  ("img", id, caption)            one photo, wide
  ("pair", id1, id2, caption)     two photos side by side
  ("list", [html, ...])           bullet list
  ("steps", [(title, html), ...]) numbered steps
  ("prices",)                     studio packages from the master .md (Q900 / Q1,200 / Q1,500 + IVA)
  ("facts", [(big, small), ...])  row of short real facts
  ("links", [path, ...])          cards to other guides
  ("video", film_id, caption)     one film from /videos (poster, controls, VideoObject schema)

English pages: lang="en" in the guide (strings in STR). alt="/path/" links the other-language twin (hreflang).
"""
import html, json, os, re

BASE = "https://sebasbregni.com"
esc = lambda s: html.escape(s or "", quote=True)
strip = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()
MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
          "septiembre", "octubre", "noviembre", "diciembre"]

def _load_videos():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "videos", "manifest.js")
    try:
        return json.loads(re.sub(r"^window\.VIDEOS\s*=\s*|;\s*$", "", open(p).read().strip()))
    except Exception:
        return {}
VIDS = _load_videos()

STR = {
 "es": dict(html="es", locale="es_GT", skip="Saltar al contenido", nav=("Galería", "Acerca de", "Artículos", "Cotizar"), navlbl="Principal",
            route="Ruta", home=("Inicio", "/"), arts=("Artículos", "/articulos/"), service="Servicio", article="Artículo", by="Sebastián Bregni",
            mins="min de lectura", updated="Actualizado", start="Empezar a leer", quote="Pedir cotización", toc="Índice",
            tocof_a="Índice del artículo", tocof_s="Índice del contenido", aside="Fotografía de producto en estudio desde Q900 + IVA.",
            aside_btn="Cotizar", more="Sigue leyendo", cats="Portafolio por categoría", gallery="Ver la galería", fab="Cotizar",
            footer="Guatemala", ctak="Cotiza tu sesión", ctalbl="Cotizar", ig="Escribir por Instagram", faq="Preguntas frecuentes",
            photos="fotos", vat="IVA", per="por foto", withvat="con IVA", best="Mejor precio por foto", inc="Los tres incluyen:",
            includes=None, pack="Sesión de producto en estudio", packn="{n} fotos de producto en estudio",
            end=("Hablemos de tu próxima foto.", "Cuéntame qué producto tienes, cuántas fotos necesitas y para cuándo. Te respondo con una cotización clara."),
            job="Fotógrafo y filmmaker", country="Guatemala"),
 "en": dict(html="en", locale="en_US", skip="Skip to content", nav=("Work", "About", "Journal", "Get a quote"), navlbl="Main",
            route="Breadcrumb", home=("Home", "/en/"), arts=("Journal", "/articulos/"), service="Service", article="Article", by="Sebastián Bregni",
            mins="min read", updated="Updated", start="Start reading", quote="Get a quote", toc="Contents",
            tocof_a="Article contents", tocof_s="Page contents", aside="Studio product photography from Q900 + VAT.",
            aside_btn="Get a quote", more="Keep reading", cats="Portfolio by category", gallery="See the work", fab="Quote",
            footer="Guatemala", ctak="Book a shoot", ctalbl="Get a quote", ig="Message on Instagram", faq="Frequently asked questions",
            photos="photos", vat="VAT", per="per photo", withvat="with VAT", best="Best price per photo", inc="All three include:",
            includes=["Product in the studio", "Product with a pet", "Colour retouching", "Basic pet handling", "Delivery via Google Drive"],
            pack="Studio product session", packn="{n} studio product photos",
            end=("Let's talk about your next photo.", "Tell me what you sell, how many photos you need and when. I'll reply with a clear quote."),
            job="Photographer and filmmaker", country="Guatemala"),
}
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
L = lambda G: STR[G.get("lang", "es")]

# Real prices: SEBAS-BREGNI-PROYECTO.md, "Cotización plantilla". Change them only there and here.
PACKS = [(5, 900), (10, 1200), (15, 1500)]
INCLUDES = ["Producto en estudio", "Producto con mascota", "Retoque de color",
            "Manejo básico de la mascota", "Entrega por Google Drive"]

CSS = """
:root{--bg:#050505;--ink:#fff;--mute:#A3A3A3;--line:#262626;--surf:#181818;
--serif:"Instrument Serif",Georgia,serif;--sans:"Manrope","Helvetica Neue",Arial,sans-serif;--ease:cubic-bezier(.2,.7,.1,1)}
*{box-sizing:border-box;margin:0}
html{scroll-behavior:smooth;scroll-padding-top:84px}
html,body{background:var(--bg);color:var(--ink)}
body{font-family:var(--sans);font-size:17px;line-height:1.7;-webkit-font-smoothing:antialiased}
a{color:inherit}
:focus-visible{outline:1px solid var(--ink);outline-offset:4px}
.skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:16px;background:var(--ink);color:var(--bg);padding:8px 12px;z-index:50}
.wrap{max-width:1280px;margin:0 auto;padding:0 clamp(20px,4vw,48px)}
header.top{display:flex;justify-content:space-between;align-items:center;padding:28px 0}
.brand{font-family:var(--serif);font-size:22px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none}
.nav{font-weight:500;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.nav a{text-decoration:none;margin-left:22px}.nav a:hover{color:var(--ink)}
.crumbs{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin-top:clamp(24px,6vw,72px)}
.crumbs a{text-decoration:none}.crumbs a:hover{color:var(--ink)}.crumbs span{margin:0 8px;opacity:.5}
.hero{max-width:900px;padding:20px 0 40px}
.kicker{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
h1{font-family:var(--serif);font-weight:400;font-size:clamp(46px,6.4vw,96px);line-height:.94;letter-spacing:-.015em;margin-top:18px}
.lead{margin-top:26px;color:#d4d4d4;font-size:clamp(18px,1.6vw,21px);line-height:1.55;max-width:58ch}
.meta{display:flex;flex-wrap:wrap;gap:6px 22px;margin-top:28px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}
.hero-cta{display:inline-flex;gap:14px;align-items:center;margin-top:34px}
.btn{display:inline-block;font-size:13px;font-weight:500;letter-spacing:.08em;text-transform:uppercase;text-decoration:none;
 background:var(--ink);color:var(--bg);padding:15px 24px;border:1px solid var(--ink);transition:background .25s,color .25s}
.btn:hover{background:transparent;color:var(--ink)}
.btn.ghost{background:transparent;color:var(--ink);border-color:#525252}.btn.ghost:hover{border-color:var(--ink)}
.cover{margin:8px 0 0;position:relative;overflow:hidden}
.cover img{display:block;width:100%;height:auto;max-height:82vh;object-fit:cover}
@media (min-width:1000px){.head{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(40px,5vw,80px);align-items:end}
 .head .hero{padding-bottom:8px}.cover{margin:0}.cover img{max-height:none;aspect-ratio:4/5}}
.cover figcaption,.ph figcaption{font-size:13px;color:var(--mute);padding:10px 0 0}
.layout{display:grid;grid-template-columns:minmax(0,1fr);gap:0;margin-top:56px}
@media (min-width:1000px){.layout{grid-template-columns:250px minmax(0,700px);gap:clamp(48px,7vw,110px);justify-content:center}}
/* index */
.toc{position:sticky;top:0;z-index:20;margin:0 calc(-1*clamp(20px,4vw,48px));background:rgba(5,5,5,.94);
 -webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.toc-bar{display:flex;align-items:center;gap:12px;width:100%;background:none;border:0;color:var(--ink);font:inherit;
 padding:14px clamp(20px,4vw,48px);cursor:pointer;text-align:left}
.toc-bar .lbl{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);flex:none}
.toc-bar .cur{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:14px}
.toc-bar .pct{font-size:12px;color:var(--mute);font-variant-numeric:tabular-nums}
.toc-bar .chev{width:9px;height:9px;border-right:1px solid var(--ink);border-bottom:1px solid var(--ink);transform:rotate(45deg) translateY(-3px);transition:transform .3s var(--ease)}
.toc[data-open] .chev{transform:rotate(-135deg) translateY(-2px)}
.toc-line{position:absolute;left:0;bottom:-1px;height:2px;width:100%;background:var(--ink);transform-origin:0 50%;transform:scaleX(var(--read,0))}
.toc-list{list-style:none;padding:0 clamp(20px,4vw,48px);max-height:0;overflow:hidden;transition:max-height .45s var(--ease)}
.toc[data-open] .toc-list{max-height:80vh;overflow:auto;padding-bottom:16px}
.toc-list a{position:relative;display:grid;grid-template-columns:28px 1fr;gap:10px;padding:10px 0 10px 16px;text-decoration:none;color:var(--mute);font-size:15px;line-height:1.35;transition:color .3s}
.toc-list a::before{content:"";position:absolute;left:0;top:8px;bottom:8px;width:1px;background:var(--line)}
.toc-list a::after{content:"";position:absolute;left:0;top:8px;bottom:8px;width:1px;background:var(--ink);transform-origin:50% 0;transform:scaleY(var(--p,0))}
.toc-list a .n{font-size:11px;letter-spacing:.08em;padding-top:3px;font-variant-numeric:tabular-nums}
.toc-list a[aria-current="true"],.toc-list a.done{color:var(--ink)}
.toc-list a:hover{color:var(--ink)}
@media (min-width:1000px){
 .toc{margin:0;background:none;-webkit-backdrop-filter:none;backdrop-filter:none;border:0;top:32px;align-self:start;max-height:calc(100vh - 64px);overflow:auto}
 .toc-bar{cursor:default;padding:0 0 18px;border-bottom:1px solid var(--line);pointer-events:none}
 .toc-bar .cur,.toc-bar .chev{display:none}
 .toc-bar .lbl{flex:1}
 .toc-line{bottom:auto;top:32px;height:1px}
 .toc-list{max-height:none;overflow:visible;padding:14px 0 0}
 .toc-aside-cta{display:block!important}
}
.toc-aside-cta{display:none;margin-top:28px;padding-top:22px;border-top:1px solid var(--line);font-size:14px;color:var(--mute)}
.toc-aside-cta a{display:inline-block;margin-top:10px;color:var(--ink);text-decoration:none;border-bottom:1px solid var(--ink);font-size:12px;letter-spacing:.1em;text-transform:uppercase}
/* body */
article{min-width:0;padding-top:28px}
@media (min-width:1000px){article{padding-top:0}}
article section{padding-bottom:28px}
article h2{font-family:var(--serif);font-weight:400;font-size:clamp(34px,4vw,50px);line-height:1.02;letter-spacing:-.01em;margin:56px 0 22px}
article section:first-child h2{margin-top:0}
article h2 .n{display:block;font-family:var(--sans);font-size:12px;letter-spacing:.14em;color:var(--mute);margin-bottom:12px}
article p{margin:0 0 20px;color:#e5e5e5}
article p a,article li a,.faq a{text-decoration:underline;text-decoration-color:#737373;text-underline-offset:3px}
article p a:hover,article li a:hover{text-decoration-color:var(--ink)}
article strong{color:var(--ink);font-weight:500}
article ul.dots{list-style:none;padding:0;margin:4px 0 26px;border-top:1px solid var(--line)}
article ul.dots li{padding:13px 0 13px 26px;border-bottom:1px solid var(--line);position:relative;color:#e5e5e5}
article ul.dots li::before{content:"";position:absolute;left:2px;top:24px;width:10px;height:1px;background:var(--ink)}
blockquote{margin:44px 0;padding:6px 0 6px clamp(20px,3vw,34px);border-left:1px solid var(--ink)}
blockquote p{font-family:var(--serif);font-size:clamp(28px,3.3vw,40px);line-height:1.14;color:var(--ink);margin:0}
blockquote cite{display:block;margin-top:16px;font-style:normal;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.ph{margin:40px 0}
.ph img{display:block;width:100%;height:auto;background:var(--surf)}
.ph.wide{margin-left:clamp(-120px,-6vw,0px);margin-right:clamp(-120px,-6vw,0px)}
.vid video{display:block;width:100%;height:auto;background:#000}
.vid.tall video{width:auto;max-width:100%;max-height:82vh;margin:0 auto}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.pair img{aspect-ratio:4/5;object-fit:cover;height:100%}
.cta{margin:48px 0;padding:clamp(26px,4vw,42px);background:var(--surf);border:1px solid var(--line);position:relative;overflow:hidden}
.cta::before{content:"";position:absolute;inset:0 auto 0 0;width:2px;background:var(--ink)}
.cta .kicker{display:block;margin-bottom:12px}
.cta h3{font-family:var(--serif);font-weight:400;font-size:clamp(28px,3vw,38px);line-height:1.05;margin-bottom:12px}
.cta p{color:var(--mute);margin-bottom:22px}
.cta .row{display:flex;flex-wrap:wrap;gap:12px}
.prices{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:34px 0 14px}
.pk{border:1px solid var(--line);padding:24px 20px 22px;display:flex;flex-direction:column;gap:6px;position:relative}
.pk.hl{border-color:var(--ink);background:var(--surf)}
.pk .tag{position:absolute;top:-10px;left:18px;background:var(--ink);color:var(--bg);font-size:10px;letter-spacing:.14em;text-transform:uppercase;padding:3px 8px}
.pk .q{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.pk .v{font-family:var(--serif);font-size:clamp(34px,4vw,46px);line-height:1}
.pk .v small{font-family:var(--sans);font-size:13px;color:var(--mute)}
.pk .u{font-size:13px;color:var(--mute)}
.inc{font-size:14px;color:var(--mute);margin-bottom:26px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin:36px 0}
.facts div{background:var(--bg);padding:22px 18px}
.facts b{display:block;font-family:var(--serif);font-weight:400;font-size:38px;line-height:1}
.facts span{display:block;margin-top:8px;font-size:13px;color:var(--mute);line-height:1.4}
.steps{list-style:none;padding:0;margin:10px 0 26px;counter-reset:s}
.steps li{display:grid;grid-template-columns:56px 1fr;gap:6px 14px;padding:20px 0;border-top:1px solid var(--line)}
.steps li::before{counter-increment:s;content:counter(s,decimal-leading-zero);font-family:var(--serif);font-size:34px;line-height:1;color:var(--mute)}
.steps b{display:block;font-weight:500;color:var(--ink);margin-bottom:4px}
.steps p{margin:0;color:#d4d4d4}
.faq details{border-top:1px solid var(--line)}
.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;padding:20px 0;font-size:18px;color:var(--ink)}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-family:var(--serif);font-size:28px;line-height:.8;transition:transform .3s var(--ease)}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq details p{color:#d4d4d4;padding:0 0 22px;margin:0;max-width:62ch}
.glinks{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:24px 14px;margin:26px 0}
.glinks a{text-decoration:none;display:block}
.glinks img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;background:var(--surf);transition:opacity .3s}
.glinks a:hover img{opacity:.82}
.glinks .k{display:block;margin-top:12px;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.glinks .t{display:block;font-family:var(--serif);font-size:24px;line-height:1.08;margin-top:4px}
.end{border-top:1px solid var(--line);margin-top:96px;padding:clamp(56px,9vw,120px) 0;text-align:center}
.end .kicker{display:block}
.end h2{font-family:var(--serif);font-weight:400;font-size:clamp(42px,6.4vw,88px);line-height:.98;margin:18px auto 20px;max-width:14ch}
.end p{color:var(--mute);max-width:52ch;margin:0 auto 30px}
.end .row{display:flex;justify-content:center;flex-wrap:wrap;gap:12px}
.more{border-top:1px solid var(--line);padding:48px 0}
.more h2{font-family:var(--serif);font-weight:400;font-size:30px;margin-bottom:24px}
.fab{position:fixed;right:16px;bottom:16px;padding:12px 18px;z-index:30;opacity:0;transform:translateY(16px);pointer-events:none;transition:opacity .35s,transform .35s var(--ease);box-shadow:0 8px 30px rgba(0,0,0,.5)}
.fab.on{opacity:1;transform:none;pointer-events:auto}
@media (min-width:1000px){.fab{display:none}}
footer{padding:32px 0 48px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.rv{opacity:0;transform:translateY(22px);transition:opacity .8s var(--ease),transform .8s var(--ease)}
.rv.in{opacity:1;transform:none}
.cover{overflow:hidden}.cover img{transform:scale(1.04);transition:transform 1.6s var(--ease)}
.cover.in img{transform:none}
@media (max-width:640px){.nav a:not(:last-child){display:none}.prices{grid-template-columns:1fr}.pair{gap:8px}
 .hero-cta{flex-wrap:wrap}.crumbs{margin-top:8px}.crumbs a[aria-current],.crumbs span:last-of-type{display:none}.lead{font-size:17px}.ph.wide{margin-left:0;margin-right:0}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}
 *,*::before,*::after{transition:none!important;animation:none!important}
 .rv{opacity:1;transform:none}.cover img{transform:none}}
.no-js .rv{opacity:1;transform:none}
"""

JS = r"""
(function(){
var d=document,root=d.documentElement;root.classList.remove('no-js');
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var rv=[].slice.call(d.querySelectorAll('.rv,.cover'));
if(reduce||!('IntersectionObserver' in window)){rv.forEach(function(e){e.classList.add('in')})}
else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});rv.forEach(function(e){io.observe(e)})}
var toc=d.querySelector('.toc'),art=d.querySelector('article');if(!toc||!art)return;
var bar=toc.querySelector('.toc-bar'),cur=toc.querySelector('.cur'),pct=toc.querySelector('.pct'),fab=d.querySelector('.fab'),end=d.querySelector('.end');
var links=[].slice.call(toc.querySelectorAll('.toc-list a'));
var secs=links.map(function(a){return d.getElementById(a.getAttribute('href').slice(1))});
bar.addEventListener('click',function(){if(matchMedia('(min-width:1000px)').matches)return;
 var o=toc.hasAttribute('data-open');if(o)toc.removeAttribute('data-open');else toc.setAttribute('data-open','');bar.setAttribute('aria-expanded',String(!o))});
links.forEach(function(a){a.addEventListener('click',function(){toc.removeAttribute('data-open');bar.setAttribute('aria-expanded','false')})});
var tick=false,last=-1;
function upd(){tick=false;var vh=innerHeight,y=scrollY,mark=y+vh*.32;
 var ar=art.getBoundingClientRect(),top=ar.top+y,h=ar.height-vh*.6;
 var g=Math.max(0,Math.min(1,(y+vh*.32-top)/Math.max(1,h)));
 toc.style.setProperty('--read',g.toFixed(4));pct.textContent=Math.round(g*100)+'%';
 var act=-1;
 secs.forEach(function(s,i){if(!s)return;var r=s.getBoundingClientRect(),t=r.top+y,p=Math.max(0,Math.min(1,(mark-t)/Math.max(1,r.height)));
  links[i].style.setProperty('--p',p.toFixed(4));links[i].classList.toggle('done',p>=1);if(mark>=t)act=i});
 if(act!==last){links.forEach(function(a,i){if(i===act)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')});
  cur.textContent=act>=0?links[act].querySelector('.t').textContent:bar.getAttribute('data-first');last=act}
 if(fab){var er=end?end.getBoundingClientRect().top:1e9;fab.classList.toggle('on',y>vh*.9&&er>vh)}}
function on(){if(!tick){tick=true;requestAnimationFrame(upd)}}
addEventListener('scroll',on,{passive:true});addEventListener('resize',on);upd();
})();
"""


def _img(IMGS, i, size=1600):
    m = IMGS[i]
    s = size if size in m["sizes"] else m["sizes"][-1]
    return f"/images/{i}-{s}.webp"


def _imgtag(IMGS, ALT, i, sizes="(max-width:1000px) 100vw, 700px", lazy=True, alt=None, prio=False):
    m = IMGS[i]
    big = _img(IMGS, i)
    w = min(m["w"], max(m["sizes"]))
    h = round(m["h"] * w / m["w"])
    a = alt if alt is not None else ALT.get(i, "")
    src = (f'<source type="image/avif" srcset="/images/{i}-800.avif 800w, /images/{i}-{m["sizes"][-1]}.avif {m["sizes"][-1]}w" sizes="{sizes}">'
           if "avif" in m.get("f", []) and 800 in m["sizes"] and len(m["sizes"]) > 1 else "")
    load = ('loading="eager" fetchpriority="high"' if prio else 'loading="lazy"')
    srcset = (f'srcset="{_img(IMGS, i, 800)} 800w, {big} {m["sizes"][-1]}w" sizes="{sizes}" ' if len(m["sizes"]) > 1 else "")
    return (f'<picture>{src}<img src="{big}" {srcset}width="{w}" height="{h}" {load} decoding="async" '
            f'alt="{esc(a)}" style="background:{m.get("c", "#181818")}"></picture>')


def _fmt(q):
    return f"Q{q:,}"


def _date(iso, lang="es"):
    y, m, d = iso.split("-")
    if lang == "en":
        return f"{MONTHS_EN[int(m) - 1]} {int(d)}, {y}"
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def _block(b, IMGS, ALT, G, gidx):
    t = b[0]
    if t == "p":
        return f"<p>{b[1]}</p>"
    if t == "quote":
        cite = f"<cite>{esc(b[2])}</cite>" if len(b) > 2 else ""
        return f'<blockquote class="rv"><p>{b[1]}</p>{cite}</blockquote>'
    if t == "cta":
        S = L(G)
        btn = b[3] if len(b) > 3 else S["quote"]
        return (f'<aside class="cta rv" aria-label="{S["ctalbl"]}"><span class="kicker">{S["ctak"]}</span><h3>{b[1]}</h3>'
                f'<p>{b[2]}</p><div class="row"><a class="btn" href="/#contact" data-cta="inline">{esc(btn)}</a>'
                f'<a class="btn ghost" href="https://www.instagram.com/sebasbregni_photography/" rel="noopener" data-cta="ig">{S["ig"]}</a></div></aside>')
    if t == "video":
        v = VIDS[b[1]]
        cap = f"<figcaption>{b[2]}</figcaption>" if len(b) > 2 and b[2] else ""
        tall = " tall" if v["h"] > v["w"] else ""
        return (f'<figure class="ph vid{tall} rv"><video controls playsinline preload="none" poster="/videos/{b[1]}-poster.jpg" '
                f'width="{v["w"]}" height="{v["h"]}" aria-label="{esc(strip(b[2]) if len(b) > 2 else b[1])}">'
                f'<source src="/videos/{b[1]}-{v["sizes"][-1]}.mp4" type="video/mp4"></video>{cap}</figure>')
    if t == "img":
        cap = f"<figcaption>{b[2]}</figcaption>" if len(b) > 2 and b[2] else ""
        return f'<figure class="ph wide rv">{_imgtag(IMGS, ALT, b[1], "(max-width:1000px) 100vw, 900px")}{cap}</figure>'
    if t == "pair":
        cap = f"<figcaption>{b[3]}</figcaption>" if len(b) > 3 and b[3] else ""
        return (f'<figure class="ph rv"><div class="pair">{_imgtag(IMGS, ALT, b[1], "(max-width:640px) 100vw, 350px")}'
                f'{_imgtag(IMGS, ALT, b[2], "(max-width:640px) 100vw, 350px")}</div>{cap}</figure>')
    if t == "list":
        return '<ul class="dots">' + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>"
    if t == "steps":
        return '<ol class="steps">' + "".join(f"<li><div><b>{esc(a)}</b><p>{c}</p></div></li>" for a, c in b[1]) + "</ol>"
    if t == "facts":
        return '<div class="facts rv">' + "".join(f"<div><b>{a}</b><span>{c}</span></div>" for a, c in b[1]) + "</div>"
    if t == "prices":
        S = L(G)
        inc_list = S["includes"] or INCLUDES
        cards = []
        for n, q in PACKS:
            hl = n == 15
            cards.append(f'<div class="pk{" hl" if hl else ""}">'
                         f'{"<span class=tag>" + S["best"] + "</span>" if hl else ""}'
                         f'<span class="q">{n} {S["photos"]}</span><span class="v">{_fmt(q)} <small>+ {S["vat"]}</small></span>'
                         f'<span class="u">{_fmt(q // n)} {S["per"]} · {_fmt(round(q * 1.12))} {S["withvat"]}</span></div>')
        return (f'<div class="prices rv">{"".join(cards)}</div><p class="inc">{S["inc"]} '
                + ", ".join(x[0].lower() + x[1:] if k else x for k, x in enumerate(inc_list)) + ".</p>")
    if t == "links":
        return '<ul class="glinks">' + "".join(_gcard(gidx[p], IMGS, ALT, "350px") for p in b[1] if p in gidx) + "</ul>"
    raise ValueError(t)


def _gcard(g, IMGS, ALT, sizes):
    return (f'<li><a href="{g["path"]}">{_imgtag(IMGS, ALT, g["card"] if g.get("card") else g["hero"], f"(max-width:640px) 100vw, {sizes}")}'
            f'<span class="k">{esc(g["kicker"])}</span><span class="t">{esc(g["h1"])}</span></a></li>')


def _words(G):
    txt = G["lead"] + " " + " ".join(strip(str(b[1])) if not isinstance(b[1], list) else " ".join(strip(str(x)) for x in b[1])
                                     for s in G["sections"] for b in s["blocks"] if len(b) > 1)
    txt += " ".join(q + " " + a for q, a in G.get("faq", []))
    return len(txt.split())


def render_one(G, IMGS, ALT, gidx, ROOT, today):
    url = BASE + G["path"]
    S = L(G)
    en = S["html"] == "en"
    secs = list(G["sections"])
    if G.get("faq"):
        secs.append({"id": "faq" if en else "preguntas", "h": S["faq"], "faq": True, "blocks": []})
    toc = "".join(f'<li><a href="#{s["id"]}"><span class="n">{k:02d}</span><span class="t">{esc(s.get("toc", strip(s["h"])))}</span></a></li>'
                  for k, s in enumerate(secs, 1))
    body = []
    for k, s in enumerate(secs, 1):
        inner = "".join(_block(b, IMGS, ALT, G, gidx) for b in s["blocks"])
        if s.get("faq"):
            inner = '<div class="faq">' + "".join(
                f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in G["faq"]) + "</div>"
        body.append(f'<section id="{s["id"]}" aria-labelledby="h-{s["id"]}"><h2 id="h-{s["id"]}"><span class="n">{k:02d}</span>{s["h"]}</h2>{inner}</section>')
    mins = max(3, round(_words(G) / 210))
    is_art = G["kind"] == "article"
    parent = G.get("parent")  # (name, path) for nested service pages
    crumbs = [S["home"]] + ([parent] if parent else []) + ([S["arts"]] if is_art else []) + [(G["h1"], G["path"])]
    crumbs = [c for k, c in enumerate(crumbs) if c[1] not in [x[1] for x in crumbs[:k]]]
    crumbs_html = '<span>/</span>'.join(f'<a href="{p}">{esc(n)}</a>' if i < len(crumbs) - 1 else f'<a href="{p}" aria-current="page">{esc(n)}</a>'
                                         for i, (n, p) in enumerate(crumbs))
    hero_img = BASE + _img(IMGS, G["hero"])
    author = {"@type": "Person", "@id": BASE + "/#sebastian", "name": "Sebastián Bregni", "jobTitle": S["job"],
              "url": BASE + "/", "sameAs": ["https://www.instagram.com/sebasbregni_photography/"]}
    graph = []
    imgs_used = [G["hero"]] + [b[1] for s in G["sections"] for b in s["blocks"] if b[0] in ("img", "pair")] + \
                [b[2] for s in G["sections"] for b in s["blocks"] if b[0] == "pair"]
    seen = []
    [seen.append(i) for i in imgs_used if i not in seen]
    images = [(_img(IMGS, i), ALT.get(i, "")) for i in seen]
    image_ld = [{"@type": "ImageObject", "contentUrl": BASE + u, "description": a, "creator": {"@id": BASE + "/#sebastian"},
                 "creditText": "Sebas Bregni Photography", "copyrightNotice": "© Sebas Bregni Photography"} for u, a in images]
    if is_art:
        graph.append({"@type": "Article", "@id": url + "#article", "headline": G["h1"], "description": G["desc"],
                      "inLanguage": S["html"], "mainEntityOfPage": url, "datePublished": G["date"], "dateModified": G.get("updated", G["date"]),
                      "author": author, "publisher": {"@id": BASE + "/#studio"}, "image": image_ld, "wordCount": _words(G),
                      "about": G.get("about", []), "isPartOf": {"@id": BASE + "/#website"}})
    else:
        svc = {"@type": "Service", "@id": url + "#service", "name": G["h1"], "serviceType": G.get("serviceType", G["h1"]),
               "description": G["desc"], "url": url, "provider": {"@id": BASE + "/#studio"},
               "areaServed": {"@type": "Country", "name": "Guatemala"}, "image": [BASE + u for u, _ in images]}
        if G.get("offers"):
            svc["offers"] = {"@type": "AggregateOffer", "priceCurrency": "GTQ", "lowPrice": PACKS[0][1], "highPrice": PACKS[-1][1],
                             "offerCount": len(PACKS)}
            svc["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": S["pack"], "itemListElement": [
                {"@type": "Offer", "name": S["packn"].format(n=n), "price": q, "priceCurrency": "GTQ",
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": q, "priceCurrency": "GTQ", "valueAddedTaxIncluded": False},
                 "itemOffered": {"@type": "Service", "name": S["packn"].format(n=n), "description": ", ".join(S["includes"] or INCLUDES)}}
                for n, q in PACKS]}
        graph.append(svc)
        graph.append({"@type": "WebPage", "@id": url, "url": url, "name": G["title"], "description": G["desc"], "inLanguage": S["html"],
                      "isPartOf": {"@id": BASE + "/#website"}, "mainEntity": {"@id": url + "#service"},
                      "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": hero_img}, "dateModified": G.get("updated", G["date"]),
                      "hasPart": image_ld})
    for s_ in G["sections"]:
        for b in s_["blocks"]:
            if b[0] == "video" and b[1] in VIDS:
                v = VIDS[b[1]]
                graph.append({"@type": "VideoObject", "@id": url + "#" + b[1], "name": strip(b[2]) if len(b) > 2 else b[1],
                              "description": strip(b[2]) if len(b) > 2 else G["desc"], "thumbnailUrl": BASE + f"/videos/{b[1]}-poster.jpg",
                              "contentUrl": BASE + f"/videos/{b[1]}-{v['sizes'][-1]}.mp4", "uploadDate": G["date"],
                              "duration": f"PT{int(v['duration'])}S", "inLanguage": S["html"], "creator": {"@id": BASE + "/#sebastian"}})
    if G.get("faq"):
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in G["faq"]]})
    graph.append({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n if i > 1 else "Sebas Bregni Photography", "item": BASE + p}
        for i, (n, p) in enumerate(crumbs, 1)]})
    ld = {"@context": "https://schema.org", "@graph": graph}
    related = "".join(_gcard(gidx[p], IMGS, ALT, "300px") for p in G.get("related", []) if p in gidx)
    cats = "".join(f'<li><a href="{p}">{esc(n)}</a></li>' for n, p in G.get("cats", []))
    end_t, end_p = G.get("end", S["end"])
    meta_kind = S["article"] if is_art else S["service"]
    alts = ""
    if G.get("alt"):
        es_p, en_p = (G["alt"], G["path"]) if en else (G["path"], G["alt"])
        alts = (f'<link rel="alternate" hreflang="es" href="{BASE}{es_p}">\n<link rel="alternate" hreflang="en" href="{BASE}{en_p}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{BASE}{es_p}">\n')
    doc = f"""<!DOCTYPE html>
<html lang="{S['html']}" class="no-js">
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
<title>{esc(G['title'])}</title>
<meta name="description" content="{esc(G['desc'])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
{alts}<meta property="og:type" content="{'article' if is_art else 'website'}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(G['title'])}">
<meta property="og:description" content="{esc(G['desc'])}">
<meta property="og:image" content="{hero_img}">
<meta property="og:image:alt" content="{esc(ALT.get(G['hero'], ''))}">
<meta property="og:locale" content="{S['locale']}">
<meta property="og:site_name" content="Sebas Bregni Photography">
{f'<meta property="article:published_time" content="{G["date"]}"><meta property="article:modified_time" content="{G.get("updated", G["date"])}">' if is_art else ''}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#050505">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" as="image" href="{_img(IMGS, G['hero'], 800)}" media="(max-width:800px)">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Manrope:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#contenido">{S['skip']}</a>
<div class="wrap">
<header class="top"><a class="brand" href="{S['home'][1]}">Sebas Bregni</a>
<nav class="nav" aria-label="{S['navlbl']}"><a href="/#work">{S['nav'][0]}</a><a href="/#about">{S['nav'][1]}</a><a href="{'/en/' if en else '/articulos/'}">{'Services' if en else S['nav'][2]}</a><a href="/#contact">{S['nav'][3]}</a></nav></header>
<nav class="crumbs" aria-label="{S['route']}">{crumbs_html}</nav>
<main id="contenido">
<div class="head"><div class="hero"><span class="kicker">{esc(G['kicker'])}</span><h1>{esc(G['h1'])}</h1><p class="lead">{G['lead']}</p>
<div class="meta"><span>{meta_kind} · {S['by']}</span><span>{mins} {S['mins']}</span><span>{S['updated']} <time datetime="{G.get('updated', G['date'])}">{_date(G.get('updated', G['date']), S['html'])}</time></span></div>
<div class="hero-cta"><a class="btn" href="/#contact" data-cta="hero">{esc(G.get('hero_btn', S['quote']))}</a><a class="btn ghost" href="#{secs[0]['id']}">{S['start']}</a></div></div>
<figure class="cover">{_imgtag(IMGS, ALT, G['hero'], "(max-width:1000px) 100vw, 45vw", lazy=False, prio=True)}<figcaption>{esc(ALT.get(G['hero'], ''))}</figcaption></figure></div>
<div class="layout">
<aside class="toc" aria-label="{S['tocof_a'] if is_art else S['tocof_s']}">
<button class="toc-bar" type="button" aria-expanded="false" aria-controls="toc-list" data-first="{esc(strip(secs[0]['h']))}"><span class="lbl">{S['toc']}</span><span class="cur">{esc(strip(secs[0]['h']))}</span><span class="pct" aria-hidden="true">0%</span><span class="chev" aria-hidden="true"></span><span class="toc-line" aria-hidden="true"></span></button>
<ol class="toc-list" id="toc-list">{toc}</ol>
<div class="toc-aside-cta">{esc(G.get('aside', S['aside']))}<br><a href="/#contact" data-cta="aside">{S['aside_btn']}</a></div>
</aside>
<article>{''.join(body)}</article>
</div>
{f'<section class="more"><h2>{S['more']}</h2><ul class="glinks">{related}</ul></section>' if related else ''}
<section class="end rv"><span class="kicker">Light, built for brands.</span><h2>{end_t}</h2><p>{end_p}</p>
<div class="row"><a class="btn" href="/#contact" data-cta="end">{S['quote']}</a><a class="btn ghost" href="/#work">{S['gallery']}</a></div></section>
{f'<section class="more"><h2>{S['cats']}</h2><ul class="glinks" style="display:flex;flex-wrap:wrap;gap:12px 28px">{cats}</ul></section>' if cats else ''}
</main>
<footer>Sebas Bregni Photography · Guatemala · <a href="https://www.instagram.com/sebasbregni_photography/" rel="noopener">Instagram</a> · {'<a href="/en/">English</a> · ' if not en and '/en/' in gidx else ''}<a href="/articulos/">{'Artículos (ES)' if en else 'Artículos'}</a></footer>
</div>
<a class="btn fab" href="/#contact" data-cta="fab">{S['fab']}</a>
<script>{JS}</script>
</body>
</html>
"""
    d = os.path.join(ROOT, G["path"].strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(doc)
    return url, images


def render_guides(GUIDES, ROOT, IMGS, ALT, today):
    gidx = {g["path"]: g for g in GUIDES}
    for g in GUIDES:
        if g.get("alt") in gidx and not gidx[g["alt"]].get("alt"):
            gidx[g["alt"]]["alt"] = g["path"]
    for g in GUIDES:
        for i in [g["hero"]] + [x for s in g["sections"] for b in s["blocks"] if b[0] in ("img", "pair") for x in b[1:3] if x in IMGS]:
            assert i in IMGS, (g["path"], i)
            assert ALT.get(i), ("missing alt", i)
        for s in g["sections"]:
            for b in s["blocks"]:
                if b[0] == "video":
                    assert b[1] in VIDS, ("unknown film", g["path"], b[1])
                if b[0] == "links":
                    for p in b[1]:
                        assert p in gidx, ("unknown link", p)
    out = []
    for g in GUIDES:
        url, images = render_one(g, IMGS, ALT, gidx, ROOT, today)
        out.append((url, images, g.get("priority", "0.8")))
    return out


def guide_cards(GUIDES, IMGS, ALT):
    """Cards and ItemList entries for /articulos/."""
    cards, items = [], []
    for k, g in enumerate([g for g in GUIDES if g.get("lang", "es") == "es"], 1):
        i = g.get("card") or g["hero"]
        cards.append(f'<li><a href="{g["path"]}">{_imgtag(IMGS, ALT, i, "(max-width:700px) 100vw, 33vw")}'
                     f'<h2>{esc(g["h1"])}</h2><p>{esc(strip(g["lead"]))}</p><span class="go" aria-hidden="true">'
                     f'{"Leer el artículo" if g["kind"] == "article" else "Ver la página"}</span></a></li>')
        items.append({"@type": "ListItem", "position": k, "url": BASE + g["path"], "name": g["h1"]})
    return "".join(cards), items


# --- Category pages (seo_build.page) -------------------------------------------------------
# The 9 portfolio categories keep their gallery on top and get the same long-form body as the
# guides below it: reading index with progress, sections, quotes, CTAs and FAQ.
CAT_CSS = """
.hero.cat{padding:20px 0 48px}
.hero.cat .hero-cta{flex-wrap:wrap}
.gal h2{font-family:var(--serif);font-weight:400;font-size:clamp(28px,3vw,36px);margin:64px 0 22px}
.gal h2:first-child{margin-top:8px}
.grid{columns:3 300px;column-gap:16px}
.grid figure{break-inside:avoid;margin:0 0 16px}
.grid img,.grid video{display:block;width:100%;height:auto;background:var(--surf)}
.grid figcaption{font-size:13px;color:var(--mute);padding:8px 0 4px}
.guide-start{margin-top:88px;padding-top:36px;border-top:1px solid var(--line)}
.guide-start .kicker{display:block}
.guide-start h2{font-family:var(--serif);font-weight:400;font-size:clamp(34px,4.4vw,58px);line-height:1;margin-top:14px;max-width:20ch}
.more ul.cats{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:12px 28px}
.more ul.cats a{text-decoration:none;color:var(--mute)}.more ul.cats a:hover{color:var(--ink)}
"""


def render_long(X, IMGS, ALT, gidx, is_art=False):
    """Index + article for a category page. Returns (html, faq_ld or None)."""
    secs = list(X["sections"])
    if X.get("faq"):
        secs.append({"id": "preguntas", "h": "Preguntas frecuentes", "faq": True, "blocks": []})
    toc = "".join(f'<li><a href="#{s["id"]}"><span class="n">{k:02d}</span><span class="t">{esc(s.get("toc", strip(s["h"])))}</span></a></li>'
                  for k, s in enumerate(secs, 1))
    body = []
    for k, s in enumerate(secs, 1):
        inner = "".join(_block(b, IMGS, ALT, X, gidx) for b in s["blocks"])
        if s.get("faq"):
            inner = '<div class="faq">' + "".join(
                f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in X["faq"]) + "</div>"
        body.append(f'<section id="{s["id"]}" aria-labelledby="h-{s["id"]}"><h2 id="h-{s["id"]}"><span class="n">{k:02d}</span>{s["h"]}</h2>{inner}</section>')
    first = esc(strip(secs[0]["h"]))
    out = (f'<div class="layout"><aside class="toc" aria-label="Índice de la guía">'
           f'<button class="toc-bar" type="button" aria-expanded="false" aria-controls="toc-list" data-first="{first}"><span class="lbl">Índice</span>'
           f'<span class="cur">{first}</span><span class="pct" aria-hidden="true">0%</span><span class="chev" aria-hidden="true"></span><span class="toc-line" aria-hidden="true"></span></button>'
           f'<ol class="toc-list" id="toc-list">{toc}</ol>'
           f'<div class="toc-aside-cta">{esc(X.get("aside", "Fotografía de producto en estudio desde Q900 + IVA."))}<br><a href="/#contact" data-cta="aside">Cotizar</a></div>'
           f'</aside><article>{"".join(body)}</article></div>')
    faq = None
    if X.get("faq"):
        faq = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in X["faq"]]
    return out, faq


def words_of(X):
    return _words(dict(X, lead=X.get("lead", "")))
