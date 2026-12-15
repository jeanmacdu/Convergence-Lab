# Sam & Inès et la Boucle Temporelle — v1 « Poudlard »

Travail de la semaine Convergence Lab (14–18 décembre 2026) : une même IP déclinée en webtoon, film d'animation et jeu vidéo.

C'est la **base de travail du jeu** : une école gothique en 3D temps réel (Babylon.js). Les branches `v2-3d` et `phaser-4` (lycée en illustration peinte) sont gardées en archive.

Un incendie a ravagé le lycée. Sam et Inès se retrouvent dans l'établissement peuplé de fantômes, prisonniers d'une boucle temporelle qui leur offre une seconde chance de revenir à la vie.

Le jeu repose sur des **quêtes, des défis et des indices** placés par l'équipe. La boucle est l'axe central :
- une boucle dure **10 minutes réelles**, pendant lesquelles l'horloge avance de 9 h à 16 h ; l'heure est toujours visible ;
- à 16 h, retour au point de départ, l'horloge revient à 9 h et **la sonnerie de l'école** retentit ;
- ce que Sam et Inès ont appris reste d'une boucle à l'autre : indices trouvés, étapes accomplies, pièces débloquées ;
- des **cendres au sol** rappellent l'incendie dans la salle de classe (monde fantôme) ;
- **défi de Sam** : dans la salle de classe, il trouve le journal intime d'Inès et un dessin de lui ;
- **défi d'Inès** (proposition) : Sam répond au dessin en dessinant Inès à la craie au tableau ; Inès doit le voir avant 16 h, car le tableau s'efface à chaque boucle ;
- **se mettre en couple** (proposition) : les deux défis réussis, Sam et Inès se retrouvent sous l'horloge du couloir entre 15 h 30 et 16 h et se prennent la main ;
- quand tous les défis sont réussis et que Sam et Inès sont en couple, la boucle s'arrête : le lycée retrouve son état d'avant l'incendie (monde humain).

## Ce que contient la branche

| Dossier | Contenu |
|---|---|
| `assets3d/web/` | Le jeu (Babylon.js) : couloir et salle de classe, deux mondes, deux élèves jouables, forme fantôme, horloge de la boucle, journal des quêtes. |
| `assets3d/web/quetes.js` | **Les missions et les indices**, en données. C'est le seul fichier à modifier pour ajouter une mission ou placer un indice ; le mode d'emploi est en tête du fichier. |
| `assets3d/` | Les scripts Blender : `couloir.py` (le couloir), `salle_classe.py` (la salle de classe), `dessin_sam.py` (le dessin de Sam du journal d'Inès, rendu au trait depuis son modèle 3D), `gen_personnages.py` (personnages), `export_glb.py` (export pour le web, lumière cuite dans les textures). Rendus 4K, plan de film et bande webtoon. |
| `assets/` | Premières planches 2D (DA, assets). |
| `one-pager-sam-ines.md` | Ce qui est établi pour l'IP, avec la source de chaque élément. |
| `dossier-assets-sam-ines.pdf` | Dossier des assets de cette direction. |

## Lancer la version 3D

```bash
python3 -m http.server 8765 --directory assets3d/web
```

Puis ouvrir http://localhost:8765. Touches : ZQSD ou flèches, Maj pour courir, Espace pour sauter, E ou Tab pour changer de monde, C pour changer de personnage, F pour la forme fantôme, **R pour interagir** (porte, indice), **J pour le journal des quêtes**.

Une boucle dure 10 minutes réelles (réglage dans `quetes.js`). Pour tester : http://localhost:8765/?vitesse=20 (boucle 20 fois plus rapide), `?sansintro` (saute l'écran d'ouverture). Le changement de monde par E reste disponible pour tester ; dans l'histoire, le monde humain est la récompense finale.

## Refabriquer les décors

L'horloge est animée par le jeu : on exporte donc le couloir sans ses aiguilles (`AIGUILLES=0`). Compter environ 5 minutes par décor et par monde.

```bash
cd assets3d
AIGUILLES=0 SCENE=couloir.py /Applications/Blender.app/Contents/MacOS/Blender -b -P export_glb.py -- web/couloir_humain.glb humain 4096 0 96
SCENE=salle_classe.py /Applications/Blender.app/Contents/MacOS/Blender -b -P export_glb.py -- web/salle_classe_humain.glb humain 4096 0 96
```

Remplacer `humain` par `fantome` pour l'autre monde.

## Outils et droits

Blender (GPL), Babylon.js (Apache 2.0), MPFB (GPL pour le code), contenus MakeHuman (CC0), ffmpeg. La sonnerie est synthétisée dans le navigateur (Web Audio) : aucun fichier son, aucun droit à gérer. Le jeu ne collecte aucune donnée personnelle et ne sauvegarde rien. Produit avec l'assistant Claude : à noter au journal d'IA demandé par le guide des studios.
