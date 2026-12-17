// Quêtes de « Sam & Inès et la Boucle Temporelle » — données lues par le moteur (index.html).
// Le pourquoi de chaque choix : docs/conception-jeu.md.
//
// Principe : la progression par la connaissance (Outer Wilds). Rien ne s'emporte d'une boucle à l'autre, sauf ce que
// Sam et Inès ont compris. Le jeu ne dit pas où aller : c'est une enquête.
//   OBSERVER   on examine le décor (R). Sam et Inès ne remarquent pas la même chose : chaque indice a deux regards.
//   INTERROGER on choisit un sujet à poser à un témoin. Chacun ne sait que certaines choses : il faut trouver à qui demander.
//   DÉDUIRE    le carnet (J) pose des questions. On y répond avec ce qu'on a compris ; une erreur coûte une heure d'horloge.
//   CHOISIR    plusieurs cahiers, plusieurs livres : le bon n'est pas désigné. Une erreur coûte aussi une heure.
//   AIDE       rien ne brille pour montrer le chemin. Après 3 minutes sans avancer sur une quête, un coup de pouce est proposé (G).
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
      photo: "J’avais signalé cette horloge : elle faisait des étincelles. Mon mot est resté sur la console du hall. Personne n’est venu.",
      ignore: "Je ne sais rien de cela. Je ne connais que mes livres et mes horaires.",
      sait: {
        affichage: "De 11 h à 14 h. Je n’ai jamais ouvert une minute plus tôt, et ce n’est pas un incendie qui va m’y obliger.",
        registre: "Les romans sont au fond, rangés par auteur, de gauche à droite. Et le règlement tient toujours : un livre à la fois. Qui se trompe attend l’heure suivante.",
        mur_noirci: "Sous l’horloge ? Cela ne m’étonne pas. Allez donc voir ce que j’ai laissé sur la console du hall.",
        note_entretien: "C’est mon mot. Elle crachait des étincelles depuis une semaine. On m’a répondu : « demain ». Si j’avais insisté…",
      },
      apres: { origine: "Alors c’était bien elle. Je l’avais écrit, noir sur blanc. Merci de me l’avoir dit : je n’aurai plus à me le demander." },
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
      photo: "C’est nous, à la rentrée. Ce jour-là, j’étais sur le banc du hall. Les lanternes ont clignoté, puis plus rien.",
      ignore: "Aucune idée. Je reste sur mon banc, moi, je regarde passer les gens.",
      sait: {
        page_brulee: "L’écriture d’Inès ? Elle écrit tout le temps, dans un cahier rouge. Elle le laisse sur son pupitre. Lequel… demande à Lina, elles sont dans la même classe.",
        casier: "Fermé ? Elle a une petite clé dorée. Jade saura où : elles arrivent ensemble le matin.",
        horloge_arretee: "16 h. Moi, à 16 h, j’ai vu les lanternes du hall clignoter. C’est tout ce que je sais.",
        mur_noirci: "Le feu ? Pour moi, ça vient des lanternes du hall. Elles ont clignoté juste avant.",
      },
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
      photo: "Le dernier jour… J’ai couru vers la grande porte. Elle était déjà trop chaude pour la toucher.",
      ignore: "Je ne sais pas. Pose la question à quelqu’un qui était là-bas.",
      sait: {
        casier: "Sa clé ? Elle ne la garde jamais sur elle. Elle la glisse sous le plaid du banc, dans le hall, là où elle attend le matin.",
        horloge_arretee: "On finit tous dessous, à 16 h. Seuls. Personne n’y est jamais venu à deux… Je me demande ce que ça ferait.",
        eleve_fantome: "Elle refait sa journée, comme nous. Et comme nous, elle finit devant l’horloge, juste avant 16 h.",
      },
      // saitRevele : pistes ouvertes quand le témoin répond sur ce sujet (ici, ce qui ouvre la question de la boucle).
      saitRevele: { horloge_arretee: ["p_a_deux"] },
      horaires: [
        { de: "09:00", a: "13:00", position: [-1.8, 13.6],
          texte: "La grande porte ne s’ouvre plus depuis l’incendie. Alors on est tous restés." },
        { de: "13:00", a: "15:30", position: [1.5, -22.0],
          texte: "Tu vois l’élève qui flotte, là-bas ? Elle finit toujours devant l’horloge. Comme nous tous." },
        { de: "15:30", a: "16:00", position: [-1.4, -26.2], revele: ["p_a_deux"],
          texte: "On finit tous ici, sous l’horloge, à attendre 16 h. Mais personne n’y est jamais venu à deux." },
      ],
      humain: { position: [-1.2, 20.5], texte: "Vous deux. Enfin." },
    },
    {
      id: "lina", nom: "Lina", role: "Élève", modele: "eleve_fille.glb", teinte: [0.6, 0.65, 0.95],
      photo: "J’étais en classe. La fumée passait sous la porte. Elle venait du couloir, du côté de l’horloge.",
      ignore: "Je ne sais pas. Je ne quitte presque jamais cette salle.",
      sait: {
        page_brulee: "Inès ? Elle s’assoit au deuxième rang depuis le tableau. Elle écrit pendant tous les cours.",
        cadre_vide: "La photo de classe ? Elle est tombée quand la vitre a claqué. Elle a glissé quelque part près de l’estrade.",
        mur_noirci: "La fumée passait sous la porte. Elle venait du fond du couloir, pas du hall.",
      },
      horaires: [
        { de: "09:00", a: "13:00", position: [-4.4, -10.4], revele: ["p_regard"],
          texte: "Sam regarde le tableau, jamais Inès. S’il a quelque chose à lui répondre, c’est là qu’elle le verra." },
        { de: "13:00", a: "16:00", position: [-1.4, -10.5], revele: ["p_regard"],
          texte: "Sam fixe le tableau toute la journée, jamais Inès. À 16 h, tout s’efface : le tableau, la journée. Ce qu’on veut dire, il faut le dire avant." },
      ],
      humain: { position: [-4.6, 27.0], texte: "Tu sens ? Ça ne sent plus la fumée." },
    },
    {
      id: "malo", nom: "Malo", role: "Élève", modele: "eleve_garcon.glb", teinte: [0.9, 0.6, 0.5],
      photo: "Je rangeais un livre. L’horloge du couloir grésillait depuis des jours. Personne n’écoutait.",
      ignore: "Ça ne me dit rien. Moi, à part les livres…",
      sait: {
        affichage: "11 h. Pas avant. J’ai essayé.",
        registre: "« Le Grand Meaulnes ». Inès le rend, et le lendemain c’est Sam qui le prend. Cherche à Alain-Fournier : tout est classé par auteur.",
        mur_noirci: "L’horloge du couloir grésillait depuis des jours. Je l’ai dit. Personne n’écoutait.",
      },
      horaires: [
        { de: "09:00", a: "11:00", position: [-1.3, -15.4], revele: ["p_biblio"],
          texte: "J’attends l’ouverture. 11 h, pas avant : c’est écrit sur le panneau du hall." },
        { de: "11:00", a: "14:00", position: [-6.3, -22.4],
          texte: "Inès emprunte toujours le même livre. Le lendemain, c’est Sam qui le prend. Ils ne se croisent jamais." },
        { de: "14:00", a: "16:00", position: [0.5, 5.0],
          texte: "Fermé. Je reviendrai demain. Enfin… « demain »." },
      ],
      humain: { position: [2.0, 11.0], texte: "C’était la sonnerie de fin des cours. La vraie." },
    },
  ],

  // ------------------------------------------------------------ INDICES : ce qu'on examine dans le décor (R)
  // quete : la quête à laquelle l'indice se rattache dans le carnet (tant qu'elle n'est pas découverte : « autres observations »).
  // cible: "spectre" suit l'élève fantôme ; sinon position [x, y, z]. revele : pistes ouvertes par l'indice.
  indices: [
    {
      id: "affichage", quete: "defi_ines", titre: "Le panneau d’affichage", lieu: "Hall d’entrée", monde: "les deux", position: [-4.9, 1.5, 3.25], rayon: 1.7,
      texte: "L’emploi du temps du jour, punaisé de travers. Dernière sonnerie : 16 h. Et une note à la main : « Bibliothèque ouverte de 11 h à 14 h seulement. »",
      sujet: "La bibliothèque",
      sam: "Onze heures. Je n’y vais jamais avant : c’est l’heure où elle y est.",
      ines: "Trois heures par jour. Je les connais par cœur, ces trois heures-là.",
      revele: ["p_biblio"],
    },
    {
      id: "eleve_fantome", quete: "couple", titre: "L’élève fantôme", lieu: "Couloir", monde: "fantome", cible: "spectre", rayon: 1.9,
      texte: "Une élève fantôme rejoue sa journée. Où qu’elle aille, elle finit par revenir fixer l’horloge, tout au fond du couloir.",
      sujet: "L’élève qui flotte",
      sam: "Elle ne nous voit pas. Ou elle fait semblant.",
      ines: "Elle marche comme quelqu’un qui a rendez-vous.",
      revele: ["p_horloge"],
    },
    {
      id: "horloge_arretee", quete: "couple", titre: "L’horloge arrêtée", lieu: "Couloir, au fond", monde: "fantome", position: [0, 1.6, -29.2], rayon: 2.2,
      texte: "Chez les fantômes, l’horloge du couloir ne bouge plus : elle est bloquée sur 16 h, l’heure où tout recommence.",
      sujet: "L’horloge arrêtée",
      sam: "16 h. La fin des cours. La fin de tout, apparemment.",
      ines: "Elle ne s’est pas arrêtée n’importe quand. Elle s’est arrêtée à l’heure où l’on se quitte.",
      revele: [],
    },
    {
      id: "page_brulee", quete: "journal_ines", titre: "La page brûlée", lieu: "Salle de classe", monde: "fantome", position: [-5.4, 0.25, -5.2], rayon: 1.5,
      texte: "Dans les cendres, un coin de page à moitié brûlé. Un trait de crayon, et l’écriture d’Inès.",
      sujet: "La page brûlée",
      sam: "C’est son écriture. Je la reconnaîtrais n’importe où : je la regarde écrire depuis septembre.",
      ines: "C’est à moi. Je croyais que tout avait brûlé… Sam ne doit pas tomber dessus. Ou peut-être que si.",
      revele: ["p_journal"],
    },
    {
      id: "registre", quete: "defi_ines", titre: "Le registre des prêts", lieu: "Bibliothèque, comptoir", monde: "fantome", position: [-5.1, 1.2, -13.95], rayon: 1.5,
      texte: "Une colonne entière au nom d’Inès, toujours le même livre : « Le Grand Meaulnes ». Chaque fois, il revient le lendemain… et repart aussitôt.",
      sujet: "Le registre des prêts",
      sam: "Mon nom doit bien y être quelque part, lui aussi.",
      ines: "Je le rends chaque soir. Je n’ai jamais regardé qui le prenait après moi.",
      revele: ["p_livre"],
    },
    // PROPOSITION (idées de l'équipe, 15/12) — trois indices qui ouvrent les quêtes « souvenirs » et l'enquête.
    {
      id: "cadre_vide", quete: "photo_classe", titre: "Le cadre vide", lieu: "Salle de classe", monde: "fantome", position: [-8.9, 1.72, -3.68], rayon: 1.5,
      texte: "Un cadre décroché, la vitre fendue par la chaleur. La photo de classe n’y est plus.",
      sujet: "Le cadre vide",
      sam: "La photo de rentrée. J’étais à côté d’elle et je regardais ailleurs.",
      ines: "On y était tous. Je me demande qui s’en souvient.",
      revele: ["p_photo"],
    },
    {
      id: "casier", quete: "casier_ines", titre: "Le casier d’Inès", lieu: "Couloir", monde: "fantome", position: [-2.05, 1.4, -10.61], rayon: 1.3,
      texte: "Le seul casier qui ait gardé un peu de sa couleur. Sur l’étiquette : « Inès ». Fermé. La serrure est petite, dorée.",
      sujet: "Le casier d’Inès",
      sam: "Je ne devrais pas. Mais c’est le seul qui n’a pas brûlé.",
      ines: "Ma clé… je ne l’ai plus sur moi. Je ne la garde jamais sur moi.",
      revele: ["p_casier"],
    },
    {
      id: "mur_noirci", quete: "origine", titre: "Le mur noirci", lieu: "Couloir, au fond", monde: "fantome", position: [-1.7, 1.5, -29.3], rayon: 1.2,
      texte: "Sous l’horloge, le mur est noir jusqu’au plafond. Nulle part ailleurs dans le lycée le feu n’a mordu aussi fort.",
      sujet: "Le mur noirci",
      sam: "Le feu est monté tout droit. Il est parti d’ici, ou il est passé par ici.",
      ines: "Ça sent encore le plastique brûlé. Pas le bois : le plastique.",
      revele: ["p_foyer"],
    },
    {
      id: "note_entretien", quete: "origine", titre: "Le mot de Mme Aubert", lieu: "Hall, sur la console", monde: "fantome", position: [5.45, 0.95, 3.35], rayon: 1.4,
      texte: "« À l’entretien : l’horloge du couloir fait des étincelles. Merci de couper son alimentation. — Mme Aubert. » Daté de la veille de l’incendie.",
      sujet: "Le mot sur la console",
      sam: "Quelqu’un savait. Et personne n’est venu.",
      ines: "L’écriture de Mme Aubert. Elle date ses mots, toujours.",
      revele: ["p_note"],
    },
    // PROPOSITION — les cendres s'observent : elles racontent par où le feu est passé, et nourrissent la question « d'où est-il parti ? ».
    // cendre : la pièce du tas ; l'observation disparaît avec lui quand la pièce est réparée.
    {
      id: "cendres_classe", quete: "origine", titre: "Les cendres de la classe", lieu: "Salle de classe", monde: "fantome", position: [-8.6, 0.2, -10.3], rayon: 1.5, decor: true, cendre: "salle_classe",
      texte: "Des cendres fines, grises, presque froides. Du papier surtout : des copies, des cahiers. Le feu est passé vite ici, sans s’attarder.",
      sam: "Il n’a pas commencé ici. Il est arrivé.", ines: "Mes pages sont là-dedans. Presque toutes.",
      revele: [],
    },
    {
      id: "cendres_biblio", quete: "origine", titre: "Les cendres des livres", lieu: "Bibliothèque", monde: "fantome", position: [-6.2, 0.2, -17.4], rayon: 1.5, decor: true, cendre: "bibliotheque",
      texte: "Un tas épais, feuilleté : des livres entiers, couchés les uns sur les autres. Ceux qui regardaient la porte ont brûlé les premiers.",
      sam: "Le feu est entré par la porte. Par le couloir.", ines: "Mme Aubert a vu ça. Elle n’a pas quitté son comptoir.",
      revele: [],
    },
    {
      id: "cendres_trainee", quete: "origine", titre: "La traînée de cendres", lieu: "Couloir", monde: "fantome", position: [1.2, 0.2, -11.5], rayon: 1.5, decor: true, cendre: "couloir",
      texte: "Une traînée étirée dans la longueur du couloir, comme soufflée depuis le fond vers le hall.",
      sam: "Le feu a couru dans ce sens-là. Vers la sortie. Comme nous.", ines: "Tout le monde a couru vers la grande porte. Le feu aussi.",
      revele: [],
    },
    {
      id: "cendres_horloge", quete: "origine", titre: "Les cendres grasses", lieu: "Couloir, vers l’horloge", monde: "fantome", position: [-0.8, 0.2, -24.0], rayon: 1.5, decor: true, cendre: "couloir",
      texte: "Ici les cendres sont noires, grasses, mêlées de plastique fondu et de fils de cuivre. Plus on approche de l’horloge, plus le tas est épais.",
      sam: "Des fils. Qu’est-ce qui a des fils, dans un couloir ?", ines: "C’est plus chaud ici. Encore maintenant.",
      revele: [],
    },
    // PROPOSITION — observations sans piste : tout ce qui s'examine n'est pas une clé. decor: true = hors du compte des indices.
    {
      id: "grande_porte", titre: "La grande porte", lieu: "Hall d’entrée", monde: "fantome", position: [1.6, 1.3, 15.4], rayon: 1.5, decor: true,
      texte: "Le bois est encore tiède sous la main. Derrière les gravats, les deux vantaux ne bougent pas d’un millimètre.",
      sam: "Dehors, il y a la cour. Il y avait.", ines: "Jade a couru jusqu’ici. Elle me l’a dit sans me regarder.",
      revele: [],
    },
    {
      id: "tableau_noir", quete: "couple", titre: "Le tableau noir", lieu: "Salle de classe", monde: "fantome", position: [-10.6, 1.5, -5.0], rayon: 1.4, decor: true,
      texte: "Des traces de craie, effacées d’un revers de manche. Tout ce qu’on écrit ici disparaît à 16 h. D’ici là, toute la classe le voit.",
      sam: "Je passe mes journées à le fixer pour ne pas la regarder, elle.", ines: "Il le regarde tout le temps, ce tableau. Jamais moi.",
      revele: [],
    },
    {
      id: "rayon_romans", quete: "defi_ines", titre: "Les romans", lieu: "Bibliothèque, au fond", monde: "fantome", position: [-8.2, 1.6, -24.2], rayon: 1.2, decor: true,
      texte: "Des étiquettes de cuivre sous la suie : les romans sont rangés par auteur, de A à Z, de gauche à droite en entrant.",
      sam: "Je connais ce rayon par cœur. Enfin, une étagère surtout.", ines: "A, B, D, H, M, R… Le mien est tout au début.",
      revele: [],
    },
  ],

  // ------------------------------------------------------------ PISTES : ce que Sam et Inès en déduisent (carnet)
  pistes: {
    p_biblio: { texte: "La bibliothèque n’ouvre que de 11 h à 14 h. Inès y passait chaque jour.", vers: "Couloir, deuxième porte à droite, entre 11 h et 14 h" },
    p_horloge: { texte: "Les fantômes reviennent toujours à l’horloge du fond du couloir.", vers: "Aller voir l’horloge" },
    p_16h: { texte: "16 h, l’heure où tout recommence. Si la boucle peut se briser, c’est à ce moment-là, sous l’horloge.", vers: "Être sous l’horloge juste avant 16 h" },
    p_journal: { texte: "Inès écrivait dans cette salle. Son journal ne doit pas être loin.", vers: "Fouiller les pupitres (avec Sam)" },
    p_livre: { texte: "Quelqu’un emprunte « Le Grand Meaulnes » juste après Inès, à chaque fois.", vers: "Le rayonnage du fond, avec Inès" },
    p_regard: { texte: "Sam regarde toujours le tableau, jamais Inès. Ce qu’il y écrirait, elle le verrait.", vers: "Le tableau noir" },
    p_a_deux: { texte: "Sous l’horloge, à 16 h, chacun finit seul. Personne n’y est jamais venu à deux.", vers: "L’horloge du fond du couloir" },
    p_reponse: { texte: "Inès a dessiné Sam. Il sait ce qu’elle ressent ; à lui de répondre, avant que la boucle n’efface tout.", vers: "Le tableau noir" },
    p_photo: { texte: "La photo de classe est tombée de son cadre. Tous ceux qui sont restés ici doivent y figurer.", vers: "Derrière l’estrade de la salle de classe" },
    p_temoins: { texte: "Tous disent la même chose : les lumières ont sauté, et la fumée est venue du fond du couloir.", vers: "Le fond du couloir" },
    p_casier: { texte: "Le casier d’Inès est fermé à clé. Quelqu’un doit savoir où elle range sa clé.", vers: "Trouver sa clé" },
    p_lettres: { texte: "Inès écrivait à Sam, lettre après lettre, sans jamais oser les lui donner.", vers: "Le lui dire" },
    p_foyer: { texte: "Le feu a brûlé plus fort sous l’horloge que partout ailleurs. Est-ce là qu’il a commencé ?", vers: "Chercher qui savait quelque chose" },
    p_note: { texte: "La bibliothécaire avait signalé l’horloge la veille. Personne n’est passé.", vers: "Interroger ceux qui étaient là" },
    p_origine: { texte: "Le feu est parti de l’horloge, à 16 h précises. La boucle s’est nouée là ; c’est là qu’elle se dénouera.", vers: "Sous l’horloge, avant 16 h" },
    p_cause: { texte: "Tout désigne l’horloge du couloir : c’est de là que le feu est parti.", vers: "En avoir la preuve" },
    p_lecteur: { texte: "Sur la fiche, après chaque nom d’Inès : Sam. Il lisait ses livres pour la comprendre.", vers: "Le lui dire" },
  },

  // ------------------------------------------------------------ QUESTIONS : ce que le carnet demande de déduire
  // PROPOSITION — le jeu ne donne plus ces conclusions : le joueur les tire lui-même (principe de Return of the Obra Dinn).
  // si : la question n'apparaît que lorsque TOUS ses déclencheurs sont réunis : indices trouvés (indices), pistes connues
  // (pistes, souvent ouvertes par un témoin) et défis réussis (defis). Elle attend aussi que sa quête soit découverte et
  // commencée : le carnet la range sous le titre de cette quête, jamais ailleurs.
  // parts : une liste de choix par ligne ; bon = le rang de la bonne réponse. Une erreur ferme la question jusqu'à l'heure suivante.
  questions: [
    {
      id: "q_reponse", quete: "couple", titre: "Comment Sam peut-il répondre à Inès ?", si: { defis: ["journal_ines"], pistes: ["p_regard"] },
      de: "Sam répond à Inès", intro: "Elle l’a dessiné dans son journal sans jamais rien lui dire. À lui de répondre, d’une façon qu’elle verra.",
      parts: [{ choix: ["Lui écrire une lettre", "Glisser un mot dans son casier", "La dessiner au tableau noir", "Lui rendre son journal", "Lui parler à la bibliothèque"], bon: 2 }],
      conclusion: "Elle l’a dessiné : il la dessinera. Au tableau, là où il regarde toujours, et où elle le verra.", revele: ["p_reponse"],
    },
    {
      id: "q_boucle", quete: "couple", titre: "Où, quand et comment la boucle peut-elle se briser ?", si: { indices: ["horloge_arretee"], pistes: ["p_a_deux"] },
      parts: [
        { libelle: "Où", choix: ["Devant la grande porte", "Au tableau de la salle de classe", "Sous l’horloge du couloir", "Au comptoir de la bibliothèque"], bon: 2 },
        { libelle: "Quand", choix: ["À 9 h, à la sonnerie", "À 11 h", "À 14 h", "Juste avant 16 h"], bon: 3 },
        { libelle: "Qui", choix: ["Sam, seul", "Inès, seule", "Tous les deux, ensemble"], bon: 2 },
      ],
      conclusion: "Tous finissent seuls sous l’horloge, à 16 h. Il faut y être à deux, à l’instant où tout recommence.", revele: ["p_16h"],
    },
    {
      id: "q_feu", quete: "origine", titre: "D’où le feu est-il parti ?", si: { indices: ["mur_noirci"] },
      parts: [{ choix: ["Des lanternes du hall", "De l’horloge du couloir", "D’un rayonnage de la bibliothèque", "D’une prise de la salle de classe", "De la grande porte"], bon: 1 }],
      // PROPOSITION (choix réversible) — la conclusion ne cite que ce que le joueur a trouvé : chaque « preuve » n'y figure
      // que si son déclencheur est réuni (un indice trouvé, ou un témoin entendu : « pnj/indice »). Pour exiger au contraire
      // toutes les preuves avant de pouvoir conclure, passer exigerPreuves à true.
      exigerPreuves: false,
      preuves: [
        { si: ["mur_noirci"], texte: "le mur le plus noir" },
        { si: ["note_entretien"], texte: "le mot resté sans réponse" },
        { si: ["lina/mur_noirci", "malo/mur_noirci", "cendres_trainee", "cendres_horloge"], texte: "la fumée venue du fond" },
      ],
      conclusion: "{preuves} : c’est l’horloge.", revele: ["p_cause"],
    },
  ],
  // Une erreur coûte une heure d'horloge : groupes d'objets parmi lesquels il faut choisir.
  groupes: {
    cahiers: { erreur: "Sam le referme, gêné. Il n’en ouvrira pas d’autre au hasard", attente: "Sam n’ose plus fouiller" },
    livres: { erreur: "Mme Aubert ne prête qu’un livre à la fois", attente: "Un livre à la fois" },
  },
  // PROPOSITION — l'ouverture, comme le font les jeux indépendants : qui présente, dans quel cadre, à quoi s'attendre.
  // Affichée pendant le chargement ; une touche passe au carton suivant.
  ouverture: [
    { petit: "Efrei Bordeaux", gros: "Convergence Lab", bas: "présente" },
    { avatar: "interface/avatar-dev.webp", petit: "Developed by", gros: "Juste1MecChill" },
    { lignes: ["Un jeu imaginé et réalisé en une semaine,", "du 14 au 18 décembre 2026,", "par les étudiants du Convergence Lab."], bas: "Une histoire originale de l’équipe" },
    { lignes: ["Ce jeu parle d’un incendie et de ceux qui y sont restés.", "Rien de violent n’y est montré.", "Casque conseillé."], bas: "Aucune donnée n’est collectée · rien n’est sauvegardé" },
  ],
  // L'apprentissage : une consigne à la fois (tactile : la même, au doigt, sur un écran tactile), en bas de l'écran, pendant la première boucle. Chacune s'efface dès qu'on l'a faite.
  apprentissage: [
    { id: "marcher", touches: ["Z", "Q", "S", "D"], texte: "marcher · la souris pour regarder",
      tactile: { touches: ["Pouce gauche"], texte: "marcher · glissez ailleurs sur l’écran pour regarder" } },
    { id: "courir", touches: ["Maj"], texte: "courir · Espace pour sauter",
      tactile: { touches: ["Bord du cercle"], texte: "courir · Sauter pour sauter" } },
    { id: "examiner", touches: ["R"], texte: "examiner ce qui vous intrigue, quand vous en êtes tout près",
      tactile: { touches: ["Agir"], texte: "examiner ce qui vous intrigue, quand vous en êtes tout près" } },
    { id: "perso", touches: ["C"], texte: "passer à l’autre élève : il ne remarque pas les mêmes choses",
      tactile: { touches: ["Élève"], texte: "passer à l’autre élève : il ne remarque pas les mêmes choses" } },
    { id: "carnet", touches: ["J"], texte: "ouvrir le carnet : tout ce que vous comprenez y reste",
      tactile: { touches: ["Carnet"], texte: "ouvrir le carnet : tout ce que vous comprenez y reste" } },
    { id: "parler", touches: ["R"], texte: "parler à un fantôme, puis lui montrer ce que vous avez observé",
      tactile: { touches: ["Agir"], texte: "parler à un fantôme, puis lui montrer ce que vous avez observé" } },
  ],
  // Les crédits de l'écran titre.
  credits: {
    cadre: "Convergence Lab · Efrei Bordeaux · 14 – 18 décembre 2026",
    dev: { par: "Developed by", nom: "Juste1MecChill", avatar: "interface/avatar-dev.webp" },
    lignes: [
      ["Musique de fond", "« Mysterious Melody Loop », ncone"],
      ["Musique des défis", "« Funny Comedy Sneaky Music », mfcc"],
      ["Sonnerie", "« School Bell Longer », u_jrqwaqm503"],
      ["Bruitages", "synthétisés dans le navigateur"],
      ["Décors", "modélisés et éclairés dans Blender"],
      ["Moteur", "Babylon.js"],
      ["Polices", "Shippori Mincho, Montserrat (OFL)"],
    ],
  },
  aideApres: 180,                                          // secondes sans avancer sur une quête avant qu'un coup de pouce soit proposé
  // PROPOSITION — au réveil de chaque boucle, une pensée : l'histoire avance même quand on recommence.
  reveils: [
    // PROPOSITION — la réplique vient de la bande webtoon de l'équipe (Miro, zone « SÉRIE », 16/12) : après une remise à zéro,
    // Sam ne reconnaît plus Inès. Ici le trou ne dure qu'un instant, puis la mémoire revient : c'est ce qui les distingue des autres.
    ["Sam", "“Pardon… On se connaît ?” Une seconde, j’ai regardé Inès comme une inconnue. Puis tout est revenu : la sonnerie, les cendres, elle. Je me souviens de tout, cette fois."],
    ["Inès", "Les autres recommencent sans rien savoir. Nous, on se rappelle. Ça doit vouloir dire quelque chose."],
    ["Sam", "Je connais leurs journées par cœur, maintenant. Je sais où chacun sera à midi."],
    ["Inès", "Combien de fois ai-je entendu cette sonnerie sans oser lui parler ?"],
    ["Sam", "Un jour de plus. Le même. Autant qu’il serve à quelque chose."],
  ],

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
        { id: "ouvrir", texte: "Retrouver le journal d’Inès", type: "interaction", cible: "journal_ines", perso: "Sam",
          aide: "Avec Sam : un cahier rouge, sur un pupitre du deuxième rang depuis le tableau. Théo et Lina en parlent si on leur montre la page brûlée." },
      ],
    },
    // PROPOSITION — miroir du défi de Sam : chacun découvre ce que l'autre ressent par une trace écrite.
    {
      id: "defi_ines", defi: true, revelePar: "p_biblio", repare: "bibliotheque",
      titre: "Le livre d’Inès", qui: "Défi d’Inès",
      description: "Inès passait à la bibliothèque chaque jour. Quelque chose l’y attend, mais la porte n’ouvre que trois heures par boucle.",
      etapes: [
        { id: "entrer", texte: "Entrer dans la bibliothèque", type: "zone", zone: "bibliotheque",
          aide: "Deuxième porte du couloir. Elle n’ouvre que de 11 h à 14 h." },
        { id: "fiche", texte: "Retrouver le livre qu’Inès emprunte, et voir qui le lit après elle", type: "interaction", cible: "livre_ines", perso: "Inès",
          aide: "Le registre du comptoir donne le titre. Avec Inès (C) : les romans sont au fond, classés par auteur ; Alain-Fournier est tout à gauche en entrant." },
      ],
      revele: ["p_lecteur"],
    },
    // PROPOSITION — tout dans une même boucle : Sam répond au tableau, Inès le voit, ils se retrouvent sous l'horloge
    // à l'heure où tout recommence, et se prennent la main (Anju et Kafei, Majora's Mask). À 16 h, la boucle ne recommence pas.
    {
      id: "couple", defi: true, revelePar: ["p_lecteur"], requiert: ["journal_ines", "defi_ines"], repare: "couloir",
      titre: "Ensemble", qui: "Sam et Inès",
      description: "Ils savent ce que l’autre ressent. Il reste à se le dire, dans une seule boucle, avant 16 h.",
      annonce: ["Ensemble", "Restez sous l’horloge jusqu’à 16 h"],
      etapes: [
        { id: "comment", texte: "Comprendre comment Sam peut lui répondre (carnet)", type: "piste", piste: "p_reponse",
          aide: "Ouvrez le carnet (J) : une question attend. Lina dit où Sam regarde toujours, et où Inès verrait sa réponse." },
        { id: "ou", texte: "Comprendre où, quand et comment briser la boucle (carnet)", type: "piste", piste: "p_16h",
          aide: "Examinez l’horloge au fond du couloir, puis montrez-la à Jade. La question est dans le carnet (J)." },
        { id: "dessiner", texte: "Répondre à Inès", type: "interaction", cible: "tableau", perso: "Sam", parBoucle: true,
          aide: "Avec Sam, au tableau noir de la salle de classe." },
        { id: "voir", texte: "Qu’Inès voie la réponse avant qu’elle ne s’efface", type: "interaction", cible: "tableau", perso: "Inès", parBoucle: true,
          aide: "Avec Inès (C), devant le tableau, dans la même boucle." },
        { id: "reunis", texte: "Être tous les deux au bon endroit, au bon moment", type: "ensemble", zone: "horloge", heures: ["15:30", "16:00"], parBoucle: true,
          aide: "Sam et Inès côte à côte sous l’horloge du couloir, entre 15 h 30 et 16 h." },
        { id: "main", texte: "Oser", type: "interaction", cible: "main", parBoucle: true, aide: "Prenez-lui la main (R)." },
      ],
    },
  ],

  // ---------------------------------------------------------- SOUVENIRS ET ENQUÊTE (facultatifs : la fin ne les exige pas)
  // PROPOSITION — trois idées de l'équipe (15/12), mises en forme ici. Elles donnent un rôle aux PNJ et une cause à l'incendie,
  // sans changer la fin du brief. « tous » : une étape qu'on remplit dans l'ordre qu'on veut (une cible à la fois).
  souvenirs: [
    {
      id: "photo_classe", revelePar: "p_photo", titre: "La photo de classe", qui: "Souvenir",
      description: "Sur la photo, tous ceux qui sont restés. Chacun se souvient d’un morceau du dernier jour.",
      etapes: [
        { id: "photo", texte: "Retrouver la photo", type: "interaction", cible: "photo_classe",
          aide: "Lina sait où elle est tombée : au sol, près de l’estrade de la salle de classe." },
        { id: "tous", texte: "La montrer à ceux qui y figurent", type: "tous",
          cibles: ["pnj_theo", "pnj_jade", "pnj_lina", "pnj_malo", "pnj_bibliothecaire"],
          aide: "Cinq personnes, à heures fixes : le hall le matin, la bibliothèque de 11 h à 14 h, l’horloge en fin de journée." },
      ],
      revele: ["p_temoins"],
    },
    {
      id: "casier_ines", revelePar: "p_casier", titre: "Le casier d’Inès", qui: "Souvenir",
      description: "La clé et le casier sont aux deux bouts du lycée, et tout revient à sa place à 16 h.",
      etapes: [
        { id: "cle", texte: "Trouver sa clé", type: "interaction", cible: "cle_casier", parBoucle: true,
          aide: "Jade sait où Inès la cache : sous le plaid du banc, dans le hall." },
        { id: "ouvrir", texte: "Ouvrir le casier", type: "interaction", cible: "casier_ines", parBoucle: true,
          aide: "Le casier est dans le couloir, entre les deux portes. La clé revient à sa place à 16 h." },
      ],
      revele: ["p_lettres"],
    },
    {
      id: "origine", revelePar: "p_foyer", titre: "D’où est parti le feu", qui: "Enquête",
      description: "Personne ne sait comment l’incendie a commencé. Les traces, elles, convergent.",
      etapes: [
        { id: "cause", texte: "Comprendre d’où le feu est parti (carnet)", type: "piste", piste: "p_cause",
          aide: "Montrez le mur noirci à chacun : les témoins ne sont pas d’accord, et l’un d’eux se trompe. Un mot est resté sur la console du hall." },
        { id: "boitier", texte: "En avoir la preuve", type: "interaction", cible: "boitier_horloge",
          aide: "Sous l’horloge du couloir : ouvrez son boîtier." },
      ],
      revele: ["p_origine"],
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
      id: "journal_ines", nom: "le cahier rouge", position: [-6.15, 0.83, -8.95], monde: "fantome", perso: "Sam", groupe: "cahiers", portee: 1.0,
      couleur: [0.66, 0.07, 0.08], signet: true,          // le livre à couverture rouge qu'Inès serre contre elle (planche de l'équipe, 16/12)
      page: { image: "dessin_sam.png", reliure: "#a3181c", texte: "Un dessin de Sam. En le voyant, Sam comprend les sentiments d’Inès à son égard." },
    },
    {
      id: "livre_ines", nom: "« Le Grand Meaulnes »", position: [-4.75, 1.19, -24.33], taille: [0.045, 0.24, 0.17],
      monde: "fantome", perso: "Inès", groupe: "livres", portee: 1.0, verbe: "Prendre",
      page: { image: "fiche:pret", texte: "La fiche de prêt. Après chaque nom d’Inès, la même écriture : Sam. Il lisait ses livres, juste après elle." },
    },
    // PROPOSITION — les leurres : d'autres cahiers, d'autres livres. Se tromper coûte une heure (groupes). pour : ils
    // disparaissent du jeu quand ce défi est réussi.
    { id: "cahier_bleu", nom: "le cahier bleu", position: [-4.85, 0.83, -6.3], couleur: [0.1, 0.18, 0.42], monde: "fantome", perso: "Sam", groupe: "cahiers", portee: 1.0, pour: "journal_ines",
      leurre: "Des équations, des ratures, un emploi du temps collé en première page. Ce n’est pas l’écriture d’Inès." },
    { id: "cahier_vert", nom: "le cahier vert", position: [-7.45, 0.83, -5.1], couleur: [0.1, 0.3, 0.16], monde: "fantome", perso: "Sam", groupe: "cahiers", portee: 1.0, pour: "journal_ines",
      leurre: "Un herbier : des feuilles séchées, leurs noms en latin. Rien d’Inès là-dedans." },
    { id: "cahier_noir", nom: "le cahier noir", position: [-4.85, 0.83, -9.9], couleur: [0.07, 0.07, 0.08], monde: "fantome", perso: "Sam", groupe: "cahiers", portee: 1.0, pour: "journal_ines",
      leurre: "Des portées de musique recopiées à la main. Quelqu’un apprenait le piano. Pas elle." },
    { id: "cahier_ocre", nom: "le cahier ocre", position: [-7.45, 0.83, -8.8], couleur: [0.55, 0.36, 0.1], monde: "fantome", perso: "Sam", groupe: "cahiers", portee: 1.0, pour: "journal_ines",
      leurre: "Le cahier d’appel. Deux noms sont entourés : Inès, Sam. « Absents depuis 16 h. »" },
    { id: "livre_baudelaire", nom: "« Les Fleurs du mal »", position: [-5.55, 1.19, -24.33], taille: [0.04, 0.22, 0.17], couleur: [0.2, 0.08, 0.25], monde: "fantome", perso: "Inès", groupe: "livres", portee: 1.0, verbe: "Prendre", pour: "defi_ines",
      leurre: "La fiche de prêt porte une dizaine de noms. Aucun n’est le sien." },
    { id: "livre_dumas", nom: "« Le Comte de Monte-Cristo »", position: [-7.05, 1.19, -24.33], taille: [0.07, 0.25, 0.17], couleur: [0.1, 0.2, 0.32], monde: "fantome", perso: "Inès", groupe: "livres", portee: 1.0, verbe: "Prendre", pour: "defi_ines",
      leurre: "Un seul nom sur la fiche, tout en haut : Malo. Il ne l’a jamais rendu à l’heure." },
    { id: "livre_hugo", nom: "« Les Misérables »", position: [-9.4, 1.19, -24.33], taille: [0.08, 0.25, 0.17], couleur: [0.3, 0.22, 0.08], monde: "fantome", perso: "Inès", groupe: "livres", portee: 1.0, verbe: "Prendre", pour: "defi_ines",
      leurre: "La fiche est vierge. Personne ne l’a jamais emprunté." },
    { id: "livre_maupassant", nom: "« Le Horla »", position: [-10.2, 1.19, -24.33], taille: [0.035, 0.21, 0.17], couleur: [0.08, 0.25, 0.2], monde: "fantome", perso: "Inès", groupe: "livres", portee: 1.0, verbe: "Prendre", pour: "defi_ines",
      leurre: "Sur la fiche : Jade, trois fois. Elle n’a jamais dépassé la page vingt." },
    { id: "livre_rostand", nom: "« Cyrano de Bergerac »", position: [-11.75, 1.19, -24.33], taille: [0.04, 0.23, 0.17], couleur: [0.4, 0.1, 0.1], monde: "fantome", perso: "Inès", groupe: "livres", portee: 1.0, verbe: "Prendre", pour: "defi_ines",
      leurre: "Sur la fiche : Sam, une seule fois. Rendu le lendemain. Ce n’est pas ce livre-là qu’il attendait." },
    // PROPOSITION — objets des souvenirs. si : piste à connaître pour que l'objet apparaisse. donne / requiert : ce qu'on
    // emporte et ce qu'il faut avoir en poche (la poche se vide à 16 h). quand : visible seulement à cette étape.
    {
      id: "photo_classe", nom: "la photo de classe", forme: "plat", position: [-9.9, 0.2, -10.05], taille: [0.3, 0.012, 0.22],
      monde: "fantome", si: "p_photo", verbe: "Ramasser",
      page: { image: "photo:classe", texte: "La photo de rentrée. Quatre élèves, Mme Aubert, et au premier rang Inès et Sam, côte à côte, qui regardent chacun ailleurs." },
    },
    {
      id: "cle_casier", nom: "la petite clé dorée", forme: "cle", position: [-6.45, 0.51, 6.82], monde: "fantome", portee: 1.0,
      verbe: "Prendre", donne: "cle_casier", pour: "casier_ines",
      texte: "Une petite clé dorée, glissée sous le plaid du banc. À 16 h, elle y sera revenue.",
    },
    {
      id: "casier_ines", nom: "le casier d’Inès", forme: "aucune", position: [-2.05, 1.2, -10.61], monde: "fantome", si: "p_casier",
      verbe: "Ouvrir", requiert: "cle_casier", ferme: "Il faut une petite clé. Quelqu’un doit savoir où Inès la range.",
      page: { image: "lettres:ines", texte: "Des lettres pliées en quatre, toutes adressées à Sam, jamais données. Et un autre dessin de lui, de dos, devant le tableau." },
    },
    {
      id: "boitier_horloge", nom: "le boîtier de l’horloge", forme: "aucune", position: [0.9, 1.6, -29.5], monde: "fantome",
      quand: ["origine", "boitier"], verbe: "Ouvrir",
      texte: "Derrière le cadran, des fils fondus. Un court-circuit à 16 h précises : l’horloge s’est arrêtée à l’instant où elle a mis le feu.",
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
    { position: [-0.8, -24.0], taille: 2.0, piece: "couloir", foyer: true },   // le tas le plus chaud (braises plus vives, sans flamme) : vers l'horloge
    { position: [1.2, -11.5], taille: 1.6, piece: "couloir" },
  ],
};
