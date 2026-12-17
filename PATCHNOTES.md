# Notes de version — branche `a-tester`

Jeu : « Echoes of Love — Sam & Inès · La Boucle Temporelle » (Babylon.js, décors Blender).
Pour lancer : `python3 -m http.server 8765 --directory assets3d/web`, puis ouvrir `http://localhost:8765/`.

Le détail des mesures est dans `docs/audit-performance-affichage.md`, les choix de conception dans `docs/conception-jeu.md`.


## 17 décembre 2026, après-midi — dépôt rangé

- La racine ne garde que `README.md`, `PATCHNOTES.md`, le jeu et ses sources (`assets3d/`) et la documentation (`docs/`). Le README commence par l'URL de jeu en ligne et un tableau « Où trouver quoi ».
- Déplacés : `DEPLOIEMENT.md` → `docs/deploiement.md` ; le one-pager → `docs/pitch/` ; les 19 diapositives JPG de l'ancien pitch (15/12) → `docs/pitch/ancienne-version-15-dec/` ; les premières planches 2D (`assets/`) et le dossier des assets → `docs/visuels/` ; les rendus 4K, le plan de film et la bande webtoon → `assets3d/rendus/`.
- Le jeu n'a pas bougé (`assets3d/web/`) : le serveur, l'URL publique, le Docker et la CI de l'équipe en dépendent.
- Le site de l'équipe (Next.js, branche `development`) rejoint `a-tester` : `frontend/`, `docker-compose*.yaml`, la CI `.github/workflows/build-and-push.yaml` (l'étiquette `latest` suit désormais `a-tester`), et le `dockerfile` / `nginx.conf` du jeu. Seuls ces fichiers sont repris : le reste de `development` contient une version plus ancienne du jeu, qui aurait remplacé l'actuelle.
- Serveur : `url.sh` redonne l'adresse publique (il la lit auprès du tunnel, sans le redémarrer).
## 17 décembre 2026 — plantage sur Safari mobile (mémoire)

- Sur iPhone, Safari fermait la page après le chargement (« Un problème récurrent est survenu »). Cause mesurée : les décors sont des atlas 4096 × 4096, soit environ 2,2 Go de textures en mémoire vidéo.
- Sur téléphone et tablette (écran tactile), le jeu charge maintenant des copies des modèles à textures réduites (`assets3d/web/mobile/`, 45 Mo au lieu de 79 Mo à télécharger) et plafonne les textures à 1024 px : environ 0,3 Go en mémoire, estimation faite dans le navigateur en vue portable. `assets3d/glb_mobile.py` régénère ces copies.
- Sur ordinateur, rien ne change (textures 4096). `?textures=1024` force le mode allégé, `?textures=4096` le mode complet.
- Non vérifié : un vrai iPhone. Le correctif vise la cause la plus probable ; seul un essai sur l'appareil le confirme.

## 17 décembre 2026 — jouable au doigt, affichage sans débordement

**Portable et tablette (écran tactile)**
- Commandes à l'écran : un bâton à gauche pour marcher (au bord du cercle, on court), et à droite les boutons Agir, Sauter, Élève et Carnet, plus un bouton pause. Glisser ailleurs sur l'écran fait tourner la vue. Sur ordinateur, rien ne change : ces commandes n'apparaissent pas.
- L'invite (« Ouvrir la porte », « Parler à Lina »…) se touche directement. Toucher l'objectif donne le coup de pouce quand il est proposé.
- Le carnet et les dialogues ont un bouton Fermer. Les pages du décor se referment d'un toucher.
- Les textes nomment les boutons de l'écran au lieu des touches du clavier : consignes d'apprentissage, objectif, commandes de l'écran titre, prologue (« Toucher l'écran »), coups de pouce.

**Affichage, sur tous les formats** (vérifié en 375 × 812, 360 × 640, 812 × 375 couché, 768 × 1024, 1280 × 720 et 1440 × 900, écran par écran, sans aucun débordement ni chevauchement)
- « CONVERGENCE LAB » tient sur une ligne en portrait.
- Les notifications ne recouvrent plus l'invite ni la consigne. Sur portable, elles prennent la place de l'objectif le temps de s'afficher.
- Les sujets d'un dialogue passent en une colonne sur portable : plus de mots coupés.
- L'annonce d'une boucle (« 09:00 ») s'efface quand on lit un dialogue, une fiche ou le carnet.
- Plus aucune superposition : les titres n'ont plus leur double bleu décalé (« écho »), seulement un halo. L'annonce d'une boucle se place au-dessus de l'élève, jamais sur lui, et l'objectif s'efface le temps qu'elle s'affiche.
- Écrans peu hauts (téléphone couché, petit Android) : crédits, commandes, prologue, menu pause, pages du décor et fiches tiennent dans l'écran et défilent au besoin. L'heure et l'objectif s'effacent pendant une lecture.

**Pas encore fait**
- Le bâton n'a été essayé qu'en émulation (navigateur en mode portable). Un essai sur un vrai téléphone reste à faire, surtout pour la fluidité du rendu 3D (79 Mo à charger).

## 16 décembre 2026, midi — uniformes, journal rouge, réplique du réveil

- **Uniformes marine et gris** pour Sam (blazer, pull, chemise, cravate, boucle d'oreille) et Inès (chemise, nœud, pull sans manches, jupe plissée, chaussettes hautes). Les autres élèves ont la même base, sans blazer, avec un accessoire de couleur. Toutes les teintes se règlent dans `assets3d/web/tenues.js`.
- Les modèles 3D ne sont pas modifiés : une carte de zones par modèle (`assets3d/web/tenues/`, 290 Ko en tout) est colorée au chargement. `assets3d/tenues_zones.py` régénère ces cartes.
- **Journal d'Inès** : cahier rouge franc avec signet dans la salle de classe, page ouverte dans sa reliure rouge. La page ne dépasse plus de l'écran en 720p.
- **« Pardon… On se connaît ? »** : pensée de Sam au réveil de la boucle 2 (PROPOSITION, voir `docs/conception-jeu.md`).
- Mesures (hall, 2560 × 1440, poste de travail) : 75 images par seconde dans les deux mondes, comme avant. Dossier du jeu : 118 Mo.
- Non testé : une partie complète avec les nouvelles tenues, la forme fantôme des élèves de près, un autre navigateur que celui de l'application. Les rendus des personnages dans le pitch deck, le storyboard et le kit montrent encore les anciennes tenues. La coupe de cheveux d'Inès n'a pas changé (teinte seulement).
- En suspens : marine ou vert pour les bas (question posée à Lucine).

## 16 décembre 2026, midi — corrections après le test de jeu complet

Corrigé (chaque point vérifié dans le navigateur intégré, console sans erreur) :

1. **Questions du carnet** : une question n'apparaît plus qu'avec tous ses déclencheurs, et seulement quand sa quête est découverte et commencée. Elle se range sous le titre de sa quête (plus jamais sous « D'où est parti le feu »). « Comment Sam peut-il répondre ? » demande le journal d'Inès **et** d'avoir parlé à Lina (nouvelle piste « Sam regarde toujours le tableau »). L'énigme de la boucle demande l'horloge arrêtée **et** que Jade en ait parlé (en lui montrant l'horloge, ou à 15 h 30 sous l'horloge : piste « Personne n'y est jamais venu à deux »). Les deux attendent que le défi « Ensemble » soit ouvert. À l'ouverture, le carnet va sur la quête qui a une question en attente.
2. **Carnet** : cliquer une réponse ne fait plus remonter les panneaux ; on atteint « Conclure » sans redéfiler.
3. **Le temps s'arrête pendant la lecture** : carnet, fiche, page (journal, fiche de prêt, photo, lettres, dessin au tableau) et dialogue. L'heure passe au bleu du spectre tant qu'elle est suspendue.
4. **Chevauchements** : « C'est fait » et « Défi réussi » attendent que la fiche ou la page soit refermée. Sur l'écran titre, le menu n'apparaît qu'une fois l'avertissement effacé. La pensée du réveil arrive après la fin de l'annonce de 9 h.
5. **« Prendre Le Grand Meaulnes »** : le livre pris (et la photo ramassée) quitte sa place ; la consigne disparaît.
6. **Tableau** : on peut le dessiner ou le regarder depuis tout l'avant de la classe, entre les derniers pupitres et le tableau.
7. **Fantômes** : élève fantôme et PNJ suivent une grille de marche tirée des zones du lycée et des fichiers `…_collisions.json` (chemin A*). Ils contournent les étagères, les tables et les chaises de la bibliothèque. Malo ne se pose plus dans une chaise. Un fantôme qui passe entre la caméra et le personnage s'estompe.
8. **Double porte en ogive du fond du couloir** : « Porte verrouillée » quand on s'en approche, une fiche avec R. Quand le personnage a le dos au mur, la caméra pivote d'elle-même vers le côté le plus dégagé au lieu de rester collée dans sa nuque.
9. **Porte de la salle de classe** : pendant la première mission, une lueur de braise filtre sous la porte (elle disparaît dès qu'on l'ouvre).
10. **Touche G** : sans coup de pouce disponible, une fiche répond « Pas de coup de pouce pour l'instant ».
11. **Attendre 16 h** : Sam et Inès côte à côte sous l'horloge, R fait filer le temps (×36). Il s'arrête à 15 h 30 pour le rendez-vous, puis, la main prise, mène à 16 h et à la fin. Bouger ou appuyer de nouveau sur R l'arrête.
12. **Conclusion de l'enquête du feu** : choix fait, réversible : la conclusion **ne cite que ce que le joueur a trouvé**. Les preuves sont le mur noirci, le mot de Mme Aubert, et la fumée venue du fond (témoignage de Lina ou de Malo, ou cendres du couloir). Exemple avec le seul mur noirci : « Le mur le plus noir : c'est l'horloge. » Pour exiger au contraire toutes les preuves avant que la question n'apparaisse, passer `exigerPreuves` à `true` dans `quetes.js` (question `q_feu`). La piste « p_cause » ne cite plus de preuves.

Pas corrigé, ou à surveiller :

- Les PNJ de la classe et de la bibliothèque se tiennent parfois tout contre un pupitre : leur place d'arrêt n'a pas changé, seul le trajet évite le mobilier. Les portes, elles, se traversent toujours (ce sont des fantômes).
- La caméra ne se décolle seule que si le joueur est immobile et n'a pas touché la souris depuis 1,8 s ; dans un coin très étroit, elle peut encore se rapprocher.
- Le temps reste aussi suspendu pendant les quelques secondes où une fiche est affichée, même si l'on marche.
- Le test a été joué en grande partie par script dans le navigateur intégré (téléportations, touches simulées, rendu image par image), car le panneau était masqué. Une partie entière à la main, de 9 h à la fin, reste à faire.

## 16 décembre 2026, fin de matinée — kit de la charte graphique

- `docs/charte-graphique/echoes-of-love-charte-graphique.zip` (36 Mo, 122 fichiers) : tous les éléments de la charte **sans fond**, repris de l'interface du jeu. Il contient les logos et le sceau, l'horloge en SVG et en PNG 2048 px (16 h, 9 h, version nuit, trois états de l'arc de la boucle), l'écho, les filets, le verre fumé, les touches, les repères de cadre, les pastilles de plan et la frise de la boucle. S'y ajoutent des calques 4K (braises, halos, vignette), la palette (CSS, JSON, GPL, SVG), les polices avec leur licence OFL, les maquettes 3D et les personnages.
- `LISEZ-MOI.md` décrit les quatre signes, les couleurs et les règles de mise en page ; `generer_kit.py` régénère le kit.
- **Logos pour fond clair** : chaque logo (complet, compact, mot « Echoes », sceau) existe aussi en `-fond-clair` (nuit, écho spectre, braise) et en `-monochrome-nuit` (une couleur, pour l'impression). Les autres éléments ivoire restent faits pour un fond sombre, sauf l'horloge `horloge-16h-nuit`.
- Dans Canva, les brouillons d'import du pitch deck sont passés à la corbeille ; seul le deck final reste.

## 16 décembre 2026, matin — pitch deck du jeu refait (analyse de marché), storyboard aux codes de l'interface

- **Pitch deck du jeu, 29 pages**, dans Canva (modifiable) : https://www.canva.com/d/lRAKANghNV8tzy9 — exports dans `docs/pitch/` (`echoes-of-love-pitch-deck.pdf` et `.pptx`). Il remplace le deck de 19 pages ; les fichiers `-canva` sont retirés. Les 19 images `echoes-of-love-NN.jpg` restent celles de la version du 15 décembre.
- Plan du deck, repris des documents d'exemple du Lab (fiche du jeu, partis pris, piliers, boucle de jeu, parcours, fiches personnages, chaîne de fabrication) : le jeu (pages 1 à 9), la 3D (10 et 11), la forme (12 et 13), **l'analyse de marché (14 à 21)**, l'avancement (22), le storyboard en douze plans (23 à 27), les sources (28), les crédits (29).
- **Analyse de marché** : taille (monde et France), public français, neuf jeux comparables, grille de positionnement, distribution et prix, passerelle webtoon, synthèse. Chaque chiffre porte sa source en bas de page et la page 28 les récapitule. Les rapports d'origine (SELL, Newzoo) n'ont pas pu être ouverts : les chiffres sont cités par l'article qui les relaie, lu le 16 décembre 2026. La cible, le prix et le canal sont des **propositions** de l'équipe, signalées comme telles ; la durée de partie (30 à 45 minutes) est une estimation.
- **Charte reprise de l'interface du jeu** dans les deux livrables : panneaux de verre fumé, horloge du logo (l'arc suit la pagination), filets, titres en écho, couleurs nuit / ivoire / braise / spectre, Shippori Mincho et Montserrat.
- **Storyboard** (`docs/storyboard/`) refait dans DesignCraft avec ces codes : 6 planches A3, texte agrandi, frise de la boucle sur chaque acte. Le PDF est exporté par DesignCraft, images non compressées.
- **Maquettes 3D** (`docs/visuels/3d/`) : les neuf coupes sont ré-étalonnées (monde fantôme éclairci, halo de couleur) pour rester lisibles sur fond de nuit. Elles figurent dans le deck et le storyboard.
- Contrôles faits : toutes les pages des deux PDF relues en image ; recherche automatique de textes qui se chevauchent dans les PDF exportés (aucun, hors l'écho voulu du titre du storyboard).
- Aucun changement dans le jeu lui-même.

## 16 décembre 2026 — pitch deck Canva, storyboard DesignCraft, maquettes 3D

- **Maquettes 3D** (`docs/visuels/3d/`) : coupes isométriques des quatre pièces dans les deux mondes et de la cour, plus quatre personnages, rendues dans Blender à partir des fichiers GLB du jeu (`rendu_maquette.py`). Fond transparent.
- **Pitch deck dans Canva** (19 pages, modifiable) : https://www.canva.com/d/-yfCZBiehhjHLep — exports dans `docs/pitch/` (`echoes-of-love-pitch-deck-canva.pdf` et `.pptx`). Toutes les images sont des captures du jeu ou des maquettes 3D ; les images générées par Canva à l'import ont été retirées.
- **Storyboard mis en page dans DesignCraft** (`docs/storyboard/`) : 6 planches A3 — couverture, univers 3D (lieux et personnages), puis douze plans en quatre actes. `echoes-of-love-storyboard.pdf` est exporté par DesignCraft ; `echoes-of-love-storyboard.idml` est le document source, `Links/` ses images.
- Limites connues : dans Canva, la police de titre est une serif de remplacement (Shippori Mincho n'y est pas) ; dans DesignCraft, seule la graisse Regular de Shippori Mincho est disponible ; les liens d'images de l'IDML sont des chemins absolus de la machine de travail (à relier depuis `Links/` sur un autre poste).

## 15 décembre 2026 — pitch deck, storyboard et visuels du monde fantôme

- Pitch deck et storyboard (19 diapositives, direction artistique du jeu) : https://claude.ai/artifact/2sNrDFRPnG8CBdBMwwgWaL (privé, à partager depuis la page).
- `docs/visuels/` : quatre vues du monde fantôme prises dans le jeu (hall, couloir et cendres, salle de classe, bibliothèque), en 1280 × 720.
- Les deux maquettes de la cour fantôme ont été éclaircies pour rester lisibles sur un écran. Ce sont des maquettes : cet extérieur n'existe pas dans le jeu.
- `docs/pitch/` : le deck en PDF et ses 19 pages en 3840 × 2160, exportées avec PhotoCraft, à importer dans Canva ou DesignCraft.
- Aucun changement dans le jeu lui-même.

## 15 décembre 2026, nuit — l'enquête

Le jeu ne dit plus où aller. On observe, on interroge, on déduit ; l'aide n'arrive que si on la demande.

### Ce qui change pour le joueur

- **Deux regards.** Sam et Inès ne remarquent pas la même chose. Chaque indice se regarde deux fois, et chacun y laisse une pensée : c'est par là que l'histoire se raconte.
- **Interroger.** Parler à quelqu'un ouvre un dialogue. On choisit un sujet parmi ce qu'on a observé (touches 1 à 9 ou clic). Chacun ne sait que certaines choses : il faut trouver à qui demander. Théo se trompe sur l'origine du feu.
- **Déduire.** Le carnet pose trois questions (comment répondre à Inès ; où, quand et comment briser la boucle ; d'où le feu est parti). On choisit, on conclut. Une erreur ferme la question jusqu'à l'heure suivante de l'horloge.
- **Choisir.** Cinq cahiers sur les pupitres, six livres au fond de la bibliothèque. Le bon n'est pas désigné : il faut se rappeler la couleur, le rang, le titre, le classement par auteur. Une erreur coûte une heure.
- **Plus de liberté.** La clé du casier est à sa place dès le début : qui fouille la trouve sans qu'on le lui dise. Les étapes à venir d'une quête ne sont plus affichées.
- **L'aide, seulement au besoin.** Plus aucun halo ne montre le chemin. Après 3 minutes sans avancer sur une quête, « G · coup de pouce » apparaît : le joueur choisit de le demander, et seulement alors le texte d'aide et le halo s'affichent.
- **Le carnet par quête.** On clique une quête à gauche : à droite, ses questions, ses indices, les pensées de Sam et d'Inès, et ce que les témoins en ont dit.
- **Dialogues et fiches refermables** : Échap, R, le bouton « Fermer », ou simplement s'éloigner. Une fiche reste affichée le temps de la lire.
- **L'histoire avance.** Une pensée au réveil de chaque boucle ; Mme Aubert change de discours quand on lui apporte la preuve que son mot disait vrai.

### Son vérifié : un seul fond sonore à la fois

- **Sonnerie** : l'enregistrement fourni par l'équipe (« School Bell Longer ») remplace la sonnerie synthétisée. Elle sonne seule : la musique se coupe net et ne reprend qu'après. À la fin, elle est raccourcie à 3 s, puis vient l'accord final.
- **Jamais deux musiques ensemble** : le fond et le morceau des défis ne se croisent plus, l'un s'éteint avant que l'autre ne monte. Le vent et le bourdon synthétisés sont retirés.
- **Bruitages** : les jingles (indice, réussite, erreur…) passent l'un après l'autre, un même son ne part pas deux fois d'affilée, et rien ne sonne par-dessus la sonnerie. Le brasier du prologue se tait dès qu'on entre en jeu. La pause suspend la sonnerie.
- **Vérifié par script** : état sonore relevé toutes les 50 ms sur une partie (titre, prologue, sonnerie, exploration, défi, pause, fin) : aucun instant avec deux fonds sonores. Partie complète rejouée jusqu'à la fin, sans erreur. Rien n'a été écouté à l'oreille.
- **Visuels** : captures 2560 × 1440 du monde humain dans `docs/visuels/` (cour, hall, couloir, salle de classe, bibliothèque). Les fichiers « maquette » sont un étalonnage de nuit appliqué à la cour : l'extérieur du monde fantôme n'existe pas dans le jeu.

### Point jaune de proximité, crédits

- **Le point jaune revient, mais seulement de près** : une petite lueur sur les indices et les objets, qui naît à 3,4 m, est pleine à 2 m et se renforce à portée d'interaction. Elle n'apparaît que dans la pièce où l'on se trouve et passe devant son support (elle était jusque-là noyée dans le mur ou le meuble).
- **Crédits** : « Developed by Juste1MecChill » au centre, avec son avatar, au-dessus du reste.

### Musique, carnet, crédits

- **Deux morceaux fournis par l'équipe**, en fondu enchaîné : « Mysterious Melody Loop » (ncone) en fond pendant l'exploration, « Funny Comedy Sneaky Music » (mfcc) quand un défi se joue (à moins de 6 m de ce que demande l'étape en cours d'un défi, ou carnet ouvert sur une question à trancher — PROPOSITION). Ils se taisent en pause et à la fin. Le motif synthétisé ne revient qu'à la fin, en majeur. Licence des deux fichiers à confirmer par l'équipe.
- **Carnet** : les questions ouvertes passent en tête, dans un bloc « À trancher », quelle que soit la quête ouverte. « Sam répond à Inès » a son étiquette, une phrase de contexte et ses cinq réponses en liste. Les cartes de quête signalent une question en attente, et l'objectif à l'écran aussi.
- **Crédits** : écran refait (cadre, musiques, sons, décors, moteur, polices).

### Ouverture et apprentissage

- **Cartons d'ouverture** pendant le chargement, comme dans les jeux indépendants : « Efrei Bordeaux · Convergence Lab présente », puis le cadre (un jeu réalisé en une semaine, du 14 au 18 décembre 2026), puis l'avertissement (le sujet, casque conseillé, aucune donnée collectée). Une touche ou un clic passe au suivant. Textes dans `quetes.js` (`ouverture`), PROPOSITION à relire par l'équipe.
- **Apprentissage en jeu** : une seule consigne à la fois en bas de l'écran pendant la première boucle (marcher, courir, examiner, changer d'élève, carnet, parler). Chacune s'efface dès qu'on l'a faite ; rien ne dit où aller.
- **Plus aucune flamme dans le monde fantôme** : seulement des cendres et des braises qui rougeoient, avec quelques étincelles et un filet de fumée. Le tas du couloir, vers l'horloge, est le plus chaud. Les flammes restent réservées au prologue.
- **Correctif** : le dernier carton d'ouverture restait affiché par-dessus l'écran titre. Il s'efface maintenant complètement avant l'arrivée du logo.

### L'incendie se voit et s'observe

- **Les cendres s'examinent** : quatre tas (salle de classe, bibliothèque, deux dans le couloir) racontent par où le feu est passé. Ils se rangent sous l'enquête « D'où est parti le feu » et aident à répondre à sa question. Ils disparaissent avec la réparation de la pièce.
- **Effets en jeu** : chaque tas est un foyer qui couve encore. Lit de braises qui rougeoie par vagues, flammèches, étincelles qui montent en zigzag, fumée, lueur orangée au sol ; des flocons de cendre tombent autour du joueur tant que la boucle tient. Tout s'arrête dans une pièce réparée et à la fin. Coût mesuré : 4,0 ms par image dans le couloir avec 7 foyers actifs et 616 particules (maximum 8,8 ms).
- **Prologue** : de vraies flammes, dessinées par un shader de feu (bruit fractal). Elles montent d'un coup, tiennent cinq secondes, puis retombent et couvent sous une pluie de cendres, avec un grondement et des craquements synthétisés. Le texte complet est affiché en 3 secondes ; l'icône est l'horloge du logo, sans fond.
- Les fiches et les dialogues apparaissent presque instantanément (0,14 s au lieu de 0,35 s).
- **Plus de point lumineux vu de loin** : un indice ne se signale que lorsqu'on est à portée de l'examiner, et un objet ne pulse que lorsqu'on peut le prendre. Il faut chercher.
- Le panneau des commandes ne s'ouvre plus tout seul au début : il est dans le menu de l'écran titre et sous la touche H.

### Sam et Inès ensemble, PNJ qui passent par les portes

- **L'élève qu'on ne joue pas n'est plus un PNJ planté là** : il accompagne l'autre. Il suit ses pas (donc les mêmes portes), marche un peu de côté pour ne pas boucher la vue, presse l'allure s'il est distancé, s'arrête à deux pas.
- **Les PNJ ne traversent plus les murs.** Pour changer de pièce ils sortent par la porte, longent le couloir, entrent par la porte. Ils ne partent plus tous au même instant, ralentissent en arrivant, et attendent si le joueur est devant eux.

### Interface : une chose à la fois

Principes repris de jeux d'aventure connus, sans rien en copier : un affichage qui s'efface quand on n'en a pas besoin, un carnet comme seul écran d'information, un message à la fois.

- **Écran titre avec un vrai menu** : Commencer, Commandes, Options (son, vitesse de la caméra), Crédits. Flèches ou Z/S, Entrée, ou la souris.
- **Menu pause** : logo, Reprendre, Carnet, Commandes, Son, Caméra, Recommencer la boucle, Écran titre. Navigable au clavier.
- **Le logo décliné** : complet sur l'écran titre ; compact (ECHOES / OF LOVE) en pause et à la fin ; le mot seul dans l'en-tête du carnet ; le sceau à l'horloge sur le prologue et l'onglet. Exports faits avec PhotoCraft.
- **Moins d'informations à l'écran** : l'objectif apparaît quand il change puis s'efface (J ou H le rappellent) ; le rappel des touches disparaît après 40 s ; les messages passent un par un au lieu de s'empiler ; la ligne « monde fantôme » est retirée.

### Son

Tout est synthétisé dans le navigateur : aucun fichier, aucun droit à gérer.

- **Ambiance** : vent dans le lycée vide, bourdon grave.
- **Musique** : un motif de boîte à musique en mineur, chaque note revenant en écho. Quand la boucle est brisée, le bourdon se tait et le motif passe en majeur.
- **Bruitages** : pas (plus sourds en fantôme, plus rapprochés en courant), réception d'un saut, grincement de porte, serrure qui résiste, indice, page, clé, murmure des témoins, bonne et mauvaise déduction, coup de pouce, aspiration de 16 h, accord de fin, clics de menu. La sonnerie existait déjà.
- Le réglage « Son » des menus coupe tout.

### Porte d'entrée du hall (corrigé)

- Bande noire en damier en haut de la porte : les vantaux montaient dans le tympan, sur le même plan. Ils s'arrêtent dessous.
- Traits noirs le long des montants : le cadre de pierre était à fleur du mur. Il dépasse maintenant de 6 cm.
- Jour entre les deux vantaux : fermé. La poutre tombée ne traverse plus le sol.
- Hall recuit dans les deux mondes.

### Vérifié

- Chaque mécanique rejouée par script : regards, sujets, quatre façons de fermer un dialogue, faux cahier et faux livre (blocage puis déblocage à l'heure suivante), les trois questions (erreur puis bonne réponse), coup de pouce à 3 minutes et halo, quête principale jusqu'à la fin, casier, origine du feu.
- Porte d'entrée contrôlée à l'écran après recuisson, monde fantôme et monde humain.
- Compagnon : suit à 2,3 m en marche, s'arrête à 1,5 m, aucun rappel de sécurité. PNJ : trajets hall → couloir → bibliothèque relevés pièce par pièce.
- Menus : navigation au clavier rejouée (titre, options, commandes, pause). Sons : les 14 bruitages se déclenchent sans erreur, contexte audio actif.

### Limites

- Personne n'a encore joué cette version à la main : la difficulté réelle (trop dur, trop simple) reste à régler avec l'équipe. Les réglages sont dans `quetes.js` (`aideApres`, réponses, textes).
- Le coût d'une erreur (une heure d'horloge, environ 1 min 25 réelle) est une proposition.
- Les cahiers et les livres sont des formes simples colorées.
- **Le son n'a pas été écouté** : il est vérifié par script (déclenchement, absence d'erreur), pas à l'oreille. Volumes et timbres sont à régler en l'écoutant.
- À l'intérieur d'une pièce, les PNJ vont encore en ligne droite et peuvent traverser un meuble. Le compagnon ne subit pas les collisions.

## 15 décembre 2026, soir

### Interface : la direction artistique du logo

- Le jeu s'ouvre sur l'écran titre « Echoes of Love » (logo de l'équipe, exporté depuis ses sources PhotoCraft), posé sur le hall du jeu flouté, avec la lueur de l'incendie et des braises qui montent. Une touche : le prologue. Une touche : la sonnerie, 9 h.
- Toute l'interface suit la même palette : nuit bleue, ivoire, braise orange pour seul accent.
- Quatre signes reviennent partout : l'écho bleu derrière les grands mots, les filets fins autour des libellés, l'horloge du logo (anneau ivoire, aiguille braise) en haut à gauche, les braises sur les écrans de pause et d'annonce.
- Les panneaux sont en verre fumé à angles vifs. Le carnet et le menu pause sont des listes sans boîtes.
- Polices livrées avec le jeu : Shippori Mincho et Montserrat (licence OFL, textes dans `assets3d/web/polices/`).

### Décors : de la 3D à la place des images plates

- La végétation de la cour est modélisée dans Blender : six arbres avec tronc, branches et feuilles, haies, lierre, fougères, herbes, rochers, tas de feuilles. Les images dressées ont été retirées.
- Les tas de cendres du monde fantôme sont modélisés (monticule, éclats, débris calcinés) et cuits avec la lumière. Ils disparaissent quand la pièce est réparée.
- Les quatre pièces du monde fantôme et la cour ont été recuites en 4K.

### Fluidité

- Blocage de 242 ms en entrant dans la salle de classe : corrigé (6 ms).
- Blocage de 165 ms à la fin du jeu, quand les PNJ redeviennent humains : corrigé (4 ms).
- Les matériaux sont préparés pendant le chargement, plus à la première vue.
- Portes, indices, carnet, changement de personnage, saut, fin de boucle : aucun blocage mesuré.

### Déplacements et collisions

- On ne peut plus grimper aux murs en sautant contre eux.
- On ne monte plus sur le mobilier ni sur les appuis de fenêtre.
- Chaque pièce a sa zone autorisée : au bord on glisse, et en cas de sortie le personnage revient à sa dernière position sûre.
- La caméra ne sort plus par une fenêtre ni à travers un mur.
- L'escalier du hall est fermé : c'est un décor, il n'a jamais porté le joueur.

### Caméra

- Angle borné : plus de vue plongeante ni de vue sous l'horizon.
- Rotation verticale plus lente que l'horizontale, élan plus court quand on relâche la souris.
- La vue attend 1,8 s avant de revenir derrière le personnage.
- Un saut ne secoue plus l'image : le suivi vertical est amorti.

### Consommation

- Environ 60 images par seconde au plus, 20 sur l'écran titre, 12 en pause.
- Jamais plus de pixels qu'une image 4K, même sur un écran 5K.

### Vérifié

- Robot de test (marche, course, sauts au hasard) : 10 500 images dans les quatre pièces et la cour, aucune sortie du décor.
- Les 9 indices restent accessibles ; la quête principale se rejoue jusqu'à la boucle brisée et la sortie dans la cour.
- 38 fichiers de texture lisibles et aux bonnes tailles, 126 textures chargées.

### Limites connues

- Tests faits par script : personne n'a encore joué dix minutes à la main sur cette version, et le ressenti de la caméra à la souris reste à valider par l'équipe.
- Non testé : autre ordinateur, téléphone, écran 4K physique, Safari, Firefox.
- La végétation est stylisée ; de très près, le feuillage est plus doux que la pierre.
- La suie des murs reste après la réparation d'une pièce : seuls les tas de cendres disparaissent.
- Les objets de quête (journal, livre, clé, photo) sont des formes simples, pas des modèles Blender.
- Les PNJ traversent le mobilier.
- Babylon.js est chargé depuis son CDN : il faut une connexion.

## 15 décembre 2026, après-midi

- Monde fantôme retravaillé : palette désaturée et froide, suie, parties brûlées, cendres.
- Halos lumineux sur la cible de l'étape en cours, une fois l'indice obtenu.
- Trois quêtes facultatives : la photo de classe, le casier d'Inès, l'origine de l'incendie.
- Sols de la cour tirés du pack « Végétation + sols ».
- Cinq PNJ à horaires fixes.
