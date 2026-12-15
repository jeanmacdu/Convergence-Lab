# Sam & Inès et la Boucle Temporelle — v1 « Poudlard »

Travail de la semaine Convergence Lab (14–18 décembre 2026) : une même IP déclinée en webtoon, film d'animation et jeu vidéo.

C'est la **base de travail du jeu** : une école gothique en 3D temps réel (Babylon.js). Les branches `v2-3d` et `phaser-4` (lycée en illustration peinte) sont gardées en archive.

Un incendie a ravagé le lycée. Sam et Inès se retrouvent dans l'établissement peuplé de fantômes, prisonniers d'une boucle temporelle qui leur offre une seconde chance de revenir à la vie.

Le jeu repose sur la **progression par la connaissance** : d'une boucle à l'autre, rien ne s'emporte, sauf ce que Sam et Inès ont compris.

- On examine le décor (R) → on trouve un **indice** → il ouvre une **piste** dans le carnet (J) → la piste révèle un **défi**, ou la façon de le réussir. Les défis ne sont pas donnés d'avance.
- Une boucle dure **10 minutes réelles** ; l'horloge avance de 9 h à 16 h et reste visible ; à 16 h, retour au départ et **sonnerie**. Les étapes marquées « dans la même boucle » sont alors à refaire.
- Chaîne actuelle : l'élève fantôme regarde l'horloge → l'horloge du couloir est arrêtée sur 16 h → dans les **cendres** de la salle de classe, une page brûlée → le **journal d'Inès** (défi de Sam) → le **dessin au tableau** (défi d'Inès, proposition) → **ensemble** sous l'horloge entre 15 h 30 et 16 h (proposition) → à 16 h, la boucle est brisée et le lycée retrouve le monde humain.
- Menu pause (Échap) : reprendre, carnet, commandes, son, recommencer la boucle (garde ce qui est compris), nouvelle partie. Écran de fin avec « Rejouer ».

Références de game design (des principes, pas des reprises) :
- *Outer Wilds* : seule la connaissance survit à la boucle ; le carnet relie indices et pistes.
- *The Sexy Brutale* et *Majora's Mask* : l'horloge toujours lisible, la tension de la dernière heure.
- *Return of the Obra Dinn* : le carnet comme outil de déduction.

L'interface est en verre dépoli (glassmorphism, CSS `backdrop-filter`) avec les polices du système, sans téléchargement. Les panneaux cachés ne floutent rien, sinon le jeu ralentit fortement.

## Ce que contient la branche

| Dossier | Contenu |
|---|---|
| `assets3d/web/` | Le jeu (Babylon.js) : couloir et salle de classe, deux mondes, deux élèves jouables, forme fantôme, horloge de la boucle, journal des quêtes. |
| `assets3d/web/quetes.js` | **Indices, pistes, défis et fin**, en données. C'est le seul fichier à modifier pour placer un indice ou ajouter un défi ; le mode d'emploi est en tête du fichier. |
| `assets3d/` | Les scripts Blender : `couloir.py` (le couloir), `salle_classe.py` (la salle de classe), `dessin_sam.py` (le dessin de Sam du journal d'Inès, rendu au trait depuis son modèle 3D), `gen_personnages.py` (personnages), `export_glb.py` (export pour le web, lumière cuite dans les textures). Rendus 4K, plan de film et bande webtoon. |
| `assets/` | Premières planches 2D (DA, assets). |
| `one-pager-sam-ines.md` | Ce qui est établi pour l'IP, avec la source de chaque élément. |
| `dossier-assets-sam-ines.pdf` | Dossier des assets de cette direction. |

## Lancer la version 3D

```bash
python3 -m http.server 8765 --directory assets3d/web
```

Puis ouvrir http://localhost:8765. Touches : ZQSD ou flèches, Maj pour courir, Espace pour sauter, E ou Tab pour changer de monde, C pour changer de personnage, F pour la forme fantôme, **R pour examiner ou agir**, **J pour le carnet**, **H pour l'aide**, **Échap pour la pause**.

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
