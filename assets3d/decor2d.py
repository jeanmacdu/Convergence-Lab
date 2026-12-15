"""Décors du jeu 2D (Phaser) : le couloir de lycee.py vu en coupe, en plongée orthographique vers le mur des casiers.
Le plafond et le mur des fenêtres sont masqués pour la caméra mais éclairent toujours la scène.
Usage : Blender -b -P decor2d.py -- dossier_sortie <fantome|humain> 0 0 SAMPLES
Sortie : lycee_<monde>_0.jpg, _1.jpg, _2.jpg — trois dalles de 11 m, 200 pixels par mètre, +y du couloir vers la droite.
"""
import bpy, sys, os, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1]))
src = open(os.path.join(HERE, "lycee.py")).read().split("bpy.ops.render.render")[0]
exec(compile(src, "lycee.py", "exec"))
sys.path.insert(0, HERE)
from peint import peindre

DEST = OUT
PXM, TILT, DALLE, HAUT = 200, math.radians(25), 11.0, 5.0
os.makedirs(DEST, exist_ok=True)
MASQUES = ("plafond", "murAllege", "murBandeau", "murTrumeau", "plintheFenetres", "appui", "montant", "traverse",
           "radiateur", "lame", "dalle", "cheminCables", "suspente", "panneau", "affiche", "cielPlan")
for o in sc.objects:
    if o.name.startswith(MASQUES):
        o.visible_camera = False
bpy.data.objects.remove(vol, do_unlink=True)

f = Vector((math.cos(TILT), 0, -math.sin(TILT)))
u = Vector((math.sin(TILT), 0, math.cos(TILT)))
bas = XL * math.sin(TILT)                                   # bord du sol côté caméra
cd2 = bpy.data.cameras.new("coupe")
cd2.type, cd2.ortho_scale, cd2.clip_start, cd2.clip_end = "ORTHO", DALLE, 0.1, 100
cam2 = bpy.data.objects.new("coupe", cd2)
col.objects.link(cam2)
cam2.rotation_euler = f.to_track_quat("-Z", "Y").to_euler()
sc.camera = cam2
sc.cycles.device = "CPU"
sc.render.film_transparent = True
sc.render.image_settings.color_mode = "RGBA"
sc.render.resolution_x, sc.render.resolution_y = int(DALLE * PXM), int(HAUT * PXM)
VIDE = np.array((0.105, 0.115, 0.135) if HUM else (0.04, 0.05, 0.075), dtype=np.float32)
tmp = os.path.join(DEST, "_dalle.png")
for i in range(3):
    yc = Y0 + DALLE * (i + 0.5)
    cam2.location = u * (bas + HAUT / 2) + Vector((0, yc, 0)) - f * 20
    sc.render.filepath = tmp
    bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(tmp)
    w, h = im.size
    a = np.empty(w * h * 4, dtype=np.float32)
    im.pixels.foreach_get(a)
    bpy.data.images.remove(im)
    a = a.reshape(h, w, 4)[:, ::-1]
    rgb = a[:, :, :3] + VIDE * (1 - a[:, :, 3:4])
    rgb = peindre(np.clip(rgb, 0, 1), niveaux=9, force=0.25, graine=5 + i)
    out = np.ones((h, w, 4), dtype=np.float32)
    out[:, :, :3] = rgb
    res = bpy.data.images.new("dalle", w, h, alpha=False)
    res.pixels.foreach_set(out.ravel())
    res.filepath_raw = os.path.join(DEST, f"lycee_{WORLD}_{i}.jpg")
    res.file_format = "JPEG"
    sc.render.image_settings.quality = 90
    res.save()
    print("DALLE", res.filepath_raw, w, h)
os.remove(tmp)
print("REPERE bas", round(bas, 4), "haut", round(bas + HAUT, 4))
