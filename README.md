# Sam & Inès et la Boucle Temporelle — v2 3D

Travail de la semaine Convergence Lab (14–18 décembre 2026) : une même IP déclinée en webtoon, film d'animation et jeu vidéo.

Cette branche abandonne le couloir gothique de la v1 pour un **lycée d'aujourd'hui en illustration peinte**, toujours en 3D temps réel (Babylon.js). La branche `phaser-4` reprend ensuite ces décors en 2D.

## Ce que contient la branche

| Dossier | Contenu |
|---|---|
| `assets3d/web/` | La version jouable en 3D : `index.html` (le lycée peint), `index_couloir_v1.html` (l'ancien couloir, pour comparer). |
| `assets3d/` | Les scripts Blender : `lycee.py` (le couloir du lycée, deux mondes), `peint.py` (rendu en illustration peinte), `couloir.py` (v1), `gen_personnages.py`, `export_glb.py`. |
| `one-pager-sam-ines.md` | Ce qui est établi pour l'IP, avec la source de chaque élément. |
| `dossier-assets-sam-ines.pdf` | Dossier de la v1 (couloir gothique). |

## Lancer la version 3D

```bash
python3 -m http.server 8765 --directory assets3d/web
```

Puis ouvrir http://localhost:8765. Touches : ZQSD ou flèches, Maj pour courir, E ou Tab pour changer de monde, C pour changer de personnage, F pour la forme fantôme, T pour laisser une marque.

## Direction

- Un lycée d'aujourd'hui, rendu en aplats peints, dans la palette de la planche « Personnages » de l'équipe DA.
- Le monde fantôme est le même lieu vidé de sa couleur ; les seules couleurs qui y restent sont les traces de pas des deux héros.
- La boucle va de 9 h à 16 h. À 16 h tout recommence, sauf les traces.

## Refabriquer le décor

```bash
SCENE=lycee.py /Applications/Blender.app/Contents/MacOS/Blender -b -P assets3d/export_glb.py -- assets3d/web/lycee_humain.glb humain TAILLE_TEX 0 SAMPLES
```

Remplacer `humain` par `fantome` pour l'autre monde.

## Outils et droits

Blender (GPL), Babylon.js (Apache 2.0), MPFB (GPL pour le code), contenus MakeHuman (CC0), ffmpeg. Produit avec l'assistant Claude : à noter au journal d'IA demandé par le guide des studios.
