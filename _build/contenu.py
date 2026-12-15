# Contenu des guides Laana. Chaque guide : slug, titre, meta, intro, enbref, sections (h2, html), reperes (cartes), faq
GUIDES = [
{
"slug":"lecteur-code-barres",
"court":"Lecteur de codes-barres",
"titre":"Choisir un lecteur de codes-barres pour sa boutique",
"title":"Lecteur de codes-barres pour boutique : comment bien choisir (guide 2026)",
"meta":"1D ou 2D, filaire ou sans fil, socle : les points à vérifier avant d'acheter un lecteur de codes-barres pour une boutique ou une quincaillerie au Togo.",
"img":"scan",
"intro":"Chaque prix tapé à la main est une erreur possible et un client qui attend. Voici comment choisir un lecteur qui lit vos étiquettes et marche avec votre logiciel du premier coup.",
"enbref":["Prenez un lecteur 2D si vous voulez lire les QR codes ou des codes affichés sur un écran de téléphone.",
"Le mode « clavier USB » (HID) fonctionne avec presque tous les logiciels de caisse, sans pilote.",
"Le sans-fil est utile pour l'inventaire en rayon ; à la caisse, un modèle filaire sur socle suffit."],
"sections":[
("1D ou 2D : ce que le lecteur sait lire","<p>Un lecteur <strong>1D</strong> (souvent laser) lit les codes-barres classiques à traits : EAN-13 sur les produits emballés, Code 128 sur beaucoup d'étiquettes. Il est en général le moins cher.</p><p>Un lecteur <strong>2D</strong> (à capteur d'image) lit en plus les QR codes et les codes Data Matrix. Il lit aussi un code affiché sur l'écran d'un téléphone, ce qu'un laser fait mal. Si vos clients montrent des bons ou des reçus sur leur téléphone, ou si vos fournisseurs mettent des QR codes, prenez un 2D.</p>"),
("Filaire, sans fil ou Bluetooth","<p>Le <strong>filaire USB</strong> se branche et marche tout de suite. C'est le bon choix pour une caisse fixe.</p><p>Le <strong>sans-fil avec clé USB</strong> (radio 2,4 GHz) laisse aller jusqu'au rayon pour scanner un sac de ciment ou un carton lourd. Vérifiez la portée annoncée et l'autonomie de la batterie.</p><p>Le <strong>Bluetooth</strong> sert surtout à scanner avec une tablette ou un téléphone. Un appareil qui fait les deux (clé USB et Bluetooth) laisse le choix.</p>"),
("Compatibilité avec votre logiciel","<p>La plupart des lecteurs fonctionnent en mode <strong>émulation clavier</strong> (HID) : le code scanné s'écrit comme si vous l'aviez tapé, suivi d'un retour à la ligne. Cela suffit pour Excel, pour une caisse en ligne et pour les logiciels de caisse installés sur ordinateur.</p><p>Avant d'acheter, regardez dans la fiche du produit si la langue du clavier se règle (AZERTY). Sinon, des chiffres peuvent sortir en caractères spéciaux. Le réglage se fait en scannant un code du petit manuel livré.</p>"),
("Solidité et confort","<p>Dans une quincaillerie ou un dépôt, le lecteur tombe. Une résistance aux chutes indiquée par le fabricant (par exemple 1,5 m) et un indice de protection contre la poussière (IP) sont de bons signes. Un <strong>socle</strong> permet de scanner sans tenir le lecteur, pratique quand on a les deux mains prises.</p>")],
"tableau":[("Ce que vous scannez","Codes à traits seulement : 1D. QR codes ou écrans : 2D."),("Où vous scannez","À la caisse : filaire. En rayon ou au dépôt : sans fil."),("Avec quoi","Ordinateur : USB. Tablette ou téléphone : Bluetooth."),("Clavier","Réglable en AZERTY, avec le manuel des codes de réglage.")],
"reperes":[("Petite boutique, caisse fixe","Lecteur 2D filaire USB, avec ou sans socle.","lecteur code barre 2D USB"),("Quincaillerie ou dépôt","Lecteur 2D sans fil avec clé USB, renforcé contre les chutes.","lecteur code barre sans fil 2D"),("Caisse sur tablette","Lecteur 2D Bluetooth compatible Android.","lecteur code barre bluetooth 2D")],
"faq":[("Un lecteur de codes-barres a-t-il besoin d'un logiciel ?","Non pour lire : en mode clavier, il écrit le code dans le champ où se trouve le curseur. Il faut en revanche un logiciel ou un tableau qui sache à quel article correspond chaque code."),
("Peut-on imprimer ses propres codes-barres ?","Oui. Pour des articles sans code (vrac, coupe au mètre), on crée un code interne et on l'imprime sur des étiquettes. Un lecteur 1D ou 2D lit ces étiquettes sans problème."),
("Laser ou capteur d'image, lequel dure le plus ?","Les deux tiennent des années en usage normal. Le capteur d'image (2D) n'a pas de pièce qui bouge et lit aussi les codes abîmés ou sur écran, c'est pourquoi je le conseille en premier.")]
},
{
"slug":"imprimante-ticket",
"court":"Imprimante de tickets",
"titre":"Choisir une imprimante de tickets de caisse",
"title":"Imprimante ticket de caisse thermique 58 ou 80 mm : bien choisir (guide 2026)",
"meta":"Largeur 58 ou 80 mm, USB, Bluetooth ou réseau, coupe automatique, tiroir-caisse : le guide pour choisir une imprimante thermique de tickets.",
"img":"ticket",
"intro":"L'imprimante de tickets est souvent achetée en dernier, puis on découvre qu'elle n'imprime pas depuis le logiciel, ou que ses rouleaux sont introuvables à Lomé. Quatre points suffisent pour éviter ces deux surprises.",
"enbref":["Une imprimante thermique n'utilise ni encre ni ruban : seulement des rouleaux de papier thermique.",
"80 mm est la largeur des caisses de supermarché ; 58 mm suffit pour des tickets courts et les modèles portables.",
"Vérifiez qu'elle comprend les commandes ESC/POS : c'est le langage que la plupart des logiciels de caisse utilisent."],
"sections":[
("Thermique : pas d'encre, mais un papier spécial","<p>Les imprimantes de tickets chauffent un papier traité qui noircit. Il n'y a donc ni cartouche ni ruban à acheter, seulement des rouleaux. En contrepartie, l'impression pâlit avec le temps, la chaleur et la lumière. Si vous devez garder une trace, gardez-la dans votre logiciel ou en photo, pas seulement sur le ticket.</p>"),
("58 mm ou 80 mm","<p>Le <strong>80 mm</strong> donne des tickets plus lisibles, avec la place pour le nom de la boutique, le détail des articles et un logo. C'est le choix d'une caisse fixe.</p><p>Le <strong>58 mm</strong> équipe les petites imprimantes, y compris portables sur batterie. Il convient à un ticket court ou à une vente sur le marché. Achetez les rouleaux à la bonne largeur, et vérifiez le diamètre maximal du rouleau accepté.</p>"),
("Connexion : USB, Bluetooth ou réseau","<p><strong>USB</strong> pour un ordinateur de caisse. <strong>Bluetooth</strong> pour imprimer depuis un téléphone ou une tablette Android. <strong>Ethernet ou Wi-Fi</strong> quand plusieurs postes partagent la même imprimante, par exemple une cuisine et une salle.</p><p>Le point le plus important est la compatibilité <strong>ESC/POS</strong>. La plupart des logiciels de caisse l'utilisent. Sans elle, l'imprimante risque de ne marcher qu'avec le logiciel du fabricant.</p>"),
("Coupe automatique et tiroir-caisse","<p>Un <strong>massicot automatique</strong> coupe le ticket tout seul : c'est plus propre et plus rapide qu'un bord à déchirer. Beaucoup d'imprimantes 80 mm ont aussi une prise <strong>RJ11 ou RJ12</strong> pour le tiroir-caisse : le tiroir s'ouvre à chaque ticket imprimé, sans autre branchement à l'ordinateur.</p>")],
"tableau":[("Largeur","80 mm pour une caisse fixe, 58 mm pour un petit modèle ou une imprimante portable."),("Connexion","USB (ordinateur), Bluetooth (téléphone), réseau (plusieurs postes)."),("Langage","ESC/POS indiqué dans la fiche du produit."),("Confort","Coupe automatique, prise pour tiroir-caisse.")],
"reperes":[("Caisse fixe sur ordinateur","Imprimante thermique 80 mm USB avec coupe automatique.","imprimante ticket thermique 80mm USB"),("Vente sur téléphone","Imprimante thermique 58 mm Bluetooth sur batterie.","imprimante thermique portable 58mm bluetooth"),("Rouleaux de rechange","Rouleaux de papier thermique, à la largeur de votre imprimante.","rouleau papier thermique 80mm")],
"faq":[("Pourquoi mon ticket est-il blanc ?","Le rouleau est souvent monté à l'envers : le côté traité doit être face à la tête d'impression. Sinon, vérifiez que c'est bien du papier thermique."),
("Une imprimante de tickets peut-elle imprimer des étiquettes de codes-barres ?","Elle imprime des codes-barres sur le ticket, mais pas sur des étiquettes autocollantes. Pour étiqueter des articles, il faut une imprimante d'étiquettes, un autre appareil."),
("Faut-il un pilote ?","Sur Windows, un pilote est souvent fourni. Beaucoup de logiciels de caisse impriment aussi en direct en ESC/POS, sans pilote. Demandez-le à l'éditeur de votre logiciel avant d'acheter.")]
},
{
"slug":"onduleur-boutique",
"court":"Onduleur",
"titre":"Choisir un onduleur pour l'ordinateur de sa boutique",
"title":"Onduleur pour ordinateur de caisse : puissance, autonomie et type (guide 2026)",
"meta":"VA ou watts, onduleur off-line, line-interactive ou on-line, autonomie réelle, batterie : comment choisir un onduleur contre les coupures de courant.",
"img":"onduleur",
"intro":"Une coupure au mauvais moment peut effacer les ventes du jour ou abîmer le disque de l'ordinateur. L'onduleur ne sert pas à travailler des heures sans courant : il vous laisse le temps d'enregistrer et d'éteindre proprement. Voici comment le choisir sans payer trop.",
"enbref":["Additionnez la puissance en watts de ce qui sera branché, puis prenez un onduleur qui donne au moins un tiers de plus.",
"Là où la tension varie beaucoup, prenez un modèle « line-interactive » avec régulation (AVR).",
"La batterie s'use : prévoyez de la changer tous les 2 à 4 ans selon l'usage et la chaleur."],
"sections":[
("Ce qu'un onduleur fait vraiment","<p>Quand le courant coupe, l'onduleur passe sur sa batterie et alimente l'ordinateur quelques minutes. C'est le temps d'enregistrer la vente et d'éteindre. Pour tenir plusieurs heures, il faut une autre solution : une batterie plus grosse ou un système solaire (voir le <a href=\"kit-solaire-boutique.html\">guide du kit solaire</a>).</p>"),
("VA et watts : ne pas se tromper de chiffre","<p>Les onduleurs sont vendus en <strong>VA</strong> (par exemple 650 VA), mais ce qui compte est la puissance en <strong>watts</strong>, écrite plus petit dans la fiche. Sur les modèles d'entrée de gamme, elle vaut souvent autour de 60 % des VA : un 650 VA donne environ 360 à 400 W.</p><p>Faites la somme : un ordinateur de bureau avec son écran consomme en général entre 100 et 250 W, une box internet une dizaine de watts. Gardez au moins un tiers de marge.</p>"),
("Les trois types d'onduleurs","<p><strong>Off-line</strong> : le moins cher, il bascule sur batterie seulement en cas de coupure. Suffisant là où le courant est stable.</p><p><strong>Line-interactive</strong> : il corrige aussi les baisses et hausses de tension (AVR) sans vider la batterie. C'est le bon choix pour la plupart des boutiques.</p><p><strong>On-line</strong> (double conversion) : il fournit en permanence un courant propre. Plus cher et plus bruyant, il se justifie pour un serveur ou du matériel sensible.</p>"),
("Ce qu'il ne faut pas brancher dessus","<p>N'y branchez pas une imprimante laser, un climatiseur, un réfrigérateur ou un fer : leurs pointes de puissance font décrocher l'onduleur. Une imprimante de tickets thermique, elle, consomme peu et peut y être branchée.</p><p>Si vous utilisez un ordinateur portable, sa batterie joue déjà ce rôle pour lui. L'onduleur protège alors surtout la box internet et l'imprimante de tickets.</p>")],
"tableau":[("Puissance","En watts, somme des appareils + un tiers de marge."),("Type","Line-interactive avec AVR dans la plupart des cas."),("Prises","Assez de prises sur batterie, au format de vos fiches."),("Batterie","Remplaçable, à changer tous les 2 à 4 ans.")],
"reperes":[("Un ordinateur de caisse","Onduleur line-interactive d'environ 650 à 850 VA.","onduleur 850VA line interactive"),("Deux postes et la box","Onduleur line-interactive d'environ 1200 à 1500 VA.","onduleur 1500VA"),("Box internet seule","Mini-onduleur DC pour box et routeur (sortie 12 V).","mini onduleur routeur 12V")],
"faq":[("Combien de temps tient un onduleur ?","Pour un ordinateur de bureau, comptez souvent 5 à 15 minutes avec un petit modèle. L'autonomie baisse quand la charge monte et quand la batterie vieillit."),
("Mon onduleur bipe sans arrêt, est-ce normal ?","Il bipe quand il est sur batterie, quand il est trop chargé ou quand sa batterie est usée. Si le bip continue avec le courant revenu, testez la batterie."),
("Peut-on changer la batterie soi-même ?","Sur la plupart des modèles de bureau, oui : c'est souvent une batterie au plomb 12 V standard. Notez la tension et la capacité (en Ah) écrites dessus avant d'en acheter une.")]
},
{
"slug":"kit-solaire-boutique",
"court":"Kit solaire",
"titre":"Dimensionner un kit solaire pour sa boutique",
"title":"Kit solaire ou station d'énergie pour boutique : le calcul simple (guide 2026)",
"meta":"Calculer sa consommation, choisir la batterie (Wh, lithium LiFePO4), l'onduleur pur sinus et la puissance du panneau solaire pour une boutique au Togo.",
"img":"solaire",
"intro":"Un kit trop petit vous lâche au pire moment, un kit trop grand vous coûte pour rien. Le bon kit couvre votre consommation réelle, ni plus ni moins. Le calcul tient sur une feuille : je vous le montre avec un exemple.",
"enbref":["Commencez par la consommation : puissance de chaque appareil multipliée par ses heures d'usage par jour.",
"Une batterie lithium LiFePO4 coûte plus cher au départ mais supporte beaucoup plus de cycles qu'une batterie au plomb.",
"Pour l'ordinateur et la box, prenez une sortie « pur sinus »."],
"sections":[
("Étape 1 : calculer ce que vous consommez","<p>Pour chaque appareil, multipliez sa puissance (en watts, écrite sur l'étiquette ou le chargeur) par ses heures d'utilisation par jour. Le résultat est en <strong>wattheures (Wh)</strong>.</p><table class=\"calc\"><thead><tr><th>Appareil</th><th>Puissance</th><th>Heures</th><th>Par jour</th></tr></thead><tbody><tr><td>Ordinateur portable</td><td>50 W</td><td>8 h</td><td>400 Wh</td></tr><tr><td>Box internet</td><td>10 W</td><td>10 h</td><td>100 Wh</td></tr><tr><td>Deux ampoules LED</td><td>2 × 10 W</td><td>4 h</td><td>80 Wh</td></tr><tr><td>Imprimante de tickets</td><td>en veille surtout</td><td></td><td>environ 20 Wh</td></tr><tr><th colspan=\"3\">Total</th><th>600 Wh</th></tr></tbody></table><p>Les chiffres de cet exemple sont des ordres de grandeur. Prenez ceux de vos appareils.</p>"),
("Étape 2 : la batterie","<p>On n'utilise pas toute la capacité d'une batterie. Pour une batterie lithium, comptez environ 80 % utilisables : pour 600 Wh par jour, il faut au moins <strong>750 Wh</strong> de batterie. Pour tenir aussi une journée sans soleil, doublez.</p><p>Les <strong>stations d'énergie</strong> (batterie, onduleur et prises dans une seule boîte) sont simples à installer. Vérifiez la chimie : <strong>LiFePO4</strong> (lithium fer phosphate) supporte en général plusieurs milliers de cycles, bien plus qu'une batterie au plomb.</p>"),
("Étape 3 : le panneau solaire","<p>Au Togo, on peut compter environ 5 heures d'ensoleillement équivalent plein soleil par jour en moyenne, moins en saison des pluies. Avec les pertes (chaleur, câbles, conversion), un panneau produit à peu près 70 % de sa puissance affichée.</p><p>Pour l'exemple : 600 Wh ÷ (5 h × 0,7) = environ 170 W. On prend donc <strong>200 W de panneaux</strong>, ou plus pour la saison des pluies. Vérifiez que l'entrée solaire de la station accepte cette puissance et la tension du panneau.</p>"),
("Étape 4 : la sortie","<p>Pour un ordinateur, une box et une imprimante, prenez une sortie <strong>pur sinus</strong> (pure sine wave). La puissance de sortie doit couvrir tous les appareils allumés en même temps, avec de la marge. Un réfrigérateur ou un congélateur demande beaucoup plus : faites alors faire le calcul par un installateur.</p>")],
"tableau":[("Consommation","Somme des puissances × heures, en Wh par jour."),("Batterie","Au moins 1,25 fois la consommation, LiFePO4 de préférence."),("Panneau","Consommation ÷ (5 × 0,7), arrondi au-dessus."),("Sortie","Pur sinus, puissance supérieure aux appareils allumés ensemble.")],
"reperes":[("Ordinateur portable et box","Station d'énergie LiFePO4 d'environ 1 000 Wh avec panneau de 200 W.","station energie LiFePO4 1000Wh"),("Panneau seul","Panneau solaire pliable ou rigide de 200 W compatible avec votre station.","panneau solaire 200W"),("Éclairage seul","Kit d'éclairage solaire LED avec petite batterie.","kit eclairage solaire LED")],
"faq":[("Une station d'énergie peut-elle se recharger sur le courant normal ?","Oui, la plupart se rechargent sur le secteur et sur le panneau. Elles peuvent donc servir de gros onduleur pendant les coupures."),
("Faut-il un installateur ?","Pas pour une station d'énergie avec un panneau qui se branche dessus. Pour un système fixe sur le toit, avec plusieurs batteries ou un réfrigérateur, faites appel à un installateur."),
("Les panneaux perdent-ils de la puissance avec la chaleur ?","Oui, un panneau chaud produit un peu moins. C'est une des raisons de la marge de 30 % prise dans le calcul. Laissez de l'air sous les panneaux.")]
}]

J='https://www.jumia.ci/'
PRODUITS = {
"lecteur-code-barres":[
 ("ANTHO HS22, lecteur 2D USB","Lit les codes-barres et les QR codes, filaire USB, déclenchement manuel ou automatique.","23 000 FCFA","Jumia Côte d'Ivoire · vendeur TechnoWorld (boutique officielle)",J+"antho-lecteur-code-barre-2d-usb-scanner-qr-code-29981145.html"),
 ("YHD-1100D+, lecteur filaire avec support","Lecture automatique quand on présente l'article, pratique à la caisse.","à partir de 30 000 FCFA","Jumia Côte d'Ivoire",J+"scanner-lecteur-de-code-barre-filaire-a-balayage-automatique-avec-support-yhd-1100d-generic-mpg1060336.html"),
 ("Inateck, lecteur 2D/1D Bluetooth avec clé USB 2,4 GHz","Sans fil, lit aussi les codes sur écran : pour l'inventaire en rayon.","60 000 FCFA","Jumia Côte d'Ivoire",J+"inateck-lecteur-de-code-barre-2d1d-bluetooth-avec-adaptateur-usb-2.4ghz-scanner-codes-sur-ecran-portable-et-avec-raccourcis-exclusifs-32678725.html")],
"imprimante-ticket":[
 ("Rongta, imprimante portable 58 mm","Petite imprimante thermique de tickets pour la vente mobile.","35 000 FCFA","Jumia Côte d'Ivoire",J+"rongta-imprimante-thermique-portable-de-ticket-de-caisse-58-mm-32654666.html"),
 ("Xprinter XP-K200, 80 mm USB et réseau","80 mm, coupe automatique, ESC/POS, prise pour tiroir-caisse.","55 000 FCFA","Jumia Côte d'Ivoire · vendeur Coogle computer abidjan",J+"xprinter-imprimante-ticket-de-caisse-80x80-noir-32734907.html"),
 ("Epson TM-T20III USB","Modèle de caisse très répandu, 80 mm.","135 000 FCFA","Jumia Côte d'Ivoire",J+"epson-imprimante-ticket-caisse-tm-t20iii-usb-30470627.html")],
"onduleur-boutique":[
 ("APC Back-UPS BX650LI, 650 VA / 390 W","Line-interactive avec régulation de tension, 4 prises, batterie remplaçable.","46 300 FCFA","Jumia Côte d'Ivoire · vendeur TechnoWorld",J+"onduleur-apc-650va-prises-fr-noir-apc-mpg850624.html"),
 ("TOPLINK UPS 1000 VA / 600 W","Pour un poste de caisse et sa box, à prix bas.","29 900 FCFA","Jumia Côte d'Ivoire",J+"toplink-onduleur-ups-1000va600w-noir-31807907.html"),
 ("Mini UPS DC1018P, 10 400 mAh","Garde la box internet et le routeur allumés : sorties 5, 9 et 12 V, 18 W.","39 950 FCFA","Jumia Côte d'Ivoire",J+"generic-mini-ups-dc1018p-10400mah-onduleur-de-secours-pour-box-internet-et-routeur-wi-fi-32734932.html")],
"kit-solaire-boutique":[
 ("Oraimo PowerSolar 382","Batterie LiFePO4 avec petit panneau de 10 W, ampoules LED et charge de téléphone. Pour l'éclairage, pas pour un ordinateur.","34 200 FCFA","Jumia Côte d'Ivoire",J+"power-solar-oraimo-mpg1080695.html"),
 ("Panneau solaire 200 W 12 V monocristallin","Vmp 22 V, Voc 26,6 V : vérifiez que l'entrée solaire de votre station accepte ces valeurs.","65 000 FCFA","Jumia Côte d'Ivoire · vendeur récent, sans avis",J+"generic-panneau-200w-30418287.html")],
}

# Textes de conversion par guide (titre affiché, accroche, encadré WhatsApp du milieu, message prérempli).
# Le champ "titre" des guides reste utilisé pour les listes, le menu et les données structurées.
# Les montants des accroches sont des calculs d'exemple, présentés comme tels.
CONVERSION = {
"lecteur-code-barres":{
 "h1":"Lecteur de codes-barres : arrêtez de perdre de l'argent à la caisse",
 "accroche":"Exemple : une erreur de 500 FCFA par jour à la caisse, c'est 15 000 FCFA par mois. Souvent plus que le prix d'un lecteur.",
 "encart_t":"Pas sûr que le lecteur marche avec votre caisse ?",
 "encart_p":"Dites-moi votre logiciel (ou Excel) et ce que vous scannez : je vérifie avant que vous payiez.",
 "encart_b":"Vérifier avec Pierre sur WhatsApp",
 "urgence":"Un lecteur réglé en QWERTY écrit des symboles à la place des chiffres. Deux minutes de vérification avant l'achat vous évitent un appareil inutile.",
 "wa":"Bonjour Pierre, je viens du guide Lecteur de codes-barres sur Laana.\nMon commerce : \nJe scanne à la caisse ou en rayon : \nMon logiciel de caisse (ou Excel) : ",
},
"imprimante-ticket":{
 "h1":"Imprimante de tickets : évitez celle qui reste dans son carton",
 "accroche":"58 ou 80 mm : si vous vous trompez de largeur, vous aurez une imprimante sans papier.",
 "encart_t":"58 ou 80 mm ? USB ou Bluetooth ?",
 "encart_p":"Envoyez-moi la photo de votre ticket actuel ou le nom de votre logiciel : je vous dis quelle imprimante et quels rouleaux prendre.",
 "encart_b":"Trouver la bonne imprimante avec Pierre",
 "urgence":"Gardez toujours un carton de rouleaux d'avance : une imprimante sans papier un samedi, c'est une caisse à la main.",
 "wa":"Bonjour Pierre, je viens du guide Imprimante de tickets sur Laana.\nMon commerce : \nJ'imprime depuis un ordinateur ou un téléphone : \nMon logiciel de caisse : \nLargeur de mon ticket actuel (si je sais) : ",
},
"onduleur-boutique":{
 "h1":"Onduleur : ne perdez plus votre journée de ventes à cause d'une coupure",
 "accroche":"Un onduleur coûte moins cher qu'un disque dur à remplacer et que les ventes du jour à ressaisir.",
 "encart_t":"Pas sûr de la puissance ?",
 "encart_p":"Envoyez-moi la liste de ce que vous branchez (ou une photo de votre multiprise) : je vous dis quelle puissance prendre.",
 "encart_b":"Calculer la bonne puissance avec Pierre",
 "urgence":"La prochaine coupure ne prévient pas. Un onduleur se choisit avant, pas le jour où l'ordinateur s'éteint en pleine vente.",
 "wa":"Bonjour Pierre, je viens du guide Onduleur sur Laana.\nMon commerce : \nCe que je veux brancher : \nDurée des coupures chez moi : \nMon budget (FCFA) : ",
},
"kit-solaire-boutique":{
 "h1":"Kit solaire pour boutique : continuez à vendre quand le courant part",
 "accroche":"Un panneau sans la bonne batterie, c'est du courant le jour et le noir le soir.",
 "encart_t":"Envie d'être sûr du calcul ?",
 "encart_p":"Dites-moi vos appareils et vos heures de coupure : je dimensionne le kit avec vous.",
 "encart_b":"Dimensionner mon kit avec Pierre",
 "urgence":"Un kit se prépare avant les longues coupures, pas pendant : la livraison et l'installation prennent du temps.",
 "wa":"Bonjour Pierre, je viens du guide Kit solaire sur Laana.\nMon commerce : \nMes appareils : \nHeures de coupure par jour : \nMon budget (FCFA) : ",
},
}
