TBC = ("[to be confirmed]", "[à confirmer]", "[por confirmar]")
def ph(k): return f'<span class="todo" data-legal="{k}" data-i18n="{key(TBC)}">{TBC[0]}</span>'
def line(label, k): return f"<li>{T(label)}: {ph(k)}</li>"
def sec(title, *parts):
    out = el("h2", title)
    for x in parts: out += x if isinstance(x, str) else el("p", x)
    return out
def legal_page(slug, lead, content, desc):
    updated = f'<p>{T(("Last updated", "Dernière mise à jour", "Última actualización"))}: {ph("updated")}</p>'
    inner(slug, LABEL[slug], lead, f'<section class="sec"><div class="wrap"><div class="prose">{updated}{content}</div></div></section>', desc, cta=False)
contact_us = f'<p>{T(("Contact for this subject", "Contact à ce sujet", "Contacto para este tema"))}: {ph("email")}</p>'

legal_page("privacy", ("How personal data is handled when you use this website.", "Le traitement des données personnelles sur ce site.", "Cómo se tratan los datos personales en este sitio."),
 sec(("Who is responsible", "Responsable du traitement", "Responsable del tratamiento"), "<ul>" + line(("Publisher", "Éditeur", "Titular"), "entity") + line(("Address", "Adresse", "Dirección"), "address") + "</ul>", contact_us)
 + sec(("Data you send us", "Données que vous transmettez", "Datos que nos envía"),
   ("The contact form asks for your name, email, optional company, country, topic and message. Please do not send passwords, payment card data or other sensitive information.",
    "Le formulaire demande votre nom, e-mail, entreprise (facultatif), pays, sujet et message. N’envoyez ni mot de passe, ni données de carte, ni information sensible.",
    "El formulario pide su nombre, correo, empresa (opcional), país, tema y mensaje. No envíe contraseñas, datos de tarjeta ni información sensible."))
 + sec(("Purpose and legal basis", "Finalité et base légale", "Finalidad y base jurídica"),
   ("We use this data to answer your message and follow it up, based on your consent and, where relevant, on steps taken at your request before a contract. We do not sell it or use it for unrelated advertising.",
    "Ces données servent à répondre à votre message et à en assurer le suivi, sur la base de votre consentement et, le cas échéant, de démarches précontractuelles demandées. Elles ne sont ni vendues ni utilisées pour une publicité sans rapport.",
    "Usamos estos datos para responder a su mensaje y hacer seguimiento, según su consentimiento y, en su caso, las gestiones precontractuales solicitadas. No los vendemos ni los usamos para publicidad ajena."))
 + sec(("How the form is transmitted and which providers are involved", "Transmission du formulaire et prestataires", "Envío del formulario y proveedores"),
   ("This website has no database of its own. Depending on its configuration, your message is sent to a mail service, or prepared in your own email application or WhatsApp, which you then send yourself.",
    "Ce site n’a pas de base de données propre. Selon sa configuration, votre message est envoyé à un service de messagerie, ou préparé dans votre application e-mail ou WhatsApp, que vous envoyez vous-même.",
    "Este sitio no tiene base de datos propia. Según su configuración, su mensaje se envía a un servicio de correo, o se prepara en su aplicación de correo o WhatsApp, que usted mismo envía."),
   f'<p>{T(("Mail service, if used", "Service de messagerie, le cas échéant", "Servicio de correo, si se usa"))}: {ph("formProvider")}</p>',
   ("Email providers process messages you send by email. WhatsApp is operated by Meta under its own terms. Cloudflare hosts this website and processes technical data such as IP addresses to deliver and protect it.",
    "Les fournisseurs de messagerie traitent les messages envoyés par e-mail. WhatsApp est exploité par Meta selon ses propres conditions. Cloudflare héberge ce site et traite des données techniques, comme les adresses IP, pour le diffuser et le protéger.",
    "Los proveedores de correo procesan los mensajes enviados por correo. WhatsApp lo opera Meta con sus propias condiciones. Cloudflare aloja este sitio y trata datos técnicos, como direcciones IP, para entregarlo y protegerlo."))
 + sec(("Cookies and local storage", "Cookies et stockage local", "Cookies y almacenamiento local"),
   ("The site’s own code uses no advertising or analytics trackers. If you choose a language, it is saved in your browser’s local storage. Cloudflare may set cookies strictly needed for security.",
    "Le code du site n’utilise ni traceur publicitaire ni outil d’analyse. Si vous choisissez une langue, elle est enregistrée dans le stockage local de votre navigateur. Cloudflare peut déposer des cookies strictement nécessaires à la sécurité.",
    "El código del sitio no usa rastreadores publicitarios ni de analítica. Si elige un idioma, se guarda en el almacenamiento local de su navegador. Cloudflare puede usar cookies estrictamente necesarias para la seguridad."))
 + sec(("Retention", "Durée de conservation", "Conservación"), f'<p>{T(("Messages are kept for", "Les messages sont conservés", "Los mensajes se conservan"))}: {ph("retention")}</p>')
 + sec(("Your rights", "Vos droits", "Sus derechos"),
   ("Depending on the law that applies to you, you may ask to access, correct, delete, restrict or export your data, object to its use or withdraw consent, and complain to a data protection authority.",
    "Selon la loi qui vous est applicable, vous pouvez demander l’accès, la correction, la suppression, la limitation ou l’export de vos données, vous opposer à leur usage ou retirer votre consentement, et saisir une autorité de protection des données.",
    "Según la ley que le sea aplicable, puede solicitar acceso, rectificación, supresión, limitación o exportación de sus datos, oponerse a su uso o retirar el consentimiento, y reclamar ante una autoridad de protección de datos.")),
 ("How INDPNS handles contact form data, providers and your rights.", "Comment INDPNS traite les données du formulaire, les prestataires et vos droits.", "Cómo trata INDPNS los datos del formulario, los proveedores y sus derechos."))

legal_page("legal", ("Publisher and hosting information.", "Informations sur l’éditeur et l’hébergement.", "Información sobre el editor y el alojamiento."),
 sec(("Publisher", "Éditeur", "Editor"), "<ul>" + line(("Legal name", "Dénomination", "Denominación"), "entity") + line(("Legal form", "Forme juridique", "Forma jurídica"), "status") + line(("Address", "Adresse", "Dirección"), "address")
     + line(("Registration number", "Numéro d’immatriculation", "Número de registro"), "registration") + line(("Tax ID", "Numéro fiscal", "Identificación fiscal"), "taxId") + line(("Publication director", "Directeur de la publication", "Responsable de la publicación"), "director") + "</ul>", contact_us)
 + sec(("Hosting", "Hébergement", "Alojamiento"), ("This website is delivered by Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, USA.", "Ce site est diffusé par Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, États-Unis.", "Este sitio lo sirve Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, EE. UU."))
 + sec(("Intellectual property", "Propriété intellectuelle", "Propiedad intelectual"),
   ("The text, design, logo, illustrations and code of this website belong to their publisher or are used with permission. Third-party names and marks belong to their owners. The DM Sans and Gelasio typefaces are used under the SIL Open Font License.",
    "Les textes, le design, le logo, les illustrations et le code de ce site appartiennent à son éditeur ou sont utilisés avec autorisation. Les noms et marques tiers appartiennent à leurs propriétaires. Les polices DM Sans et Gelasio sont utilisées sous licence SIL Open Font.",
    "Los textos, el diseño, el logotipo, las ilustraciones y el código de este sitio pertenecen a su editor o se usan con permiso. Los nombres y marcas de terceros pertenecen a sus propietarios. Las tipografías DM Sans y Gelasio se usan bajo la licencia SIL Open Font."))
 + sec(("Content", "Contenu", "Contenido"), ("Content is provided for general information and may change. Product features and availability are described on each product’s own website, which is the reference.", "Le contenu est fourni à titre d’information et peut évoluer. Les fonctions et la disponibilité des produits sont décrites sur le site de chaque produit, qui fait foi.", "El contenido es informativo y puede cambiar. Las funciones y la disponibilidad de los productos se describen en el sitio de cada producto, que es la referencia.")),
 ("Legal notice for indpns.com.", "Mentions légales de indpns.com.", "Aviso legal de indpns.com."))

legal_page("terms", ("Conditions for using this website.", "Conditions d’utilisation de ce site.", "Condiciones de uso de este sitio."),
 sec(("Scope", "Champ d’application", "Alcance"), ("These terms apply to your use of indpns.com. Each INDPNS platform (Mindus Forge, INDPNS Market, Studio INDPNS, INDPNS Cloud, INDPNS Pay) has its own terms, which apply when you use it. A custom project is governed by a separate written proposal or contract, which prevails if they differ.",
    "Ces conditions s’appliquent à votre usage de indpns.com. Chaque plateforme INDPNS (Mindus Forge, INDPNS Market, Studio INDPNS, INDPNS Cloud, INDPNS Pay) a ses propres conditions, applicables lorsque vous l’utilisez. Un projet sur mesure est régi par une proposition ou un contrat écrit distinct, qui prévaut en cas de différence.",
    "Estas condiciones se aplican al uso de indpns.com. Cada plataforma de INDPNS (Mindus Forge, INDPNS Market, Studio INDPNS, INDPNS Cloud, INDPNS Pay) tiene sus propias condiciones, que se aplican al usarla. Un proyecto a medida se rige por una propuesta o contrato escrito aparte, que prevalece si difieren."))
 + sec(("Messages", "Messages", "Mensajes"), ("Sending a message creates no obligation for either party.", "L’envoi d’un message ne crée aucune obligation pour l’une ou l’autre partie.", "Enviar un mensaje no crea ninguna obligación para ninguna de las partes."))
 + sec(("Your use of the site", "Votre utilisation du site", "Su uso del sitio"), ("Provide accurate information and only content you are entitled to share. Do not misuse the website or attempt to disrupt it.", "Fournissez des informations exactes et seulement des contenus que vous avez le droit de partager. N’utilisez pas le site de façon abusive et ne tentez pas de le perturber.", "Proporcione información veraz y solo contenido que tenga derecho a compartir. No haga un uso indebido del sitio ni intente perturbarlo."))
 + sec(("Links and availability", "Liens et disponibilité", "Enlaces y disponibilidad"), ("Linked products and external providers have their own terms and availability.", "Les produits liés et les prestataires externes ont leurs propres conditions et leur propre disponibilité.", "Los productos enlazados y los proveedores externos tienen sus propias condiciones y disponibilidad."))
 + sec(("Liability", "Responsabilité", "Responsabilidad"), ("The website is provided as is. To the extent permitted by law, we are not liable for indirect loss arising from its use. Nothing here limits rights that cannot legally be limited.", "Le site est fourni en l’état. Dans la mesure permise par la loi, nous ne répondons pas des pertes indirectes liées à son usage. Rien ici ne limite des droits qui ne peuvent légalement l’être.", "El sitio se ofrece tal cual. En la medida que permita la ley, no respondemos de pérdidas indirectas derivadas de su uso. Nada aquí limita derechos que legalmente no se pueden limitar."))
 + sec(("Applicable law and courts", "Droit applicable et tribunaux", "Ley aplicable y tribunales"), f'<p>{ph("jurisdiction")}</p>'),
 ("Terms of use for indpns.com.", "Conditions d’utilisation de indpns.com.", "Condiciones de uso de indpns.com."))

MSG = {
 "msg.required": ("This field is required.", "Ce champ est obligatoire.", "Este campo es obligatorio."),
 "msg.email": ("Enter a valid email, like name@company.com.", "Saisissez un e-mail valide, ex. nom@societe.com.", "Escriba un correo válido, p. ej. nombre@empresa.com."),
 "msg.short": ("Add a little more detail (at least 30 characters).", "Ajoutez quelques détails (30 caractères minimum).", "Añada más detalle (mínimo 30 caracteres)."),
 "msg.consent": ("Tick this box so we can use your details to reply.", "Cochez la case pour que nous puissions répondre.", "Marque la casilla para que podamos responder."),
 "msg.fix": ("Please correct the fields marked above.", "Corrigez les champs signalés ci-dessus.", "Corrija los campos señalados."),
 "msg.sending": ("Sending…", "Envoi en cours…", "Enviando…"),
 "msg.sent": ("Your message was sent. We will reply by email.", "Votre message est envoyé. Nous répondrons par e-mail.", "Su mensaje fue enviado. Responderemos por correo."),
 "msg.failed": ("The message could not be sent. Your text is kept below so you can send it another way.", "L’envoi a échoué. Votre texte est conservé ci-dessous pour l’envoyer autrement.", "No se pudo enviar. Su texto queda abajo para enviarlo por otro medio."),
 "msg.rate": ("Too many attempts. Please wait a few minutes and try again.", "Trop de tentatives. Patientez quelques minutes puis réessayez.", "Demasiados intentos. Espere unos minutos e inténtelo de nuevo."),
 "msg.mailto": ("Not sent yet: your email application should open with the message ready. Press send there. If nothing opens, use the options below.", "Pas encore envoyé : votre messagerie doit s’ouvrir avec le message prêt. Cliquez sur Envoyer. Sinon, utilisez les options ci-dessous.", "Aún no enviado: su correo debería abrirse con el mensaje listo. Pulse enviar. Si no se abre, use las opciones de abajo."),
 "msg.wa": ("Not sent yet: open WhatsApp below and send the prepared message.", "Pas encore envoyé : ouvrez WhatsApp ci-dessous et envoyez le message préparé.", "Aún no enviado: abra WhatsApp abajo y envíe el mensaje preparado."),
 "msg.noconfig": ("Not sent: online sending is not available yet. Copy your message below so you do not lose it.", "Non envoyé : l’envoi en ligne n’est pas encore disponible. Copiez votre message pour le conserver.", "No enviado: el envío en línea aún no está disponible. Copie su mensaje para no perderlo."),
 "msg.yours": ("Your message", "Votre message", "Su mensaje"),
 "msg.openmail": ("Open email", "Ouvrir l’e-mail", "Abrir correo"),
 "msg.openwa": ("Open WhatsApp", "Ouvrir WhatsApp", "Abrir WhatsApp"),
 "msg.copy": ("Copy message", "Copier le message", "Copiar mensaje"),
 "msg.copied": ("Copied", "Copié", "Copiado"),
}
for k, (a, b, c) in MSG.items(): EN[k], FR[k], ES[k] = a, b, c
