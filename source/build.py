#!/usr/bin/env python3
"""Builds the static INDPNS corporate site into ../site. Run: python3 build.py"""
import hashlib, html, json, shutil, pathlib
from art import *
from products import PR, BY, STATUS, same

ROOT = pathlib.Path(__file__).parent
OUT = ROOT.parent / "site"
BASE = "https://indpns.com"
EN, FR, ES = {}, {}, {}

def key(t):
    k = "k" + hashlib.md5("|".join(t).encode()).hexdigest()[:9]
    EN[k], FR[k], ES[k] = t
    return k
def e(s): return html.escape(s, quote=True)
def el(tag, t, attrs=""): return f'<{tag} data-i18n="{key(t)}"{" " + attrs if attrs else ""}>{e(t[0])}</{tag}>'
def T(t): return el("span", t)
def at(name, t): return f'{name}="{e(t[0])}" data-i18n-{name}="{key(t)}"'
def H(tag, a, b=None, attrs=""):
    """Heading whose second half is greyed out."""
    return f'<{tag}{" " + attrs if attrs else ""}>{T(a)}' + (f' <span class="dim" data-i18n="{key(b)}">{e(b[0])}</span>' if b else "") + f"</{tag}>"

_n = [0]
def iso(kind, accent=None):
    _n[0] += 1
    colors = {"forge": ORANGE, "market": GREEN, "studio": INDIGO, "cloud": SKY, "pay": PINK}
    return slab(kind, accent or colors[kind], str(_n[0]))
def mark(p, cls="pm"):
    return f'<span class="{cls} c-{p["slug"]}">{icon(p["icon"])}</span>'
def status(p):
    return el("span", STATUS[p["status"]], f'class="status s-{p["status"]}"')

# ---------- shared strings ----------
TOUCH = ("Get in touch", "Nous contacter", "Contactar")
VISIT = lambda p: (f"Visit {p['host']}", f"Visiter {p['host']}", f"Visitar {p['host']}")
HOME = ("Home", "Accueil", "Inicio")
PLAT = ("Platforms", "Plateformes", "Plataformas")
LABEL = dict(products=PLAT, about=("About", "À propos", "Nosotros"), contact=("Contact", "Contact", "Contacto"),
 privacy=("Privacy Policy", "Politique de confidentialité", "Política de privacidad"),
 legal=("Legal Notice", "Mentions légales", "Aviso legal"), terms=("Terms of Use", "Conditions d’utilisation", "Condiciones de uso"))
TAGLINE = ("INDPNS is a technology company building connected platforms to create, sell, host and get paid online.",
 "INDPNS est une entreprise technologique qui crée des plateformes connectées pour créer, vendre, héberger et être payé en ligne.",
 "INDPNS es una empresa tecnológica que crea plataformas conectadas para crear, vender, alojar y cobrar en línea.")

def logo(cls="logo", h=None):
    return f'<a class="{cls}" href="/" aria-label="INDPNS"><img src="/assets/brand/indpns-logo.svg" alt="INDPNS" width="136" height="38"></a>'

def langs(cls="lang"):
    b = "".join(f'<button type="button" data-lang="{c}" aria-pressed="{"true" if c == "en" else "false"}" aria-label="{n}" lang="{c}">{c.upper()}</button>' for c, n in (("en", "English"), ("fr", "Français"), ("es", "Español")))
    return f'<div class="{cls}" role="group" aria-label="Language / Langue / Idioma">{b}</div>'

def header(cur):
    subs = "".join(f'<li><a href="/products/{p["slug"]}">{mark(p)}<span>{p["name"]}<small data-i18n="{key(p["tag"])}">{e(p["tag"][0])}</small></span></a></li>' for p in PR)
    def nl(slug):
        cp = ' aria-current="page"' if cur == slug else ""
        return el("a", LABEL[slug], f'class="nl" href="/{slug}"{cp}')
    tog = ("Show platforms list", "Afficher la liste des plateformes", "Mostrar lista de plataformas")
    nav = (f'<ul class="nav-links" {at("aria-label", ("Main navigation", "Navigation principale", "Navegación principal"))}>'
           f'<li class="has-sub">{nl("products")}<button type="button" class="sub-toggle" aria-expanded="false" aria-controls="sub" {at("aria-label", tog)}></button><ul class="dropdown" id="sub">{subs}</ul></li>'
           f'<li>{nl("about")}</li><li>{nl("contact")}</li></ul>')
    dd = "".join(f'<a class="big c-{p["slug"]}" href="/products/{p["slug"]}"><i class="dot"></i>{p["name"]}</a>' for p in PR)
    drawer = (f'<div class="drawer" id="drawer"><h2 data-i18n="{key(PLAT)}">Platforms</h2>{dd}'
              f'<h2 data-i18n="{key(("Company", "Entreprise", "Empresa"))}">Company</h2>'
              f'{el("a", LABEL["about"], "class=\"big\" href=\"/about\"")}{el("a", LABEL["contact"], "class=\"big\" href=\"/contact\"")}'
              f'<h2 data-i18n="{key(("Language", "Langue", "Idioma"))}">Language</h2>{langs()}</div>')
    return f'''<a class="skip" href="#main" data-i18n="{key(("Skip to content", "Aller au contenu", "Ir al contenido"))}">Skip to content</a>
<header class="header"><div class="wrap bar">{logo()}{nav}{langs("lang lang-d")}
{el("a", ("Get in touch", "Contact", "Contacto"), 'class="btn btn-primary" href="/contact"')}
<button type="button" class="burger" aria-expanded="false" aria-controls="drawer" {at("aria-label", ("Menu", "Menu", "Menú"))}><i></i><i></i></button>
</div></header>
{drawer}'''

def footer():
    def col(title, items):
        return "<div>" + el("h2", title) + "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul></div>"
    plats = [f'<a href="/products/{p["slug"]}">{p["name"]}</a>' for p in PR]
    sites = [f'<a href="{p["url"]}" rel="noopener" target="_blank">{p["host"]}</a>' for p in PR]
    comp = [el("a", LABEL[s], f'href="/{s}"') for s in ("about", "contact")] + ['<a hidden data-email="show">Email</a>', '<a hidden data-whatsapp rel="noopener" target="_blank">WhatsApp</a>']
    leg = [el("a", LABEL[s], f'href="/{s}"') for s in ("privacy", "legal", "terms")]
    social = "".join(f'<a hidden data-social="{k}" rel="noopener" target="_blank" aria-label="{n}">{ab}</a>' for k, n, ab in (("x", "X", "X"), ("linkedin", "LinkedIn", "in"), ("github", "GitHub", "GH"), ("facebook", "Facebook", "f")))
    return f'''<footer class="footer"><div class="wrap"><div class="f-top">{logo("logo")}<div class="social" data-social-group hidden>{social}</div></div>
{el("p", TAGLINE, 'class="f-note"')}
<div class="f-cols">{col(PLAT, plats)}{col(("Company", "Entreprise", "Empresa"), comp)}{col(("Legal", "Informations légales", "Legal"), leg)}{col(("Our websites", "Nos sites", "Nuestros sitios"), sites)}</div>
<div class="legal-line"><span>© <span data-year>2026</span> INDPNS</span><a href="https://indpns.com/">indpns.com</a></div></div></footer>'''

def closer(title=("Let’s build what comes next.", "Construisons la suite.", "Construyamos lo que viene."),
           text=("Talk to the INDPNS team about any of our platforms, or start a custom project with Studio.",
                 "Parlez à l’équipe INDPNS de l’une de nos plateformes, ou lancez un projet sur mesure avec Studio.",
                 "Hable con el equipo de INDPNS sobre cualquiera de nuestras plataformas, o inicie un proyecto a medida con Studio.")):
    return f'''<section class="closer"><div class="wrap"><div class="card-cta"><div>
<img class="logo-s" src="/assets/brand/indpns-logo.svg" alt="INDPNS" width="120" height="34">{el("h2", title)}{el("p", text, 'class="lead"')}
<div class="actions">{el("a", TOUCH, 'class="btn btn-primary" href="/contact"')}{el("a", PLAT, 'class="btn btn-line" href="/products"')}</div></div>
<div class="visual">{iso("studio", PINK)}</div></div></div></section>'''

def page_hero(h1, lead, crumbs, extra=""):
    lis = "<li>" + el("a", HOME, 'href="/"') + "</li>"
    for label, url in crumbs:
        lis += "<li>" + (el("a", label, f'href="{url}"') if url else el("span", label, 'aria-current="page"')) + "</li>"
    return f'<section class="page-hero"><div class="wrap"><nav {at("aria-label", ("Breadcrumb", "Fil d’Ariane", "Ruta de navegación"))}><ol class="crumbs">{lis}</ol></nav>{el("h1", h1)}{el("p", lead, "class=\"lead\"")}{extra}</div></section>'

PAGES = []
def write(path, title, desc, body, cur="", scripts=(), ld=(), noindex=False):
    url = BASE + ("/" if path == "index" else "/" + path)
    full = tuple((x + " | INDPNS") if path != "index" else x for x in title)
    lds = "".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in ld)
    js = "".join(f'<script src="/assets/js/{n}.js" defer></script>' for n in ("config", "translations", "main", "navigation", "interactions", *scripts))
    robots = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{el("title", full)}
<meta name="description" {at("content", desc)}>
{robots}
<meta name="theme-color" content="#FBFBFE">
<meta property="og:type" content="website"><meta property="og:site_name" content="INDPNS">
<meta property="og:title" content="{e(full[0])}"><meta property="og:description" content="{e(desc[0])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/images/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(full[0])}">
<meta name="twitter:description" content="{e(desc[0])}"><meta name="twitter:image" content="{BASE}/assets/images/og.png">
<link rel="icon" href="/assets/icons/favicon.svg" type="image/svg+xml"><link rel="icon" href="/assets/icons/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/dmsans.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/assets/css/main.css">
<link rel="stylesheet" href="/assets/css/responsive.css">
<link rel="stylesheet" href="/assets/css/animations.css">
{lds}{js}
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    f = OUT / (path + ".html"); f.parent.mkdir(parents=True, exist_ok=True); f.write_text(doc, encoding="utf-8")
    if not noindex: PAGES.append(url)

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement":
            [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate([("Home", "/")] + items)]}

def qa(i, q, a):
    return f'<div class="qa"><h3><button type="button" data-acc aria-expanded="true" aria-controls="{i}">{T(q)}</button></h3><div class="panel" id="{i}">{el("p", a)}</div></div>'
def ticks(items, cls="ticks"): return f'<ul class="{cls}">' + "".join(el("li", x) for x in items) + "</ul>"
def tags(items): return '<ul class="tags">' + "".join(el("li", x) for x in items) + "</ul>"

if OUT.exists(): shutil.rmtree(OUT)
exec((ROOT / "pages.py").read_text(encoding="utf-8"))
exec((ROOT / "legal_pages.py").read_text(encoding="utf-8"))

shutil.copytree(ROOT / "static" / "assets", OUT / "assets", dirs_exist_ok=True)
runtime = (OUT / "assets/js/i18n-runtime.js").read_text(encoding="utf-8"); (OUT / "assets/js/i18n-runtime.js").unlink()
(OUT / "assets/js/translations.js").write_text("window.I18N=" + json.dumps({"en": EN, "fr": FR, "es": ES}, ensure_ascii=False, separators=(",", ":")) + ";\n" + runtime, encoding="utf-8")
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in PAGES) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
(OUT / "_headers").write_text("""/*
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self' https://forge.indpns.com; form-action 'self'; base-uri 'self'; frame-ancestors 'none'; object-src 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Strict-Transport-Security: max-age=31536000

/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/assets/brand/*
  Cache-Control: public, max-age=86400

/assets/images/*
  Cache-Control: public, max-age=86400
""")
(OUT / "_redirects").write_text("/platforms /products 301\n/platforms/* /products/:splat 301\n/quote /contact 301\n")
(OUT / "assets/js/config.js").write_text((ROOT / "static/assets/js/config.js").read_text(encoding="utf-8"), encoding="utf-8")
print(len(PAGES), "indexable pages,", len(EN), "strings")
