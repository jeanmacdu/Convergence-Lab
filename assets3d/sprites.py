"""Planches de sprites pour le jeu 2D (Phaser) : le personnage 3D est rendu en vue plongeante orthographique,
image par image, puis passé au rendu peint. Même angle et même échelle que les décors de decor2d.py.
Usage : Blender -b -P sprites.py -- perso.glb dossier_sortie nom [repos_seul]
Sortie : nom_repos.png, nom_marche.png, nom_course.png — colonnes = images, lignes = droite, haut (de dos), bas (de face).
"""
import bpy, sys, os, math
import numpy as np
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1])))
from peint import peindre

argv = sys.argv[sys.argv.index("--") + 1:]
GLB, DEST, NOM = argv[0], argv[1], argv[2]
REPOS_SEUL = len(argv) > 3
PXM, FW, FH, TILT = 200, 288, 384, math.radians(25)     # pixels par mètre, taille d'une image, plongée
os.makedirs(DEST, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=GLB)
sc = bpy.context.scene
arm = next(o for o in sc.objects if o.type == "ARMATURE")
racine = arm
while racine.parent:
    racine = racine.parent
pivot = bpy.data.objects.new("pivot", None)
sc.collection.objects.link(pivot)
racine.parent = pivot

f = Vector((math.cos(TILT), 0, -math.sin(TILT)))
u = Vector((math.sin(TILT), 0, math.cos(TILT)))
cd = bpy.data.cameras.new("cam")
cd.type, cd.ortho_scale = "ORTHO", max(FW, FH) / PXM     # Blender applique l'échelle au plus grand côté
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
cam.location = u * (FH / PXM / 2 - 0.2) - f * 10           # les pieds tombent à 0,2 m du bas de l'image
cam.rotation_euler = f.to_track_quat("-Z", "Y").to_euler()
sc.camera = cam
sol = bpy.data.lights.new("soleil", "SUN")
sol.energy, sol.angle = 2.6, math.radians(8)
so = bpy.data.objects.new("soleil", sol)
sc.collection.objects.link(so)
so.rotation_euler = Vector((1.0, 0.35, -0.75)).to_track_quat("-Z", "Y").to_euler()
w = bpy.data.worlds.new("monde")
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.82, 0.83, 0.86, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.9
sc.world = w
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = 12
sc.cycles.use_denoising = True
sc.render.film_transparent = True
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = FW, FH, 100
sc.view_settings.view_transform = "Standard"
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"

if REPOS_SEUL:                                             # la jeune fille fantôme : une forme pâle, sans matière
    pale = bpy.data.materials.new("pale")
    pale.use_nodes = True
    pale.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.62, 0.74, 0.95, 1)
    pale.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1.0
    for o in sc.objects:
        if o.type == "MESH":
            for i in range(len(o.data.materials)):
                o.data.materials[i] = pale
ad = arm.animation_data
for t in list(ad.nla_tracks):
    t.mute = True
DIRS = [("droite", math.pi), ("haut", math.pi / 2), ("bas", -math.pi / 2)]
ANIMS = [("Repos", 8)] if REPOS_SEUL else [("Repos", 8), ("Marche", 14), ("Course", 9)]
if REPOS_SEUL:
    DIRS = DIRS[2:]
tmp = os.path.join(DEST, "_image.png")
for nom_anim, n in ANIMS:
    act = next(a for a in bpy.data.actions if a.name.split(".")[0].split("_")[0] == nom_anim or nom_anim in a.name)
    ad.action = act
    try:
        ad.action_slot = act.slots[0]
    except Exception:
        pass
    a0, a1 = act.frame_range
    planche = np.zeros((FH * len(DIRS), FW * n, 4), dtype=np.float32)
    for li, (_, angle) in enumerate(DIRS):
        pivot.rotation_euler = (0, 0, angle)
        for k in range(n):
            sc.frame_set(int(round(a0 + (a1 - a0) * k / n)))
            sc.render.filepath = tmp
            bpy.ops.render.render(write_still=True)
            im = bpy.data.images.load(tmp)
            px = np.empty(FW * FH * 4, dtype=np.float32)
            im.pixels.foreach_get(px)
            bpy.data.images.remove(im)
            px = px.reshape(FH, FW, 4)[:, ::-1]                    # miroir : dans le jeu, +y du couloir part vers la droite
            alpha = px[:, :, 3:4]
            rgb = np.where(alpha > 0.01, px[:, :, :3] / np.maximum(alpha, 0.01), 0)
            rgb = peindre(np.clip(rgb, 0, 1), niveaux=8, force=0.12, flou=0, graine=3)
            px = np.concatenate([rgb * (alpha > 0.01), np.where(alpha > 0.5, 1.0, alpha)], axis=2)
            l0 = (len(DIRS) - 1 - li) * FH                           # les lignes d'image Blender partent du bas
            planche[l0:l0 + FH, k * FW:(k + 1) * FW] = px
    out = bpy.data.images.new("planche", FW * n, FH * len(DIRS), alpha=True)
    out.pixels.foreach_set(planche.ravel())
    out.filepath_raw = os.path.join(DEST, f"{NOM}_{nom_anim.lower()}.png")
    out.file_format = "PNG"
    out.save()
    print("PLANCHE", out.filepath_raw, FW * n, FH * len(DIRS))
os.remove(tmp)
