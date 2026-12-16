"""Audit d'une scène : objets posés sur rien, chevauchements, sortie des murs. Rendu de plusieurs vues."""
import bpy, os, sys, json
from mathutils import Vector
HERE = os.environ["ICI"]
SCENE = os.environ["SCENE"]
os.chdir(HERE)
__file__ = os.path.join(HERE, SCENE)
exec(compile(open(os.path.join(HERE, SCENE)).read().split("bpy.ops.render.render")[0], SCENE, "exec"))
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
POSES = ("ecole_", "banc", "table", "chaise", "pupitre", "comptoir", "vase", "plaid", "cartable", "corbeille", "rayon", "globe", "echelle",
         "bureau", "estrade", "armoire", "etagere", "casier", "colonne", "base", "gravat", "pot", "lampe", "console", "tiroir", "sac", "pile", "livre")
def bb(o):
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return [min(p[i] for p in pts) for i in range(3)], [max(p[i] for p in pts) for i in range(3)]
obs = [o for o in sc.objects if o.type == "MESH" and not o.hide_render and o.name not in ("cielPlan", "brume")]
rap = {"scene": SCENE, "monde": WORLD, "flottants": [], "chevauchements": [], "hors_piece": []}
bpy.data.objects.remove(vol, do_unlink=True)
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
obs = [o for o in obs if o.name in sc.objects]
murs = [o for o in obs if o.name.startswith("mur")]
ml = [min(bb(w)[0][k] for w in murs) for k in range(3)]; mh = [max(bb(w)[1][k] for w in murs) for k in range(3)]
for o in obs:
    lo, hi = bb(o)
    # hors de la pièce : sous le sol, au-dessus du plafond, au-delà des murs
    if not o.name.startswith(("sol", "plafond", "mur", "cadre", "ciel", "marche", "palier", "porte", "dormant", "meneau", "traverse", "appui", "battant", "tympan", "ferrure", "anneau", "poignee", "plomb")):
        if lo[2] < -0.12 or hi[2] > mh[2] + 0.3 or any(hi[k] < ml[k] - 0.05 or lo[k] > mh[k] + 0.05 for k in range(2)):
            rap["hors_piece"].append([o.name, [round(v, 2) for v in lo], [round(v, 2) for v in hi]])
    if not o.name.startswith("ecole_"):
        continue
    if lo[2] > 0.012:                       # posé sur quelque chose ?
        c = Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2] + 0.001))
        hit, loc, n, i, ob, m = sc.ray_cast(dg, c - Vector((0, 0, 0.004)), Vector((0, 0, -1)))
        gap = (c.z - loc.z) if hit else 99
        accroche = o.name.startswith(("ecole_affichage", "ecole_radiateur"))
        if gap > 0.03 and not accroche:
            rap["flottants"].append([o.name, round(lo[2], 3), round(gap, 3), ob.name if hit else None])
    for w in murs:
        wl, wh = bb(w)
        inter = [max(0, min(hi[k], wh[k]) - max(lo[k], wl[k])) for k in range(3)]
        if min(inter) > 0.04:
            rap["chevauchements"].append([o.name, w.name, [round(v, 2) for v in inter]])
# chevauchements entre meubles du pack et le reste
eco = [o for o in obs if o.name.startswith("ecole_")]
autres = [o for o in obs if o.name.startswith(POSES) and not o.name.startswith(("ecole_", "livre", "tranche"))]
for e in eco:
    lo, hi = bb(e)
    for o in autres + [x for x in eco if x is not e]:
        ol, oh = bb(o)
        inter = [max(0, min(hi[k], oh[k]) - max(lo[k], ol[k])) for k in range(3)]
        if min(inter) > 0.03:
            rap["chevauchements"].append([e.name, o.name, [round(v, 2) for v in inter]])
for e in eco:
    lo, hi = bb(e)
    rap.setdefault("ecole", []).append([e.name, [round(v, 2) for v in lo], [round(v, 2) for v in hi], round(e.rotation_euler.z * 57.3)])
print("AUDIT3D " + json.dumps(rap, ensure_ascii=False))
# vues
VUES = json.loads(os.environ.get("VUES", "[]"))
sc.cycles.samples = 12
sc.render.resolution_x, sc.render.resolution_y = 800, 450
for k, (pos, cible) in enumerate(VUES):
    cam.location = pos
    cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.environ["SORTIE"] + f"_{k}.png"
    bpy.ops.render.render(write_still=True)
