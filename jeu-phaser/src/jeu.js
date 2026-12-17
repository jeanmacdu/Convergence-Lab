// Sam & Inès et la Boucle Temporelle — prototype Phaser 4.
// Le couloir est modélisé en 3D (Blender) puis rendu en coupe ; ici tout est en 2D.
// Repère du jeu, en mètres : x le long du couloir (0 à 33), p la profondeur (-2,6 côté caméra, +2,6 au mur des casiers), h la hauteur.
const PXM = 200, PLONGEE = 25 * Math.PI / 180, HAUT_IMAGE = 3.9012;
const SIN = Math.sin(PLONGEE), COS = Math.cos(PLONGEE);
const ecranX = (x) => x * PXM;
const ecranY = (p, h) => (HAUT_IMAGE - (p * SIN + h * COS)) * PXM;

const R = { marche: 1.9, course: 4.2, accel: 14, frein: 18, accelAir: 4, gravite: 20, saut: 6.0, profondeur: 0.75 };
const LIMITES = { x0: 0.5, x1: 32.5, p0: -2.25, p1: 1.85 };
const OBSTACLES = [{ x0: 11.3, x1: 13.3, p0: -2.6, p1: -1.45 }, { x0: 14.95, x1: 15.45, p0: -2.6, p1: -1.7 }];   // banc, poubelle
const BOUCLE = { debut: 9 * 60, fin: 16 * 60, duree: 210 };      // 7 heures de jeu en 3 min 30 réelles
const MONDES = { humain: { nom: "MONDE HUMAIN", traces: 0.32 }, fantome: { nom: "MONDE FANTÔME", traces: 0.95 } };
const PERSOS = {
  garcon: { nom: "Le garçon", couleur: 0xe09430, depart: { x: 5.5, p: 0.3 } },
  fille: { nom: "La fille", couleur: 0xdc5c52, depart: { x: 9.6, p: 0.6 } },
};
const ANIMS = { repos: { n: 8, ips: 2 }, marche: { n: 14, ips: 12 }, course: { n: 9, ips: 12 } };
const LIGNES = ["droite", "haut", "bas"];

// Clavier lu par position des touches (e.code) : ZQSD sur un clavier français, WASD ailleurs.
const touches = {}, appuis = [];
window.addEventListener("keydown", (e) => {
  if (["Space", "ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "Tab"].includes(e.code)) e.preventDefault();
  if (!touches[e.code]) appuis.push(e.code);
  touches[e.code] = true;
});
window.addEventListener("keyup", (e) => { touches[e.code] = false; });
window.addEventListener("blur", () => { for (const k in touches) touches[k] = false; });

class Couloir extends Phaser.Scene {
  constructor() { super("couloir"); }

  preload() {
    for (const m in MONDES) for (let i = 0; i < 3; i++) this.load.image(`lycee_${m}_${i}`, `assets/lycee_${m}_${i}.jpg`);
    for (const p in PERSOS) for (const a in ANIMS) this.load.spritesheet(`${p}_${a}`, `assets/${p}_${a}.png`, { frameWidth: 288, frameHeight: 384 });
    this.load.spritesheet("spectre_repos", "assets/spectre_repos.png", { frameWidth: 288, frameHeight: 384 });
  }

  create() {
    this.fonds = {};
    for (const m in MONDES) this.fonds[m] = [0, 1, 2].map((i) => this.add.image(i * 2200, 0, `lycee_${m}_${i}`).setOrigin(0, 0).setDepth(0));
    this.traces = this.add.container(0, 0).setDepth(2);
    this.nbTraces = 0;

    for (const p in PERSOS) for (const a in ANIMS) LIGNES.forEach((dir, l) => {
      this.anims.create({ key: `${p}_${a}_${dir}`, frames: this.anims.generateFrameNumbers(`${p}_${a}`, { start: l * ANIMS[a].n, end: (l + 1) * ANIMS[a].n - 1 }), frameRate: ANIMS[a].ips, repeat: -1 });
    });
    this.anims.create({ key: "spectre", frames: this.anims.generateFrameNumbers("spectre_repos", { start: 0, end: 7 }), frameRate: 2, repeat: -1 });

    this.persos = {};
    for (const id in PERSOS) {
      const d = PERSOS[id];
      this.persos[id] = {
        id, ...d, x: d.depart.x, p: d.depart.p, h: 0, vx: 0, vp: 0, vh: 0, auSol: true, dir: "bas", miroir: false, fantome: false, pied: 1, dernier: null,
        ombre: this.add.ellipse(0, 0, 96, 30, 0x000000, 0.28),
        image: this.add.sprite(0, 0, `${id}_repos`).setOrigin(0.5, 0.896),
      };
      this.persos[id].image.play(`${id}_repos_bas`);
    }
    this.actif = "garcon";
    this.spectre = this.add.sprite(ecranX(26), ecranY(0.5, 0.05), "spectre_repos").setOrigin(0.5, 0.896).setAlpha(0.8).play("spectre");

    this.cible = this.add.zone(0, 500, 1, 1);
    this.cameras.main.setBounds(0, 0, 6600, 1000);
    this.cameras.main.startFollow(this.cible, false, 0.08, 1);
    this.temps = 0; this.heure = BOUCLE.debut; this.boucle = 1;
    this.monde = new URLSearchParams(location.search).get("monde") === "fantome" ? "fantome" : "humain";
    this.montrer(this.monde);
    this.placer();
    window.ETAT = () => {
      const j = this.persos[this.actif];
      return { heure: +(this.heure / 60).toFixed(2), boucle: this.boucle, traces: this.nbTraces, perso: j.nom, fantome: j.fantome, monde: this.monde,
        x: +j.x.toFixed(2), p: +j.p.toFixed(2), h: +j.h.toFixed(2), allure: +Math.hypot(j.vx, j.vp).toFixed(2), anim: j.image.anims.getName(), ips: Math.round(this.game.loop.actualFps) };
    };
  }

  montrer(m) {
    this.monde = m;
    for (const k in this.fonds) this.fonds[k].forEach((f) => f.setVisible(k === m));
    this.traces.setAlpha(MONDES[m].traces);
    this.spectre.setVisible(m === "fantome");
    document.getElementById("monde").textContent = MONDES[m].nom;
    this.legende();
  }

  legende() {
    const j = this.persos[this.actif];
    document.getElementById("perso").textContent = j.nom + (j.fantome ? " · forme fantôme" : "");
    const h = Math.floor(this.heure / 60), mn = Math.floor(this.heure % 60);
    document.getElementById("heure").textContent = h + " h " + String(mn).padStart(2, "0") + " · boucle " + this.boucle;
  }

  // La patte des héros : chaque pas laisse une touche de couleur, T pose une grande marque. Elles restent d'une boucle à l'autre.
  toucher(j, x, p, large, long, angleSol) {
    const c = Math.abs(Math.cos(angleSol)), s = Math.abs(Math.sin(angleSol));
    const w = (long * c + large * s) * PXM, hh = (long * s + large * c) * PXM * SIN;
    this.traces.add(this.add.ellipse(ecranX(x), ecranY(p, 0), w, Math.max(4, hh), j.couleur, 1));
    this.nbTraces++;
    if (this.traces.length > 1600) this.traces.removeAt(0, true);
  }

  basculer() {
    this.cameras.main.flash(260, 241, 239, 232);
    this.montrer(this.monde === "humain" ? "fantome" : "humain");
  }

  reboucler() {
    this.heure = BOUCLE.debut; this.boucle++;
    this.cameras.main.flash(500, 241, 239, 232);
    for (const id in this.persos) { const j = this.persos[id]; Object.assign(j, { x: j.depart.x, p: j.depart.p, h: 0, vx: 0, vp: 0, vh: 0, auSol: true, dir: "bas", dernier: null }); }
    this.legende();
  }

  libre(x, p) {
    if (x < LIMITES.x0 || x > LIMITES.x1 || p < LIMITES.p0 || p > LIMITES.p1) return false;
    return !OBSTACLES.some((o) => x > o.x0 && x < o.x1 && p > o.p0 && p < o.p1);
  }

  update(_, deltaMs) {
    const dt = Math.min(deltaMs / 1000, 0.05);
    this.temps += dt;
    const j = this.persos[this.actif];

    // actions ponctuelles
    while (appuis.length) {
      const k = appuis.shift();
      if (k === "KeyE" || k === "Tab") this.basculer();
      else if (k === "KeyC") { this.actif = this.actif === "garcon" ? "fille" : "garcon"; this.legende(); }
      else if (k === "KeyF") { j.fantome = !j.fantome; this.legende(); }
      else if (k === "KeyT" && j.auSol && !j.fantome) { this.toucher(j, j.x, j.p, 0.7, 0.85, 0); this.toucher(j, j.x + 0.45, j.p + 0.2, 0.2, 0.3, 0.5); this.toucher(j, j.x - 0.4, j.p - 0.25, 0.25, 0.25, 0); }
      else if (k === "Space" && j.auSol) { j.vh = R.saut; j.auSol = false; }
    }

    // déplacement avec inertie
    const ax = (touches.KeyD || touches.ArrowRight ? 1 : 0) - (touches.KeyA || touches.ArrowLeft ? 1 : 0);
    const ap = (touches.KeyW || touches.ArrowUp ? 1 : 0) - (touches.KeyS || touches.ArrowDown ? 1 : 0);
    const n = Math.hypot(ax, ap), vmax = touches.ShiftLeft || touches.ShiftRight ? R.course : R.marche;
    const cx = n ? (ax / n) * vmax : 0, cp = n ? (ap / n) * vmax * R.profondeur : 0;
    const pas = (j.auSol ? (n ? R.accel : R.frein) : R.accelAir) * dt;
    const dx = cx - j.vx, dp = cp - j.vp, d = Math.hypot(dx, dp);
    if (d <= pas) { j.vx = cx; j.vp = cp; } else { j.vx += (dx / d) * pas; j.vp += (dp / d) * pas; }
    if (this.libre(j.x + j.vx * dt, j.p)) j.x += j.vx * dt; else j.vx = 0;
    if (this.libre(j.x, j.p + j.vp * dt)) j.p += j.vp * dt; else j.vp = 0;
    j.vh -= R.gravite * dt; j.h += j.vh * dt;
    if (j.h <= 0) { j.h = 0; j.vh = 0; j.auSol = true; }
    const allure = Math.hypot(j.vx, j.vp);

    // le temps de la boucle
    const avant = Math.floor(this.heure);
    this.heure += dt * (BOUCLE.fin - BOUCLE.debut) / BOUCLE.duree;
    if (this.heure >= BOUCLE.fin) this.reboucler(); else if (Math.floor(this.heure) !== avant) this.legende();

    // traces de pas
    if (j.auSol && !j.fantome && allure > 0.3) {
      const dd = j.dernier ? Math.hypot(j.x - j.dernier.x, j.p - j.dernier.p) : 9;
      if (dd > (allure > 2.6 ? 0.75 : 0.42)) {
        j.pied = -j.pied; j.dernier = { x: j.x, p: j.p };
        const a = Math.atan2(j.vp, j.vx);
        this.toucher(j, j.x - Math.sin(a) * 0.09 * j.pied, j.p + Math.cos(a) * 0.09 * j.pied, 0.13, 0.3, a);
      }
    }

    // orientation et animation, d'après la vitesse réelle
    if (allure > 0.15) {
      if (Math.abs(j.vx) >= Math.abs(j.vp) * 0.9) { j.dir = "droite"; j.miroir = j.vx < 0; } else { j.dir = j.vp > 0 ? "haut" : "bas"; j.miroir = false; }
    }
    this.placer();
    this.cible.x = ecranX(j.x);

    this.spectre.y = ecranY(0.5, 0.06 + 0.05 * Math.sin(this.temps * 1.3));
  }

  placer() {
    for (const id in this.persos) {
      const j = this.persos[id];
      const allure = Math.hypot(j.vx, j.vp);
      const anim = !j.auSol ? "course" : allure < 0.15 ? "repos" : allure < 2.6 ? "marche" : "course";
      j.image.play(`${id}_${anim}_${j.dir}`, true);
      j.image.anims.timeScale = anim === "marche" ? Math.max(0.5, allure / 1.45) : anim === "course" ? (j.auSol ? allure / 3.6 : 0.35) : 1;
      j.image.setFlipX(j.miroir);
      const flotte = j.fantome ? 0.05 + 0.03 * Math.sin(this.temps * 1.6) : 0;
      j.image.setPosition(ecranX(j.x), ecranY(j.p, j.h + flotte));
      j.image.setDepth(10 + (2.6 - j.p));
      j.image.setAlpha(j.fantome ? 0.55 : 1);
      if (j.fantome) j.image.setTint(0x8fb0ff, 0x8fb0ff, 0xc8d8ff, 0xc8d8ff); else j.image.clearTint();
      j.ombre.setPosition(ecranX(j.x), ecranY(j.p, 0)).setDepth(3).setVisible(!j.fantome).setScale(1 / (1 + j.h * 0.5));
    }
    this.spectre.setDepth(10 + (2.6 - 0.5));
  }
}

window.JEU = new Phaser.Game({
  type: Phaser.AUTO, parent: "jeu", width: 1600, height: 1000, backgroundColor: "#0d0f13",
  scale: { mode: Phaser.Scale.FIT, autoCenter: Phaser.Scale.CENTER_BOTH },
  scene: [Couloir],
});
