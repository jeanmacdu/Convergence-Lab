# Sam & Inès et la Boucle Temporelle — v1 « Poudlard »

Travail de la semaine Convergence Lab (14–18 décembre 2026) : une même IP déclinée en webtoon, film d'animation et jeu vidéo.

Cette branche garde la **première direction** : un couloir d'école gothique, en 3D temps réel (Babylon.js). Elle a été abandonnée ensuite pour un lycée d'aujourd'hui en illustration peinte (branches `v2-3d` et `phaser-4`).

## Ce que contient la branche

| Dossier | Contenu |
|---|---|
| `assets3d/web/` | La version jouable en 3D (Babylon.js) : couloir gothique, deux mondes, deux élèves jouables, forme fantôme. |
| `assets3d/` | Les scripts Blender : `couloir.py` (le couloir, deux mondes), `gen_personnages.py` (personnages), `export_glb.py` (export pour le web). Rendus 4K, plan de film et bande webtoon. |
| `assets/` | Premières planches 2D (DA, assets). |
| `one-pager-sam-ines.md` | Ce qui est établi pour l'IP, avec la source de chaque élément. |
| `dossier-assets-sam-ines.pdf` | Dossier des assets de cette direction. |

## Lancer la version 3D

```bash
python3 -m http.server 8765 --directory assets3d/web
```

Puis ouvrir http://localhost:8765. Touches : ZQSD ou flèches, Maj pour courir, E ou Tab pour changer de monde, C pour changer de personnage, F pour la forme fantôme.

## Outils et droits

Blender (GPL), Babylon.js (Apache 2.0), MPFB (GPL pour le code), contenus MakeHuman (CC0), ffmpeg. Produit avec l'assistant Claude : à noter au journal d'IA demandé par le guide des studios.
