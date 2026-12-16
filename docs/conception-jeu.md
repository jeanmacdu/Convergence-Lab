# Sam & Inès et la Boucle Temporelle — document de conception du jeu

Branche `jeu-complet`. Ce document fixe l'intrigue, les pièces, les quêtes et l'interface, et justifie chaque choix.

## 1. Sources

| Source | Ce qu'elle fixe |
|---|---|
| Brief de Lucine Marchand (Discord #général, 15/12) | Incendie, lycée peuplé de fantômes, boucle de 10 min (9 h → 16 h), sonnerie, cendres, journal d'Inès avec le dessin de Sam, défi d'Inès à définir, fin : défis + couple → monde humain |
| Sondage « IP Convergence Lab » (Aymeric, clos le 15/12) | *Sam & Inès et la Boucle Temporelle* gagnante (35 %) |
| Images de Sarah-Marie (15/12, 11 h 32) | Direction artistique : façade gothique d'automne, nuit, lune, fantômes ; hall voûté en pierre, grand escalier, lanternes, sol en damier, banc et plaid rouge, branches d'automne, blason au livre et aux lauriers |
| Branche `v1-poudlard` | Couloir gothique en 3D, deux mondes (fantôme / humain), deux élèves jouables |
| Pack « École de quartier » (fourni par l'équipe, 15/12) | 24 modèles de mobilier scolaire en GLB, en mètres (voir § 8) |

Tout ce qui n'est pas dans ces sources est marqué **proposition**, à valider par l'équipe.

## 2. Références

Des principes empruntés, rien de recopié.

| Œuvre | Ce qu'on prend |
|---|---|
| *Outer Wilds* (2019) | Seule la connaissance survit à la boucle. Le carnet relie indices et pistes. |
| *The Legend of Zelda: Majora's Mask* (2000) | Un couple à réunir avant la catastrophe (Anju et Kafei), le carnet des horaires, une horloge toujours lisible. |
| *The Sexy Brutale* (2017) | Les habitants rejouent leur journée à heure fixe : on apprend leurs horaires. |
| *Eternal Threads* (2021) | Un incendie, et des pièces qui changent à mesure qu'on répare le passé. Chez nous, les cendres disparaissent salle par salle. |
| *Return of the Obra Dinn* (2018) | Le carnet comme outil de déduction. |
| *Twelve Minutes* (2021) | Une boucle courte en temps réel tient si chaque essai apprend quelque chose. |
| *La Traversée du temps* (Hosoda, 2006) | Une lycéenne, le temps qui se répète, une romance qui se révèle tard. |

## 3. Pièces du lycée

Toutes sont modélisées dans Blender, en deux mondes, avec la lumière précalculée.

| Pièce | Rôle | Ce qu'on y trouve |
|---|---|---|
| **Hall d'entrée** (nouveau) | Point de départ de chaque boucle. La sonnerie y retentit à 9 h. | Voûtes de pierre, grand escalier à rampe de fer, lanternes, damier, banc et plaid rouge, branches d'automne, blason, porte d'entrée, **panneau d'affichage** (horaires du jour). Chez les fantômes, la porte d'entrée est bloquée par des gravats. |
| **Couloir** | La liaison entre les pièces | L'horloge du fond (arrêtée sur 16 h chez les fantômes), l'élève fantôme, les portes de la classe et de la bibliothèque |
| **Salle de classe** | Défi de Sam ; le tableau pour le dernier acte | Pupitres, tableau noir, cendres, journal d'Inès |
| **Bibliothèque** (nouveau) | Défi d'Inès. **Ouverte de 11 h à 14 h seulement** (proposition). | Rayonnages, tables de lecture, lampes, échelle, registre des prêts, cendres |
| **Cour d'entrée** (nouveau) | L'épilogue. On n'y sort qu'une fois la boucle brisée : dans le monde fantôme, la grande porte du hall est close et barrée par les gravats de l'incendie. | Façade gothique à pignon et tourelles (référence de Sarah-Marie), horloge du pignon qui a dépassé 16 h, allée pavée, arbres d'automne, réverbères, bancs, grille |

**Pourquoi des horaires.** La boucle est l'axe central. Une pièce ouverte à certaines heures oblige à planifier ses 10 minutes, et le panneau du hall apprend ces horaires (principe de *The Sexy Brutale* et de *Majora's Mask*).

## 4. Intrigue en trois actes

**Prologue.** Le lycée brûle. Sam et Inès se réveillent dans le hall, à 9 h, au son de la sonnerie, dans un lycée peuplé de fantômes (brief).

**Acte I — Comprendre la boucle.**
- Le panneau du hall donne les horaires du jour, dont ceux de la bibliothèque.
- L'élève fantôme du couloir fixe l'horloge du fond.
- L'horloge est arrêtée sur 16 h, l'heure où tout recommence.
- Ce qu'on en déduit : c'est à 16 h, sous l'horloge, que la boucle pourrait se briser.

**Acte II — Les défis**, qui font évoluer la relation (brief).
- **Défi de Sam : le journal d'Inès** (brief). Dans les cendres de la salle de classe, une page brûlée porte l'écriture d'Inès. Elle mène au journal. Sam l'ouvre et y trouve le dessin de lui.
- **Défi d'Inès : la fiche de prêt** (proposition). La bibliothèque n'est ouverte que de 11 h à 14 h. Inès y cherche le livre qu'elle emprunte toujours. Sur la fiche de prêt, après chacun de ses emprunts, il y a le nom de Sam : il le lisait juste après elle. C'est le miroir du défi de Sam : chacun découvre les sentiments de l'autre par une trace écrite.
- Chaque défi réussi efface les cendres de sa pièce, et ces cendres ne reviennent plus. Le lycée se répare sous les yeux du joueur (principe d'*Eternal Threads*).

**Acte III — Ensemble** (proposition). Il faut tout faire dans une même boucle de 10 minutes :
1. Sam dessine Inès au tableau ; à 16 h, le tableau est effacé.
2. Inès voit le dessin avant 16 h.
3. Ils se retrouvent sous l'horloge du couloir entre 15 h 30 et 16 h et se prennent la main.

À 16 h, la boucle ne recommence pas. Le lycée retrouve son état d'avant l'incendie, dans le monde humain (brief). Un écran de fin donne le bilan. La grande porte du hall s'ouvre alors sur la cour d'entrée : le joueur peut sortir du lycée avec Sam et Inès, sous l'horloge du pignon qui a enfin dépassé 16 h. PROPOSITION : le brief dit que tout le monde retourne dans le monde humain ; sortir par la porte le montre au lieu de le dire.

### Règle des deux mondes (demande du 15/12)

- Tant que la boucle tient, le lycée est le monde fantôme, et Sam et Inès y sont des fantômes, comme tous ceux qui s'y trouvent. Le joueur ne peut choisir ni le monde ni la forme de son personnage.
- Le monde humain n'apparaît qu'une fois : à la fin, quand les défis sont réussis et que Sam et Inès sont ensemble. Ils y retrouvent leur corps. C'est ce que dit le brief (« tout le monde retourne dans le monde des humains »).
- Avant la fin, le monde humain se devine pièce par pièce : une pièce « réparée » perd ses cendres. PROPOSITION, pour que le joueur voie son avancée sans quitter le monde fantôme.
- Les touches d'essai (E, F) ont été retirées du jeu. `?test` dans l'adresse rend la touche E aux développeurs.

### Les PNJ : ceux qui sont restés (demande du 15/12)

PROPOSITION. Le brief dit que le lycée est « rempli de fantômes » et qu'à la fin « tout le monde » retrouve le monde humain. Ces fantômes sont donc les autres victimes de l'incendie : quatre élèves et la bibliothécaire. Les mêmes personnes existent dans les deux mondes, fantômes pendant la boucle, vivantes après, exactement comme Sam et Inès.

- **Ils rejouent leur journée à heures fixes** (principe de *The Sexy Brutale* et de *Majora's Mask*). On apprend où les trouver ; ils traversent les murs pour changer de poste.
- **Chacun dit une chose utile**, jamais du décor muet. Une réplique par créneau, liée à une quête existante.
- **La bibliothécaire** vient de la planche de personnages de l'équipe (cardigan bordeaux, lunettes, cheveux gris). Elle explique pourquoi la bibliothèque n'ouvre que de 11 h à 14 h : c'est sa journée, qu'elle répète.
- Les noms (Mme Aubert, Théo, Jade, Lina, Malo) sont inventés et se changent dans `quetes.js`.

| PNJ | Où et quand (monde fantôme) | Ce que sa réplique apporte |
|---|---|---|
| Mme Aubert, bibliothécaire | Hall 9 h–11 h, comptoir de la bibliothèque 11 h–14 h, sous l'horloge 14 h–16 h | Les horaires de la bibliothèque (ouvre la piste), puis le registre |
| Théo | Hall 9 h–12 h, couloir 12 h–16 h | La sonnerie de 9 h ; le cahier rouge d'Inès sur son pupitre |
| Jade | Hall 9 h–13 h, couloir 13 h–15 h 30, sous l'horloge 15 h 30–16 h | Pourquoi personne ne sort ; venir à deux sous l'horloge (ouvre la piste de 16 h) |
| Lina | Salle de classe 9 h–13 h, couloir 13 h–16 h | Répondre à Inès au tableau ; le dire avant 16 h |
| Malo | Devant la bibliothèque 9 h–11 h, dans la bibliothèque 11 h–14 h, hall 14 h–16 h | L'ouverture à 11 h ; le livre qu'Inès et Sam empruntent tour à tour |

Dans le monde humain, on les retrouve dans le hall et la cour, avec une réplique d'épilogue chacun. L'élève fantôme du couloir (l'indice de l'horloge) reste telle qu'elle était.

### Souvenirs et enquête : trois quêtes facultatives (idées de l'équipe, 15/12)

Les trois idées notées par l'équipe sont en jeu. Elles ne conditionnent pas la fin (le brief ne demande que les défis et le couple) : elles donnent un rôle aux PNJ et une cause à l'incendie. Leur mise en forme est une **PROPOSITION**.

| Quête | Indice qui l'ouvre | Étapes | Ce qu'elle apporte |
|---|---|---|---|
| La photo de classe | Le cadre vide, salle de classe | Ramasser la photo près de l'estrade, puis la montrer aux cinq PNJ, dans l'ordre qu'on veut | Chacun raconte son dernier jour ; piste « la fumée venait du fond du couloir » |
| Le casier d'Inès | Le casier resté vert, couloir | Prendre la clé sur le banc du hall, ouvrir le casier **dans la même boucle** (à 16 h la clé retourne à sa place) | Les lettres jamais données et un second dessin de Sam |
| D'où est parti le feu | Le mur noirci sous l'horloge | Le mot de Mme Aubert (console du hall), les témoignages de la photo, puis le boîtier de l'horloge | Court-circuit de l'horloge à 16 h ; donne aussi la piste « sous l'horloge, avant 16 h » |

Justification : l'horloge arrêtée à 16 h et la boucle qui recommence à 16 h étaient déjà dans le jeu ; faire partir le feu de cette horloge relie les deux sans rien ajouter au lore. L'origine de l'incendie n'est pas dans le brief : c'est à valider avec l'équipe.

### L'enquête : observer, interroger, déduire (demande du 15/12, nuit)

Demande : moins de guidage, plus d'actions et de réflexion, une vraie histoire ; l'aide seulement au besoin, après 3 minutes par quête.

PROPOSITION — tout ce qui suit est un choix de conception à valider par l'équipe. Les données sont dans `assets3d/web/quetes.js`.

| Mécanique | Ce que fait le joueur | Pourquoi |
|---|---|---|
| Deux regards | Examine chaque indice avec Sam, puis avec Inès : chacun y laisse une pensée différente. | L'histoire d'amour se raconte par ce que chacun remarque, sans cinématique. Donne une raison de changer de personnage. |
| Sujets | Parle à un témoin et choisit un sujet parmi ses observations. Chacun ne sait que certaines choses. | « Chercher à qui demander » : le joueur apprend qui fréquente quoi. Théo donne une fausse piste (les lanternes). |
| Questions du carnet | Répond lui-même à trois questions, au lieu de recevoir la conclusion. | Principe de Return of the Obra Dinn : la déduction est l'action de jeu. |
| Leurres | Choisit le bon cahier parmi cinq, le bon livre parmi six. | « Se rappeler du livre à prendre » : la couleur, le rang, le titre et le classement viennent des témoins et du décor. |
| Coût d'une erreur | Une mauvaise réponse ou un mauvais objet ferme l'essai jusqu'à l'heure suivante de l'horloge. | Empêche d'essayer au hasard sans punir d'une boucle entière ; l'horloge du logo devient une ressource. |
| Coup de pouce | Après 3 minutes sans avancer sur une quête, « G » est proposé. Le halo n'apparaît qu'alors. | L'aide existe mais ne s'impose jamais. Remplace les halos automatiques du 15/12. |
| Carnet par quête | Clique une quête : ses indices, pensées, témoignages et questions. | Demande du 15/12 : des indices identifiables, rattachés à leur quête. |

Fil de l'histoire ajouté : une pensée au réveil de chaque boucle ; le cahier d'appel (« Absents depuis 16 h ») ; la fiche de « Cyrano » que Sam n'a prise qu'une fois ; Mme Aubert, qui avait signalé l'horloge et ne se le pardonne pas, jusqu'à ce qu'on lui apporte la preuve.

Limite : la difficulté n'a été jouée que par script. Elle doit être réglée après un essai à la main.

### Compagnon, PNJ, interface calme, son (demandes du 15/12, nuit)

- Sam et Inès sont un duo : celui qu'on ne joue pas suit l'autre au lieu d'attendre comme un PNJ. PROPOSITION : la réunion sous l'horloge devient une question de lieu et d'heure, plus de va-et-vient entre deux personnages.
- Les PNJ changent de pièce par les portes et le couloir (points de passage dans `index.html`, `PASSAGES`).
- Interface : l'objectif s'efface après 9 s, un message à la fois, menu complet sur l'écran titre, logo décliné en quatre formats (`assets3d/web/interface/`).
- Son synthétisé (Web Audio) : ambiance, motif musical avec écho (mineur, puis majeur à la fin), bruitages. PROPOSITION : l'écho sur chaque note est la traduction sonore du titre.

### L'incendie : cendres observables et effets (demande du 15/12, nuit)

- Quatre tas de cendres sont des observations (`cendre` dans `quetes.js`) : papier vite brûlé en classe, livres brûlés côté porte, traînée soufflée vers le hall, cendres grasses et fils de cuivre vers l'horloge. PROPOSITION : elles donnent le sens de propagation, donc la réponse à « d'où est parti le feu » sans la dire.
- Effets : braises et fumée sur chaque tas, flocons de cendre autour du joueur (systèmes de particules Babylon, éteints à plus de 13 m). Prologue : brasier puis pluie de cendres.
- Les indices ne brillent plus de loin : le repère n'apparaît qu'à portée d'interaction.

### Uniformes, journal rouge et réplique du réveil (Miro de l'équipe, 16/12)

Source : trois planches ajoutées par Lucine Marchand dans la zone « SÉRIE » du Miro, le 16/12. Ce sont des images générées (ChatGPT) : elles servent de **référence visuelle** seulement. Rien n'en est recopié ni intégré au jeu ; elles sont à noter au journal d'usage de l'IA comme « référence Miro de l'équipe ».

- **Uniformes.** Sam : blazer marine, pull gris, chemise blanche, cravate sombre, pantalon marine, chaussures sombres, une boucle d'oreille. Inès : chemise blanche, nœud marine, pull gris sans manches, jupe plissée marine, chaussettes hautes sombres. Toutes les teintes sont dans `assets3d/web/tenues.js` (`COULEURS`) : c'est le seul endroit à changer. **En suspens** : la fiche « Monde humain » du 15/12 montrait des bas verts ; en attendant la réponse de Lucine, la version marine et gris est appliquée.
- PROPOSITION. Les autres élèves gardent la base marine et gris mais sans blazer, avec une cravate ou un nœud de couleur et des cheveux d'une autre teinte. Justification : l'uniforme dit « même lycée », le détail qui change évite de les confondre avec Sam et Inès, que le joueur doit repérer de loin.
- Limite : la coupe de cheveux d'Inès reste le carré du modèle (teinte châtain seulement). Des cheveux ondulés aux épaules demandent un autre maillage.
- **Journal d'Inès.** C'est le livre à couverture rouge qu'elle serre contre elle sur la planche. Dans la salle de classe, le cahier rouge est d'un rouge franc avec un signet ; à l'écran, la page s'ouvre dans sa reliure rouge. PROPOSITION : la reliure et le signet sur la page, pour que l'objet 3D et l'interface se répondent.
- PROPOSITION — **« Pardon… On se connaît ? »** La réplique vient de la bande webtoon (baiser dans le hall, puis Sam ne reconnaît plus Inès). Dans le jeu, c'est la pensée de Sam au réveil de la boucle 2, la première fois qu'il revoit Inès après une remise à zéro : un instant il ne la reconnaît pas, puis tout lui revient. Justification : le jeu repose sur le fait que Sam et Inès gardent ce qu'ils ont compris (les indices restent d'une boucle à l'autre), alors que le webtoon montre l'oubli. Faire durer l'oubli une seconde garde la réplique et l'idée de la boucle qui efface, sans contredire la règle du jeu. Donnée : `reveils` dans `quetes.js`.

### Décor du monde fantôme (demande du 15/12)

Tous les matériaux du monde fantôme passent par un même traitement dans Blender (`fantomiser`, `couloir.py`) : saturation ramenée à un tiers, teinte refroidie vers le bleu, voile de suie large et léger, plaques carbonisées nettes et locales. Le papier et le bois brûlent plus que la pierre et le fer. La suie se densifie vers l'horloge du fond du couloir, où le feu a pris. Des dépôts de cendre sont posés au sol le long des murs et sur quelques meubles (bureau, tables, comptoir, banc). Les grands tas de cendre des pièces à réparer sont modélisés eux aussi (`amas`, `couloir.py`) : un monticule, des éclats, des débris calcinés, cuits avec la lumière. Ils remplacent les taches plates dessinées par le jeu, et s'effacent quand la pièce est réparée. Des casiers noircis, portes faussées, restent debout dans le couloir. Trois éléments gardent volontairement un reste de couleur pour rester repérables : le casier d'Inès, le registre des prêts et les objets de quête.

## 5. Ce qui rend le jeu ludique

- **La progression par la connaissance.** Indice (R) → piste → défi révélé. Un défi pas encore découvert apparaît en « ? ? ? » dans le carnet.
- **Le temps comme ressource.** L'horloge reste visible. La dernière demi-heure est signalée. Certaines pièces n'ouvrent qu'à certaines heures. Certaines étapes doivent se faire dans une même boucle.
- **La progression visible.** Les cendres disparaissent pièce par pièce, et le carnet indique « Lycée réparé : n / 3 pièces ».
- **Jouer à deux.** Avec C, on passe de Sam à Inès. L'autre reste là où on l'a laissé, et certaines actions demandent l'un ou l'autre.
- **Le bilan de fin.** Nombre de boucles, d'indices trouvés et temps total.

## 6. Interface : la direction « Echoes of Love » (demande du 15/12)

L'interface reprend l'écran titre de l'équipe (logo fait dans PhotoCraft). Elle tient en une palette et quatre signes, répétés partout.

- **Palette.** Nuit bleue `#070b14`, ivoire `#efe9dc`, braise `#e0662e` (le seul accent), braise claire `#ffb46a`, bleu spectre `#86a8ff` (réservé à l'écho et aux pièces réparées). Ce sont les couleurs du script du logo.
- **L'écho.** Les grands mots (titre, annonces, heure, carnet, pause) sont doublés d'un fantôme bleu décalé à gauche, comme « ECHOES » dans le logo.
- **Les filets.** Un mot en capitales espacées entre deux traits fins, comme « OF LOVE ». Les panneaux n'ont pas de cadre : un filet en haut, un en bas, qui s'effacent vers les bords. Angles vifs, pas de cartes arrondies.
- **L'horloge.** Le O du logo : anneau ivoire épais, graduations, aiguille des heures en braise. Elle flotte sur l'image, sans boîte. L'arc de progression est en braise.
- **Les braises.** Des étincelles montent sur l'écran titre, le prologue, la pause et les annonces. Rien n'est dessiné pendant le jeu.
- **Verre fumé.** Les panneaux gardent le flou de la scène (16 px), teinté de nuit. Une vignette assombrit les bords de l'image.
- **Polices.** Shippori Mincho (titres et récit) et Montserrat (libellés), les deux sous licence OFL, livrées avec le jeu et réduites aux caractères latins (17 Ko par graisse, 44 Ko pour Montserrat).
- **Écran titre.** Le logo de l'équipe sur le hall du jeu, flouté, avec la lueur de l'incendie par le bas. Une touche : le prologue. Une touche : la sonnerie, 9 h.

PROPOSITION (à valider par l'équipe) : les libellés en capitales très espacées et les listes sans boîte, pour que l'interface ressemble au logo plutôt qu'à un tableau de bord. Le logo n'est pas modifié : il est recadré et réduit à 2000 px.

- Défi ou piste en cours en haut à droite.
- Notifications sur le côté (nouvelle piste, nouveau défi, pièce réparée).
- Fiche d'indice et invite d'action en bas : « R · Examiner ».
- Carnet (J) : défis à gauche, indices et pistes à droite.
- Menu pause (Échap) : reprendre, carnet, commandes, son, recommencer la boucle, nouvelle partie. Écran de fin avec bilan.
- Écran de chargement avec progression réelle.

## 7. Technique

- Babylon.js (WebGL 2). Les décors sont en GLB, avec la lumière de Cycles cuite dans les textures.
- Collisions sur des boîtes exportées depuis Blender pour chaque meuble, plutôt que sur les maillages (voir `audit-performance-affichage.md`).
- Seules les lumières de la pièce où l'on se trouve sont allumées.
- Les quêtes sont des données (`assets3d/web/quetes.js`). Le dialogue reste dans le jeu, sans bibliothèque : inkjs (MIT) a été étudié et pourra servir si les dialogues grossissent.
- Aucune donnée personnelle, aucune sauvegarde hors du navigateur.

## 8. Intégration du pack « École de quartier »

Le pack fourni par l'équipe compte 24 modèles en GLB : mètres, axe Y vertical, textures de 512 px, de 240 à 20 000 triangles. Les modèles retenus sont copiés dans `assets3d/ecole/` et posés dans les scènes Blender par `ecole()` (dans `couloir.py`). Ils sont donc cuits avec la même lumière que le reste. Chez les fantômes, leurs couleurs sont assombries et refroidies.

| Modèle | Où | Pourquoi |
|---|---|---|
| Panneau d'affichage | Hall (c'est l'indice des horaires) ; salle de classe, mur sud | L'objet de l'indice existe en vrai dans le décor |
| Radiateur | Sous les ogives du hall, de la classe et de la bibliothèque | Un lycée en service, chauffé : détail du monde humain |
| Console, manuels, lampe | Hall, contre le mur nord ; manuels sur les tables de la bibliothèque | Remplissent le bas-côté sans masquer l'escalier |
| Plante | Hall, monde humain seulement | Chez les fantômes, rien de vivant |
| Corbeille, cartable | Hall, classe, bibliothèque | Traces du quotidien des élèves |

Écartés : le mur, le dallage, la porte, la fenêtre, la grille, le pilier, la colonne, l'escalier et le garde-corps. Ils sont trop modernes pour le lycée gothique, qui a déjà les siens, modélisés d'après les images de Sarah-Marie. Pupitre, chaise, banc, tableau, casiers et bibliothèque doublent ceux déjà en place. On pourra les échanger si l'équipe préfère ce style.

## 9. Intégration du pack « Végétation + sols » (15/12)

Le pack contient quatre matières de sol (pavés humides, gravier, pelouse, sous-bois : textures répétables et plans GLB de 2 × 2 m), des dalles isométriques 2D et des végétaux peints en PNG (arbres, massifs, version de nuit).

| Élément du pack | Usage dans le jeu |
|---|---|
| Textures de sol | Matières de la cour dans Blender : allée et parvis en pavés, bandes de gravier sous les bancs, pelouse, sous-bois au pied des arbres. Cuites avec la lumière. |
| Arbres et massifs (PNG) | Référence seulement (essences, teintes, silhouettes). Dans le jeu, tout est modélisé dans Blender (`cour.py`) : six arbres (érable, chêne, bouleau, sorbier) avec tronc, branches et feuilles, haies le long des murets, buis, lierre, fougères, herbes, graminées, rochers, tas de feuilles. |
| Dalles isométriques, atlas 2D, arbres de nuit | Non utilisés : le jeu est en 3D, et la cour n'existe que de jour, une fois la boucle brisée. |
| Scripts `export.cjs`, `surfaces.cjs` | Non exécutés, non copiés. |

Limite à connaître : la végétation est stylisée. Les feuilles sont de petites facettes, environ 70 000 en tout, qui se partagent une seule texture de 4096 px : de très près, le feuillage est doux, moins net que la pierre. La cour pèse 17,5 Mo et 138 850 triangles.
