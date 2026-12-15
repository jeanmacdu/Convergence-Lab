# Sam & Inès et la Boucle Temporelle

Travail de la semaine Convergence Lab (14–18 décembre 2026) : une même IP déclinée en webtoon, film d'animation et jeu vidéo.

## Ce que contient le dépôt

| Dossier | Contenu |
|---|---|
| `jeu-phaser/` | Le prototype du jeu, en **Phaser 4** (2D). Décors et personnages sont modélisés en 3D puis rendus en images. |
| `assets3d/` | Les scripts Blender qui fabriquent tout : `lycee.py` (le couloir, deux mondes), `decor2d.py` (décors du jeu), `sprites.py` (planches de sprites), `gen_personnages.py` (personnages), `peint.py` (rendu en illustration peinte). |
| `assets3d/web/` | Première version jouable en 3D (Babylon.js), gardée comme référence. |
| `one-pager-sam-ines.md` | Ce qui est établi pour l'IP, avec la source de chaque élément. |
| `dossier-assets-sam-ines.pdf` | Dossier de la première direction (couloir gothique), abandonnée depuis. |

## Lancer le jeu

```bash
python3 -m http.server 8770 --directory jeu-phaser
```

Puis ouvrir http://localhost:8770. Touches : ZQSD ou flèches, Maj pour courir, Espace pour sauter, E pour changer de monde, C pour changer de personnage, F pour la forme fantôme, T pour laisser une marque.

## Direction

- Un lycée d'aujourd'hui, rendu en aplats peints, dans la palette de la planche « Personnages » de l'équipe DA.
- Le monde fantôme est le même lieu vidé de sa couleur ; les seules couleurs qui y restent sont les traces de pas des deux héros.
- La boucle va de 9 h à 16 h. À 16 h tout recommence, sauf les traces.

## Refabriquer les images

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b -P assets3d/decor2d.py -- jeu-phaser/assets humain 0 0 48
```

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b -P assets3d/sprites.py -- assets3d/web/eleve_garcon.glb jeu-phaser/assets garcon
```

`gen_personnages.py` demande l'extension Blender MPFB et le pack « MakeHuman system assets » (CC0).

## Outils et droits

Blender (GPL), Phaser 4 (MIT), MPFB (GPL pour le code), contenus MakeHuman (CC0), ffmpeg. Aucune image générée ni modèle repris d'une œuvre existante. Produit avec l'assistant Claude : à noter au journal d'IA demandé par le guide des studios.


## Lancer le frontend

```shell
docker compose up --build
```