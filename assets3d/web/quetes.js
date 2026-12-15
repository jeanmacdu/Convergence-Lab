// Quêtes de « Sam & Inès et la Boucle Temporelle » — données lues par le moteur (index.html).
//
// Principe : la progression par la connaissance. Rien ne s'emporte d'une boucle à l'autre, sauf ce que Sam et Inès ont
// compris. On examine le décor (R) → on trouve un INDICE → il ouvre une PISTE dans le carnet (J) → la piste révèle un
// DÉFI ou la façon de le réussir. Les défis ne sont pas donnés d'avance : il faut les découvrir.
//
// Ce qui recommence à 16 h : les élèves reviennent au départ, la porte se referme, le tableau s'efface,
//   et les étapes marquées parBoucle sont à refaire dans une même boucle.
// Ce qui reste : indices trouvés, pistes, étapes et défis réussis.
//
// Source : le brief de l'équipe (incendie, boucle de 10 min de 9 h à 16 h, sonnerie, cendres, journal d'Inès, fin).
// Marqué PROPOSITION : ce que le brief laissait à définir, à valider par l'équipe.
//
// Repère : 1 unité = 1 m, sol à y = 0. Couloir : x -2,6 → 2,6, z 0 → -30 (horloge au fond, z = -30).
//          Salle de classe : x -3,3 → -10,9, z -3,6 → -11,4 (tableau au mur x = -10,9).

window.QUETES = {
  histoire: {
    titre: "Sam & Inès et la Boucle Temporelle",
    lignes: [
      "Un incendie a ravagé entièrement le lycée.",
      "Sam et Inès se retrouvent dans l’établissement, désormais peuplé de fantômes, prisonniers d’une boucle temporelle.",
      "Cette boucle leur offre une seconde chance : revenir à la vie et retrouver le monde humain.",
      "Chaque boucle dure 10 minutes. L’horloge avance de 9 h à 16 h, puis tout recommence.",
    ],
  },

  boucle: { debut: "09:00", fin: "16:00", minutesReelles: 10 },

  // ------------------------------------------------------------ INDICES : ce qu'on examine dans le décor (R)
  // cible: "spectre" suit l'élève fantôme ; sinon position [x, y, z]. revele : pistes ouvertes par l'indice.
  indices: [
    {
      id: "eleve_fantome", titre: "L’élève fantôme", lieu: "Couloir", monde: "fantome", cible: "spectre", rayon: 1.9,
      texte: "Une élève fantôme, immobile au milieu du couloir. Elle ne quitte pas des yeux l’horloge, tout au fond.",
      revele: ["p_horloge"],
    },
    {
      id: "horloge_arretee", titre: "L’horloge arrêtée", lieu: "Couloir, au fond", monde: "fantome", position: [0, 1.6, -29.2], rayon: 2.2,
      texte: "Chez les fantômes, l’horloge du couloir ne bouge plus : elle est bloquée sur 16 h, l’heure où tout recommence.",
      revele: ["p_16h"],
    },
    {
      id: "page_brulee", titre: "La page brûlée", lieu: "Salle de classe", monde: "fantome", position: [-5.4, 0.25, -5.2], rayon: 1.5,
      texte: "Dans les cendres, un coin de page à moitié brûlé. Un trait de crayon, et l’écriture d’Inès.",
      revele: ["p_journal"],
    },
  ],

  // ------------------------------------------------------------ PISTES : ce que Sam et Inès en déduisent (carnet)
  pistes: {
    p_horloge: { texte: "Les fantômes regardent l’horloge du fond du couloir.", vers: "Aller voir l’horloge" },
    p_16h: { texte: "16 h, l’heure où tout recommence. Si la boucle peut se briser, c’est à ce moment-là, sous l’horloge.", vers: "Être sous l’horloge juste avant 16 h" },
    p_journal: { texte: "Inès écrivait dans cette salle. Son journal ne doit pas être loin.", vers: "Fouiller les pupitres (avec Sam)" },
    p_reponse: { texte: "Inès a dessiné Sam. Il sait maintenant ce qu’elle ressent. À lui de répondre, avant que la boucle n’efface tout.", vers: "Le tableau noir" },
    p_ensemble: { texte: "Sam et Inès ressentent la même chose. Il leur reste à se retrouver au bon endroit, au bon moment.", vers: "Se retrouver" },
  },

  // ------------------------------------------------------------ DÉFIS
  // revelePar : la piste qui fait apparaître le défi dans le carnet. requiert : défis à réussir avant.
  // Étapes : zone, interaction, perso, piste (connaître une piste), ensemble (Sam et Inès réunis), a_definir.
  defis: [
    {
      id: "salle_de_classe", titre: "La salle de classe", mission: true,
      description: "Une porte du couloir donne sur la salle de classe.",
      etapes: [
        { id: "porte", texte: "Trouver la porte de la salle de classe", type: "zone", zone: "porte_classe" },
        { id: "ouvrir", texte: "Ouvrir la porte", type: "interaction", cible: "porte_classe" },
        { id: "entrer", texte: "Entrer dans la salle de classe", type: "zone", zone: "salle_classe" },
      ],
    },
    {
      id: "journal_ines", defi: true, revelePar: "p_journal", requiert: ["salle_de_classe"],
      titre: "Le journal d’Inès", qui: "Défi de Sam",
      description: "Dans une salle de classe, Sam découvre le journal intime d’Inès.",
      etapes: [
        { id: "ouvrir", texte: "Avec Sam, trouver le journal sur un pupitre et l’ouvrir", type: "interaction", cible: "journal_ines", perso: "Sam" },
      ],
      revele: ["p_reponse"],
    },
    // PROPOSITION — miroir du défi de Sam : Inès l'a dessiné en secret, il répond en la dessinant à la craie au tableau.
    // Il se sert de la boucle : à 16 h le tableau s'efface, donc Sam dessine et Inès voit le dessin dans une même boucle.
    {
      id: "defi_ines", defi: true, revelePar: "p_reponse", requiert: ["journal_ines"],
      titre: "Le dessin au tableau", qui: "Défi d’Inès",
      description: "Sam répond au dessin du journal. Inès doit le voir avant 16 h : à chaque boucle, le tableau est effacé.",
      etapes: [
        { id: "dessiner", texte: "Avec Sam, dessiner Inès au tableau noir", type: "interaction", cible: "tableau", perso: "Sam", parBoucle: true },
        { id: "voir", texte: "Avec Inès (C), regarder le tableau avant 16 h", type: "interaction", cible: "tableau", perso: "Inès", parBoucle: true },
      ],
      revele: ["p_ensemble"],
    },
    // PROPOSITION — le couple se forme sous l'horloge, à l'heure où tout recommence : à 16 h, la boucle ne recommence pas.
    {
      id: "couple", defi: true, revelePar: "p_ensemble", requiert: ["journal_ines", "defi_ines"],
      titre: "Ensemble", qui: "Sam et Inès",
      description: "Pour arrêter la boucle, tous les défis réussis, Sam et Inès doivent se mettre en couple.",
      annonce: ["Ensemble", "Restez sous l’horloge jusqu’à 16 h"],
      etapes: [
        { id: "ou", texte: "Comprendre où et quand se retrouver (une piste manque)", type: "piste", piste: "p_16h" },
        { id: "reunis", texte: "Réunir Sam et Inès sous l’horloge, entre 15 h 30 et 16 h (C pour aller chercher l’autre)", type: "ensemble", zone: "horloge", heures: ["15:30", "16:00"], parBoucle: true },
        { id: "main", texte: "Se prendre la main", type: "interaction", cible: "main", parBoucle: true },
      ],
    },
  ],

  fin: {
    requiert: ["journal_ines", "defi_ines", "couple"],
    titre: "La boucle est brisée",
    texte: "Le lycée retrouve son état d’avant l’incendie. Tout le monde revient à la vie et retrouve le monde humain.",
  },

  // ------------------------------------------------------------ objets et décor
  objets: [
    {
      id: "journal_ines", nom: "le journal intime d’Inès", position: [-6.15, 0.83, -8.95], monde: "fantome", perso: "Sam",
      page: { image: "dessin_sam.png", texte: "Un dessin de Sam. En le voyant, Sam comprend les sentiments d’Inès à son égard." },
    },
  ],
  tableau: { image: "dessin_ines.png", texte: "Sam a répondu à son dessin : il l’a dessinée au tableau." },
  cendres: [
    { position: [-5.4, -5.2], taille: 2.2 },
    { position: [-8.6, -10.3], taille: 2.8 },
    { position: [-9.6, -6.4], taille: 1.6 },
    { position: [-4.3, -10.6], taille: 1.4 },
  ],
};
