import json, os, sys, html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from contenu import GUIDES, PRODUITS, CONVERSION
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE='https://affiliation.pierredegboevi.com/'
V='12'
MAJ='14 décembre 2026'; MAJ_ISO='2026-12-14'
WA='22891512041'
E=html.escape

def wa_attr(msg):
    "Message prérempli pour data-wa : échappé, retours à la ligne conservés."
    return E(msg).replace('\n','&#10;')

WA_GENERAL="Bonjour Pierre, j'ai une question après avoir lu Laana.\nMon commerce : \nCe que je cherche : "
WA_ACCUEIL="Bonjour Pierre, je veux équiper ma boutique.\nType de commerce : \nCe que j'ai déjà : \nCe que je cherche : \nBudget (FCFA) : "
ENGAGEMENTS=["Conseil gratuit, sans obligation d'achat.","C'est moi qui réponds, pas un robot.","Votre numéro reste chez moi : jamais revendu, jamais ajouté à un groupe sans votre accord.","Si un produit ne convient pas à votre boutique, je vous le dis, même s'il me rapporte une commission."]
def engagements(cls='engagements'):
    return f'<ul class="{cls}">'+''.join(f'<li>{E(x)}</li>' for x in ENGAGEMENTS)+'</ul>'
MICRO_WA="Gratuit, sans obligation d'achat. C'est Pierre lui-même qui vous répond."

PICTOS={
"scan":'<svg viewBox="0 0 120 120" aria-hidden="true"><rect x="22" y="30" width="6" height="60" fill="currentColor"/><rect x="34" y="30" width="3" height="60" fill="currentColor"/><rect x="42" y="30" width="8" height="60" fill="currentColor"/><rect x="56" y="30" width="3" height="60" fill="currentColor"/><rect x="64" y="30" width="5" height="60" fill="currentColor"/><rect x="75" y="30" width="3" height="60" fill="currentColor"/><rect x="83" y="30" width="7" height="60" fill="currentColor"/><rect x="94" y="30" width="4" height="60" fill="currentColor"/><rect x="12" y="58" width="96" height="4" fill="#F2A93B"/></svg>',
"ticket":'<svg viewBox="0 0 120 120" aria-hidden="true"><path d="M32 14h56v86l-7-6-7 6-7-6-7 6-7-6-7 6-7-6-7 6z" fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round"/><path d="M44 36h32M44 50h32M44 64h20" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><path d="M66 64h10" stroke="#F2A93B" stroke-width="6" stroke-linecap="round"/></svg>',
"onduleur":'<svg viewBox="0 0 120 120" aria-hidden="true"><rect x="30" y="16" width="60" height="88" rx="8" fill="none" stroke="currentColor" stroke-width="6"/><path d="M64 34 50 62h14l-6 24 18-32H62l6-20z" fill="#F2A93B"/></svg>',
"solaire":'<svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="86" cy="30" r="12" fill="#F2A93B"/><path d="M20 98 34 52h54l14 46z" fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round"/><path d="M27 75h68M54 52l-6 46M68 52l6 46" stroke="currentColor" stroke-width="5"/></svg>',
}
WA_SVG='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2zm5.8 14.03c-.25.69-1.44 1.32-1.99 1.37-.51.05-.99.24-3.33-.69-2.82-1.11-4.6-4-4.74-4.18-.14-.19-1.13-1.5-1.13-2.87 0-1.37.72-2.04.97-2.32.25-.28.55-.35.74-.35h.53c.17 0 .4-.06.62.48.25.6.84 2.07.91 2.22.07.15.12.32.02.51-.1.19-.15.31-.29.48-.15.17-.31.38-.44.51-.15.15-.3.31-.13.6.17.29.76 1.26 1.64 2.04 1.13 1 2.08 1.31 2.37 1.46.29.15.46.12.63-.07.17-.19.73-.85.92-1.14.19-.29.39-.24.65-.14.27.1 1.7.8 1.99.95.29.15.48.22.55.34.07.12.07.69-.18 1.38z"/></svg>'

def head(title, desc, path, extra_ld, depth, p=None, robots=''):
    p='../'*depth if p is None else p
    url=BASE+path
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{robots}<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0F5C4D">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Laana">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{p}img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{p}img/apple-touch-icon.png">
<link rel="preconnect" href="https://images.pexels.com">
<link rel="preload" href="{p}fonts/bricolage-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}css/animations-pme.css?v={V}">
<link rel="stylesheet" href="{p}css/style.css?v={V}">
<script>if(!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('anim');</script>
<script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="saut" href="#contenu">Aller au contenu</a>
'''

def nav(depth, actif, p=None):
    p='../'*depth if p is None else p
    def li(href,label,key):
        a=' aria-current="page"' if key==actif else ''
        return f'<li><a href="{p}{href}"{a}>{label}</a></li>'
    sous=''.join(f'<li><a href="{p}guides/{g["slug"]}.html">{g["court"]}</a></li>' for g in GUIDES)
    ga=' aria-current="page"' if actif=='guides' else ''
    return f'''<header class="header">
  <div class="barre">
    <a class="marque" href="{p}index.html" aria-label="Laana, accueil">
      <img src="{p}img/logo.svg" width="139" height="40" alt="Laana">
      <span class="marque-ligne">Guides d'achat pour commerçants</span>
    </a>
    <nav class="nav" id="nav" aria-label="Menu principal">
      <ul>
        {li('index.html','Accueil','accueil')}
        <li class="ap-deroule ap-deroule--plat"><a href="{p}index.html#guides"{ga}>Guides</a><button class="ap-deroule-btn" type="button" aria-expanded="false" aria-controls="menu-guides" aria-label="Liste des guides"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></button><ul class="ap-deroule-menu" id="menu-guides">{sous}</ul></li>
        {li('methode.html','Ma méthode','methode')}
        {li('a-propos.html','À propos','apropos')}
        {li('contact.html','Contact','contact')}
      </ul>
    </nav>
    <a class="btn btn-wa-entete" href="https://wa.me/{WA}" data-wa="{wa_attr(WA_GENERAL)}" data-suivi="whatsapp-entete">Conseil gratuit</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="contenu">
'''

def foot(depth, p=None):
    p='../'*depth if p is None else p
    return f'''</main>
<footer class="pied">
  <div class="wrap pied-grille">
    <div>
      <img src="{p}img/logo-sombre.svg" width="173" height="50" alt="Laana" loading="lazy" class="pied-logo">
      <p>Des guides d'achat clairs pour équiper une boutique : caisse, codes-barres, tickets, courant.</p>
    </div>
    <nav aria-label="Guides">
      {''.join(f'<a href="{p}guides/{g["slug"]}.html">{g["court"]}</a>' for g in GUIDES)}
    </nav>
    <div class="pied-contact">
      <a href="https://wa.me/{WA}" data-wa="{wa_attr(WA_GENERAL)}" data-suivi="whatsapp-pied">WhatsApp : +228 91 51 20 41</a>
      <a href="{p}contact.html">Formulaire de contact</a>
      <a href="{p}methode.html">Comment je choisis</a>
      <a class="realise" href="https://produits.pierredegboevi.com" target="_blank" rel="noopener"><img src="{p}img/logo-dekopi.svg" width="28" height="28" alt="" loading="lazy">Site réalisé par DEKOPI GOLD</a>
    </div>
  </div>
  <div class="wrap pied-bas">
    <p class="pied-legal">
      <a href="{p}mentions-legales.html#mentions">Mentions légales</a>
      <a href="{p}mentions-legales.html#confidentialite">Confidentialité</a>
      <a href="{p}mentions-legales.html#affiliation">Liens affiliés</a>
    </p>
    <p id="avertissement" class="pied-avert"></p>
    <p>© <span id="annee">2026</span> <span data-site="nom">Laana</span> · Site réalisé par <a href="https://produits.pierredegboevi.com/" target="_blank" rel="noopener">DEKOPI GOLD</a></p>
  </div>
</footer>
<a class="wa-float" href="https://wa.me/{WA}" data-wa="{wa_attr(WA_GENERAL)}" data-suivi="whatsapp-flottant" aria-label="Un doute avant d'acheter ? Écrire à Pierre sur WhatsApp" title="Un doute avant d'acheter ? Je réponds sur WhatsApp">{WA_SVG}</a>
<script src="{p}js/data.js?v={V}"></script>
<script src="{p}js/main.js?v={V}"></script>
<script src="{p}js/rotating-text.js?v={V}"></script>
<script src="{p}js/animations-pme.js?v={V}" data-cartes=".carte, .repere" data-boutons=".btn, .wa-float" data-entete=".header" data-wa=".wa-float" data-bureau="(min-width: 900px)" data-apparition=".bloc, .carte, .repere" data-sans=""></script>
</body>
</html>
'''

ORG={"@type":"Organization","@id":BASE+"#org","name":"Laana","url":BASE,"logo":BASE+"img/favicon-192.png"}
WEBSITE={"@type":"WebSite","@id":BASE+"#site","name":"Laana","url":BASE,"inLanguage":"fr","publisher":{"@id":BASE+"#org"}}

def aff_btn(q, cls='btn btn-plein'):
    from urllib.parse import quote_plus
    ali='https://fr.aliexpress.com/w/wholesale-'+quote_plus(q).replace('+','-')+'.html'
    ama='https://www.amazon.fr/s?k='+quote_plus(q)
    return (f'<a class="{cls}" href="{ali}" data-aff="aliexpress" data-q="{E(q)}" data-suivi="affilie-aliexpress" target="_blank" rel="sponsored nofollow noopener">Voir les offres sur AliExpress</a>'
            f'<a class="btn btn-ligne" href="{ama}" data-aff="amazon" data-q="{E(q)}" data-suivi="affilie-amazon" target="_blank" rel="sponsored nofollow noopener">Comparer sur Amazon</a>')

def write(path, s):
    f=os.path.join(R,path); os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'w').write(s)

# ---------- Guides
for i,g in enumerate(GUIDES):
    path=f'guides/{g["slug"]}.html'; url=BASE+path
    ld={"@context":"https://schema.org","@graph":[ORG,WEBSITE,
        {"@type":"Article","headline":g["titre"],"description":g["meta"],"inLanguage":"fr","datePublished":MAJ_ISO,"dateModified":MAJ_ISO,"author":{"@type":"Person","name":"Pierre Kossi DEGBOEVI","url":"https://pierredegboevi.com"},"publisher":{"@id":BASE+"#org"},"mainEntityOfPage":url,"image":BASE+"img/og-image.png"},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":BASE},{"@type":"ListItem","position":2,"name":"Guides","item":BASE+"#guides"},{"@type":"ListItem","position":3,"name":g["court"],"item":url}]},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in g["faq"]]}]}
    c=CONVERSION[g["slug"]]; wa_g=wa_attr(c["wa"])
    s=head(g["title"],g["meta"],path,ld,1)+nav(1,'guides')
    s+=f'''<article class="guide">
<header class="guide-tete">
  <div class="wrap guide-tete-grille">
    <div>
      <nav class="ariane" aria-label="Fil d'Ariane"><a href="../index.html">Accueil</a> › <a href="../index.html#guides">Guides</a> › <span>{g["court"]}</span></nav>
      <h1>{c["h1"]}</h1>
      <p class="chapo">{g["intro"]}</p>
      <p class="maj">Vérifié le <time datetime="{MAJ_ISO}">{MAJ}</time> par Pierre Kossi DEGBOEVI, qui installe ce matériel chez des commerçants de Lomé</p>
    </div>
    <div class="picto">{PICTOS[g["img"]]}</div>
  </div>
</header>
<div class="wrap guide-corps">
  <section class="enbref bloc" aria-labelledby="enbref-t"><h2 id="enbref-t">En bref</h2><p class="accroche">{c["accroche"]}</p><ul>{''.join(f"<li>{x}</li>" for x in g["enbref"])}</ul></section>
  <aside class="divulgation" role="note"><strong>Comment je suis payé :</strong> si vous achetez par mes liens, la boutique me verse une petite commission. Votre prix ne change pas, et mes critères non plus : aucun fabricant ne paie pour être conseillé ici. <a href="../mentions-legales.html#affiliation">En savoir plus</a></aside>
'''
    for h2,body in g["sections"]:
        s+=f'  <section class="bloc"><h2>{h2}</h2>{body}</section>\n'
    s+='  <section class="bloc"><h2>Ce qu\'il faut vérifier</h2><p class="note">Montrez cette liste au vendeur avant de payer.</p><table class="verif"><tbody>'+''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in g["tableau"])+'</tbody></table></section>\n'
    s+=f'''  <aside class="encart-wa bloc" aria-label="Conseil sur WhatsApp"><div><h2>{c["encart_t"]}</h2><p>{c["encart_p"]}</p><p class="urgence">{c["urgence"]}</p></div><div class="encart-wa-action"><a class="btn btn-plein" href="https://wa.me/{WA}" data-wa="{wa_g}" data-suivi="whatsapp-milieu">{c["encart_b"]}</a><p class="micro">{MICRO_WA}</p></div></aside>\n'''
    pr=PRODUITS.get(g["slug"],[])
    if pr:
        s+='  <section class="bloc"><h2>Ordre de prix (relevé en Côte d\'Ivoire)</h2><p>Des modèles trouvés en ligne dans la sous-région, avec le prix affiché le <time datetime="'+MAJ_ISO+'">'+MAJ+'</time>. Ils donnent un ordre d\'idée : vérifiez le prix sur la fiche avant de commander.</p><div class="produits">'
        for n,d,px,ou,u in pr:
            s+=f'<div class="produit"><h3>{n}</h3><p>{d}</p><p class="px">{px}</p><p class="ou">{ou}</p><a class="btn btn-ligne" href="{u}" target="_blank" rel="nofollow noopener">Voir la fiche</a></div>'
        s+='</div>'
        if g["slug"]=="kit-solaire-boutique":
            s+='<p class="note">Je n\'ai pas trouvé de station d\'énergie d\'environ 1 000 Wh en vente sur Jumia Côte d\'Ivoire à cette date. Pour ce format, voyez les liens AliExpress et Amazon ci-dessous.</p>'
        s+='<p class="note">Jumia Côte d\'Ivoire livre en Côte d\'Ivoire. Depuis le Togo, comparez avec les boutiques de Lomé ou les plateformes internationales ci-dessous.</p>'
        s+=f'<div class="prix-lome"><p>À Lomé, le prix change avec les arrivages. Demandez-moi le prix du jour avant de vous déplacer.</p><a class="btn btn-ligne" href="https://wa.me/{WA}" data-wa="{wa_attr("Bonjour Pierre, je viens du guide " + g["court"] + " sur Laana.\nJe voudrais le prix du jour à Lomé pour : ")}" data-suivi="whatsapp-prix">Demander le prix du jour à Lomé</a></div></section>\n'
    s+='  <section class="bloc"><h2>Mes repères selon votre boutique</h2><p>Je ne mets pas de prix fixe ici : ils changent chaque semaine et selon la livraison. Les liens ouvrent une recherche déjà filtrée ; comparez les fiches avec la liste ci-dessus.</p><div class="reperes">'
    for t,d,q in g["reperes"]:
        s+=f'<div class="repere"><h3>{t}</h3><p>{d}</p><div class="repere-btns">{aff_btn(q)}</div></div>'
    s+=f'</div><p class="note">Avant de payer, vérifiez que la livraison vers le Togo est proposée, son délai et les frais à l\'arrivée. Une commande en ligne peut mettre plusieurs semaines à arriver : commandez avant d\'en avoir besoin, pas le jour de la panne. Un doute sur un vendeur ? <a href="https://wa.me/{WA}" data-wa="{wa_attr("Bonjour Pierre, je viens du guide " + g["court"] + " sur Laana.\nPouvez-vous vérifier ce produit avant que je commande ?\nLien : ")}" data-suivi="whatsapp-verifier-lien">Envoyez-moi le lien</a>, je regarde.</p></section>\n'
    s+='  <section class="bloc faq"><h2>Questions fréquentes</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in g["faq"])+'</section>\n'
    autres=[x for x in GUIDES if x is not g]
    s+='  <section class="bloc"><h2>À lire aussi</h2><ul class="liens-guides">'+''.join(f'<li><a href="{x["slug"]}.html">{x["titre"]}</a></li>' for x in autres)+'</ul></section>\n'
    s+=f'  <section class="question bloc"><h2>Vous hésitez encore entre deux modèles ?</h2><p>Envoyez-moi les deux liens, ou dites-moi ce que vous vendez et ce que vous avez déjà : je vous dis lequel prendre.</p><a class="btn btn-plein" href="https://wa.me/{WA}" data-wa="{wa_g}" data-suivi="whatsapp-fin-guide">Poser ma question à Pierre</a>{engagements("engagements engagements-clair")}</section>\n'
    s+='</div>\n</article>\n'+foot(1)
    write(path,s)

# ---------- Accueil
# Photo d'accueil (Pexels, licence gratuite). Changer HERO_CHOIX pour en prendre une autre.
HEROS={
 "comptoir":{"src":"https://images.pexels.com/photos/30019690/pexels-photo-30019690.jpeg","w":2880,"h":1920,"pos":"center","alt":"Jeune commerçant accoudé au comptoir de sa boutique","auteur":"Muhammad-Taha Ibrahim","auteur_url":"https://www.pexels.com/@planeteelevene/","page":"https://www.pexels.com/photo/young-shopkeeper-in-abuja-market-30019690/"},
 "epicerie":{"src":"https://images.pexels.com/photos/30020992/pexels-photo-30020992.jpeg","w":1920,"h":2880,"pos":"center 30%","alt":"Commerçant dans son épicerie aux rayons remplis","auteur":"Muhammad-Taha Ibrahim","auteur_url":"https://www.pexels.com/@planeteelevene/","page":"https://www.pexels.com/photo/nigerian-shopkeeper-in-local-grocery-store-30020992/"},
 "boutique":{"src":"https://images.pexels.com/photos/30848031/pexels-photo-30848031.jpeg","w":3024,"h":4032,"pos":"center 35%","alt":"Commerçant dans une petite boutique de quartier remplie de marchandises","auteur":"Kalz Michael","auteur_url":"https://www.pexels.com/@kalz-michael-1277172/","page":"https://www.pexels.com/photo/small-shop-interior-with-local-shopkeeper-30848031/"},
}
HERO_CHOIX="comptoir"
H=HEROS[HERO_CHOIX]
ld={"@context":"https://schema.org","@graph":[ORG,WEBSITE,{"@type":"ItemList","name":"Guides d'achat Laana","itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+f'guides/{g["slug"]}.html',"name":g["titre"]} for i,g in enumerate(GUIDES)]},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":"Le conseil sur WhatsApp est-il payant ?","acceptedAnswer":{"@type":"Answer","text":"Non. Le conseil est gratuit et sans obligation d'achat. C'est moi qui réponds, et votre numéro ne sert qu'à vous répondre."}},{"@type":"Question","name":"Laana vend-il les produits ?","acceptedAnswer":{"@type":"Answer","text":"Non. Laana explique comment choisir et renvoie vers des boutiques en ligne. Si vous achetez par ces liens, Laana peut toucher une commission, sans frais pour vous."}},{"@type":"Question","name":"Les boutiques livrent-elles au Togo ?","acceptedAnswer":{"@type":"Answer","text":"Cela dépend du vendeur. Vérifiez sur la fiche du produit que la livraison vers le Togo est proposée, son délai et les frais à l'arrivée."}}]}]}
s=head("Laana : guides d'achat du matériel pour boutiques et commerces au Togo","Lecteur de codes-barres, imprimante de tickets, onduleur, kit solaire : des guides clairs pour équiper une boutique à Lomé et au Togo, sans se tromper.", '', ld,0)+nav(0,'accueil')
s+=f'''<section class="hero">
  <img class="hero-fond" src="{H["src"]}?auto=compress&amp;cs=tinysrgb&amp;w=1600" srcset="{H["src"]}?auto=compress&amp;cs=tinysrgb&amp;w=800 800w, {H["src"]}?auto=compress&amp;cs=tinysrgb&amp;w=1280 1280w, {H["src"]}?auto=compress&amp;cs=tinysrgb&amp;w=1920 1920w" sizes="100vw" width="{H["w"]}" height="{H["h"]}" fetchpriority="high" style="object-position:{H["pos"]}" alt="{H["alt"]}">
  <div class="hero-voile" aria-hidden="true"></div>
  <div class="wrap hero-contenu">
    <p class="sur-titre">Guides d'achat pour commerçants</p>
    <h1>Le bon matériel pour votre boutique, sans jeter votre argent</h1>
    <p class="rt-ligne">Bien choisir son <span class="rt" data-mots="lecteur de codes-barres|imprimante de tickets|onduleur|kit solaire" data-intervalle="2600">lecteur de codes-barres</span><span class="sr-only">lecteur de codes-barres, imprimante de tickets, onduleur ou kit solaire</span></p>
    <p class="chapo">Lecteur, imprimante, onduleur, solaire : ce qu'il faut vérifier avant de payer, expliqué par un ingénieur de Lomé qui installe ce matériel chez des commerçants.</p>
    <div class="hero-btns"><a class="btn btn-ambre" href="https://wa.me/{WA}" data-wa="{wa_attr(WA_ACCUEIL)}" data-suivi="whatsapp-accueil">Recevoir mon conseil sur WhatsApp</a><a class="btn btn-ligne-clair" href="#guides">Voir les guides</a></div>
    <p class="hero-micro">Dites-moi votre boutique, je vous dis quoi acheter. Gratuit, sans obligation d'achat.</p>
  </div>
  <p class="hero-credit">Photo : <a href="{H["auteur_url"]}" target="_blank" rel="noopener">{H["auteur"]}</a> sur <a href="{H["page"]}" target="_blank" rel="noopener">Pexels</a></p>
</section>
<section class="wrap section" id="guides" aria-labelledby="guides-t">
  <h2 id="guides-t">Les guides</h2>
  <div class="grille-guides">
'''
for g in GUIDES:
    s+=f'<a class="carte" href="guides/{g["slug"]}.html"><div class="carte-picto">{PICTOS[g["img"]]}</div><h3>{g["court"]}</h3><p>{g["meta"]}</p><span class="lire">Lire le guide →</span></a>\n'
s+=f'''  </div>
</section>
<section class="bande">
  <div class="wrap bande-grille">
    <div class="bloc"><h2>Je ne vends pas ce matériel. Je le branche.</h2><p>Je suis Pierre Kossi DEGBOEVI, ingénieur informatique à Lomé. Je crée WOE CS et Lotus QS, des logiciels de caisse et de stock pour dépôts et quincailleries. Quand je les installe, je branche aussi le lecteur, l'imprimante et l'onduleur du client. Les guides de Laana, ce sont les conseils que je donne sur place, écrits pour tous. <a href="a-propos.html">En savoir plus</a></p></div>
    <div class="bloc"><h2>Mes engagements</h2>{engagements()}<p>Le pire achat n'est pas le plus cher : c'est celui qui ne marche pas avec ce que vous avez déjà. Ici, des critères à vérifier, des calculs faits avec un exemple, et pas de classement acheté ni de faux avis.</p><p>Vous avez équipé votre boutique grâce à un guide ? <a href="https://wa.me/{WA}" data-wa="{wa_attr('Bonjour Pierre, j\'ai équipé ma boutique grâce à un guide Laana.\nMon commerce et mon quartier : \nCe que j\'ai acheté : \nMon avis : ')}" data-suivi="whatsapp-temoignage">Racontez-le-moi sur WhatsApp</a> : votre retour aidera d'autres commerçants.</p></div>
  </div>
</section>
<section class="wrap section faq" aria-labelledby="faq-t">
  <p class="vers-contact">Vous préférez remplir un formulaire ? <a href="contact.html">Décrivez votre boutique en 1 minute</a>, je vous réponds sur WhatsApp.</p>
  <h2 id="faq-t">Questions fréquentes</h2>
  <details><summary>Le conseil sur WhatsApp est-il payant ?</summary><p>Non. Le conseil est gratuit et sans obligation d'achat. C'est moi qui réponds, et votre numéro ne sert qu'à vous répondre.</p></details>
  <details><summary>Laana vend-il les produits ?</summary><p>Non. Laana explique comment choisir et renvoie vers des boutiques en ligne. Si vous achetez par ces liens, Laana peut toucher une commission, sans frais pour vous.</p></details>
  <details><summary>Les boutiques livrent-elles au Togo ?</summary><p>Cela dépend du vendeur. Vérifiez sur la fiche du produit que la livraison vers le Togo est proposée, son délai et les frais à l'arrivée.</p></details>
  <details><summary>Je ne trouve pas mon matériel dans les guides</summary><p>Écrivez-moi sur WhatsApp avec ce que vous vendez et ce que vous cherchez. Les questions qui reviennent deviennent de nouveaux guides.</p></details>
</section>
<section class="wrap section" id="vendre-en-ligne" aria-labelledby="vel-t">
  <h2 id="vel-t">Vendre aussi en ligne</h2>
  <div class="grille-offres">
  <div class="carte offre">
    <h3>systeme.io : créer sa page de vente</h3>
    <p>Vous réexpliquez votre produit à chaque client sur WhatsApp ? Mettez les explications sur une page de vente et envoyez le lien. systeme.io permet aussi d'envoyer des e-mails à vos clients. Le compte est gratuit pour commencer.</p>
    <a class="btn btn-plein" href="https://systeme.io?sa=sa00757432892d4491045f1f44701bdcdf046eb6c0" target="_blank" rel="sponsored nofollow noopener">Créer mon compte gratuit</a>
    <p class="offre-mention">Lien affilié : Laana peut toucher une commission si vous prenez une formule payante, sans frais pour vous.</p>
  </div>
  <div class="carte offre">
    <h3>UptimeRobot : savoir quand votre site tombe</h3>
    <p>Votre boutique en ligne ou votre page de vente ne répond plus et personne ne vous prévient ? UptimeRobot visite votre site à intervalle régulier et vous envoie une alerte (e-mail ou application) dès qu'il est hors ligne. Une formule gratuite existe pour commencer.</p>
    <a class="btn btn-plein" href="https://uptimerobot.com/?red=dekopi" target="_blank" rel="sponsored nofollow noopener">Surveiller mon site</a>
    <p class="offre-mention">Lien affilié : Laana peut toucher une commission si vous prenez une formule payante, sans frais pour vous.</p>
  </div>
  <div class="carte offre">
    <h3>Kit Cerveau IA : un assistant qui connaît votre boutique</h3>
    <p>Vous utilisez Claude pour écrire vos messages ou vos fiches produits ? Ce kit gratuit de Codelynx lui donne un dossier sur votre activité (offre, clients, façon de parler) qu'il lit avant chaque tâche, et le relie à vos outils comme Gmail, Notion ou Stripe. Une vidéo explique l'installation, même sans savoir coder.</p>
    <a class="btn btn-plein" href="https://codelynx.dev/bras-droit/cerveau/skills" target="_blank" rel="nofollow noopener">Recevoir le kit gratuit</a>
    <p class="offre-mention">Lien conseillé, sans commission pour Laana.</p>
  </div>
  </div>
</section>
'''+foot(0)
write('index.html',s)

# ---------- Méthode
ld={"@context":"https://schema.org","@graph":[ORG,WEBSITE]}
s=head("Comment Laana choisit le matériel conseillé","Les critères utilisés dans les guides Laana, et comment le site est financé par l'affiliation.",'methode.html',ld,0)+nav(0,'methode')
s+='''<section class="wrap page-simple">
<h1>Comment je choisis</h1>
<div class="bloc"><h2>Partir de l'usage</h2><p>Chaque guide commence par la question : que faites-vous dans votre boutique ? Un dépôt de ciment, une pharmacie et un vendeur sur le marché n'ont pas besoin du même lecteur ni de la même imprimante. Les repères sont donc donnés par type de boutique, pas sous forme de « meilleur produit ».</p></div>
<div class="bloc"><h2>Des critères qu'on peut vérifier</h2><p>Je n'écris que des critères qui se lisent sur une fiche produit : la largeur du papier, la puissance en watts, la chimie d'une batterie, le type de connexion. Vous pouvez ainsi juger n'importe quelle offre, même hors de ces liens.</p></div>
<div class="bloc"><h2>Pas de prix inventé</h2><p>Les prix en ligne changent souvent et la livraison vers le Togo s'ajoute. Je ne publie donc pas de prix fixe : les liens ouvrent une recherche et vous voyez le prix du jour.</p></div>
<div class="bloc"><h2>Comment le site est financé</h2><p>Certains liens sont des liens affiliés. Si vous achetez après avoir cliqué, la boutique verse une petite commission à Laana. Le prix reste le même pour vous. Cette commission ne change pas les critères des guides.</p></div>
<div class="bloc"><h2>Les mises à jour</h2><p>Chaque guide affiche sa date de mise à jour. Si une information vous semble fausse, écrivez-moi : je la vérifie et je corrige.</p></div>
</section>
'''+foot(0)
write('methode.html',s)

# ---------- À propos
ld={"@context":"https://schema.org","@graph":[ORG,WEBSITE,{"@type":"AboutPage","url":BASE+"a-propos.html","about":{"@type":"Person","name":"Pierre Kossi DEGBOEVI","jobTitle":"Ingénieur informatique","url":"https://pierredegboevi.com","worksFor":{"@type":"Organization","name":"DEKOPI GOLD","url":"https://produits.pierredegboevi.com"}}}]}
s=head("À propos de Laana","Laana est tenu par Pierre Kossi DEGBOEVI, ingénieur informatique à Lomé et fondateur de DEKOPI GOLD.",'a-propos.html',ld,0)+nav(0,'apropos')
s+='''<section class="wrap page-simple">
<h1>À propos</h1>
<div class="bloc"><p>Je suis Pierre Kossi DEGBOEVI, ingénieur informatique à Lomé et fondateur de DEKOPI GOLD. Je crée des logiciels pour les commerces : WOE CS pour les dépôts de ciment et Lotus QS pour les quincailleries, qui fonctionnent sans internet.</p>
<p>Quand j'installe un de ces logiciels, la même question revient : quel lecteur, quelle imprimante, quel onduleur acheter ? Laana rassemble mes réponses, pour que chacun puisse choisir seul.</p>
<!-- Emplacement prévu pour une vraie photo de Pierre (à fournir) -->
</div>
<div class="bloc"><h2>Mes logiciels pour commerces</h2><p>Si vous cherchez aussi un logiciel de caisse et de stock, mes produits sont présentés sur <a href="https://produits.pierredegboevi.com/produits.html" target="_blank" rel="noopener">produits.pierredegboevi.com</a>.</p></div>
<div class="bloc"><h2>Mes engagements</h2>'''+engagements()+'''</div>
<div class="bloc"><h2>Me contacter</h2><p>Sur WhatsApp au <a href="https://wa.me/22891512041" data-wa="Bonjour Pierre, je vous écris depuis Laana." data-suivi="whatsapp-apropos">+228 91 51 20 41</a>.</p></div>
</section>
'''+foot(0)
write('a-propos.html',s)

# ---------- Mentions légales
ld={"@context":"https://schema.org","@graph":[ORG,WEBSITE]}
s=head("Mentions légales et confidentialité · Laana","Éditeur, hébergement, données personnelles et liens affiliés du site Laana.",'mentions-legales.html',ld,0)+nav(0,'')
s+='''<section class="wrap page-simple">
<h1>Mentions légales</h1>
<div class="bloc" id="mentions"><h2>Éditeur</h2><p>Laana est édité par Pierre Kossi DEGBOEVI (DEKOPI GOLD), Lomé, Togo. Contact : WhatsApp +228 91 51 20 41.</p><p>NIF : 1001836730 (particulier).</p><h2>Hébergement</h2><p>GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p></div>
<div class="bloc" id="confidentialite"><h2>Confidentialité</h2><p>Laana ne demande aucun compte, n'a pas de formulaire et ne dépose pas de cookie publicitaire. Aucune mesure d'audience n'est installée pour l'instant. Si elle l'est un jour, ce sera GoatCounter, qui compte les visites et les clics sur les boutons sans cookie ni donnée personnelle.</p><p>Quand vous cliquez sur un lien vers une boutique, celle-ci peut déposer ses propres cookies, en particulier pour reconnaître le lien affilié. Ses règles de confidentialité s'appliquent alors.</p><p>Si vous écrivez sur WhatsApp, votre numéro et votre message ne servent qu'à vous répondre.</p></div>
<div class="bloc" id="affiliation"><h2>Liens affiliés</h2><p>Les boutons « Voir les offres » et « Comparer » sont des liens affiliés, comme les boutons « Créer mon compte gratuit » (systeme.io) et « Surveiller mon site » (UptimeRobot). Si vous achetez après avoir cliqué, la boutique peut verser une commission à Laana. Le prix ne change pas pour vous. Ces liens portent l'attribut « sponsored ».</p><p>Programmes utilisés : systeme.io, UptimeRobot ; <span class="a-confirmer">à confirmer</span> (AliExpress Portals, Partenaires Amazon).</p></div>
</section>
'''+foot(0)
write('mentions-legales.html',s)

# ---------- 404
s=head("Page introuvable · Laana","Cette page n'existe pas ou a changé d'adresse.",'404.html',{"@context":"https://schema.org","@graph":[ORG]},0,p='/',robots='<meta name="robots" content="noindex">\n').replace('<link rel="canonical" href="'+BASE+'404.html">\n','')
s+=nav(0,'',p='/')
s+='<section class="wrap page-simple page-404"><p class="code-404" aria-hidden="true">404</p><h1>Cette page n\'existe plus, mais votre question, oui</h1><p>Le lien est peut-être ancien ou mal recopié. Les guides, eux, sont toujours là :</p><ul class="liens-guides">'
s+=''.join(f'<li><a href="/guides/{g["slug"]}.html">{g["titre"]}</a></li>' for g in GUIDES)
s+='</ul><p class="btns-404"><a class="btn btn-plein" href="/">Retour à l\'accueil</a><a class="btn btn-ligne" href="https://wa.me/'+WA+'" data-wa="Bonjour, je cherche une page sur Laana qui n\'existe plus.">Demander sur WhatsApp</a></p></section>\n'
s+=foot(0,p='/')
write('404.html',s)

# ---------- Contact (formulaire qui ouvre WhatsApp avec le message rempli : pas de serveur, rien n'est stocké)
COMMERCES=["Boutique","Quincaillerie","Dépôt (ciment, boissons, gaz…)","Pharmacie","Supermarché ou alimentation","Restaurant ou maquis","Autre"]
MATERIEL=[g["court"] for g in GUIDES]+["Logiciel de caisse et de stock","Autre matériel"]
BUDGETS=["Je ne sais pas encore","Moins de 50 000 FCFA","50 000 à 150 000 FCFA","150 000 à 500 000 FCFA","Plus de 500 000 FCFA"]
ld={"@context":"https://schema.org","@graph":[ORG,WEBSITE,{"@type":"ContactPage","url":BASE+"contact.html","name":"Contacter Laana"}]}
s=head("Contact · Laana : un conseil gratuit pour équiper votre boutique","Décrivez votre boutique et ce que vous cherchez : Pierre vous répond sur WhatsApp avec un conseil gratuit, sans obligation d'achat.",'contact.html',ld,0)+nav(0,'contact')
s+=f'''<section class="wrap page-simple">
<h1>Décrivez votre boutique, je vous dis quoi acheter</h1>
<p class="chapo-simple">Remplissez ces quelques lignes. Le bouton ouvre WhatsApp avec votre message déjà écrit : vous n'avez plus qu'à l'envoyer.</p>
<form class="form-contact bloc" data-form-wa novalidate>
  <div class="champ"><label for="f-nom">Votre prénom</label><input id="f-nom" name="nom" type="text" autocomplete="given-name" required></div>
  <div class="champ"><label for="f-commerce">Votre commerce</label><select id="f-commerce" name="commerce" required><option value="">Choisir…</option>{''.join(f'<option>{E(x)}</option>' for x in COMMERCES)}</select></div>
  <div class="champ"><label for="f-lieu">Quartier ou ville <span class="facultatif">(facultatif)</span></label><input id="f-lieu" name="lieu" type="text" autocomplete="address-level2" placeholder="Par exemple : Agoè, Lomé"></div>
  <fieldset class="champ"><legend>Ce que vous cherchez</legend><div class="cases">{''.join(f'<label class="case"><input type="checkbox" name="materiel" value="{E(x)}"> {E(x)}</label>' for x in MATERIEL)}</div></fieldset>
  <div class="champ"><label for="f-besoin">Votre besoin en quelques mots</label><textarea id="f-besoin" name="besoin" rows="4" placeholder="Par exemple : je veux scanner les articles à la caisse, j'ai un ordinateur portable et des coupures le soir."></textarea></div>
  <div class="champ"><label for="f-budget">Votre budget</label><select id="f-budget" name="budget">{''.join(f'<option>{E(x)}</option>' for x in BUDGETS)}</select></div>
  <p class="form-erreur" role="alert" hidden>Indiquez au moins votre prénom et votre commerce.</p>
  <button class="btn btn-plein" type="submit" data-suivi="formulaire-contact">Envoyer sur WhatsApp</button>
  <p class="micro">{MICRO_WA} Rien n'est enregistré sur ce site : votre message part seulement quand vous l'envoyez dans WhatsApp.</p>
  <noscript><p>Le formulaire a besoin de JavaScript. Écrivez-moi directement sur WhatsApp au <a href="https://wa.me/{WA}">+228 91 51 20 41</a>.</p></noscript>
</form>
<div class="bloc"><h2>Mes engagements</h2>{engagements()}</div>
<div class="bloc"><h2>Vous préférez écrire directement ?</h2><p>WhatsApp : <a href="https://wa.me/{WA}" data-wa="{wa_attr(WA_GENERAL)}" data-suivi="whatsapp-contact">+228 91 51 20 41</a></p></div>
</section>
'''+foot(0)
write('contact.html',s)

# ---------- sitemap, robots, llms
pages=['','guides/'+GUIDES[0]["slug"]+'.html']+[f'guides/{g["slug"]}.html' for g in GUIDES[1:]]+['contact.html','methode.html','a-propos.html','mentions-legales.html']
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{p}</loc><lastmod>{MAJ_ISO}</lastmod></url>\n' for p in pages)+'</urlset>\n')
write('robots.txt',f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
write('llms.txt','# Laana\n\n> Guides d\'achat en français du matériel pour petits commerces au Togo et en Afrique de l\'Ouest : lecteur de codes-barres, imprimante de tickets, onduleur, kit solaire. Tenu par Pierre Kossi DEGBOEVI (DEKOPI GOLD, Lomé). Les liens vers les boutiques sont des liens affiliés.\n\n## Guides\n\n'+''.join(f'- [{g["titre"]}]({BASE}guides/{g["slug"]}.html): {g["meta"]}\n' for g in GUIDES)+f'\n## À propos\n\n- [Contact]({BASE}contact.html)\n- [Comment je choisis]({BASE}methode.html)\n- [À propos]({BASE}a-propos.html)\n')
print('ok')
