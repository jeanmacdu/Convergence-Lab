"""Volumes de collision du mobilier : une boîte par objet qui gêne le passage, en JSON pour le jeu.
Le jeu teste ces boîtes au lieu des ~20 000 triangles du mobilier cuit (docs/audit-performance-affichage.md : 2,5 ms → 0,2 ms
par déplacement). Les murs, sols et plafonds restent testés sur leur maillage. Rapide : rien n'est rendu ni cuit.
Usage : SCENE=hall.py Blender -b -P collisions.py -- web/hall_fantome_collisions.json fantome 64 64 1
Repère du jeu : (x, y, z) Blender → (-x, z, -y). Chaque boîte : [x, y, z, largeur, hauteur, profondeur].
"""
import bpy, os, json, sys
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
SCENE = os.environ.get("SCENE", "couloir.py")
exec(compile(open(os.path.join(HERE, SCENE)).read().split("bpy.ops.render.render")[0], SCENE, "exec"))

STRUCT = ("sol", "plafond", "mur", "enduit", "poutre", "sabliere", "plinthe", "cimaise", "lambris", "panneauL", "battant")
DECOR = ("cadre", "dormant", "tympan", "meneau", "traverse", "plomb", "appui", "marche", "nez", "ciel", "brume", "tapis",
         "feuille", "page", "livre", "tranche", "affiche", "punaise", "carte", "plaid", "grille", "niche", "vitre")
bpy.context.view_layer.update()
boites = []
for o in sc.objects:
    if o.type != "MESH" or o.name.startswith(STRUCT + DECOR) or o.hide_render or o.name.startswith(("ombreSeuleFeuillage", "ombreSeuleMassif")):
        continue
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]
    sx, sy = hi[0] - lo[0], hi[1] - lo[1]
    if lo[2] > 1.4 or max(sx, sy) < 0.2 or sx * sy < 0.03:
        continue                                   # en hauteur, ou trop petit pour gêner
    if o.name.startswith("palier"):
        bas = lo[2]
    else:
        bas = 0.0 if lo[2] < 1.0 else lo[2]        # un plateau de table bloque jusqu'au sol
    if hi[2] - bas < 0.25:
        continue                                   # ce qui est bas (estrade, gravillons) s'enjambe
    boites.append([round(v, 3) for v in (-(lo[0] + hi[0]) / 2, (bas + hi[2]) / 2, -(lo[1] + hi[1]) / 2, sx, hi[2] - bas, sy)])
sortie = {"scene": SCENE, "monde": WORLD, "boites": boites}
if "VEGETATION" in globals():      # végétaux peints, posés par la scène : [image, x, y, hauteur, genre, angle], convertis au repère du jeu
    sortie["vegetation"] = [[v[0], round(-v[1], 3), round(-v[2], 3), v[3], v[4], v[5] if len(v) > 5 else 0] for v in VEGETATION]
json.dump(sortie, open(OUT, "w"))
print("COLLISIONS", len(boites), OUT)
