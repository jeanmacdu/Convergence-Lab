# Echoes of Love — kit de la charte graphique

Éléments repris de l'interface du jeu (`assets3d/web/index.html`), tous sans fond : PNG transparents et SVG vectoriels.
Les éléments ivoire sont faits pour un fond sombre (la nuit `#070B14`). Sur fond clair, utiliser les logos `-fond-clair` ou `-monochrome-nuit` et l'horloge `horloge-16h-nuit`.

## Les quatre signes
- **L'écho** : le mot en Shippori Mincho ivoire, doublé de deux fantômes bleus décalés à gauche (spectre à 26 % puis 12 %), avec un léger halo ivoire.
- **Les filets** : un mot en Montserrat SemiBold, capitales espacées (0,42 em), couleur braise, entre deux traits ivoire à 30 %.
- **L'horloge** : le O du logo, avec un anneau ivoire, une aiguille des heures braise et un arc braise qui suit la boucle (9 h → 16 h). Arrêtée sur 16 h.
- **Les braises** : des points chauds qui montent du bas de l'image.

## Dossiers
| Dossier | Contenu |
|---|---|
| `01-logos` | logo complet, logo compact, mot « Echoes », sceau, chacun en trois versions : d'origine (fond sombre), `-fond-clair`, `-monochrome-nuit` |
| `02-horloge` | horloge à 16 h et à 9 h, sans cadran, version nuit, trois états de l'arc de la boucle ; SVG et PNG 2048 px (plus 512, 256, 128 et 64 px) |
| `03-signes` | écho, filets (seuls ou autour d'un mot), panneaux de verre fumé, touches du clavier (normales et actives), repères de cadre, flèche, pastilles « PLAN 01 » à « PLAN 12 », frise de la boucle ; modèles SVG à texte modifiable |
| `04-textures` | calques 3840 × 2160 à poser sur une image : braises, halo braise, halo spectre, vignette de nuit |
| `05-couleurs` | palette en CSS, JSON, GPL (GIMP, Krita, Inkscape) et SVG, pastilles unies 512 px |
| `06-polices` | Shippori Mincho (Regular, SemiBold, ExtraBold) et Montserrat (variable), en TTF et WOFF, avec leurs licences |
| `07-maquettes-3d` | coupes isométriques des pièces dans les deux mondes et de la cour (rendus Blender) |
| `08-personnages` | Sam, Inès, Mme Aubert, la jeune fille fantôme (rendus Blender), les deux dessins du journal |

## Les trois versions du logo
- **D'origine** (fichiers de l'équipe, en PNG sans perte) : pour fond sombre. Lettres ivoire, écho bleu, braises.
- **`-fond-clair`** : pour fond ivoire ou blanc. L'ivoire passe en nuit en gardant le grain usé des lettres, l'écho passe en spectre profond (`#2E489E`, plus discret) et la braise est assombrie de 14 % pour rester lisible. Les poussières pâles deviennent gris clair au lieu de faire des points noirs.
- **`-monochrome-nuit`** : une seule couleur (nuit), sans écho et sans les petites braises rondes, pour l'impression en une couleur, le tampon ou la gravure.
- Ne pas poser la version d'origine sur un fond clair : l'ivoire y disparaît.

## Couleurs
| Nom | Hex | Usage |
|---|---|---|
| Nuit | `#070B14` | fond |
| Encre | `#090D18` | teinte des panneaux de verre (62 % en haut, 46 % en bas) |
| Ivoire | `#EFE9DC` | titres et texte ; 74 % texte courant, 46 % mentions, 30 % filets |
| Braise | `#E0662E` | la seule couleur d'accent |
| Braise claire | `#FFB46A` | chiffres et heures mis en valeur, touche active |
| Spectre | `#86A8FF` | le monde fantôme, l'écho des titres |

## Règles de mise en page
- Angles vifs (2 px au plus), pas de cartes arrondies.
- Une seule couleur d'accent par écran : la braise.
- Titres en Shippori Mincho, libellés en Montserrat SemiBold, en capitales espacées de 0,34 à 0,42 em.
- Le verre fumé suppose un flou de l'image derrière (16 px dans le jeu). Ce flou se règle dans l'outil de mise en page, puisqu'un PNG ne peut pas le porter.

## Licences
- Polices : SIL Open Font License 1.1 (fichiers `OFL-*.txt`), redistribution autorisée avec la licence.
- Logos, horloge, signes, maquettes et personnages : équipe Convergence Lab, projet « Sam & Inès et la Boucle Temporelle ».
