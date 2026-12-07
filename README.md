# INDPNS : site officiel (indpns.com)

Site statique (HTML, CSS, JavaScript), en anglais, français et espagnol. Aucun serveur, aucune base de données.
Construit à partir du code de Studio INDPNS, entièrement redessiné.

## Contenu
- `/` accueil, `/products` + 5 pages produit (Forge, Market, Studio, Cloud, Pay), `/about`, `/contact`
- `/privacy`, `/legal`, `/terms`, `404`

## Avant de publier
Modifier `site/assets/js/config.js` (et `source/static/assets/js/config.js` pour que ce soit durable) :
`email`, `whatsapp`, `social`, `legal` (éditeur, adresse, etc.).

### Formulaire de contact
Il envoie en JSON vers `formEndpoint` (par défaut le même backend que Studio : `https://forge.indpns.com/api/forms/studio/contact`).
Champs envoyés : name, email, company, country, service (sujet), description, consent, lang, page, source = "indpns.com".
Si votre backend refuse « company » ou « source », ou doit distinguer ce site, adaptez-le ou changez `formEndpoint`.
Sans endpoint ni e-mail, le visiteur peut copier son message.

## Déployer (Cloudflare Pages)
Uploader le dossier `site` (sortie : `site`, pas de commande de build). Domaine : `indpns.com`.

## Modifier
```
python3 source/serve.py      # aperçu http://127.0.0.1:8080
python3 source/build.py      # régénère site/ (écrase site/)
python3 source/brand.py      # régénère logo, favicon, image de partage (Playwright)
```
| Pour changer | Fichier |
|---|---|
| Produits (textes, statuts) | `source/products.py` |
| Pages | `source/pages.py`, `source/legal_pages.py` |
| Illustrations / couleurs | `source/art.py` |
| Styles / scripts | `source/static/assets/` |

Chaque texte est un tuple `(anglais, français, espagnol)`.

## Logo
`site/assets/brand/` : logo horizontal (SVG/PNG, version blanche), symbole, icône d'application. Cinq barres = les cinq plateformes
(Forge orange, Market vert, Studio indigo, Cloud bleu, Pay rose) formant un « I ».
