"""Exporte le couloir en GLB prêt pour le web (Babylon.js, three.js, Godot).
La lumière Cycles est cuite dans deux textures par époque ; les matériaux exportés sont « unlit ».
Usage : Blender -b -P export_glb.py -- sortie.glb <fantome|humain> TAILLE_TEX 0 SAMPLES
"""
import bpy, sys, os, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SCENE = os.environ.get("SCENE", "couloir.py")        # couloir.py, salle_classe.py, ou lycee.py (illustration peinte)
PEINT = SCENE == "lycee.py"
PREFIXE = SCENE[:-3]
src = open(os.path.join(HERE, SCENE)).read().split("bpy.ops.render.render")[0]
exec(compile(src, SCENE, "exec"))
if PEINT:
    sys.path.insert(0, HERE)
    from peint import peindre          # construit la scène, sans rendre

TEX = W
EXPO = (0.42 if HUM else 2.0) if PEINT else (0.62 if HUM else 2.0)
STRUCT = ("sol", "plafond", "mur", "plinthe", "ligneSol") if PEINT else ("sol", "plafond", "mur", "enduit", "poutre", "sabliere", "plinthe", "cimaise", "lambris", "panneauL")

# la brume ne se cuit pas : elle sera refaite par le moteur (fog)
bpy.data.objects.remove(vol, do_unlink=True)
bpy.context.view_layer.update()

meshes = [o for o in sc.objects if o.type == "MESH" and o not in (sky, cutter)]
for o in meshes:                                   # biseaux plus légers pour le temps réel
    for md in o.modifiers:
        if md.type == "BEVEL":
            md.segments = 1
for o in meshes:                                   # détacher des pivots en gardant la pose
    if o.parent:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
with bpy.context.temp_override(active_object=meshes[0], selected_objects=meshes, selected_editable_objects=meshes):
    bpy.ops.object.convert(target="MESH")
if cutter: bpy.data.objects.remove(cutter, do_unlink=True)

# Les volumes de collision du mobilier sont calculés à part, sans cuisson : collisions.py.
groups = {"structure": [], "mobilier": []}
for o in meshes:
    if o.name.startswith("battant"):          # battant de porte que le jeu ouvre : un maillage par porte
        cle = "porte" + o.name[len("battant"):].replace("Poignee", "").split(".")[0]
        groups.setdefault(cle, []).append(o)
    elif o.name.startswith("ecole_"):          # modèles du pack : très découpés, ils ont leur propre texture
        groups.setdefault("pack", []).append(o)   # (mêlés au mobilier, ils réduisaient sa texture à 0,4 % de surface utile)
    elif o.name.startswith("cendre"):          # cendres : un maillage à part, que le jeu efface quand la pièce est réparée
        groups.setdefault("cendres", []).append(o)
    elif o.name.startswith("vegetal"):         # arbres et massifs : des milliers de feuilles, donc leur propre texture
        groups.setdefault("vegetal", []).append(o)
    else:
        groups["structure" if o.name.startswith(STRUCT) else "mobilier"].append(o)
groups = {k: v for k, v in groups.items() if v}

joined = {}
for gname, obs in groups.items():
    with bpy.context.temp_override(active_object=obs[0], selected_objects=obs, selected_editable_objects=obs):
        bpy.ops.object.join()
    ob = obs[0]
    ob.name = ob.data.name = f"{PREFIXE}_{WORLD}_{gname}"
    joined[gname] = ob

sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.render.bake.margin = 6

def linear_to_srgb(x):
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(np.maximum(x, 1e-8), 1 / 2.4) - 0.055)

final = {}
for gname, ob in joined.items():
    size = TEX if not gname.startswith("porte") else max(256, TEX // (4 if "Entree" in gname else 8))
    if gname == "pack":
        size = TEX // 2
    if gname == "cendres":
        size = TEX // 4
    for o in sc.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    # marge entre îlots : mesurée sur le hall, 0,003 n'utilisait que 32 % de la texture du mobilier, 0,001 près du double
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.0001 if gname in ("pack", "vegetal") else 0.001)
    bpy.ops.object.mode_set(mode="OBJECT")
    img = bpy.data.images.new(f"bake_{gname}", size, size, float_buffer=True, alpha=False)
    for i, m in enumerate(ob.data.materials):
        if m is None:
            ob.data.materials[i] = m = M_STONE
        nt = m.node_tree
        n = nt.nodes.get("BAKE") or nt.nodes.new("ShaderNodeTexImage")
        n.name = "BAKE"
        n.image = img
        for x in nt.nodes:
            x.select = False
        n.select = True
        nt.nodes.active = n
    bpy.ops.object.bake(type="COMBINED", use_clear=True)
    px = np.empty(size * size * 4, dtype=np.float32)
    img.pixels.foreach_get(px)
    rgb = px.reshape(-1, 4)[:, :3] * EXPO
    rgb = rgb * (1 + rgb / 16.0) / (1 + rgb)          # épaule douce, les hautes lumières ne brûlent pas
    rgb = np.clip(linear_to_srgb(rgb), 0, 1)
    if PEINT:
        rgb = peindre(rgb.reshape(size, size, 3), niveaux=9, force=0.25).reshape(-1, 3)
    out = np.ones((size * size, 4), dtype=np.float32)
    out[:, :3] = rgb
    tex = bpy.data.images.new(f"{PREFIXE}_{WORLD}_{gname}", size, size, alpha=False)
    tex.pixels.foreach_set(out.ravel())
    tex.filepath_raw = os.path.join(os.path.dirname(OUT), "textures", f"{PREFIXE}_{WORLD}_{gname}.jpg")
    tex.file_format = "JPEG"
    sc.render.image_settings.quality = 88
    os.makedirs(os.path.dirname(tex.filepath_raw), exist_ok=True)
    tex.save()
    final[gname] = tex

for gname, ob in joined.items():
    m = bpy.data.materials.new(f"{PREFIXE}_{WORLD}_{gname}")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    t = nt.nodes.new("ShaderNodeTexImage")
    t.image = final[gname]
    e = nt.nodes.new("ShaderNodeEmission")
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(t.outputs["Color"], e.inputs["Color"])
    nt.links.new(e.outputs[0], o.inputs["Surface"])
    ob.data.materials.clear()
    ob.data.materials.append(m)
    ob.data.polygons.foreach_set("material_index", [0] * len(ob.data.polygons))

for o in sc.objects:
    o.select_set(o in joined.values())
kw = dict(filepath=OUT, export_format="GLB", use_selection=True, export_apply=True, export_yup=True,
          export_image_format="JPEG", export_cameras=False, export_lights=False)
try:
    bpy.ops.export_scene.gltf(**kw, export_image_quality=88)
except TypeError:
    bpy.ops.export_scene.gltf(**kw)
tris = sum(len(p.vertices) - 2 for ob in joined.values() for p in ob.data.polygons)
print("EXPORT", OUT, "triangles", tris, "octets", os.path.getsize(OUT))

# Matériaux réellement « unlit » : texture en couleur de base + extension KHR_materials_unlit.
import json, struct
raw = open(OUT, "rb").read()
jlen = struct.unpack_from("<I", raw, 12)[0]
j = json.loads(raw[20:20 + jlen])
rest = raw[20 + jlen:]
for m in j["materials"]:
    t = m.pop("emissiveTexture")
    m.pop("emissiveFactor", None)
    m["doubleSided"] = False
    m["pbrMetallicRoughness"] = {"baseColorTexture": t, "metallicFactor": 0.0, "roughnessFactor": 1.0}
    m["extensions"] = {"KHR_materials_unlit": {}}
j["extensionsUsed"] = sorted(set(j.get("extensionsUsed", []) + ["KHR_materials_unlit"]))
j["asset"]["extras"] = {"projet": "Sam & Inès et la Boucle Temporelle", "unite": "metre", "epoque": WORLD}
jb = json.dumps(j, separators=(",", ":")).encode()
jb += b" " * (-len(jb) % 4)
with open(OUT, "wb") as f:
    f.write(b"glTF" + struct.pack("<II", 2, 12 + 8 + len(jb) + len(rest)))
    f.write(struct.pack("<I4s", len(jb), b"JSON") + jb + rest)
print("UNLIT OK", os.path.getsize(OUT))
