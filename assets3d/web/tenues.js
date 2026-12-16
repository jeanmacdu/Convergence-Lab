// Tenues des personnages : l'uniforme du lycée (marine et gris), réglé ICI et nulle part ailleurs.
// Référence : les planches « SÉRIE » du Miro de l'équipe (16/12). Elles servent de repère visuel, rien n'en est recopié.
// Pour changer une teinte (par exemple passer du marine au vert), modifier COULEURS : tous les personnages suivent.
//
// Les vêtements ne sont pas repeints dans les modèles. Chaque modèle a une « carte de zones » (tenues/*_zones.png,
// produite par assets3d/tenues_zones.py) : rouge = numéro de zone, vert = ombrage du tissu. Au chargement, on colore
// les zones avec les teintes ci-dessous. Les chaussettes hautes sont un masque posé sur la peau des jambes.
"use strict";
const TENUES = {
  COULEURS: {
    marine: [27, 36, 64],       // blazer, pantalon, jupe, nœud
    gris: [128, 132, 140],      // pull
    blanc: [238, 236, 230],     // chemise
    sombre: [22, 24, 34],       // cravate, chaussettes, chaussures
    laiton: [196, 164, 96],     // boutons du blazer
    bordeaux: [112, 34, 44],    // accessoires des autres élèves : même base, un détail qui change
    bouteille: [30, 82, 62],
    ocre: [176, 124, 50],
    ardoise: [70, 84, 110],
  },
  // zone de la carte -> nom de couleur. « revers » : le col du blazer, un ton plus clair que le blazer.
  ZONES: { 1: "blazer", 2: "pull", 3: "chemise", 4: "cravate", 5: "pantalon", 6: "revers", 7: "bouton", 8: "noeud", 9: "jupe" },
  MODELES: {
    "eleve_garcon.glb": { carte: "tenues/eleve_garcon_zones.png" },
    "eleve_fille.glb": { carte: "tenues/eleve_fille_zones.png", chaussettes: "tenues/eleve_fille_chaussettes.png" },
  },
  // Sam et Inès portent l'uniforme complet. Les autres élèves gardent la base marine et gris, sans blazer,
  // avec une cravate ou un nœud de couleur et des cheveux d'une autre teinte : on ne les confond pas avec eux.
  PERSONNAGES: {
    Sam: { blazer: "marine", revers: "marine", pull: "gris", chemise: "blanc", cravate: "sombre", pantalon: "marine", bouton: "laiton",
           chaussures: "sombre", cheveux: [0.62, 0.48, 0.38], boucle: true },
    "Inès": { pull: "gris", chemise: "blanc", noeud: "marine", jupe: "marine", chaussettes: "sombre", chaussures: "sombre", cheveux: [1.0, 0.72, 0.5] },
    "Théo": { blazer: "gris", revers: "gris", pull: "gris", chemise: "blanc", cravate: "bouteille", pantalon: "marine", bouton: "gris",
              chaussures: "sombre", cheveux: [1.5, 1.25, 0.8] },
    Malo: { blazer: "gris", revers: "gris", pull: "gris", chemise: "blanc", cravate: "bordeaux", pantalon: "marine", bouton: "gris",
            chaussures: "sombre", cheveux: [0.3, 0.26, 0.24] },
    Jade: { pull: "gris", chemise: "blanc", noeud: "ocre", jupe: "marine", chaussettes: "blanc", chaussures: "sombre", cheveux: [0.34, 0.26, 0.22] },
    Lina: { pull: "ardoise", chemise: "blanc", noeud: "bordeaux", jupe: "marine", chaussettes: "sombre", chaussures: "sombre", cheveux: [1.55, 1.2, 0.7] },
  },
};

(function () {
  const images = {};
  const image = (src) => images[src] || (images[src] = new Promise((ok, non) => { const i = new Image(); i.onload = () => ok(i); i.onerror = non; i.src = src; }));
  const rvb = (nom) => TENUES.COULEURS[nom] || TENUES.COULEURS.gris;
  const matiere = (p, motif) => { const m = p.meshes.find((x) => x.material && motif.test(x.material.name)); return m ? m.material : null; };
  const remplacer = (mat, tex) => { const o = mat.albedoTexture; if (o) { tex.uScale = o.uScale; tex.vScale = o.vScale; tex.coordinatesIndex = o.coordinatesIndex; } mat.albedoTexture = tex; };

  // Les vêtements : on colore la carte de zones.
  async function vetements(p, t, modele, scene) {
    const mat = matiere(p, /suit/i); if (!mat || !modele.carte) return;
    const img = await image(modele.carte), w = img.width, h = img.height;
    const tex = new BABYLON.DynamicTexture("tenue_" + p.nom, { width: w, height: h }, scene, true);
    const g = tex.getContext(); g.drawImage(img, 0, 0); const d = g.getImageData(0, 0, w, h), px = d.data;
    const teintes = {};
    for (const z in TENUES.ZONES) {
      const role = TENUES.ZONES[z]; let c = rvb(t[role] || "blanc");
      if (role === "revers" && t.revers === t.blazer && t.blazer === "marine") c = c.map((v) => Math.min(255, v * 1.28));
      teintes[z] = c;
    }
    const defaut = rvb(t.blazer || t.chemise || "blanc");
    for (let i = 0; i < px.length; i += 4) {
      const c = teintes[Math.round(px[i] / 25)] || defaut, o = px[i + 1] / 200;
      px[i] = c[0] * o; px[i + 1] = c[1] * o; px[i + 2] = c[2] * o; px[i + 3] = 255;
    }
    g.putImageData(d, 0, 0); tex.update(false);
    remplacer(mat, tex); mat.albedoColor = BABYLON.Color3.White();
  }
  // Les chaussettes hautes : la peau d'origine, puis la couleur à travers le masque.
  async function chaussettes(p, t, modele, scene) {
    const mat = matiere(p, /body/i); if (!mat || !modele.chaussettes || !t.chaussettes || !mat.albedoTexture) return;
    const o = mat.albedoTexture, { width: w, height: h } = o.getSize(); const brut = await o.readPixels(); if (!brut) return;
    const tex = new BABYLON.DynamicTexture("peau_" + p.nom, { width: w, height: h }, scene, true);
    const g = tex.getContext(); g.putImageData(new ImageData(new Uint8ClampedArray(brut.buffer, brut.byteOffset, w * h * 4), w, h), 0, 0);
    const m = document.createElement("canvas"); m.width = w; m.height = h; const gm = m.getContext("2d");
    gm.drawImage(await image(modele.chaussettes), 0, 0, w, h); const dm = gm.getImageData(0, 0, w, h), pm = dm.data, c = rvb(t.chaussettes);
    for (let i = 0; i < pm.length; i += 4) { pm[i + 3] = pm[i]; pm[i] = c[0]; pm[i + 1] = c[1]; pm[i + 2] = c[2]; }
    gm.putImageData(dm, 0, 0); g.drawImage(m, 0, 0); tex.update(false);
    remplacer(mat, tex);
  }
  // La boucle d'oreille de Sam : un petit anneau qui suit la tête.
  function boucle(p, scene) {
    const tete = p.pivot.getChildTransformNodes(false).find((n) => n.name === "head"), racine = p.meshes[0];
    if (!tete || !racine) return;
    racine.computeWorldMatrix(true); tete.computeWorldMatrix(true);
    const anneau = BABYLON.MeshBuilder.CreateTorus("boucle_" + p.nom, { diameter: 0.017, thickness: 0.0042, tessellation: 12 }, scene);
    const mat = new BABYLON.PBRMaterial("boucle", scene); mat.albedoColor = new BABYLON.Color3(0.86, 0.84, 0.78); mat.metallic = 1; mat.roughness = 0.3; mat.emissiveColor = new BABYLON.Color3(0.2, 0.19, 0.17);
    anneau.material = mat; anneau.isPickable = false;
    // lobe de l'oreille gauche au repos, dans le repère du fichier (x, hauteur, profondeur)
    const monde = BABYLON.Vector3.TransformCoordinates(new BABYLON.Vector3(0.0885, 1.538, 0.036), racine.getWorldMatrix());
    anneau.parent = tete; anneau.position = BABYLON.Vector3.TransformCoordinates(monde, BABYLON.Matrix.Invert(tete.getWorldMatrix()));
    anneau.rotation.z = Math.PI / 2;
    p.meshes.push(anneau);
  }

  // p : { pivot, meshes, nom } ; fichier : le modèle chargé. Sans réglage pour ce nom, on ne touche à rien.
  window.appliquerTenue = async function (p, fichier, scene) {
    const t = TENUES.PERSONNAGES[p.nom], modele = TENUES.MODELES[fichier];
    if (!t || !modele) return;
    try {
      await vetements(p, t, modele, scene); await chaussettes(p, t, modele, scene);
      const ch = matiere(p, /shoes/i); if (ch && t.chaussures) { const c = rvb(t.chaussures); ch.albedoColor = new BABYLON.Color3(c[0] / 60, c[1] / 60, c[2] / 60).scale(0.55); }
      const cv = matiere(p, /short|bob|long|ponytail/i); if (cv && t.cheveux) cv.albedoColor = new BABYLON.Color3(...t.cheveux);
      if (t.boucle) boucle(p, scene);
    } catch (e) { console.warn("tenue non appliquée pour " + p.nom, e); }
  };
})();
