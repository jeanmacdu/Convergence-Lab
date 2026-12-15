// Quêtes, défis et indices de « Sam & Inès et la Boucle Temporelle ».
// Ce fichier ne contient que des données : le moteur (index.html) les lit, les affiche dans le journal (touche J)
// et vérifie les étapes. L'histoire vient du brief de l'équipe ; ce qui reste « à définir » attend ses consignes.
//
// Ce qui recommence à chaque boucle (16 h → 9 h, sonnerie) : la position des élèves, les portes refermées.
// Ce qui reste d'une boucle à l'autre : les indices trouvés, les étapes accomplies, les pièces débloquées.
//
// Repère des positions : 1 unité = 1 mètre, sol à y = 0.
//   Couloir : x de -2,6 à 2,6, z de 0 à -30 (le fond, avec l'horloge, est à z = -30).
//   Salle de classe : x de -3,3 à -10,9, z de -3,6 à -11,4 (le tableau noir est au mur x = -10,9).
//
// Types d'étapes : "zone" (aller dans un lieu), "interaction" (R sur une porte ou un objet), "indice" (trouver un indice),
// "monde" (être dans un monde), "perso" (jouer tel personnage), "heure" (avant une heure de la boucle),
// "ensemble" (Sam et Inès réunis au même endroit), "a_definir" (affichée dans le journal, ne se valide pas encore).
// parBoucle: true : l'étape s'efface à 16 h si la mission n'est pas finie (il faut la refaire dans une même boucle).
// perso: "Sam" sur une interaction : seul ce personnage peut la faire.

window.QUETES = {
  // Écran d'ouverture (brief de l'équipe).
  histoire: {
    titre: "Sam & Inès et la Boucle Temporelle",
    lignes: [
      "Un incendie a ravagé entièrement le lycée.",
      "Sam et Inès se retrouvent dans l’établissement, désormais peuplé de fantômes, prisonniers d’une boucle temporelle.",
      "Cette boucle leur offre une seconde chance : revenir à la vie et retrouver le monde humain.",
      "Chaque boucle dure 10 minutes : l’horloge du lycée avance de 9 h à 16 h. Explorez les lieux et réussissez les défis.",
    ],
  },

  // La boucle : 10 minutes réelles, de 9 h à 16 h.
  boucle: { debut: "09:00", fin: "16:00", minutesReelles: 10 },

  missions: [
    {
      id: "salle_de_classe",
      titre: "La salle de classe",
      description: "Une porte du couloir donne sur la salle de classe.",
      etapes: [
        { id: "trouver_porte", texte: "Trouver la porte de la salle de classe", type: "zone", zone: "porte_classe" },
        { id: "ouvrir_porte", texte: "Ouvrir la porte (R)", type: "interaction", cible: "porte_classe" },
        { id: "entrer", texte: "Entrer dans la salle de classe", type: "zone", zone: "salle_classe" },
      ],
      recompense: { debloque: "salle_classe" },
    },
    {
      id: "journal_ines",
      defi: true,
      titre: "Défi de Sam : le journal d’Inès",
      description: "Dans une salle de classe, Sam découvre le journal intime d’Inès.",
      requiert: ["salle_de_classe"],
      etapes: [
        { id: "jouer_sam", texte: "Jouer Sam (C pour changer de personnage)", type: "perso", perso: "Sam" },
        { id: "ouvrir_journal", texte: "Trouver et ouvrir le journal intime d’Inès dans la salle de classe", type: "interaction", cible: "journal_ines" },
      ],
    },
    // Proposition (à valider par l'équipe) : le miroir du défi de Sam. Inès l'a dessiné en secret ; Sam répond en la
    // dessinant à la craie, en grand, au tableau. Le défi utilise la boucle : à 16 h, le tableau est effacé avec le reste,
    // donc Sam dessine et Inès voit le dessin dans une même boucle de 10 minutes.
    {
      id: "defi_ines",
      defi: true,
      titre: "Défi d’Inès : le dessin au tableau",
      description: "Sam répond au dessin du journal : il dessine Inès à la craie au tableau. Inès doit le voir avant 16 h, sinon le tableau est effacé.",
      requiert: ["journal_ines"],
      etapes: [
        { id: "dessiner", texte: "Avec Sam, dessiner Inès au tableau noir (R)", type: "interaction", cible: "tableau", perso: "Sam", parBoucle: true },
        { id: "jouer_ines", texte: "Jouer Inès (C)", type: "perso", perso: "Inès", parBoucle: true },
        { id: "voir", texte: "Avec Inès, regarder le tableau avant 16 h (R)", type: "interaction", cible: "tableau", perso: "Inès", parBoucle: true },
      ],
    },
    // Proposition (à valider) : le couple se forme sous l'horloge du couloir, à la fin de la boucle. C'est à 16 h que tout
    // recommence : s'ils sont ensemble à ce moment-là, la boucle ne recommence pas.
    {
      id: "couple",
      titre: "Sam et Inès se mettent en couple",
      description: "Les deux défis réussis, Sam et Inès se retrouvent sous l’horloge du couloir entre 15 h 30 et 16 h. À 16 h, la boucle ne recommence pas.",
      requiert: ["journal_ines", "defi_ines"],
      annonce: ["ENSEMBLE", "Restez sous l’horloge jusqu’à 16 h"],
      etapes: [
        { id: "ensemble", texte: "Réunir Sam et Inès sous l’horloge du couloir, entre 15 h 30 et 16 h (C pour aller chercher l’autre)", type: "ensemble", zone: "horloge", heures: ["15:30", "16:00"], parBoucle: true },
        { id: "main", texte: "Lui prendre la main (R)", type: "interaction", cible: "main", parBoucle: true },
      ],
    },
  ],

  // Pour arrêter la boucle : tous les défis réussis ET Sam et Inès en couple. La fin arrive à 16 h, au lieu du retour à 9 h.
  fin: {
    requiert: ["journal_ines", "defi_ines", "couple"],
    titre: "LA BOUCLE EST BRISÉE",
    texte: "Le lycée retrouve son état d’avant l’incendie. Tout le monde revient à la vie et retrouve le monde humain.",
  },

  // Objets avec lesquels on interagit (R).
  objets: [
    {
      id: "journal_ines",
      nom: "le journal intime d’Inès",
      position: [-6.15, 0.83, -8.95],          // sur un pupitre de la rangée du milieu, près de l'allée
      monde: "fantome",
      perso: "Sam",                            // seul Sam peut l'ouvrir
      page: { image: "dessin_sam.png", texte: "Un dessin de Sam. En le voyant, Sam comprend les sentiments d’Inès à son égard." },
    },
  ],

  // Le dessin de Sam au tableau (défi d'Inès) : il s'efface à chaque boucle.
  tableau: { image: "dessin_ines.png", texte: "Sam a répondu à son dessin : il l’a dessinée au tableau." },

  // Traces de l'incendie : cendres au sol dans certaines salles (monde fantôme).
  cendres: [
    { piece: "salle_classe", position: [-5.4, -5.2], taille: 2.2 },
    { piece: "salle_classe", position: [-8.6, -10.3], taille: 2.8 },
    { piece: "salle_classe", position: [-9.6, -6.4], taille: 1.6 },
    { piece: "salle_classe", position: [-4.3, -10.6], taille: 1.4 },
  ],

  // Les indices que l'équipe place dans le décor. Vide tant que rien n'est fourni.
  // {
  //   id: "id_unique",
  //   titre: "Titre court",
  //   texte: "Ce que le joueur lit quand il le trouve.",
  //   piece: "couloir" | "salle_classe",
  //   position: [x, y, z],                      // voir le repère plus haut
  //   monde: "humain" | "fantome" | "les deux",
  //   heures: ["09:00", "16:00"],               // facultatif : visible seulement dans ce créneau de la boucle
  //   support: "objet" | "tableau",             // « tableau » : le texte s'écrit à la craie sur le tableau noir
  // }
  indices: [],

  // Verrous : une porte reste fermée tant que les indices listés n'ont pas été trouvés. Liste vide = porte libre.
  verrous: {
    porte_classe: { indices: [], message: "La porte est fermée." },
  },
};
