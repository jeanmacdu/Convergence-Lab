# Notes de version — branche `a-tester`

Jeu : « Echoes of Love — Sam & Inès · La Boucle Temporelle » (Babylon.js, décors Blender).
Pour lancer : `python3 -m http.server 8765 --directory assets3d/web`, puis ouvrir `http://localhost:8765/`.

Le détail des mesures est dans `docs/audit-performance-affichage.md`, les choix de conception dans `docs/conception-jeu.md`.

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
