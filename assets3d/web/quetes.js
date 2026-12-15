// Quêtes de « Sam & Inès et la Boucle Temporelle » — données lues par le moteur (index.html).
// Le pourquoi de chaque choix : docs/conception-jeu.md.
//
// Principe : la progression par la connaissance (Outer Wilds). Rien ne s'emporte d'une boucle à l'autre, sauf ce que
// Sam et Inès ont compris. On examine le décor (R) → on trouve un INDICE → il ouvre une PISTE dans le carnet (J) →
// la piste révèle un DÉFI ou la façon de le réussir. Les défis ne sont pas donnés d'avance : il faut les découvrir.
//
// Ce qui recommence à 16 h : retour au hall, portes refermées, tableau effacé, étapes « parBoucle » à refaire.
// Ce qui reste : indices, pistes, étapes et défis réussis, pièces réparées (leurs cendres ne reviennent pas).
//
// Source : le brief de l'équipe (incendie, boucle de 10 min de 9 h à 16 h, sonnerie, cendres, journal d'Inès, fin).
// Marqué PROPOSITION : ce que le brief laissait à définir, à valider par l'équipe.
//
// Repère : 1 unité = 1 m, sol à y = 0.
//   Hall d'entrée : x -7 → 7, z 2,7 → 16 (départ ; arche vers le couloir à z = 2,4).
//   Couloir : x -2,6 → 2,6, z 0 → -30 (horloge au fond). Portes à droite (x = -2,6) : z = -7,5 classe, z = -18,2 bibliothèque.
//   Salle de classe : x -3,3 → -10,9, z -3,6 → -11,4.   Bibliothèque : x -3,3 → -13,1, z -12,6 → -24,8.

window.QUETES = {
  histoire: {
    titre: "Sam & Inès et la Boucle Temporelle",
    lignes: [
      "Un incendie a ravagé entièrement le lycée.",
      "Sam et Inès se réveillent dans le hall, au son de la sonnerie. L’établissement est désormais peuplé de fantômes, et ils sont prisonniers d’une boucle temporelle.",
      "Cette boucle leur offre une seconde chance : revenir à la vie et retrouver le monde humain.",
      "Chaque boucle dure 10 minutes. L’horloge avance de 9 h à 16 h, puis tout recommence.",
    ],
  },

  boucle: { debut: "09:00", fin: "16:00", minutesReelles: 10 },

  pieces: {
    hall: "Hall d’entrée", couloir: "Couloir", salle_classe: "Salle de classe", bibliotheque: "Bibliothèque", cour: "Cour d’entrée",
  },

  // PROPOSITION — horaires des pièces (principe de The Sexy Brutale et Majora's Mask : on apprend l'emploi du temps).
  horaires: { bibliotheque: ["11:00", "14:00"] },

  // PROPOSITION — l'élève fantôme rejoue sa journée ; quoi qu'elle fasse, elle revient vers l'horloge.
  fantome: [
    { de: "09:00", a: "11:00", position: [0.5, -20] },
    { de: "11:00", a: "14:00", position: [-9.4, -23.2] },
    { de: "14:00", a: "16:00", position: [0.4, -26.6] },
  ],

  // ------------------------------------------------------------ PNJ : ceux qui sont restés
  // PROPOSITION — le brief veut un lycée « rempli de fantômes ». Ce sont les autres élèves et la bibliothécaire, pris dans
  // l'incendie. Ils rejouent leur journée à heures fixes (principe de The Sexy Brutale et de Majora's Mask) : on apprend où
  // les trouver, et chacun dit une chose utile à une quête. Quand la boucle est brisée, ils redeviennent humains (brief :
  // « tout le monde retourne dans le monde des humains »). Noms inventés. Positions [x, z] ; ils traversent les murs.
  // teinte : nuance du pull, pour distinguer les élèves qui partagent un modèle. revele : pistes ouvertes par la réplique.
  pnj: [
    {
      id: "bibliothecaire", nom: "Mme Aubert", role: "Bibliothécaire", modele: "bibliothecaire.glb",
      horaires: [
        { de: "09:00", a: "11:00", position: [-2.4, 5.2], revele: ["p_biblio"],
          texte: "La bibliothèque ? Pas avant 11 h. Et je ferme à 14 h, comme tous les jours. Comme tous les jours…" },
        { de: "11:00", a: "14:00", position: [-4.6, -13.15],
          texte: "Tout est noté dans le registre, sur le comptoir. Il y a un livre qui ne passe jamais une nuit sur son rayon." },
        { de: "14:00", a: "16:00", position: [1.3, -25.2],
          texte: "C’est fermé. Je viens voir l’heure, et il est toujours presque 16 h." },
      ],
      humain: { position: [-2.0, 14.2], texte: "Vous me rendrez ce livre demain. Demain… j’aime bien dire ce mot." },
    },
    {
      id: "theo", nom: "Théo", role: "Élève", modele: "eleve_garcon.glb", teinte: [0.55, 0.75, 0.6],
      horaires: [
        { de: "09:00", a: "12:00", position: [2.6, 11.5],
          texte: "Tu as entendu la sonnerie ? 9 h. Elle sonne toujours 9 h, et on est toujours là." },
        { de: "12:00", a: "16:00", position: [1.6, -4.5],
          texte: "Inès écrit dans un cahier rouge, en classe. Elle le laisse sur son pupitre. Moi, je n’ai jamais osé l’ouvrir." },
      ],
      humain: { position: [4.4, 22.6], texte: "Il est 16 h passées. Ça ne m’était jamais arrivé." },
    },
    {
      id: "jade", nom: "Jade", role: "Élève", modele: "eleve_fille.glb", teinte: [0.95, 0.8, 0.5],
      horaires: [
        { de: "09:00", a: "13:00", position: [-1.8, 13.6],
          texte: "La grande porte ne s’ouvre plus depuis l’incendie. Alors on est tous restés." },
        { de: "13:00", a: "15:30", position: [1.5, -22.0],
          texte: "Tu vois l’élève qui flotte, là-bas ? Elle finit toujours devant l’horloge. Comme nous tous." },
        { de: "15:30", a: "16:00", position: [-1.4, -26.2], revele: ["p_16h"],
          texte: "On finit tous ici, sous l’horloge, à attendre 16 h. Mais personne n’y est jamais venu à deux." },
      ],
      humain: { position: [-1.2, 20.5], texte: "Vous deux. Enfin." },
    },
    {
      id: "lina", nom: "Lina", role: "Élève", modele: "eleve_fille.glb", teinte: [0.6, 0.65, 0.95],
      horaires: [
        { de: "09:00", a: "13:00", position: [-4.4, -10.4],
          texte: "Sam regarde le tableau, jamais Inès. S’il a quelque chose à lui répondre, c’est là qu’elle le verra." },
        { de: "13:00", a: "16:00", position: [-1.4, -10.5],
          texte: "À 16 h, tout s’efface : le tableau, la journée. Ce qu’on veut dire, il faut le dire avant." },
      ],
      humain: { position: [-4.6, 27.0], texte: "Tu sens ? Ça ne sent plus la fumée." },
    },
    {
      id: "malo", nom: "Malo", role: "Élève", modele: "eleve_garcon.glb", teinte: [0.9, 0.6, 0.5],
      horaires: [
        { de: "09:00", a: "11:00", position: [-1.3, -15.4], revele: ["p_biblio"],
          texte: "J’attends l’ouverture. 11 h, pas avant : c’est écrit sur le panneau du hall." },
        { de: "11:00", a: "14:00", position: [-7.2, -21.5],
          texte: "Inès emprunte toujours le même livre. Le lendemain, c’est Sam qui le prend. Ils ne se croisent jamais." },
        { de: "14:00", a: "16:00", position: [0.5, 5.0],
          texte: "Fermé. Je reviendrai demain. Enfin… « demain »." },
      ],
      humain: { position: [2.0, 11.0], texte: "C’était la sonnerie de fin des cours. La vraie." },
    },
  ],

  // ------------------------------------------------------------ INDICES : ce qu'on examine dans le décor (R)
  // cible: "spectre" suit l'élève fantôme ; sinon position [x, y, z]. revele : pistes ouvertes par l'indice.
  indices: [
    {
      id: "affichage", titre: "Le panneau d’affichage", lieu: "Hall d’entrée", monde: "les deux", position: [-4.9, 1.5, 3.25], rayon: 1.7,
      texte: "L’emploi du temps du jour, punaisé de travers. Dernière sonnerie : 16 h. Et une note à la main : « Bibliothèque ouverte de 11 h à 14 h seulement. »",
      revele: ["p_biblio"],
    },
    {
      id: "eleve_fantome", titre: "L’élève fantôme", lieu: "Couloir", monde: "fantome", cible: "spectre", rayon: 1.9,
      texte: "Une élève fantôme rejoue sa journée. Où qu’elle aille, elle finit par revenir fixer l’horloge, tout au fond du couloir.",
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
    {
      id: "registre", titre: "Le registre des prêts", lieu: "Bibliothèque, comptoir", monde: "fantome", position: [-5.1, 1.2, -13.95], rayon: 1.5,
      texte: "Une colonne entière au nom d’Inès, toujours le même livre : « Le Grand Meaulnes ». Chaque fois, il revient le lendemain… et repart aussitôt.",
      revele: ["p_livre"],
    },
  ],

  // ------------------------------------------------------------ PISTES : ce que Sam et Inès en déduisent (carnet)
  pistes: {
    p_biblio: { texte: "La bibliothèque n’ouvre que de 11 h à 14 h. Inès y passait chaque jour.", vers: "Couloir, deuxième porte à droite, entre 11 h et 14 h" },
    p_horloge: { texte: "Les fantômes reviennent toujours à l’horloge du fond du couloir.", vers: "Aller voir l’horloge" },
    p_16h: { texte: "16 h, l’heure où tout recommence. Si la boucle peut se briser, c’est à ce moment-là, sous l’horloge.", vers: "Être sous l’horloge juste avant 16 h" },
    p_journal: { texte: "Inès écrivait dans cette salle. Son journal ne doit pas être loin.", vers: "Fouiller les pupitres (avec Sam)" },
    p_livre: { texte: "Quelqu’un emprunte « Le Grand Meaulnes » juste après Inès, à chaque fois.", vers: "Le rayonnage du fond, avec Inès" },
    p_reponse: { texte: "Inès a dessiné Sam. Il sait ce qu’elle ressent ; à lui de répondre, avant que la boucle n’efface tout.", vers: "Le tableau noir" },
    p_lecteur: { texte: "Sur la fiche, après chaque nom d’Inès : Sam. Il lisait ses livres pour la comprendre.", vers: "Le lui dire" },
  },

  // ------------------------------------------------------------ DÉFIS
  // revelePar : la ou les pistes qui font apparaître le défi. requiert : défis à réussir avant.
  // repare : la pièce dont les cendres disparaissent quand le défi est réussi (Eternal Threads).
  // Étapes : zone, interaction, perso, piste, ensemble (Sam et Inès réunis), monde.
  defis: [
    {
      id: "salle_de_classe", titre: "La salle de classe", mission: true,
      description: "Du hall, l’arche mène au couloir. Une de ses portes donne sur la salle de classe.",
      etapes: [
        { id: "porte", texte: "Trouver la porte de la salle de classe, dans le couloir", type: "zone", zone: "porte_classe" },
        { id: "ouvrir", texte: "Ouvrir la porte", type: "interaction", cible: "porte_classe" },
        { id: "entrer", texte: "Entrer dans la salle de classe", type: "zone", zone: "salle_classe" },
      ],
    },
    {
      id: "journal_ines", defi: true, revelePar: "p_journal", requiert: ["salle_de_classe"], repare: "salle_classe",
      titre: "Le journal d’Inès", qui: "Défi de Sam",
      description: "Dans une salle de classe, Sam découvre le journal intime d’Inès.",
      etapes: [
        { id: "ouvrir", texte: "Avec Sam, trouver le journal sur un pupitre et l’ouvrir", type: "interaction", cible: "journal_ines", perso: "Sam" },
      ],
      revele: ["p_reponse"],
    },
    // PROPOSITION — miroir du défi de Sam : chacun découvre ce que l'autre ressent par une trace écrite.
    {
      id: "defi_ines", defi: true, revelePar: "p_biblio", repare: "bibliotheque",
      titre: "Le livre d’Inès", qui: "Défi d’Inès",
      description: "Inès passait à la bibliothèque chaque jour. Quelque chose l’y attend, mais la porte n’ouvre que trois heures par boucle.",
      etapes: [
        { id: "entrer", texte: "Entrer dans la bibliothèque (ouverte de 11 h à 14 h)", type: "zone", zone: "bibliotheque" },
        { id: "quel", texte: "Trouver quel livre Inès emprunte", type: "piste", piste: "p_livre" },
        { id: "fiche", texte: "Avec Inès (C), prendre le livre au rayonnage du fond et lire la fiche de prêt", type: "interaction", cible: "livre_ines", perso: "Inès" },
      ],
      revele: ["p_lecteur"],
    },
    // PROPOSITION — tout dans une même boucle : Sam répond au tableau, Inès le voit, ils se retrouvent sous l'horloge
    // à l'heure où tout recommence, et se prennent la main (Anju et Kafei, Majora's Mask). À 16 h, la boucle ne recommence pas.
    {
      id: "couple", defi: true, revelePar: ["p_reponse", "p_lecteur"], requiert: ["journal_ines", "defi_ines"], repare: "couloir",
      titre: "Ensemble", qui: "Sam et Inès",
      description: "Ils savent ce que l’autre ressent. Il reste à se le dire, dans une seule boucle, avant 16 h.",
      annonce: ["Ensemble", "Restez sous l’horloge jusqu’à 16 h"],
      etapes: [
        { id: "ou", texte: "Comprendre où et quand se retrouver (une piste manque)", type: "piste", piste: "p_16h" },
        { id: "dessiner", texte: "Avec Sam, dessiner Inès au tableau noir", type: "interaction", cible: "tableau", perso: "Sam", parBoucle: true },
        { id: "voir", texte: "Avec Inès (C), regarder le tableau avant qu’il ne soit effacé", type: "interaction", cible: "tableau", perso: "Inès", parBoucle: true },
        { id: "reunis", texte: "Réunir Sam et Inès sous l’horloge, entre 15 h 30 et 16 h", type: "ensemble", zone: "horloge", heures: ["15:30", "16:00"], parBoucle: true },
        { id: "main", texte: "Se prendre la main", type: "interaction", cible: "main", parBoucle: true },
      ],
    },
  ],

  fin: {
    requiert: ["journal_ines", "defi_ines", "couple"],
    titre: "La boucle est brisée",
    texte: "Le lycée retrouve son état d’avant l’incendie. Tout le monde revient à la vie et retrouve le monde humain. Dans le hall, la grande porte s’est ouverte sur la cour.",
  },

  // ------------------------------------------------------------ objets et décor
  objets: [
    {
      id: "journal_ines", nom: "le journal intime d’Inès", position: [-6.15, 0.83, -8.95], monde: "fantome", perso: "Sam",
      page: { image: "dessin_sam.png", texte: "Un dessin de Sam. En le voyant, Sam comprend les sentiments d’Inès à son égard." },
    },
    {
      id: "livre_ines", nom: "« Le Grand Meaulnes »", position: [-4.75, 1.19, -24.33], taille: [0.045, 0.24, 0.17],
      monde: "fantome", perso: "Inès",
      page: { image: "fiche:pret", texte: "La fiche de prêt. Après chaque nom d’Inès, la même écriture : Sam. Il lisait ses livres, juste après elle." },
    },
  ],
  tableau: { image: "dessin_ines.png", texte: "Sam a répondu à son dessin : il l’a dessinée au tableau." },
  cendres: [
    { position: [-5.4, -5.2], taille: 2.2, piece: "salle_classe" },
    { position: [-8.6, -10.3], taille: 2.8, piece: "salle_classe" },
    { position: [-9.6, -6.4], taille: 1.6, piece: "salle_classe" },
    { position: [-4.3, -10.6], taille: 1.4, piece: "salle_classe" },
    { position: [-6.2, -17.4], taille: 2.4, piece: "bibliotheque" },
    { position: [-11.2, -22.4], taille: 2.6, piece: "bibliotheque" },
    { position: [-11.8, -15.0], taille: 1.8, piece: "bibliotheque" },
    { position: [-0.8, -24.0], taille: 2.0, piece: "couloir" },
    { position: [1.2, -11.5], taille: 1.6, piece: "couloir" },
  ],
};
