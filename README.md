# Echoes of Love — Sam & Inès et la Boucle Temporelle

**Jouer en ligne : <https://hometown-tribes-gentleman-pete.trycloudflare.com/>** (ordinateur, tablette ou téléphone). Branche de référence : `a-tester`.

## Où trouver quoi

| Je cherche… | C'est ici |
|---|---|
| Le jeu (à lancer ou modifier) | [`assets3d/web/`](assets3d/web/) ; les quêtes, indices et dialogues dans [`assets3d/web/quetes.js`](assets3d/web/quetes.js) |
| Ce qui a changé, version par version | [`PATCHNOTES.md`](PATCHNOTES.md) |
| Les choix de game design et d'interface | [`docs/conception-jeu.md`](docs/conception-jeu.md) |
| Les mesures de performance et d'affichage | [`docs/audit-performance-affichage.md`](docs/audit-performance-affichage.md) |
| Le serveur, l'URL publique, redéployer | [`docs/deploiement.md`](docs/deploiement.md) |
| Le site de l'équipe (Next.js : jeu, webtoon, série animée) | [`frontend/`](frontend/) ; Docker dans `docker-compose.yaml`, intégration continue dans [`.github/workflows/`](.github/workflows/) |
| Le pitch deck (29 pages) | [`docs/pitch/echoes-of-love-pitch-deck.pdf`](docs/pitch/echoes-of-love-pitch-deck.pdf) et `.pptx` ; modifiable dans [Canva](https://www.canva.com/d/lRAKANghNV8tzy9). L'ancienne version de 19 pages (15/12) est en JPG dans `docs/pitch/ancienne-version-15-dec/`. |
| Le one-pager de l'IP | [`docs/pitch/one-pager-sam-ines.md`](docs/pitch/one-pager-sam-ines.md) |
| Le storyboard (PDF et InDesign) | [`docs/storyboard/`](docs/storyboard/) |
| La charte graphique (logos, horloge, couleurs, polices) | [`docs/charte-graphique/`](docs/charte-graphique/) et son [`LISEZ-MOI.md`](docs/charte-graphique/LISEZ-MOI.md) |
| Les visuels des pièces (humain / fantôme, vues 3D) | [`docs/visuels/`](docs/visuels/) |
| Les premières planches 2D et le dossier des assets | [`docs/visuels/planches-2d/`](docs/visuels/planches-2d/), [`docs/visuels/dossier-assets-sam-ines.pdf`](docs/visuels/dossier-assets-sam-ines.pdf) |
| Les scripts Blender des décors et personnages | [`assets3d/`](assets3d/) (`hall.py`, `couloir.py`…) |
| Rendus 4K, plan de film, bande webtoon | [`assets3d/rendus/`](assets3d/rendus/) |

Les versions précédentes restent consultables dans les branches `v2-3d` (lycée d'aujourd'hui en illustration peinte) et `phaser-4` (prototype 2D).

## Le jeu

Travail de la semaine Convergence Lab (14–18 décembre 2026) : une même IP déclinée en webtoon, film d'animation et jeu vidéo.

C'est le **jeu complet**, construit sur la base `v1-poudlard` : un lycée gothique en 3D temps réel (Babylon.js), entièrement modélisé et éclairé dans Blender. Quatre pièces en deux mondes, et la cour d'entrée avec la façade, où l'on sort à la fin. Le pourquoi de chaque choix est dans [`docs/conception-jeu.md`](docs/conception-jeu.md), les mesures dans [`docs/audit-performance-affichage.md`](docs/audit-performance-affichage.md).

Un incendie a ravagé le lycée. Sam et Inès se retrouvent dans l'établissement peuplé de fantômes, prisonniers d'une boucle temporelle qui leur offre une seconde chance de revenir à la vie.

Le jeu repose sur la **progression par la connaissance** : d'une boucle à l'autre, rien ne s'emporte, sauf ce que Sam et Inès ont compris.

- C'est une **enquête** : on examine le décor (R) avec Sam puis avec Inès, qui ne remarquent pas la même chose ; on interroge les fantômes en choisissant un sujet (chacun ne sait que certaines choses) ; on répond soi-même aux questions du carnet (J) ; on choisit le bon cahier, le bon livre. Une erreur coûte une heure d'horloge. Rien ne montre le chemin : un coup de pouce (G) est proposé après 3 minutes sans avancer sur une quête.
- Une boucle dure **10 minutes réelles** ; l'horloge avance de 9 h à 16 h et reste visible ; à 16 h, retour au départ et **sonnerie**. Les étapes marquées « dans la même boucle » sont alors à refaire.
- Pièces : le **hall d'entrée** (départ de chaque boucle, d'après les images de Sarah-Marie), le **couloir**, la **salle de classe** et la **bibliothèque**, ouverte de 11 h à 14 h seulement.
- Chaîne des quêtes :
  - Le panneau du hall donne les horaires de la bibliothèque.
  - L'élève fantôme rejoue sa journée et revient toujours à l'horloge, arrêtée sur 16 h chez les fantômes.
  - **Défi de Sam** : dans les **cendres** de la salle de classe, une page brûlée mène au **journal d'Inès**.
  - **Défi d'Inès** (proposition) : à la bibliothèque, le registre des prêts mène au livre d'Inès, et sa **fiche de prêt** porte le nom de Sam après chacun de ses emprunts.
  - **Ensemble** (proposition), dans une même boucle : Sam dessine Inès au tableau, Inès le voit, puis ils se prennent la main sous l'horloge entre 15 h 30 et 16 h.
  - À 16 h, la boucle est brisée et le lycée retrouve le monde humain.
- Chaque défi réussi **répare sa pièce** : ses cendres disparaissent et ne reviennent plus (carnet : « lycée réparé n / 3 »).
- Menu pause (Échap) : reprendre, carnet, commandes, son, recommencer la boucle (garde ce qui est compris), nouvelle partie. Écran de fin avec « Rejouer ».

Références de game design (des principes, pas des reprises) :
- *Outer Wilds* : seule la connaissance survit à la boucle ; le carnet relie indices et pistes.
- *The Sexy Brutale* et *Majora's Mask* : l'horloge toujours lisible, les horaires des pièces et des personnages, un couple à réunir avant la catastrophe.
- *Eternal Threads* : un incendie, et des pièces qui changent à mesure qu'on répare le passé.
- *Return of the Obra Dinn* : le carnet comme outil de déduction.

L'interface suit la direction artistique du logo « Echoes of Love » : nuit bleue, ivoire, braise orange pour seul accent, verre fumé (CSS `backdrop-filter`). Le jeu s'ouvre sur l'écran titre, puis le prologue. Les polices Shippori Mincho et Montserrat sont dans `assets3d/web/polices/` (licence OFL, réduites aux caractères latins) ; le logo vient des sources PhotoCraft de l'équipe (`assets3d/web/interface/`). Le détail est dans `docs/conception-jeu.md`, § 6. Les panneaux cachés ne floutent rien, sinon le jeu ralentit fortement.

## Ce que contient le dépôt

| Dossier | Contenu |
|---|---|
| `assets3d/web/` | Le jeu (Babylon.js) : hall, couloir, salle de classe et bibliothèque, deux mondes, deux élèves jouables (fantômes tant que la boucle tient), cinq PNJ à horaires fixes (décrits dans `quetes.js`), trois quêtes facultatives (photo de classe, casier d'Inès, origine de l'incendie), halos lumineux sur la cible de l'étape en cours, horloge de la boucle, carnet. Les `*_collisions.json` sont les volumes de collision du mobilier. |
| `assets3d/web/quetes.js` | **Indices, pistes, défis et fin**, en données. C'est le seul fichier à modifier pour placer un indice ou ajouter un défi ; le mode d'emploi est en tête du fichier. |
| `assets3d/ecole/` | Mobilier du pack « École de quartier » fourni par l'équipe (radiateurs, panneau d'affichage, plantes, corbeilles, console, manuels, lampe, cartables), placé dans Blender et cuit avec le reste. |
| `assets3d/exterieur/` | Textures de sol du pack « Végétation + sols » fourni par l'équipe (pavés, gravier, pelouse, sous-bois), utilisées par `cour.py`. Les végétaux peints du même pack ont servi de référence d'essences et de teintes : dans le jeu, arbres, haies, lierre, herbes et rochers sont modélisés dans `cour.py`. |
| `assets3d/` | Les scripts Blender : `hall.py` (le hall d'entrée), `couloir.py` (le couloir), `salle_classe.py` (la salle de classe), `bibliotheque.py` (la bibliothèque), `cour.py` (la cour et la façade, monde humain), `audit_scene.py` (contrôle des placements : objets hors pièce, meubles dans un mur), `collisions.py` (boîtes de collision du mobilier), `dessin_sam.py` (le dessin de Sam du journal d'Inès, rendu au trait depuis son modèle 3D), `gen_personnages.py` (personnages), `export_glb.py` (export pour le web, lumière cuite dans les textures). Rendus 4K, plan de film et bande webtoon dans `assets3d/rendus/`. |
| `docs/` | Pitch deck, storyboard, charte graphique, visuels, conception, déploiement : voir « Où trouver quoi » plus haut. |

## Le site de l'équipe

Le site (`frontend/`, Next.js) présente le jeu, le webtoon et la série animée ; sa page « Jeu » affiche la version en ligne (`NEXT_PUBLIC_GAME_URL`, à défaut l'URL du tunnel).

```bash
docker compose up --build          # site sur http://localhost:3000, jeu sur http://localhost:8765
```

À chaque push sur `a-tester`, la CI (`.github/workflows/build-and-push.yaml`) construit les images du site et du jeu et les publie sur ghcr.io, avec l'étiquette `latest`.

## Lancer la version 3D

```bash
python3 -m http.server 8765 --directory assets3d/web
```

Puis ouvrir http://localhost:8765. Touches : ZQSD ou flèches, Maj pour courir, Espace pour sauter, C pour changer de personnage, **R pour examiner, agir ou parler**, **J pour le carnet**, **H pour l'aide**, **Échap pour la pause**.

Une boucle dure 10 minutes réelles (réglage dans `quetes.js`). Pour tester : http://localhost:8765/?vitesse=20 (boucle 20 fois plus rapide), `?sansintro` (saute l'écran d'ouverture). Le joueur ne choisit ni son monde ni sa forme : Sam et Inès sont des fantômes dans le monde fantôme, et ne redeviennent humains qu'à la fin. Pour les essais seulement, `?test` réactive la touche E (changer de monde).

## Refabriquer les décors

L'horloge est animée par le jeu : on exporte donc le couloir sans ses aiguilles (`AIGUILLES=0`). Compter environ 6 minutes par pièce et par monde pour la cuisson ; les collisions, elles, se calculent en quelques secondes.

```bash
cd assets3d
B=/Applications/Blender.app/Contents/MacOS/Blender
for p in hall couloir salle_classe bibliotheque; do for m in humain fantome; do
  AIGUILLES=0 SCENE=$p.py $B -b -P export_glb.py -- web/${p}_$m.glb $m 4096 0 96
  SCENE=$p.py $B -b -P collisions.py -- web/${p}_${m}_collisions.json $m 64 64 1
done; done
```

Les cuissons se lancent l'une après l'autre : deux en même temps saturent la mémoire de la carte graphique et donnent des textures vides. La cour ne se cuit que dans le monde humain (`SCENE=cour.py`, même commandes).

Aperçu rapide d'une pièce, sans export : `$B -b -P hall.py -- apercu.png fantome 960 540 24`.

## Outils et droits

Blender (GPL), Babylon.js (Apache 2.0), pack « École de quartier » fourni par l'équipe (voir `assets3d/ecole/Lire-moi.txt`), pack « Végétation + sols » fourni par l'équipe (voir `assets3d/exterieur/Lire-moi.txt`), polices Shippori Mincho et Montserrat (SIL Open Font License, textes dans `assets3d/web/polices/`), logo et icône de l'équipe exportés avec PhotoCraft, MPFB (GPL pour le code), contenus MakeHuman (CC0), ffmpeg. Tout le son (sonnerie, ambiance, musique, bruitages) est synthétisé dans le navigateur (Web Audio) : aucun fichier son, aucun droit à gérer. Le jeu ne collecte aucune donnée personnelle et ne sauvegarde rien. Produit avec l'assistant Claude : à noter au journal d'IA demandé par le guide des studios. Les planches « SÉRIE » du Miro (images générées par ChatGPT, ajoutées par l'équipe le 16/12) ont servi de référence visuelle pour les uniformes et le journal rouge : à noter au même journal comme « référence Miro de l'équipe » ; aucune n'est intégrée au jeu.
