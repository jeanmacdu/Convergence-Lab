"""Cartes de zones des uniformes (Sam, Inès, élèves) : une image par modèle, colorée au chargement par web/tenues.js.

Rouge = numéro de zone x 25, vert = ombrage x 200 (plis du tissu, plis de la jupe). Les couleurs ne sont PAS ici :
elles sont dans web/tenues.js, pour qu'un changement de teinte (marine -> vert, par exemple) se fasse à un seul endroit.

  blender -b --factory-startup -P tenues_export.py -- web/eleve_garcon.glb /tmp/eleve_garcon.npz   (idem eleve_fille)
  python3 tenues_zones.py /tmp web/tenues
Les textures d'origine des vêtements (pour reprendre leurs plis) sont lues dans les GLB.
"""
import sys, io, json, struct, math
import numpy as np
from PIL import Image, ImageFilter

SRC, OUT = sys.argv[1], sys.argv[2]
T = 1024
ZONES = {"blazer": 1, "pull": 2, "chemise": 3, "cravate": 4, "pantalon": 5, "revers": 6, "bouton": 7, "noeud": 8, "jupe": 9}

def texture_origine(glb, fin):
    b = open(glb, "rb").read(); l = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + l]); d0 = 20 + l + 8
    for m in j["materials"]:
        if m["name"].endswith(fin):
            bv = j["bufferViews"][j["images"][j["textures"][m["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]]["bufferView"]]
            o = d0 + bv.get("byteOffset", 0); return np.asarray(Image.open(io.BytesIO(b[o:o + bv["byteLength"]])).convert("L").resize((T, T))).astype(np.float32)

def cartes(P, U, N, attr):
    """Pour chaque texel : position 3D au repos, normale, attribut du triangle ; -1 là où rien n'est dessiné."""
    pos = np.zeros((T, T, 3), np.float32); nor = np.zeros((T, T, 3), np.float32); att = np.full((T, T), -1, np.int32)
    uv = np.stack([U[..., 0] * (T - 1), (1 - U[..., 1]) * (T - 1)], -1)
    for k in range(len(P)):
        a, b, c = uv[k]; x0, x1 = int(max(0, math.floor(min(a[0], b[0], c[0])) - 1)), int(min(T - 1, math.ceil(max(a[0], b[0], c[0])) + 1))
        y0, y1 = int(max(0, math.floor(min(a[1], b[1], c[1])) - 1)), int(min(T - 1, math.ceil(max(a[1], b[1], c[1])) + 1))
        den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(den) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
        w0 = ((b[1] - c[1]) * (X - c[0]) + (c[0] - b[0]) * (Y - c[1])) / den; w1 = ((c[1] - a[1]) * (X - c[0]) + (a[0] - c[0]) * (Y - c[1])) / den; w2 = 1 - w0 - w1
        e = -0.6 / max(1.0, abs(den) ** 0.5)                      # déborde un peu : pas de couture vide entre triangles
        m = (w0 >= e) & (w1 >= e) & (w2 >= e)
        if not m.any(): continue
        yy, xx = Y[m], X[m]
        pos[yy, xx] = w0[m][:, None] * P[k, 0] + w1[m][:, None] * P[k, 1] + w2[m][:, None] * P[k, 2]; nor[yy, xx] = N[k]; att[yy, xx] = attr[k]
    return pos, nor, att

def boucher(zone, ombre, vide, tours=10):
    """Étale les zones sur les texels vides voisins : le filtrage de la texture ne ramène pas de noir sur les bords."""
    z = zone.copy(); o = ombre.copy(); v = vide.copy()
    for _ in range(tours):
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            zs = np.roll(z, (dy, dx), (0, 1)); os_ = np.roll(o, (dy, dx), (0, 1)); vs = np.roll(v, (dy, dx), (0, 1))
            m = v & ~vs; z[m] = zs[m]; o[m] = os_[m]; v[m] = False
    return z, o

def ecrire(nom, zone, ombre):
    im = np.zeros((T, T, 3), np.uint8); im[..., 0] = zone * 25; im[..., 1] = np.clip(ombre * 200, 0, 255)
    Image.fromarray(im).save(f"{OUT}/{nom}", optimize=True)

# ------------------------------------------------------------------ garçon : blazer, pull, chemise, cravate, pantalon
z = np.load(f"{SRC}/eleve_garcon.npz"); P, U, N = z["male_casualsuit02_P"], z["male_casualsuit02_U"], z["male_casualsuit02_N"]
lum = texture_origine("web/eleve_garcon.glb", "male_casualsuit02")
c = U.mean(1); l = lum[((1 - c[:, 1]) * (T - 1)).astype(int).clip(0, T - 1), (c[:, 0] * (T - 1)).astype(int).clip(0, T - 1)]
classe = np.where(l < 80, 0, np.where(l < 135, 1, np.where(l < 200, 2, 3)))        # 0 pantalon, 1 manches, 2 torse, 3 col
pos, nor, att = cartes(P, U, N, classe)
x, y, zz = pos[..., 0], pos[..., 1], pos[..., 2]; devant = nor[..., 1] < -0.15
zone = np.zeros((T, T), np.uint8); ombre = np.ones((T, T), np.float32)
zone[att == 0] = ZONES["pantalon"]; zone[(att == 1) | (att == 2)] = ZONES["blazer"]; zone[att == 3] = ZONES["chemise"]
HAUT, BOUTON = 1.415, 1.09                                                          # le V du blazer : du col au premier bouton
v = np.clip(0.082 * (zz - BOUTON) / (HAUT - BOUTON), 0, 1); torse = (att == 2) | (att == 3)
zone[torse & devant & (np.abs(x) < v + 0.024) & (zz > BOUTON - 0.01)] = ZONES["revers"]
zone[torse & devant & (np.abs(x) < v)] = ZONES["pull"]
v2 = np.clip(0.066 * (zz - 1.27) / (HAUT - 1.27), 0, 1)                              # le col du pull laisse voir la chemise
zone[torse & devant & (np.abs(x) < v2)] = ZONES["chemise"]
zone[torse & devant & (np.abs(x) < v2) & (np.abs(x) < 0.010 + 0.008 * np.clip((zz - 1.37) / 0.03, 0, 1))] = ZONES["cravate"]
for zb in (1.045, 0.955):
    zone[torse & devant & ((x - 0.016) ** 2 + (zz - zb) ** 2 < 0.0105 ** 2)] = ZONES["bouton"]
ombre[torse & devant & (zz < BOUTON) & (np.abs(x - 0.004) < 0.0028)] = 0.72         # la fente du blazer
det = np.ones_like(lum)
for k in (0, 1, 2): m = att == k; det[m] = np.clip(lum[m] / np.median(lum[m]), 0.78, 1.18)
ombre *= det
zone, ombre = boucher(zone, ombre, att < 0); ecrire("eleve_garcon_zones.png", zone, ombre)

# ------------------------------------------------------------------ fille : chemise, pull sans manches, nœud, jupe plissée
z = np.load(f"{SRC}/eleve_fille.npz"); P, U, N = z["female_elegantsuit01_P"], z["female_elegantsuit01_U"], z["female_elegantsuit01_N"]
lum = texture_origine("web/eleve_fille.glb", "female_elegantsuit01")
c = U.mean(1); l = lum[((1 - c[:, 1]) * (T - 1)).astype(int).clip(0, T - 1), (c[:, 0] * (T - 1)).astype(int).clip(0, T - 1)]
classe = np.where(l < 80, 0, np.where(l < 200, 2, 3))                               # 0 jupe, 2 corps, 3 manches et col
pos, nor, att = cartes(P, U, N, classe)
x, y, zz = pos[..., 0], pos[..., 1], pos[..., 2]; devant = nor[..., 1] < -0.15
zone = np.zeros((T, T), np.uint8); ombre = np.ones((T, T), np.float32)
zone[att == 0] = ZONES["jupe"]; zone[att == 2] = ZONES["pull"]; zone[att == 3] = ZONES["chemise"]
HAUT, BAS = 1.15, 1.035                                                             # encolure en V du pull
v = np.clip(0.05 * (zz - BAS) / (HAUT - BAS), 0, 1)
zone[(att == 2) & devant & (np.abs(x) < v)] = ZONES["chemise"]
ZN = 1.092                                                                          # le nœud, sous le col
noeud = devant & (att >= 2) & (np.abs(x) < 0.052) & (np.abs(zz - ZN) < 0.007 + 0.42 * np.abs(x)) & (np.abs(zz - ZN) < 0.024)
pans = devant & (att >= 2) & (zz < ZN) & (zz > ZN - 0.05) & (np.abs(np.abs(x) - 0.012 - 0.25 * (ZN - zz)) < 0.008)
zone[noeud | pans] = ZONES["noeud"]
ombre[noeud & (np.abs(x) < 0.009)] = 0.7
ombre[(att == 2) & (zz < 0.705)] = 0.86                                             # bord-côte du pull
ang = np.arctan2(x, -y); s = (ang * 16 / (2 * np.pi)) % 1.0                         # seize plis autour de la jupe
pli = 0.74 + 0.26 * s; pli[s < 0.07] = 0.62
ombre[att == 0] = pli[att == 0]
zone, ombre = boucher(zone, ombre, att < 0); ecrire("eleve_fille_zones.png", zone, ombre)

# ------------------------------------------------------------------ fille : chaussettes hautes (masque à poser sur la peau des jambes)
P, U, N = z["body_P"], z["body_U"], z["body_N"]
pos, nor, att = cartes(P, U, N, np.zeros(len(P), np.int32))
m = (att >= 0) & (pos[..., 2] < 0.365)
a = np.where(m, 255, 0).astype(np.uint8); cote = m & (pos[..., 2] > 0.345); a[cote] = 215       # revers de la chaussette
Image.fromarray(a).filter(ImageFilter.MaxFilter(5)).resize((512, 512), Image.BILINEAR).save(f"{OUT}/eleve_fille_chaussettes.png", optimize=True)
print("ok")
