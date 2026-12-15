"""Couloir d'un lycée d'aujourd'hui — une seule géométrie, deux mondes, rendu en illustration peinte.
Monde humain : gris chauds et accents ocre de la planche « Personnages » de l'équipe.
Monde fantôme : le même lieu vidé de sa couleur, lumières éteintes, objets des vivants en formes pâles.
Usage : Blender -b -P lycee.py -- out.png <fantome|humain> W H SAMPLES
"""
import bpy, bmesh, math, sys, os, random
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(globals().get("__file__", "lycee.py"))) if "__file__" in globals() else os.getcwd()
argv = sys.argv[sys.argv.index("--") + 1:]
OUT, WORLD, W, Hh, SAMPLES = argv[0], argv[1], int(argv[2]), int(argv[3]), int(argv[4])
HUM = WORLD == "humain"
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
col = sc.collection
cutter = None

CW, CH, Y0, L = 5.2, 3.1, -3.0, 30.0
XL, XR = -CW / 2, CW / 2          # XL : mur des fenêtres ; XR : mur des casiers


# ------------------------------------------------------------------ matières : couleurs franches, sans grain
def teinte(c):
    if HUM:
        return c
    l = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
    return (l * 0.46, l * 0.54, l * 0.66)


def flat(name, c, rough=0.75, emit=0.0, brut=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    c = c if brut else teinte(c)
    b.inputs["Base Color"].default_value = (*c, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*c, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


def mat_sol():
    m = flat("sol", (0.55, 0.54, 0.51), 0.5)
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ch = nt.nodes.new("ShaderNodeTexChecker")
    ch.inputs["Scale"].default_value = 1.25
    ch.inputs["Color1"].default_value = (*teinte((0.58, 0.57, 0.54)), 1)
    ch.inputs["Color2"].default_value = (*teinte((0.47, 0.47, 0.45)), 1)
    nt.links.new(tc.outputs["Object"], ch.inputs["Vector"])
    nt.links.new(ch.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


M_MUR = flat("mur", (0.80, 0.79, 0.74))
M_STONE = M_MUR
M_BAS = flat("soubassement", (0.56, 0.58, 0.57))
M_PLAF = flat("plafond", (0.86, 0.86, 0.83))
M_SOL = mat_sol()
M_LIGNE = flat("ligne", (0.71, 0.51, 0.25))
M_ALU = flat("alu", (0.17, 0.19, 0.20), 0.45)
M_RAD = flat("radiateur", (0.83, 0.83, 0.80), 0.5)
M_PORTE = flat("porte", (0.59, 0.45, 0.29), 0.55)
M_VITRE = flat("vitre", (0.20, 0.25, 0.28), 0.15)
M_NOIR = flat("noir", (0.03, 0.03, 0.035))
M_BLANC = flat("blanc", (0.88, 0.87, 0.82))
M_LIEGE = flat("liege", (0.64, 0.47, 0.32))
M_BANC = flat("banc", (0.42, 0.28, 0.21), 0.5)
M_LED = flat("dalleLed", (1.0, 0.97, 0.9), emit=3.0 if HUM else 0.03)
M_SORTIE = flat("sortie", (0.25, 0.62, 0.42), emit=3.0 if HUM else 0.6)
CASIERS = [(0.33, 0.38, 0.42), (0.71, 0.51, 0.25), (0.68, 0.67, 0.63), (0.64, 0.43, 0.32), (0.33, 0.38, 0.42), (0.68, 0.67, 0.63)]
M_CAS = [flat(f"casier{i}", c, 0.45) for i, c in enumerate(CASIERS)]
PAPIERS = [flat(f"papier{i}", c) for i, c in enumerate([(0.9, 0.89, 0.84), (0.71, 0.51, 0.25), (0.33, 0.38, 0.42), (0.64, 0.43, 0.32)])]
# objets des vivants : en couleur côté humain, formes pâles côté fantôme
VIV = (lambda n, c: flat(n, c, 0.6)) if HUM else (lambda n, c: flat(n, (0.62, 0.70, 0.82), 0.9, emit=0.35, brut=True))
M_SAC1, M_SAC2, M_SAC3 = VIV("sacOcre", (0.59, 0.45, 0.29)), VIV("sacMarine", (0.17, 0.20, 0.25)), VIV("sacGris", (0.45, 0.47, 0.47))
M_CAHIER = VIV("cahier", (0.71, 0.55, 0.40))


# ------------------------------------------------------------------ géométrie
def add(me, name, m, bevel=0.0):
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    if m:
        me.materials.append(m)
    if bevel:
        md = ob.modifiers.new("bev", "BEVEL")
        md.width, md.segments, md.limit_method = bevel, 2, "ANGLE"
    return ob


def box(name, c, s, m, bevel=0.0):
    x, y, z = c
    a, b, d = s[0] / 2, s[1] / 2, s[2] / 2
    v = [(x-a, y-b, z-d), (x+a, y-b, z-d), (x+a, y+b, z-d), (x-a, y+b, z-d),
         (x-a, y-b, z+d), (x+a, y-b, z+d), (x+a, y+b, z+d), (x-a, y+b, z+d)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    return add(me, name, m, bevel)


def cyl(name, c, r, h, m, axis="Z", seg=24):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = add(me, name, m)
    ob.location = c
    if axis == "Y":
        ob.rotation_euler = (math.radians(90), 0, 0)
    elif axis == "X":
        ob.rotation_euler = (0, math.radians(90), 0)
    for p in me.polygons:
        p.use_smooth = len(p.vertices) == 4
    return ob


LY = L - Y0
YM = (L + Y0) / 2
# sol, plafond, ligne de guidage peinte au sol
box("sol", (0, YM, -0.1), (CW + 0.8, LY + 0.6, 0.2), M_SOL)
box("ligneSol", (-1.15, YM, 0.002), (0.12, LY, 0.004), M_LIGNE)
box("plafond", (0, YM, CH + 0.1), (CW + 0.8, LY + 0.6, 0.2), M_PLAF)
# murs du fond et du départ, mur des casiers
box("murDepart", (0, Y0 - 0.15, CH / 2), (CW + 0.6, 0.3, CH), M_MUR)
box("murCasiers", (XR + 0.15, YM, CH / 2), (0.3, LY, CH), M_MUR)
box("plintheCasiers", (XR - 0.01, YM, 0.06), (0.02, LY, 0.12), M_ALU)
# mur des fenêtres : allège, bandeau haut et trumeaux — de grandes baies rectangulaires
APPUI, LINTEAU, LARG, PASF, NF, Y1 = 0.95, 2.65, 2.9, 4.0, 7, 2.5
box("murAllege", (XL - 0.15, YM, APPUI / 2), (0.3, LY, APPUI), M_BAS)
box("murBandeau", (XL - 0.15, YM, (LINTEAU + CH) / 2), (0.3, LY, CH - LINTEAU), M_MUR)
bords = [Y0] + [v for i in range(NF) for v in (Y1 + i * PASF - LARG / 2, Y1 + i * PASF + LARG / 2)] + [L]
for i in range(0, len(bords), 2):
    a, b = bords[i], bords[i + 1]
    box(f"murTrumeau{i}", (XL - 0.15, (a + b) / 2, (APPUI + LINTEAU) / 2), (0.3, b - a, LINTEAU - APPUI), M_MUR)
box("plintheFenetres", (XL + 0.01, YM, 0.06), (0.02, LY, 0.12), M_ALU)
for i in range(NF):
    y = Y1 + i * PASF
    hz, mz = LINTEAU - APPUI, (APPUI + LINTEAU) / 2
    box(f"appui{i}", (XL + 0.03, y, APPUI + 0.015), (0.42, LARG + 0.06, 0.03), M_BLANC, 0.006)
    for k, yy in enumerate((y - LARG / 2 + 0.025, y - LARG / 6, y + LARG / 6, y + LARG / 2 - 0.025)):
        box(f"montant{i}_{k}", (XL - 0.12, yy, mz), (0.06, 0.05, hz), M_ALU)
    for k, zz in enumerate((APPUI + 0.055, LINTEAU - 0.025, LINTEAU - 0.55)):
        box(f"traverse{i}_{k}", (XL - 0.12, y, zz), (0.06, LARG, 0.045), M_ALU)
    # radiateur à lames sous chaque baie
    box(f"radiateur{i}", (XL + 0.07, y, 0.48), (0.07, 1.6, 0.6), M_RAD, 0.01)
    for k in range(9):
        box(f"lame{i}_{k}", (XL + 0.11, y - 0.72 + k * 0.18, 0.48), (0.02, 0.05, 0.56), M_RAD)

# mur du fond : porte double vitrée, horloge, bloc « sortie »
box("murFondG", (-(CW / 2 + 0.95) / 2, L + 0.15, CH / 2), (CW / 2 - 0.95 + 0.3, 0.3, CH), M_MUR)
box("murFondD", ((CW / 2 + 0.95) / 2, L + 0.15, CH / 2), (CW / 2 - 0.95 + 0.3, 0.3, CH), M_MUR)
box("murFondH", (0, L + 0.15, (2.25 + CH) / 2), (1.9, 0.3, CH - 2.25), M_MUR)
for s in (-1, 1):
    box(f"battant{s}", (s * 0.47, L + 0.06, 1.12), (0.9, 0.05, 2.2), M_PORTE, 0.006)
    box(f"vitreBattant{s}", (s * 0.47, L + 0.03, 1.45), (0.5, 0.02, 1.1), M_VITRE)
    box(f"barre{s}", (s * 0.47, L + 0.0, 1.0), (0.7, 0.04, 0.05), M_ALU, 0.008)
box("cadreFond", (0, L + 0.02, 2.24), (1.98, 0.06, 0.07), M_ALU)
box("sortie", (0, L - 0.02, 2.48), (0.55, 0.04, 0.2), M_SORTIE, 0.006)
ckz = 2.82
cyl("horlogeBord", (1.55, L - 0.03, ckz - 0.6), 0.24, 0.06, M_ALU, "Y", 36)
cyl("horlogeCadran", (1.55, L - 0.065, ckz - 0.6), 0.21, 0.01, flat("cadran", (0.92, 0.91, 0.86), emit=0.25, brut=True), "Y", 36)
# 9 h : petite aiguille vers la gauche du spectateur, grande aiguille vers le haut
box("aiguilleH", (1.55 - 0.06, L - 0.075, ckz - 0.6), (0.13, 0.008, 0.03), M_NOIR)
box("aiguilleM", (1.55, L - 0.075, ckz - 0.6 + 0.085), (0.02, 0.008, 0.18), M_NOIR)

# plafond : dalles lumineuses et chemin de câbles
for i in range(11):
    box(f"dalle{i}", (0.3, Y0 + 1.5 + i * 3.0, CH - 0.012), (0.6, 1.2, 0.03), M_LED)
box("cheminCables", (1.9, YM, CH - 0.09), (0.22, LY, 0.06), M_ALU)
for i in range(12):
    box(f"suspente{i}", (1.9, Y0 + 1 + i * 2.8, CH - 0.03), (0.03, 0.03, 0.08), M_ALU)

# mur des casiers : portes de classe, casiers par travées
PORTES = [5.9, 15.9, 25.9]
for i, y in enumerate(PORTES):
    box(f"porteClasse{i}", (XR - 0.02, y, 1.05), (0.05, 0.95, 2.1), M_PORTE, 0.006)
    box(f"oculus{i}", (XR - 0.05, y + 0.22, 1.5), (0.02, 0.22, 0.75), M_VITRE)
    box(f"poignee{i}", (XR - 0.07, y - 0.34, 1.02), (0.05, 0.13, 0.025), M_ALU, 0.006)
    box(f"plaque{i}", (XR - 0.012, y + 0.72, 1.55), (0.012, 0.22, 0.16), M_BLANC)
    for k, (yy, zz, sy, sz) in enumerate(((y - 0.52, 1.07, 0.07, 2.2), (y + 0.52, 1.07, 0.07, 2.2), (y, 2.165, 1.11, 0.07))):
        box(f"huisserie{i}_{k}", (XR - 0.02, yy, zz), (0.07, sy, sz), M_ALU)
n = 0
for a, b in ((Y0 + 0.5, PORTES[0] - 0.95), (PORTES[0] + 1.15, PORTES[1] - 0.95), (PORTES[1] + 1.15, PORTES[2] - 0.95), (PORTES[2] + 1.15, L - 0.6)):
    y = a
    while y + 0.38 <= b:
        m = M_CAS[n % len(M_CAS)]
        ouvert = (not HUM) and n % 9 == 4                 # côté fantôme, quelques portes restées entrouvertes
        box(f"casier{n}", (XR - 0.25, y + 0.19, 0.975), (0.5, 0.37, 1.85), m, 0.008)
        p = box(f"casierPorte{n}", (0, 0, 0), (0.02, 0.34, 1.78), m, 0.005)
        p.location = (XR - 0.51, y + 0.19, 0.975)
        if ouvert:
            p.location = (XR - 0.62, y + 0.19 + 0.13, 0.975)
            p.rotation_euler = (0, 0, math.radians(48))
            box(f"casierFond{n}", (XR - 0.49, y + 0.19, 0.975), (0.01, 0.33, 1.76), M_NOIR)
        else:
            for k in range(3):
                box(f"casierOuie{n}_{k}", (XR - 0.522, y + 0.19, 1.62 + k * 0.05), (0.006, 0.2, 0.018), M_NOIR)
            box(f"casierPoignee{n}", (XR - 0.53, y + 0.31, 1.0), (0.02, 0.025, 0.1), M_ALU)
        box(f"casierSocle{n}", (XR - 0.24, y + 0.19, 0.025), (0.46, 0.37, 0.05), M_ALU)
        y += 0.38
        n += 1

# panneaux d'affichage sur deux trumeaux, banc, poubelle
for i, y in enumerate((Y1 + PASF / 2, Y1 + PASF * 4.5)):
    box(f"panneau{i}", (XL + 0.015, y, 1.75), (0.03, 0.9, 1.1), M_LIEGE, 0.006)
    box(f"panneauCadre{i}", (XL + 0.01, y, 1.75), (0.02, 0.96, 1.16), M_ALU)
    if HUM:                                               # côté fantôme, le panneau est vide
        for k in range(7):
            box(f"affiche{i}_{k}", (XL + 0.034, y - 0.3 + (k % 3) * 0.3 + random.uniform(-0.03, 0.03), 1.42 + (k // 3) * 0.36 + random.uniform(-0.03, 0.03)),
                (0.004, random.uniform(0.16, 0.24), random.uniform(0.2, 0.3)), PAPIERS[k % 4])
BY = 9.3
box("bancAssise", (XL + 0.75, BY, 0.44), (0.42, 1.7, 0.05), M_BANC, 0.01)
for s in (-0.7, 0.7):
    box(f"bancPied{s}", (XL + 0.75, BY + s, 0.21), (0.36, 0.05, 0.42), M_ALU)
cyl("poubelle", (XL + 0.6, 12.2, 0.3), 0.19, 0.6, M_ALU, "Z", 20)


def sac(nom, x, y, m, rz=0.0, z=0.0):
    a = box(nom, (0, 0, 0.21), (0.2, 0.32, 0.42), m, 0.05)
    b = box(nom + "Poche", (-0.11, 0, 0.14), (0.05, 0.22, 0.2), m, 0.02)
    for o in (a, b):
        o.location = Vector((x, y, z)) + Vector(o.location)
    a.rotation_euler = b.rotation_euler = (0, 0, rz)


sac("sacBanc", XL + 0.75, BY - 0.45, M_SAC1, 0.3, 0.465)
sac("sacCasier", XR - 0.72, 3.4, M_SAC2, 0.15)
sac("sacCasier2", XR - 0.75, 19.6, M_SAC3, -0.2)
for k in range(3):
    c = box(f"cahier{k}", (0, 0, 0), (0.21, 0.29, 0.018), M_CAHIER if k != 1 else (PAPIERS[0] if HUM else M_CAHIER))
    c.location = (XL + 0.75, BY + 0.35, 0.474 + k * 0.019)
    c.rotation_euler = (0, 0, 0.25 * k - 0.2)

# ------------------------------------------------------------------ lumière
def sun(direction, color, strength, angle):
    d = bpy.data.lights.new("soleil", "SUN")
    d.energy, d.color, d.angle = strength, color, math.radians(angle)
    o = bpy.data.objects.new("soleil", d)
    col.objects.link(o)
    o.rotation_euler = Vector(direction).normalized().to_track_quat("-Z", "Y").to_euler()
    return o


world = bpy.data.worlds.new("monde")
world.use_nodes = True
sc.world = world
bg = world.node_tree.nodes["Background"]
sky_m = bpy.data.materials.new("ciel")
sky_m.use_nodes = True
sky_m.node_tree.nodes.clear()
em = sky_m.node_tree.nodes.new("ShaderNodeEmission")
outn = sky_m.node_tree.nodes.new("ShaderNodeOutputMaterial")
sky_m.node_tree.links.new(em.outputs[0], outn.inputs["Surface"])
if HUM:
    sun((1.0, 0.5, -0.55), (1.0, 0.88, 0.7), 8.0, 1.2)
    bg.inputs["Color"].default_value = (0.9, 0.9, 0.86, 1)
    bg.inputs["Strength"].default_value = 0.6
    em.inputs["Color"].default_value = (0.92, 0.93, 0.9, 1)
    em.inputs["Strength"].default_value = 5.0
else:
    sun((1.0, 0.5, -0.62), (0.62, 0.74, 1.0), 4.5, 2.0)
    bg.inputs["Color"].default_value = (0.12, 0.16, 0.24, 1)
    bg.inputs["Strength"].default_value = 0.25
    em.inputs["Color"].default_value = (0.5, 0.6, 0.78, 1)
    em.inputs["Strength"].default_value = 1.6
sky = box("cielPlan", (XL - 6, YM, 4), (0.1, LY + 30, 30), sky_m)
sky.visible_shadow = False

vol = box("brume", (0, YM, CH / 2), (CW - 0.02, LY - 0.02, CH - 0.02), None)
vm = bpy.data.materials.new("brume")
vm.use_nodes = True
vm.node_tree.nodes.clear()
vs = vm.node_tree.nodes.new("ShaderNodeVolumeScatter")
vs.inputs["Density"].default_value = 0.008 if HUM else 0.02
vs.inputs["Anisotropy"].default_value = 0.5
vo = vm.node_tree.nodes.new("ShaderNodeOutputMaterial")
vm.node_tree.links.new(vs.outputs[0], vo.inputs["Volume"])
vol.data.materials.append(vm)

# ------------------------------------------------------------------ caméra
cd = bpy.data.cameras.new("cam")
cd.lens, cd.sensor_width = 24, 36
cam = bpy.data.objects.new("cam", cd)
col.objects.link(cam)
cam.location = (0.35, -2.2, 1.4)
cam.rotation_euler = (Vector((-0.1, 16.0, 1.45)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam

# ------------------------------------------------------------------ rendu
sc.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "METAL"
prefs.get_devices()
for d in prefs.devices:
    d.use = True
sc.cycles.device = "GPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.sample_clamp_indirect = 8.0
sc.cycles.volume_bounces = 1
sc.render.resolution_x, sc.render.resolution_y = W, Hh
sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "Standard"
sc.view_settings.exposure = -1.45 if HUM else 1.0
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("RENDU", OUT)
if os.environ.get("PEINT", "1") != "0":
    sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1])))
    from peint import peindre
    im = bpy.data.images.load(OUT)
    w, h = im.size
    a = np.empty(w * h * 4, dtype=np.float32)
    im.pixels.foreach_get(a)
    a = a.reshape(h, w, 4)
    a[:, :, :3] = peindre(a[:, :, :3], niveaux=9)
    im.pixels.foreach_set(a.ravel())
    im.save()
    print("PEINT", OUT)
