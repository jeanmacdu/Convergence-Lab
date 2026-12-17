# Audit de performance et d'affichage — version de référence

Mesuré le 15/12/2026 sur la branche `salle-de-classe` (commit `acfcaec`), avant le jeu complet. Toutes les valeurs ont été relevées dans le jeu en cours d'exécution, avec les instruments de Babylon.js (`SceneInstrumentation`, `EngineInstrumentation`) et l'API `performance` du navigateur. Aucune valeur n'est estimée.

## Conditions

| | |
|---|---|
| Machine | MacBook Pro, Apple M3 Pro, 18 Go |
| Navigateur | Chrome (WebGL 2, ANGLE sur Metal) |
| Fenêtre | 1512 × 827 points, densité d'écran 2 |
| Serveur | `python3 -m http.server`, en local |
| Mesure | 3 s par point, après 1,2 s de stabilisation, personnage immobile |

Le navigateur intégré de l'application Claude a été écarté : il limite l'affichage à 22–40 images par seconde même sans le jeu. Ses chiffres ne disent rien du jeu.

## Images par seconde

| Lieu | Images/s | Image médiane | Image la plus lente (99e centile) | Processeur | Carte graphique | Appels de dessin |
|---|---|---|---|---|---|---|
| Couloir, monde fantôme | 95 | 10,1 ms | 17,1 ms | 9,4 ms | 2,6 ms | 64 |
| Couloir, fantôme, sans flou d'interface | 96 | 10,2 ms | 14,9 ms | 9,1 ms | 2,9 ms | 64 |
| Salle de classe, fantôme | 61 | 16,2 ms | 31,5 ms | 10,5 ms | 2,9 ms | 64 |
| Couloir, monde humain | 87 | 11,4 ms | 17,2 ms | 10,5 ms | 2,7 ms | 44 |
| Salle de classe, humain | 70 | 13,6 ms | 34,6 ms | 10,8 ms | 2,7 ms | 49 |

**Lecture.** La carte graphique est peu sollicitée (moins de 3 ms). Le goulot est le processeur, autour de 10 ms par image. Dans la salle de classe, des à-coups dépassent 30 ms. Le flou de l'interface ne coûte presque rien une fois les panneaux cachés exclus (voir plus bas).

## D'où vient le coût du processeur (salle de classe, monde fantôme)

| Essai | Images/s | Image la plus lente | Processeur |
|---|---|---|---|
| Tel quel | 58 | 126,6 ms | 13,7 ms |
| **Collisions sur murs et sols seulement** | **119** | **11,4 ms** | **8,7 ms** |
| Sans ombres portées | 68 | 24,0 ms | 9,9 ms |
| Sans les 8 bougies (lumières ponctuelles) | 77 | 23,8 ms | 10,5 ms |

Un déplacement avec collisions coûte **2,48 ms** quand le personnage teste le mobilier (environ 20 000 triangles par pièce, fusionnés en un seul maillage). Avec les murs et les sols seulement, il ne coûte plus que **0,20 ms**. C'est la cause principale des à-coups.

## Autres constats

1. **Image floue sur écran Retina.** Le jeu calcule l'image en 1512 × 827 pixels alors que l'écran en affiche le double : c'est une demi-résolution. La carte graphique a la marge pour calculer en 1,5× ou 2×.
2. **Triangles inutiles.** Les dents des trois personnages (7 120 triangles chacun) sont calculées sans jamais être visibles. L'élève fantôme fait 21 746 triangles.
3. **Flou d'interface sur un panneau caché.** Le menu pause, plein écran et invisible, gardait son flou actif : le jeu tombait à 2 images par seconde. C'est corrigé dans le commit `acfcaec` (un panneau caché ne floute plus rien).
4. **Chargement.** Babylon.js arrive du CDN en 1,4 s. Les décors et les personnages pèsent 22 Mo (GLB, plus 9 Mo de textures JPEG). Ils sont chargés en 1,8 s en local, cache vide ; il faut compter nettement plus sur un réseau d'école. Mémoire JavaScript : 124 Mo.
5. **Lumières.** 10 lumières actives : ciel, soleil et 8 bougies, dont 3 dans la salle de classe. Elles restent toutes calculées même quand on est dans une autre pièce.

## Affichage

| Format | Constat |
|---|---|
| Ordinateur 1280 × 800, monde humain (clair) | Interface lisible sur fond clair, sans chevauchement. |
| Ordinateur 1280 × 800, monde fantôme | Lisible. Une annonce et une fiche d'indice peuvent se superposer au centre quand tout arrive en même temps. |
| Mobile 375 × 812 | **L'horloge de la boucle est cachée sous le panneau de mission.** Le carnet garde deux colonnes trop étroites et deux étiquettes se chevauchent (« MISSIONEN COURS »). **Aucune commande tactile** : le jeu n'est pas jouable au doigt. |

## Corrections décidées pour le jeu complet

| Priorité | Correction | Gain attendu (mesuré pendant l'audit) |
|---|---|---|
| 1 | Collisions sur des volumes simples (boîtes exportées depuis Blender pour chaque meuble), plus sur le maillage du mobilier | ≈ 2× plus d'images par seconde dans les pièces meublées, à-coups supprimés |
| 2 | Calcul de l'image à la densité de l'écran (plafonnée à 2), avec baisse automatique si les images/s chutent | image nette sur Retina |
| 3 | Masquer les dents et autres maillages jamais visibles | −21 000 triangles |
| 4 | N'allumer que les lumières de la pièce où l'on se trouve | moins de lumières par objet |
| 5 | Interface adaptée au mobile (horloge visible, carnet sur une colonne) et message « clavier conseillé » sur écran tactile | lisibilité |
| 6 | Écran de chargement avec progression réelle | retour visible pendant les secondes de chargement |

## Audit de la 3D et du mobilier (15/12, jeu complet)

Méthode : `assets3d/audit_scene.py` construit chaque pièce dans Blender, dans les deux mondes, sans rien cuire. Il liste les objets hors de la pièce (sous le sol, au-dessus du plafond, au-delà des murs), les modèles du pack « École de quartier » qui traversent un mur ou un autre meuble, et ceux qui ne reposent sur rien. Il rend aussi des vues de contrôle sous plusieurs angles.

| Attendu | Constaté avant correction | Cause | Correction |
|---|---|---|---|
| Radiateurs le long des murs, sous les fenêtres | 6 radiateurs (hall, bibliothèque) en travers du mur, enfoncés de 0,5 m | L'import glTF laisse les objets en rotation par quaternions : l'angle demandé était ignoré | `ecole()` passe l'objet en rotation XYZ |
| Panneau d'affichage de la classe face à la salle | Tourné vers le mur | Même cause | Même correction |
| Gravats au sol devant la porte d'entrée (monde fantôme) | 38 blocs éparpillés de 7,7 m sous le sol à 8,5 m de haut | `box()` créait les sommets en coordonnées de scène : toute rotation pivotait autour du centre de la scène | `box()` centre la boîte sur sa propre origine |
| Échelle contre les rayonnages | Montants enfoncés de 4,6 m sous le sol, barreaux inclinés à l'envers | Même cause, et un signe inversé | Même correction, signe corrigé |
| Main courante sur l'escalier du hall | Décalée hors de l'escalier | Même cause | Même correction |
| Livres debout sur les tablettes (bibliothèque, salle de classe) | Livres décalés jusqu'à 0,6 m de leur tablette | Même cause (l'inclinaison de quelques degrés déplaçait le livre) | Même correction |
| Console libre contre le mur nord du hall | Dans une colonne (0,27 × 0,17 m) | Placement | Déplacée de 1 m vers l'ouest |
| Plante à côté du banc | Dans le banc | Placement | Déplacée dans l'angle nord-est |
| Cartables au pied des pupitres | Un dans un sac, deux contre un pied de banc | Placement | Déplacés dans l'allée centrale |
| Lampe sur le comptoir de la bibliothèque | Dans le tiroir à fiches | Placement | Déplacée à l'autre bout du comptoir |
| Sol du hall plan | Dalles claires en relief de 4 cm | Dalle de fond trop basse | Fond remonté au niveau des dalles |
| Mobilier net, texture de 4096 px bien remplie | Texture du mobilier noire à 96–99 % : 0,4 % de surface utile dans le hall, meubles flous ou sombres | Les modèles du pack (jusqu'à 5 000 triangles, très découpés) créent des milliers d'îlots UV ; la marge entre îlots mangeait toute la place | Les modèles du pack ont leur propre texture (2048 px) ; marge entre îlots ramenée de 0,003 à 0,001 : la surface utile du mobilier passe de 32 % à environ 60 % |
| Sam et Inès fantômes dans le monde fantôme, sans choix du joueur | Touche F (forme fantôme), touche E et bouton « Changer de monde » | Restes des essais | Forme liée au monde ; touches et bouton retirés (`?test` pour les essais) |
| Tableau noir utilisable pour le défi « Ensemble » | Aucune action proposée devant le tableau | Le moteur cherchait l'étape dans l'ancien défi d'Inès | Étape rattachée au défi « Ensemble » |
| Sam visible au départ | Sam invisible à la première image dans certains cas | Pas de temps nul à la première image : division par zéro dans l'inclinaison du corps | Pas de temps borné à 1 ms au minimum |
| Lycée complet, avec sa façade | Façade et cour absentes | Non modélisées | `cour.py` : façade gothique, cour, grille ; la porte du hall s'ouvre à la fin |

Après correction, sur les 8 scènes (4 pièces × 2 mondes) : 0 objet hors pièce, 0 modèle du pack dans un mur ou un meuble. Les gravats du hall s'enfoncent de 13 à 18 cm dans le sol, ce qui est voulu pour un tas d'éboulis. Le couloir n'avait aucun défaut de placement.

Constat de production : deux cuissons Cycles lancées en même temps saturent la mémoire de la carte graphique (erreur Metal « Insufficient Memory ») et produisent des textures vides, sans code d'erreur. Les cuissons se lancent donc l'une après l'autre, et chaque texture est contrôlée après coup (part de pixels noirs).

Relancer l'audit d'une pièce :

```bash
cd assets3d
ICI="$PWD" SCENE=hall.py SORTIE=/tmp/vue VUES='[[[0,-4,1.7],[0,-16,2]]]' \
  /Applications/Blender.app/Contents/MacOS/Blender -b -P audit_scene.py -- /tmp/x.png fantome 64 64 1 | grep AUDIT3D
```

## Définition de l'image

- Textures des décors : 4096 × 4096 px par groupe (structure, mobilier), lumière Cycles à 96 échantillons.
- Rendu du jeu : à la densité de l'écran, plafonnée à 2. Sur un écran 4K, le jeu rend donc en 3840 × 2160.
- Si le jeu passe sous 50 images par seconde pendant 3 secondes, la définition baisse par paliers de 0,25.

## Après corrections (15/12, branche `jeu-complet`)

Même machine, même navigateur, mêmes instruments, même protocole (3 s par point après stabilisation, personnage immobile). Deux différences avec la référence : la fenêtre mesure 1200 × 717 points, et le jeu calcule désormais l'image à la densité de l'écran, soit **2400 × 1434 pixels** (4 fois plus de pixels qu'avant par point de fenêtre). Le jeu compte maintenant quatre pièces et la cour.

| Lieu | Images/s | Image médiane | 99e centile | Processeur | Carte graphique | Appels de dessin | Lumières actives |
|---|---|---|---|---|---|---|---|
| Hall, monde fantôme | 86 | 8,4 ms | 17,4 ms | 9,9 ms | 4,6 ms | 76 | 7 |
| Couloir, fantôme | 87 | 8,4 ms | 18,1 ms | 9,9 ms | 4,6 ms | 57 | 7 |
| Salle de classe, fantôme | 93 | 8,4 ms | 17,8 ms | 9,2 ms | 4,6 ms | 62 | 5 |
| Bibliothèque, fantôme | 97 | 8,4 ms | 17,5 ms | 8,9 ms | 4,5 ms | 51 | 5 |
| Couloir, monde humain | 120 | 8,3 ms | 10,2 ms | 6,3 ms | 4,4 ms | 42 | 2 |
| Salle de classe, humain | 120 | 8,3 ms | 10,3 ms | 6,9 ms | 4,4 ms | 53 | 2 |
| Hall, humain | 120 | 8,3 ms | 10,1 ms | 6,8 ms | 4,3 ms | 43 | 2 |
| Cour, humain | 120 | 8,3 ms | 10,1 ms | 6,0 ms | 4,3 ms | 39 | 2 |

L'écran de la machine plafonne à 120 images par seconde : le monde humain est au plafond.

| Point de l'audit | Référence | Après |
|---|---|---|
| Salle de classe fantôme, images/s | 61 | 93 |
| Salle de classe fantôme, image la plus lente | 31,5 ms (jusqu'à 126,6 ms) | 17,8 ms |
| Un déplacement avec collisions | 2,48 ms | 0,27 ms |
| Définition de l'image | demi-résolution (1 pixel pour 4 à l'écran) | densité de l'écran (échelle 0,5 mesurée dans le moteur) |
| Lumières actives, monde fantôme | 10 | 5 à 7 selon la pièce |
| Dents des personnages (7 120 triangles chacune) | calculées | désactivées (vérifié sur les 3 personnages) |
| Triangles actifs | non relevé | 238 730 pour tout le lycée et les personnages |
| Mobile 375 × 812 | horloge cachée, carnet sur deux colonnes | horloge visible, piste dessous, carnet sur une colonne, message « clavier conseillé » |

Ce qui s'est alourdi, et qu'il faut savoir :

- **Poids.** Les décors et personnages pèsent 62 Mo (22 fichiers), contre 22 Mo : cinq lieux au lieu de deux, en textures 4096 px. Chargement en 2,3 s en local ; sur un réseau d'école, il faudra compter bien plus. Une compression des textures (KTX2) serait la suite logique.
- **Mémoire JavaScript** : 152 Mo (124 Mo avant).
- **Carte graphique** : 4,5 ms par image au lieu de 2,7 ms, à cause de la pleine définition. La marge reste large.
- **Tactile** : toujours aucune commande au doigt. Le jeu se joue au clavier et à la souris ; un message le dit sur écran tactile.

### Parcours vérifié dans le jeu

Joué de bout en bout dans le navigateur, étape par étape, en lisant l'état du jeu après chaque action :

1. Départ dans le hall à 9 h, Sam en fantôme. Le panneau d'affichage donne la piste de la bibliothèque.
2. À 9 h, la porte de la bibliothèque répond « Fermée · ouverte de 11 h à 14 h ».
3. Élève fantôme, horloge arrêtée, porte de la classe, page brûlée, journal d'Inès : la salle de classe est réparée, ses cendres disparaissent.
4. À 11 h, la bibliothèque s'ouvre. Registre, puis le livre : Sam ne peut pas le prendre, Inès oui. Fiche de prêt, bibliothèque réparée.
5. Sam dessine au tableau, Inès regarde, les deux se retrouvent sous l'horloge après 15 h 30, se prennent la main.
6. À 16 h, la boucle ne recommence pas : monde humain, Sam et Inès redeviennent humains, écran de fin (« En 1 boucle · 5 indices sur 5 »).
7. La grande porte du hall est ouverte : on sort dans la cour. La grille et les murets retiennent le joueur sur les quatre côtés.

Sans les défis réussis, à 16 h la boucle revient bien à 9 h dans le hall, boucle 2, en gardant indices et pistes.

Non vérifié : le jeu n'a été essayé ni sur un autre ordinateur, ni sur un vrai téléphone, ni sur un écran 4K physique (la définition 4K découle du réglage mesuré, pas d'un essai sur un tel écran).

## Coût des PNJ (15/12, après-midi)

Cinq PNJ ajoutés : la bibliothécaire et quatre élèves. Mesure « sans » puis « avec » dans la même session Chrome, à la suite, même protocole. Fenêtre de 1512 × 771 points, image calculée en 3024 × 1542 pixels. La machine était plus disponible que lors des mesures du matin (plus aucune cuisson Blender en cours) : ces chiffres ne se comparent qu'entre eux, pas avec le tableau précédent.

| Lieu | PNJ visibles | Images/s sans → avec | 99e centile sans → avec | Processeur sans → avec | Carte graphique | Appels de dessin sans → avec |
|---|---|---|---|---|---|---|
| Hall, monde fantôme | 4 | 120 → 120 | 8,9 → 9,2 ms | 2,7 → 5,1 ms | 5,4 → 5,9 ms | 45 → 122 |
| Couloir, fantôme | 3 | 120 → 120 | 9,4 → 8,9 ms | 3,0 → 4,9 ms | 5,4 → 5,9 ms | 59 → 94 |
| Salle de classe, fantôme | 5 | 120 → 120 | 8,8 → 9,4 ms | 2,9 → 5,1 ms | 5,4 → 5,8 ms | 63 → 120 |
| Bibliothèque, fantôme | 2 | 120 → 120 | 9,3 → 9,0 ms | 2,9 → 3,9 ms | 5,4 → 5,6 ms | 54 → 76 |
| Hall, monde humain | 5 | 120 → 120 | 9,4 → 9,2 ms | 2,1 → 3,6 ms | 5,4 → 5,7 ms | 43 → 115 |
| Cour, humain | 5 | 120 → 120 | 9,2 → 9,3 ms | 2,0 → 3,2 ms | 5,4 → 5,6 ms | 39 → 111 |

**Lecture.** Le jeu reste au plafond de l'écran (120 images/s) partout. Les PNJ coûtent environ 2 ms de processeur par image et 15 à 20 appels de dessin chacun : un personnage compte une dizaine de maillages, et la forme fantôme, translucide, les dessine deux fois. Sur une machine plus faible, c'est le premier poste à alléger (fusionner les maillages d'un PNJ, ou un modèle simplifié de loin).

Ce qui limite le coût :

- un modèle n'est chargé qu'une fois, puis copié : géométrie et textures partagées entre les élèves ; un seul fichier nouveau, `bibliothecaire.glb` (3,5 Mo) ;
- un PNJ à plus de 22 m du joueur n'est ni affiché ni animé ;
- les PNJ fantômes ne projettent pas d'ombre ; les dents sont désactivées comme pour les autres personnages.

Total : 8 squelettes, 380 000 triangles chargés, 72 Mo de fichiers (25), 211 Mo de mémoire JavaScript (152 Mo sans les PNJ).

Parcours revérifié avec les PNJ : les cinq répliques du matin, les déplacements de midi (ils marchent vers leur nouveau poste), la priorité des indices sur les PNJ, toute la chaîne de quêtes jusqu'à la fin, puis les cinq répliques du monde humain dans le hall et la cour.


## Décor fantôme, halos, végétation (15/12, fin d'après-midi)

Ce qui a changé : le monde fantôme des quatre pièces a été recuit en 4K avec la palette désaturée, la suie et les cendres ; la cour a été recuite avec les sols du pack « Végétation + sols » ; le jeu affiche des halos sur la cible de l'étape en cours et 46 végétaux peints dans la cour.

### Cuisson

| Pièce | Durée | Triangles | Résultat |
|---|---|---|---|
| Salle de classe, fantôme | 256 s | 40 620 | code 0 |
| Couloir, fantôme | 207 s | 24 012 | code 0 |
| Hall, fantôme | 277 s | 39 464 | code 0 |
| Bibliothèque, fantôme | 230 s | 52 514 | code 0 |
| Cour, humain | 208 s | 27 736 | code 0 |

Une cuisson à la fois ; aucune ligne « Insufficient Memory » dans les cinq journaux. Les textures de structure et de mobilier restent en 4096 px.

Saturation moyenne des textures du monde fantôme, mesurée sur les pixels utiles : 0,31 à 0,35. Elle n'est pas nulle parce que la lumière chaude des bougies et des lanternes est cuite dans la texture ; les matières elles-mêmes sont ramenées à un tiers de leur saturation.

### Coût dans le jeu

Mesure dans le navigateur intégré, images lancées à la main (le volet est masqué, donc pas de mesure d'images par seconde) : temps de processeur par image, moyenne sur 300 images.

| Situation | Processeur par image | Appels de dessin |
|---|---|---|
| Cour, sans les végétaux peints | 1,50 ms | 75 |
| Cour, avec les 46 végétaux | 1,73 ms | 95 |
| Hall fantôme, halos visibles | 2,9 à 3,3 ms selon la passe | 96 |

- Végétation : +20 appels de dessin et +0,2 ms. Les 14 images pèsent 3,3 Mo.
- Halos : l'écart avec et sans est inférieur à la dispersion entre deux passes (0,2 à 0,4 ms). Un halo, ce sont trois plans transparents ; six halos au plus.
- Ces chiffres ne se comparent pas au tableau « Coût des PNJ » : autre navigateur, autre fenêtre, pas de synchronisation à l'écran.

### Vérifié

- Quête principale rejouée jusqu'à la boucle brisée, halos actifs à chaque étape (porte, journal, livre, tableau, horloge).
- Les trois quêtes facultatives, étape par étape : casier fermé sans la clé, clé en poche, casier ouvert ; photo ramassée, montrée aux cinq PNJ ; mot de Mme Aubert, mur noirci, boîtier de l'horloge.
- À 16 h, la clé retourne sur le banc et l'étape « clé » se décoche.
- Deux défauts trouvés et corrigés pendant le test : l'enquête se cochait avant d'avoir été ouverte par son indice ; à portée de deux indices, le jeu prenait le premier de la liste et non le plus proche.
- Un défaut d'affichage trouvé et corrigé : les végétaux apparaissaient dans un rectangle opaque (la découpe par transparence ne s'appliquait pas).

### Non vérifié, limites

- Pas de mesure d'images par seconde dans Chrome pour cette passe.
- Parcours joué par script (positions et actions), pas à la main sur dix minutes.
- Les végétaux sont des images 2D d'environ 450 px de haut : nettement moins définis que le décor 4K quand on s'en approche, et plats vus de près.
- Le hall fantôme reste chaud à l'œil : ses lanternes éclairent en orangé un décor pourtant désaturé.
- Les PNJ n'évitent pas les nouveaux casiers du couloir (ils traversent le mobilier, comme avant).

## Blocages, garde-fous, consommation, caméra, interface (15/12, soir)

Mesures dans le navigateur intégré, images lancées à la main avec attente de la carte graphique (`gl.finish`), fenêtre 1280 × 720 rendue en 2560 × 1440. Contrôle de cadence réelle dans Chrome, 3024 × 1654.

### Micro-blocages

| Déclencheur | Avant | Après | Cause et correction |
|---|---|---|---|
| Seuil de la salle de classe, première fois | 242 ms | 6 ms | Le jeu allumait et éteignait des lumières en changeant de pièce : les shaders des personnages étaient recompilés. Cinq lumières fixes, déplacées d'une pièce à l'autre. |
| Première apparition des PNJ redevenus humains | 165 ms | 4 ms | Matériaux compilés à la première vue. Tout est précompilé au chargement, puis derrière le voile blanc de la fin (170 ms, invisibles). |
| Ouverture des portes, indice, fiche, carnet, changement de personnage, saut, fin de boucle | 5 à 13 ms | inchangé | Aucun blocage mesuré. |
| Première image après le chargement | 65 à 73 ms | inchangé | Elle est rendue sous l'écran titre. |

Dans Chrome, marche réelle hall → couloir → porte : aucune image au-dessus de 33 ms (maximum 29,7 ms).

### Collisions et garde-fous

- Au sol, les murs et les fenêtres arrêtaient déjà le joueur. Le défaut était ailleurs : collé à un mur en l'air, le joueur était compté « au sol » et pouvait ressauter, donc grimper (jusqu'à 2,5 m). Le sol est maintenant vérifié par un rayon vers le bas.
- On ne monte plus sur le mobilier : les boîtes de collision de plus de 50 cm montent à 2,4 m.
- Zones autorisées (pièces, embrasures, cour) mesurées en jeu : au bord, le joueur glisse ; hors zone, perché ou tombé, il revient à sa dernière position sûre.
- La caméra ne sort plus par une fenêtre : elle se rapproche tant qu'elle est hors des zones, et se rapproche d'un coup devant un mur.
- L'escalier du hall n'a jamais porté le joueur (on s'enfonçait de 35 cm dans les marches). Il est fermé par une paroi invisible : c'est un décor.
- Robot (marche, course, sauts au hasard) : 7 200 images dans les quatre pièces, 3 300 dans la cour : 0 sortie, 0 rappel. Les 9 indices restent accessibles ; la quête principale se rejoue jusqu'à la boucle brisée.

### Consommation

- Plafond d'environ 60 images/s (72 sur un écran 144 Hz) ; 20 sur l'écran titre et la page du journal ; 12 en pause (mesuré : 12,1).
- Jamais plus de pixels qu'une image 4K, même sur un écran 5K.
- Une image coûte 3 à 6 ms en monde fantôme : le jeu n'utilise qu'une fraction de la carte graphique à 60 images/s.
- Mesuré dans Chrome avec un plafond à 60 : 53 à 58 images/s (une image sautée de temps en temps). Le plafond a été porté à 75 pour l'éviter ; ce dernier réglage n'a pas été remesuré.

### Textures

38 fichiers, tous lisibles, aux tailles prévues (4096, 2048, 1024, 512). Aucune coordonnée de texture hors image dans les 13 GLB. 126 textures chargées, toutes prêtes. Les grandes zones noires des atlas sont des faces cachées (dos des meubles, extérieur des murs). Contrôle visuel fait dans la salle de classe, la bibliothèque et le couloir du monde fantôme, tas de cendres compris ; pas refait pour le hall ni le monde humain après cette cuisson.

### Caméra

Angle limité (ni plongée ni sous l'horizon), rotation verticale plus lente que l'horizontale, élan réduit (0,72), retour derrière le personnage après 1,8 s, suivi vertical amorti (un saut de 0,85 m ne déplace la vue que de 0,56 m). Réglages faits sur mesures et lecture du code : le ressenti à la souris n'a pas été essayé à la main.

### Non vérifié

Partie jouée à la main sur dix minutes, autre ordinateur, téléphone, écran 4K physique, Safari et Firefox.
