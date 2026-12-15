# Laana : guides d'achat du matériel pour boutiques

Site d'affiliation SEO en français : guides pour choisir un lecteur de codes-barres, une imprimante de tickets, un onduleur et un kit solaire pour une boutique au Togo. Les boutons renvoient vers AliExpress et Amazon avec des liens affiliés.

En ligne : https://affiliation.pierredegboevi.com/

Construit avec les skills `site-vitrine-pme` et `site-client-pierre` (HTML, CSS, JS sans compilation, 10 animations du module `animations-pme`). Logo et charte : skill `premium-brand-identity-studio` (dossier `BRAND_IDENTITY` de ce dépôt : logo SVG et PNG, palette, notes).

## Pour… / Modifier

| Pour… | Modifier |
|---|---|
| Ajouter vos identifiants affiliés | `js/data.js`, objet `AFFILIATION` (`amazonTag`, `aliexpressParam`) |
| Changer le lien affilié systeme.io | `index.html`, section `vendre-en-ligne` |
| Changer le numéro WhatsApp ou l'avertissement | `js/data.js`, objet `SITE` |
| Activer les statistiques (clics WhatsApp et affiliés) | créer un compte gratuit sur goatcounter.com, puis coller son code dans `js/data.js`, `SITE.goatcounter`. Chaque bouton suivi porte `data-suivi` ; les clics apparaissent comme événements `clic-<bouton>-<page>`. Mettre aussi à jour le paragraphe Confidentialité (`build.py`) |
| Textes de conversion d'un guide (titre affiché, accroche, encadré WhatsApp, message prérempli) | `_build/contenu.py`, dictionnaire `CONVERSION` |
| Engagements, messages WhatsApp généraux | `_build/build.py`, `ENGAGEMENTS`, `WA_GENERAL`, `WA_ACCUEIL` |
| Couleurs, polices | `css/style.css`, bloc `:root` |
| Ajouter un guide | copier une page de `guides/`, puis l'ajouter au menu, à l'accueil, au pied de page, à `sitemap.xml` et à `llms.txt` |

## À faire / à demander

- [ ] S'inscrire à AliExpress Portals et aux Partenaires Amazon, puis coller les identifiants dans `js/data.js`
- [x] NIF dans les mentions légales (1001836730, particulier ; pas de RCCM)
- [ ] Une vraie photo de Pierre pour la page À propos (emplacement prévu en commentaire)
- [ ] Héberger la photo de l'accueil dans `img/` au lieu de la charger depuis Unsplash (plus rapide en 3G)
- [ ] Ajouter des témoignages réels (prénom, métier, quartier, accord écrit) quand il y en a : aucun bloc témoignages tant qu'il n'y en a pas
- [x] Domaine propre : affiliation.pierredegboevi.com (CNAME Cloudflare en DNS only vers dekopigold.github.io)

## Technique

- Pages statiques, une page par sujet. Données structurées : Organization, WebSite, Article, BreadcrumbList, FAQPage, ItemList.
- `sitemap.xml`, `robots.txt`, `llms.txt` (lisible par les assistants IA), `404.html`, image d'aperçu `img/og-image.png`.
- Liens affiliés en `rel="sponsored nofollow noopener"`. Aucun prix fixe affiché : les prix changent, la recherche ouvre le prix du jour.
- Publication : `.github/workflows/static.yml`, à chaque push sur `main`. Quand le CSS ou le JS change, augmenter `?v=` dans les pages.

## Google

1. Search Console : ajouter la propriété `https://affiliation.pierredegboevi.com/` (balise HTML dans le `<head>` de `index.html`).
2. Envoyer `sitemap.xml`.
3. Demander l'indexation de l'accueil et des 4 guides.

## Prix relevés (14/12/2026)

Les cartes « Prix relevés en Afrique de l'Ouest » des guides viennent de Jumia Côte d'Ivoire (`contenu.py` du générateur, ou directement dans chaque page de `guides/`). Les prix changent : les relever à nouveau avant chaque mise à jour, avec la date.

- Ces liens Jumia ne sont pas encore affiliés (`rel="nofollow"`). Jumia a un programme d'affiliation (à vérifier pour la Côte d'Ivoire) : une fois inscrit, remplacer les liens et passer en `rel="sponsored nofollow noopener"`.
- Aucune station d'énergie d'environ 1 000 Wh trouvée sur Jumia CI à cette date. Les prix AliExpress et Amazon n'ont pas pu être relevés (pages dynamiques) : les boutons ouvrent la recherche.

## Générateur des pages

Les pages HTML sont produites par `_build/build.py` (contenu des guides et prix dans `_build/contenu.py`). Modifier ces deux fichiers puis lancer `python -I _build/build.py` depuis la racine : une modification faite à la main dans un `.html` serait écrasée au prochain lancement. Augmenter `V` dans `build.py` quand le CSS ou le JS change.

## Composant tiers

`js/rotating-text.js` est adapté en JavaScript sans bibliothèque du composant « Rotating Text » de React Bits (https://reactbits.dev), © David Haz, licence MIT + Commons Clause : utilisable dans ce site, mais le composant ne doit pas être revendu ou redistribué seul. Garder le commentaire de crédit en tête du fichier.
