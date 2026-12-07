# Page content. Executed by build.py. Every text is a tuple (English, French, Spanish).
ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "INDPNS", "url": BASE + "/", "logo": BASE + "/assets/brand/indpns-logo.png",
       "description": TAGLINE[0], "subOrganization": [{"@type": "Organization", "name": p["name"], "url": p["url"]} for p in PR]}

# ================= HOME =================

def prow(p, i, tag="h3"):
    soon = (el("h4", ("In preparation", "En préparation", "En preparación")) + ticks(p["soon"], "ticks soon")) if p["soon"] else ""
    return f'''<article class="rowp c-{p["slug"]}{" flip" if i % 2 else ""}" id="{p["slug"]}"><div class="art">{iso(p["kind"])}</div><div>{status(p)}
<p class="eyebrow">{p["pre"]}</p><{tag} class="rn">{p["short"]}</{tag}>{el("p", p["tag"], 'class="lead"')}{el("p", p["desc"])}
{el("h4", ("Available now", "Disponible", "Disponible"))}{ticks(p["live"])}{soon}
<div class="actions"><a class="btn btn-primary" href="/products/{p["slug"]}">{T(("Learn more", "En savoir plus", "Saber más"))}</a>{el("a", VISIT(p), f'class="btn btn-line" href="{p["url"]}" rel="noopener" target="_blank"')}</div></div></article>'''

steps_data = [("forge", ("Create", "Créer", "Crear"), ("Start with an idea. Build it with the Mindus Forge AI assistant, or have Studio INDPNS engineer it for you.", "Partez d’une idée. Construisez-la avec l’assistant IA de Mindus Forge, ou confiez-la à Studio INDPNS.", "Parta de una idea. Constrúyala con el asistente de IA de Mindus Forge o encárguela a Studio INDPNS.")),
 ("market", ("Sell", "Vendre", "Vender"), ("List your digital products and software on INDPNS Market and follow sales, revenue and payouts.", "Publiez vos produits numériques et logiciels sur INDPNS Market et suivez ventes, revenus et reversements.", "Publique sus productos digitales y software en INDPNS Market y siga ventas, ingresos y pagos.")),
 ("cloud", ("Host", "Héberger", "Alojar"), ("Organise projects and resources in INDPNS Cloud, whose services are added step by step.", "Organisez projets et ressources dans INDPNS Cloud, dont les services arrivent étape par étape.", "Organice proyectos y recursos en INDPNS Cloud, cuyos servicios se añaden paso a paso.")),
 ("pay", ("Get paid", "Être payé", "Cobrar"), ("Take payments with INDPNS Pay, starting in the sandbox with a first test payment.", "Encaissez avec INDPNS Pay, en commençant dans la sandbox par un premier paiement de test.", "Cobre con INDPNS Pay, empezando en la sandbox con un primer pago de prueba."))]
steps = "".join(f'<li class="c-{sl}"><span class="n">{i + 1}</span>{el("h3", a)}{el("p", b)}</li>' for i, (sl, a, b) in enumerate(steps_data))
facts = "".join(f'<li><b>{n}</b>{el("span", t)}</li>' for n, t in (("5", ("platforms", "plateformes", "plateformas")), ("3", ("languages: English, French, Spanish", "langues : français, anglais, espagnol", "idiomas: español, inglés, francés")), ("1", ("connected ecosystem", "écosystème connecté", "ecosistema conectado"))))
def qa2(i, q, a, open_=False):
    return f'<div class="qa"><h3><button type="button" data-acc{" data-open" if open_ else ""} aria-expanded="false" aria-controls="{i}">{T(q)}</button></h3><div class="panel" id="{i}">{el("p", a)}</div></div>'
faq = (qa2("q1", ("What is INDPNS?", "Qu’est-ce qu’INDPNS ?", "¿Qué es INDPNS?"), TAGLINE, True)
 + qa2("q2", ("Are all the platforms available today?", "Toutes les plateformes sont-elles disponibles aujourd’hui ?", "¿Están todas las plataformas disponibles hoy?"), ("Each product shows its real stage: Studio and Market are online, Pay has an open sandbox, Cloud is an early version and Forge is in active development. The product websites are the reference.", "Chaque produit indique son stade réel : Studio et Market sont en ligne, Pay a une sandbox ouverte, Cloud est une première version et Forge est en développement actif. Les sites des produits font foi.", "Cada producto muestra su etapa real: Studio y Market están en línea, Pay tiene una sandbox abierta, Cloud es una versión inicial y Forge está en desarrollo activo. Los sitios de los productos son la referencia."))
 + qa2("q3", ("Can I use one platform without the others?", "Puis-je utiliser une plateforme sans les autres ?", "¿Puedo usar una plataforma sin las demás?"), ("Yes. Every platform stands on its own and is designed to fit with the others when you need more.", "Oui. Chaque plateforme fonctionne seule et s’emboîte avec les autres quand vous avez besoin de plus.", "Sí. Cada plataforma funciona por sí sola y encaja con las demás cuando necesita más."))
 + qa2("q4", ("How do I start a custom project?", "Comment lancer un projet sur mesure ?", "¿Cómo empiezo un proyecto a medida?"), ("Send a message through the contact page. We reply with questions or a written proposal before any work starts.", "Envoyez un message depuis la page contact. Nous répondons par des questions ou une proposition écrite avant tout travail.", "Envíe un mensaje desde la página de contacto. Respondemos con preguntas o una propuesta escrita antes de empezar.")))

pill = f'<a class="pill" href="/products/forge"><span class="ink" data-i18n="{key(("Meet Mindus Forge, our AI software builder", "Découvrez Mindus Forge, notre créateur de logiciels IA", "Conozca Mindus Forge, nuestro creador de software con IA"))}">Meet Mindus Forge, our AI software builder</span>{T(("Learn more", "En savoir plus", "Saber más"))}</a>'
partners = "".join(f'<li><a href="/products/{p["slug"]}" class="c-{p["slug"]}">{mark(p)}<span>{p["short"]}</span></a></li>' for p in PR)

tabs = "".join(f'<button type="button" class="tab c-{p["slug"]}" role="tab" id="tab-{p["slug"]}" data-slug="{p["slug"]}" aria-controls="panel-{p["slug"]}" aria-selected="false" {at("aria-label", (p["name"],) * 3)}><span>{icon(p["icon"])}</span></button>' for p in PR)
panels = "".join(f'''<div class="tabpanel" role="tabpanel" id="panel-{p["slug"]}" aria-labelledby="tab-{p["slug"]}" tabindex="0"><div>{status(p)}<br><br>{el("h2", p["hl"])}{el("p", p["hp"], 'class="lead"')}
<a class="more" href="/products/{p["slug"]}"><span data-i18n="{key((f"Learn more about {p['short']}", f"En savoir plus sur {p['short']}", f"Saber más sobre {p['short']}"))}">Learn more about {p["short"]}</span></a></div><div>{iso(p["kind"])}</div></div>''' for p in PR)

cards = "".join(f'''<article class="pcard c-{p["slug"]}"><div class="art">{iso(p["kind"])}</div><div class="txt"><p class="eyebrow">{p["pre"]}</p><h3>{p["short"]}</h3><div class="st">{status(p)}</div>{el("p", p["tag"])}<a class="more" href="/products/{p["slug"]}">{T(("Learn more", "En savoir plus", "Saber más"))}</a></div></article>''' for p in PR)

principles = [
 (("Be <b>easy</b> to start with, <b>solid</b> when you grow", "Être <b>simple</b> à prendre en main, <b>solide</b> quand vous grandissez", "Ser <b>fácil</b> de empezar y <b>sólido</b> al crecer")),
 (("Say <b>plainly</b> what is live and what is coming", "Dire <b>clairement</b> ce qui est en ligne et ce qui arrive", "Decir <b>claramente</b> qué está activo y qué viene")),
 (("Let every platform <b>stand on its own</b>", "Laisser chaque plateforme <b>exister seule</b>", "Dejar que cada plataforma <b>funcione por sí sola</b>")),
 (("Make them <b>fit together</b> when you need more", "Les faire <b>s’emboîter</b> quand il vous faut plus", "Hacer que <b>encajen entre sí</b> cuando necesite más")),
]
def rich(t):
    k = key(t)
    return f'<li data-i18n="{k}" data-html>{t[0]}</li>'
tint = "".join(rich(t) for t in principles)

body = f'''<section class="hero"><div class="wrap">{pill}
{el("h1", ("Everything digital business runs on.", "Tout ce dont une entreprise numérique a besoin.", "Todo lo que necesita un negocio digital."))}
<p class="lead">{T(("INDPNS is a technology company building", "INDPNS est une entreprise technologique qui crée", "INDPNS es una empresa tecnológica que crea"))} <b>{T(("five connected platforms", "cinq plateformes connectées", "cinco plataformas conectadas"))}</b> {T(("to create, sell, host and get paid online. From first idea to growing business.", "pour créer, vendre, héberger et être payé en ligne. De la première idée à l’entreprise qui grandit.", "para crear, vender, alojar y cobrar en línea. De la primera idea al negocio que crece."))}</p>
<form class="signup" action="/contact" method="get"><input type="email" name="email" autocomplete="email" {at("placeholder", ("Enter your email…", "Saisissez votre e-mail…", "Escriba su correo…"))} {at("aria-label", ("Your email", "Votre e-mail", "Su correo"))}>
{el("button", TOUCH, 'type="submit" class="btn btn-primary"')}</form>
<div class="partners"><ul {at("aria-label", ("The five INDPNS platforms", "Les cinq plateformes INDPNS", "Las cinco plataformas de INDPNS"))}>{partners}</ul></div></div></section>
<section class="tabs-sec"><div class="wrap"><div class="tablist" role="tablist" data-tabs {at("aria-label", ("INDPNS platforms", "Plateformes INDPNS", "Plataformas de INDPNS"))}>{tabs}</div>{panels}</div></section>
<section class="sec facts-sec"><div class="wrap"><ul class="facts">{facts}</ul></div></section>
<section class="sec"><div class="wrap">{H("h2", ("Platforms designed to help you build, sell and grow", "Des plateformes pensées pour créer, vendre et grandir", "Plataformas pensadas para crear, vender y crecer"), ("— whatever your stage", "— quel que soit votre stade", "— sea cual sea su etapa"), 'class="head"')}
{"".join(prow(p, i) for i, p in enumerate(PR))}</div></section>
<section class="sec steps-sec"><div class="wrap">{H("h2", ("From first idea to paid invoice", "De la première idée à la première vente", "De la primera idea al primer cobro"), ("— in four steps", "— en quatre étapes", "— en cuatro pasos"), 'class="head"')}<ol class="steps">{steps}</ol></div></section>
<section class="sec"><div class="wrap center"><div class="head center">{el("p", ("Technology is changing fast, and so should the tools behind a business. INDPNS is built around teams that would rather ship than wait.", "La technologie évolue vite, et les outils d’une entreprise doivent suivre. INDPNS s’adresse aux équipes qui préfèrent livrer plutôt qu’attendre.", "La tecnología cambia rápido y las herramientas de un negocio también deben hacerlo. INDPNS se dirige a equipos que prefieren entregar a esperar."), 'class="lead"')}
<h3>{T(("We’ve designed INDPNS to:", "Nous avons conçu INDPNS pour :", "Hemos diseñado INDPNS para:"))}</h3></div>
<ul class="tint">{tint}</ul><p class="sticky-note"><a class="more" href="/about">{T(("Read our story", "Lire notre histoire", "Leer nuestra historia"))}</a></p></div></section>
<section class="sec"><div class="wrap"><div class="faq">{H("h2", ("Questions, answered", "Vos questions, nos réponses", "Sus preguntas, respondidas"), None, 'class="head"')}{faq}</div></div></section>
{closer()}'''
write("index", ("INDPNS | Platforms to create, sell, host and get paid online", "INDPNS | Des plateformes pour créer, vendre, héberger et être payé en ligne", "INDPNS | Plataformas para crear, vender, alojar y cobrar en línea"),
 ("INDPNS builds five connected platforms: Mindus Forge, INDPNS Market, Studio INDPNS, INDPNS Cloud and INDPNS Pay.",
  "INDPNS crée cinq plateformes connectées : Mindus Forge, INDPNS Market, Studio INDPNS, INDPNS Cloud et INDPNS Pay.",
  "INDPNS crea cinco plataformas conectadas: Mindus Forge, INDPNS Market, Studio INDPNS, INDPNS Cloud e INDPNS Pay."), body,
 ld=[ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": "INDPNS", "url": BASE + "/"}])

# ================= PRODUCTS =================
def inner(slug, h1, lead, content, desc, ld=(), cta=True, cur=None, scripts=()):
    write(slug, LABEL[slug], desc, page_hero(h1, lead, [(LABEL[slug], None)]) + content + (closer() if cta else ""), cur=cur or slug, scripts=scripts, ld=[crumbs_ld([(LABEL[slug][0], "/" + slug)]), *ld])

rows = "".join(prow(p, i, "h2") for i, p in enumerate(PR))
inner("products", ("Five platforms. One ecosystem.", "Cinq plateformes. Un écosystème.", "Cinco plataformas. Un ecosistema."),
 ("Each INDPNS platform does one job and works on its own. Together they cover the road from an idea to a business that sells and gets paid.",
  "Chaque plateforme INDPNS remplit une mission et fonctionne seule. Ensemble, elles couvrent la route de l’idée à l’entreprise qui vend et encaisse.",
  "Cada plataforma de INDPNS cumple una misión y funciona por sí sola. Juntas cubren el camino de la idea al negocio que vende y cobra."),
 f'<section class="sec"><div class="wrap">{rows}<div class="note">{el("p", ("Each product shows its real stage. Features change; every product website is the reference for what is available today.", "Chaque produit indique son stade réel. Les fonctions évoluent : le site de chaque produit fait foi pour ce qui est disponible aujourd’hui.", "Cada producto muestra su etapa real. Las funciones cambian: el sitio de cada producto es la referencia de lo disponible hoy."))}</div></div></section>',
 ("Mindus Forge, INDPNS Market, Studio INDPNS, INDPNS Cloud and INDPNS Pay: the five platforms of the INDPNS ecosystem.",
  "Mindus Forge, INDPNS Market, Studio INDPNS, INDPNS Cloud et INDPNS Pay : les cinq plateformes de l’écosystème INDPNS.",
  "Mindus Forge, INDPNS Market, Studio INDPNS, INDPNS Cloud e INDPNS Pay: las cinco plataformas del ecosistema INDPNS."))

# ================= PRODUCT PAGES =================
for p in PR:
    shot = ""
    if p["shots"]:
        alt = (f"{p['name']} dashboard on desktop", f"Tableau de bord {p['name']} sur ordinateur", f"Panel de {p['name']} en ordenador")
        malt = (f"{p['name']} on mobile", f"{p['name']} sur mobile", f"{p['name']} en móvil")
        shot = f'''<section class="sec"><div class="wrap"><div class="shot"><div class="browser"><div class="dots"><i></i><i></i><i></i><span>{p["host"]}</span></div>
<img data-img="{p["shots"]}-desktop" src="/assets/images/products/{p["shots"]}-desktop-en.webp" width="1800" height="1125" loading="lazy" {at("alt", alt)}></div>
<div class="phone"><img data-img="{p["shots"]}-mobile" src="/assets/images/products/{p["shots"]}-mobile-en.webp" width="624" height="1350" loading="lazy" {at("alt", malt)}></div></div></div></section>'''
    soon = (el("h3", ("In preparation", "En préparation", "En preparación")) + ticks(p["soon"], "ticks soon")) if p["soon"] else ""
    others = "".join(f'<a href="/products/{o["slug"]}" class="c-{o["slug"]}">{mark(o)}<span>{o["name"]}</span><small data-i18n="{key(o["tag"])}">{e(o["tag"][0])}</small></a>' for o in PR if o is not p)
    hero = f'''<section class="page-hero c-{p["slug"]}"><div class="wrap"><nav {at("aria-label", ("Breadcrumb", "Fil d’Ariane", "Ruta de navegación"))}><ol class="crumbs"><li>{el("a", HOME, 'href="/"')}</li><li>{el("a", PLAT, 'href="/products"')}</li><li>{el("span", (p["name"],) * 3, 'aria-current="page"')}</li></ol></nav>
<div class="ph-split"><div>{status(p)}<br><br><h1>{p["name"]}</h1>{el("p", p["tag"], 'class="lead"')}{el("p", p["desc"])}
<div class="actions">{el("a", VISIT(p), f'class="btn btn-primary" href="{p["url"]}" rel="noopener" target="_blank"')}{el("a", TOUCH, f'class="btn btn-line" href="/contact?topic={p["slug"]}"')}</div></div><div>{iso(p["kind"])}</div></div></div></section>'''
    detail = f'''<section class="sec"><div class="wrap"><div class="split"><div>{el("h3", ("Available now", "Disponible", "Disponible"))}{ticks(p["live"])}</div><div>{soon}{el("h3", ("Expertise behind it", "Expertise mise en œuvre", "Experiencia aplicada"))}{tags(p["tech"])}</div></div></div></section>'''
    more = f'''<section class="sec"><div class="wrap">{H("h2", ("The rest of the ecosystem", "Le reste de l’écosystème", "El resto del ecosistema"))}<div class="mini mini4">{others}</div></div></section>'''
    write("products/" + p["slug"], (p["name"] + ": " + p["tag"][0], p["name"] + " : " + p["tag"][1], p["name"] + ": " + p["tag"][2]), p["desc"],
          hero + shot + detail + more + closer(), cur="products",
          ld=[crumbs_ld([("Platforms", "/products"), (p["name"], "/products/" + p["slug"])]), {"@context": "https://schema.org", "@type": "WebApplication" if p["slug"] != "studio" else "Service", "name": p["name"], "url": p["url"], "description": p["desc"][0], "provider": {"@type": "Organization", "name": "INDPNS", "url": BASE + "/"}}])

# ================= ABOUT =================
AB = [
 (("Our mission", "Notre mission", "Nuestra misión"), ("To give people and businesses useful, maintainable digital tools at a scope and cost that make sense for them.", "Offrir aux personnes et aux entreprises des outils numériques utiles et maintenables, à une échelle et un coût raisonnables.", "Dar a personas y empresas herramientas digitales útiles y mantenibles, con un alcance y un coste razonables.")),
 (("Our vision", "Notre vision", "Nuestra visión"), ("A connected set of platforms that helps anyone, anywhere, build and run a business online.", "Un ensemble de plateformes connectées qui aide chacun, partout, à créer et faire tourner une activité en ligne.", "Un conjunto de plataformas conectadas que ayude a cualquiera, en cualquier lugar, a crear y operar un negocio en línea.")),
 (("Simple first", "La simplicité d’abord", "Primero, lo simple"), ("We prefer simple architecture, readable code and decisions that can be explained, and add complexity only when the need is proven.", "Nous privilégions une architecture simple, un code lisible et des décisions explicables, et n’ajoutons de la complexité que si le besoin est prouvé.", "Preferimos arquitectura simple, código legible y decisiones explicables, y añadimos complejidad solo cuando la necesidad está probada.")),
 (("Honest about stage", "Franc sur le stade", "Honestos con la etapa"), ("Every product states whether it is online, in sandbox, an early version or in development. Nothing is presented as finished before it is.", "Chaque produit indique s’il est en ligne, en sandbox, en première version ou en développement. Rien n’est présenté comme fini avant de l’être.", "Cada producto indica si está en línea, en sandbox, en versión inicial o en desarrollo. Nada se presenta como terminado antes de serlo.")),
 (("AI with people in charge", "L’IA, avec l’humain aux commandes", "IA con las personas al mando"), ("We adopt new tools, including AI, where they improve a real task, and keep people responsible for important decisions.", "Nous adoptons les nouveaux outils, dont l’IA, quand ils améliorent une tâche réelle, et laissons aux personnes les décisions importantes.", "Adoptamos nuevas herramientas, incluida la IA, cuando mejoran una tarea real, y dejamos las decisiones importantes en manos de personas.")),
 (("Quality you can check", "Une qualité vérifiable", "Calidad verificable"), ("Responsive layouts, accessibility basics, input validation, secrets kept out of public code and testing before release.", "Affichage responsive, bases d’accessibilité, validation des saisies, secrets hors du code public et tests avant publication.", "Diseño adaptable, bases de accesibilidad, validación de datos, secretos fuera del código público y pruebas antes de publicar.")),
]
mini5 = "".join(f'<a href="/products/{o["slug"]}" class="c-{o["slug"]}">{mark(o)}<span>{o["name"]}</span><small data-i18n="{key(o["tag"])}">{e(o["tag"][0])}</small></a>' for o in PR)
inner("about", ("A technology company building in the open", "Une entreprise technologique qui construit à ciel ouvert", "Una empresa tecnológica que construye a la vista"),
 ("Who we are, what we aim for and how we hold ourselves to it.", "Qui nous sommes, nos objectifs et la façon dont nous les tenons.", "Quiénes somos, qué buscamos y cómo lo cumplimos."),
 f'''<section class="sec"><div class="wrap grid"><div class="head">{el("p", ("INDPNS is a technology company. We design, build and run a family of platforms: Mindus Forge to create with AI, INDPNS Market to sell digital products, Studio INDPNS for custom engineering, INDPNS Cloud for projects and resources, and INDPNS Pay for payments.", "INDPNS est une entreprise technologique. Nous concevons, développons et exploitons une famille de plateformes : Mindus Forge pour créer avec l’IA, INDPNS Market pour vendre des produits numériques, Studio INDPNS pour l’ingénierie sur mesure, INDPNS Cloud pour projets et ressources, et INDPNS Pay pour les paiements.", "INDPNS es una empresa tecnológica. Diseñamos, desarrollamos y operamos una familia de plataformas: Mindus Forge para crear con IA, INDPNS Market para vender productos digitales, Studio INDPNS para ingeniería a medida, INDPNS Cloud para proyectos y recursos e INDPNS Pay para pagos."), 'class="lead"')}
{el("p", ("This website is the front door to all of them. It stays deliberately small: the real work happens in the products.", "Ce site est la porte d’entrée vers toutes. Il reste volontairement léger : le vrai travail se fait dans les produits.", "Este sitio es la puerta de entrada a todas. Es deliberadamente pequeño: el trabajo real ocurre en los productos."))}</div>
<div class="defs three">{"".join(f"<div>{el('h3', a)}{el('p', b)}</div>" for a, b in AB)}</div></div></section>
<section class="sec"><div class="wrap">{H("h2", ("The INDPNS ecosystem", "L’écosystème INDPNS", "El ecosistema INDPNS"))}<div class="mini mini5">{mini5}</div></div></section>''',
 ("INDPNS: mission, vision, principles and the five platforms of the ecosystem.", "INDPNS : mission, vision, principes et les cinq plateformes de l’écosystème.", "INDPNS: misión, visión, principios y las cinco plataformas del ecosistema."), ld=[ORG])

# ================= CONTACT =================
OPT = ("Please choose", "Choisissez", "Seleccione")
def field(i, label, control, full=False, hint=None):
    h = el("p", hint, f'class="hint" id="{i}-hint"') if hint else ""
    return f'<div class="field{" full" if full else ""}">{el("label", label, f"for=\"{i}\"")}{control}{h}<p class="err" id="{i}-err"></p></div>'
def inp(i, name, type_="text", req=True, ac=""):
    return f'<input id="{i}" name="{name}" type="{type_}" maxlength="120"{" required" if req else ""}{f" autocomplete=\"{ac}\"" if ac else ""} aria-describedby="{i}-err">'
topics = [("general", ("General question", "Question générale", "Pregunta general"))] + [(p["slug"], (p["name"],) * 3) for p in PR] + [
 ("partnership", ("Partnership", "Partenariat", "Alianza")), ("press", ("Press", "Presse", "Prensa")), ("other", ("Something else", "Autre", "Otro"))]
sel = '<select id="f-topic" name="service" required aria-describedby="f-topic-err">' + el("option", OPT, 'value=""') + "".join(el("option", t, f'value="{v}"') for v, t in topics) + "</select>"
form = f'''<form id="contact-form" novalidate>
{field("f-name", ("Your name", "Votre nom", "Su nombre"), inp("f-name", "name", ac="name"))}
{field("f-email", ("Email", "E-mail", "Correo electrónico"), inp("f-email", "email", "email", ac="email"))}
{field("f-company", ("Company (optional)", "Entreprise (facultatif)", "Empresa (opcional)"), inp("f-company", "company", req=False, ac="organization"))}
{field("f-country", ("Country", "Pays", "País"), inp("f-country", "country", ac="country-name"))}
{field("f-topic", ("What is it about?", "Quel est le sujet ?", "¿De qué se trata?"), sel, True)}
{field("f-desc", ("Your message", "Votre message", "Su mensaje"), '<textarea id="f-desc" name="description" required maxlength="2800" aria-describedby="f-desc-hint f-desc-err"></textarea>', True, ("Tell us what you need and what you already have. At least 30 characters.", "Dites-nous ce dont vous avez besoin et ce que vous avez déjà. 30 caractères minimum.", "Cuéntenos qué necesita y qué tiene ya. Mínimo 30 caracteres."))}
<div class="field full"><div class="consent"><input id="f-consent" name="consent" type="checkbox" required value="yes" aria-describedby="f-consent-err"><label for="f-consent">{T(("I agree that my details are used to answer this request. See the Privacy Policy.", "J’accepte que mes données servent à répondre à cette demande. Voir la politique de confidentialité.", "Acepto que mis datos se usen para responder a esta solicitud. Vea la política de privacidad."))}</label></div><p class="err" id="f-consent-err"></p></div>
<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="full">{el("button", ("Send message", "Envoyer le message", "Enviar mensaje"), 'type="submit" class="btn btn-primary"')}</div>
<div class="full form-status" id="form-status" role="status" tabindex="-1"></div>
</form>'''
inner("contact", ("Let’s talk.", "Parlons-en.", "Hablemos."),
 ("A question about a platform, a partnership or a custom project? Write to the INDPNS team.", "Une question sur une plateforme, un partenariat ou un projet sur mesure ? Écrivez à l’équipe INDPNS.", "¿Una pregunta sobre una plataforma, una alianza o un proyecto a medida? Escriba al equipo de INDPNS."),
 f'''<section class="sec"><div class="wrap grid contact"><div>{el("h2", ("Send us a message", "Envoyez-nous un message", "Envíenos un mensaje"))}{form}<noscript><p>The form needs JavaScript. Please enable it to send your message.</p></noscript></div>
<aside class="aside">{el("h2", ("Other ways to reach us", "Autres moyens de contact", "Otras formas de contacto"))}
<a class="btn btn-primary" hidden data-whatsapp rel="noopener" target="_blank">WhatsApp</a><a class="btn btn-line" hidden data-email="label">Email</a>
{el("h3", ("What happens next", "La suite", "Qué ocurre después"))}{ticks([("We read your message", "Nous lisons votre message", "Leemos su mensaje"), ("We reply with an answer or a question", "Nous répondons ou posons une question", "Respondemos o hacemos una pregunta"), ("If it is a project, we send a written proposal", "S’il s’agit d’un projet, nous envoyons une proposition écrite", "Si es un proyecto, enviamos una propuesta escrita")])}</aside></div></section>''',
 ("Contact INDPNS about a platform, a partnership or a custom project.", "Contactez INDPNS au sujet d’une plateforme, d’un partenariat ou d’un projet sur mesure.", "Contacte con INDPNS sobre una plataforma, una alianza o un proyecto a medida."), cta=False, scripts=("forms",))

# ================= 404 =================
write("404", ("Page not found", "Page introuvable", "Página no encontrada"), ("This address does not exist.", "Cette adresse n’existe pas.", "Esta dirección no existe."),
 f'''<section class="sec"><div class="wrap center"><p class="num404">404</p>{el("h2", ("This page took a wrong turn.", "Cette page s’est égarée.", "Esta página se ha perdido."))}
{el("p", ("This address does not exist. Go back to the home page or tell us what you were looking for.", "Cette adresse n’existe pas. Retournez à l’accueil ou dites-nous ce que vous cherchiez.", "Esta dirección no existe. Vuelva al inicio o cuéntenos qué buscaba."), 'class="lead"')}
<div class="actions">{el("a", HOME, 'class="btn btn-primary" href="/"')}{el("a", TOUCH, 'class="btn btn-line" href="/contact"')}</div></div></section>''', noindex=True)
