"""La bibliothèque — derrière la seconde porte du mur droit du couloir (y = 18,2). Une géométrie, deux mondes (Cycles).
Le défi d'Inès s'y joue (proposition) : la fiche de prêt de son livre. Ouverte de 11 h à 14 h dans la boucle.
Usage : Blender -b -P bibliotheque.py -- out.png <fantome|humain> W H SAMPLES
Export jeu : SCENE=bibliotheque.py Blender -b -P export_glb.py -- web/bibliotheque_humain.glb humain 4096 0 96
"""
import os

_ICI = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_ICI, "couloir.py")).read().split("# dimensions")[0], "couloir.py", "exec"))
random.seed(23)

# ------------------------------------------------------------------ raccord avec le couloir
XR_COULOIR, WT_COULOIR = 2.6, 0.7
PORTE_Y = 18.2
X0 = XR_COULOIR + WT_COULOIR
X1 = X0 + 9.8
Y0, Y1 = 12.6, 24.8
H = 5.4
E = 0.6
XC, YC = (X0 + X1) / 2, (Y0 + Y1) / 2

M_LAMPE = mat("abatJour", (0.05, 0.3, 0.14), 0.3, emit=(0.2, 0.9, 0.45), emit_s=0.4)
M_AMPOULE = mat("ampoule", (1.0, 0.8, 0.5), 0.3, emit=(1.0, 0.72, 0.38), emit_s=4.0 if not HUM else 1.5)
M_BRULE = mat("bois brûlé", (0.02, 0.018, 0.016), 0.9, bump=0.5, bump_scale=30, var=0.3)
M_TAPIS = mat("tapis", (0.32, 0.06, 0.05) if HUM else (0.1, 0.05, 0.05), 0.95, bump=0.25, bump_scale=200, var=0.25)
LIVRES = M_CUIR + ([M_PAPER[1], M_PAPER[2], M_PAPER[3]] if HUM else [])

# ------------------------------------------------------------------ sol, plafond, poutres
box("sol", (XC - 0.05, YC, -0.1), (X1 - X0 + 0.1, Y1 - Y0 + 2 * E, 0.2), M_FLOOR, 0)
box("plafond", (XC, YC, H + 0.1), (X1 - X0 + 2 * E, Y1 - Y0 + 2 * E, 0.2), M_CEIL, 0)
for i in range(5):
    box(f"poutre{i}", (X0 + 1.0 + i * 1.95, YC, H - 0.18), (0.26, Y1 - Y0, 0.36), M_WOOD, 0.02)

# ------------------------------------------------------------------ murs
def percer(obj, coupe):
    b = obj.modifiers.new("baie", "BOOLEAN")
    b.object = coupe
    b.solver = "EXACT"
    with bpy.context.temp_override(object=obj, active_object=obj):
        bpy.ops.object.modifier_apply(modifier="baie")
    bpy.data.objects.remove(coupe, do_unlink=True)


peau = box("murOuest", (X0 + 0.06, YC, H / 2), (0.12, Y1 - Y0, H), M_PLASTER, 0)
percer(peau, prism("baie", [(u + PORTE_Y, z) for u, z in arch_pts(1.25, -0.1, 2.05)], "YZ", X0 - 0.2, 0.6, None))
ring("cadreBiblio", [(u + PORTE_Y, z) for u, z in arch_pts(1.5, -0.05, 2.05)], "YZ", X0 + 0.12, 0.1, 0.14, M_WOOD)
box("murNord", (XC, Y1 + E / 2, H / 2), (X1 - X0 + 2 * E, E, H), M_PLASTER, 0)
box("murSud", (XC, Y0 - E / 2, H / 2), (X1 - X0 + 2 * E, E, H), M_PLASTER, 0)
# est : trois hautes ogives entre les rayonnages
WIN_W, SILL, SPRING = 1.4, 1.2, 3.4
WIN_Y = [Y0 + 2.4, YC, Y1 - 2.4]
murE = box("murEst", (X1 + E / 2, YC, H / 2), (E, Y1 - Y0 + 2 * E, H), M_STONE, 0)
for y in WIN_Y:
    percer(murE, prism("baie", [(u + y, z) for u, z in arch_pts(WIN_W, SILL, SPRING)], "YZ", X1 - 0.2, E + 0.4, None))
fm = M_WOOD if HUM else M_IRON
for y in WIN_Y:
    ring("dormant", [(u + y, z) for u, z in arch_pts(WIN_W, SILL, SPRING)], "YZ", X1 + E * 0.4, 0.09, 0.09, fm)
    box("meneau", (X1 + E * 0.45, y, (SILL + SPRING + 1.2) / 2), (0.06, 0.06, SPRING + 1.2 - SILL), fm, 0.005)
    for z in (2.2, SPRING):
        box("traverse", (X1 + E * 0.45, y, z), (0.05, WIN_W, 0.05), fm, 0.005)
    box("appui", (X1 - 0.08, y, SILL - 0.05), (0.24, WIN_W + 0.3, 0.1), M_STONE, 0.015)
box("plintheN", (XC, Y1 - 0.03, 0.11), (X1 - X0, 0.06, 0.22), M_WOOD, 0.01)

# ------------------------------------------------------------------ rayonnages : une caisse par travée, des livres debout
HB, NIV = 3.0, 6                                     # hauteur des rayonnages, nombre de tablettes
def rayonnage(cx, cy, larg, axe, brule=False):
    """Travée de bibliothèque contre un mur. axe 'X' : façade vers -y ou +y le long de x ; 'Y' : le long de y."""
    bois = M_BRULE if brule else M_WOOD
    prof = 0.38
    if axe == "X":
        box("rayonFond", (cx, cy, HB / 2), (larg, 0.04, HB), bois, 0)
        for sx in (-1, 1):
            box("rayonMontant", (cx + sx * larg / 2, cy, HB / 2), (0.05, prof, HB), bois, 0.004)
        box("rayonCorniche", (cx, cy, HB + 0.06), (larg + 0.12, prof + 0.1, 0.12), bois, 0.01)
    else:
        box("rayonFond", (cx, cy, HB / 2), (0.04, larg, HB), bois, 0)
        for sy in (-1, 1):
            box("rayonMontant", (cx, cy + sy * larg / 2, HB / 2), (prof, 0.05, HB), bois, 0.004)
        box("rayonCorniche", (cx, cy, HB + 0.06), (prof + 0.1, larg + 0.12, 0.12), bois, 0.01)
    for k in range(NIV):
        z = 0.12 + k * (HB - 0.2) / NIV
        if axe == "X":
            box("tablette", (cx, cy, z), (larg, prof, 0.025), bois, 0)
        else:
            box("tablette", (cx, cy, z), (prof, larg, 0.025), bois, 0)
        u = -larg / 2 + 0.04
        while u < larg / 2 - 0.08:
            w = random.uniform(0.035, 0.07)
            h = random.uniform(0.22, 0.34) if k else random.uniform(0.3, 0.4)
            if brule and random.random() < 0.35:     # des trous noirs dans les rayonnages
                u += random.uniform(0.15, 0.4)
                continue
            m = random.choice(LIVRES)
            if axe == "X":
                b = box("livre", (cx + u + w / 2, cy, z + 0.013 + h / 2), (w, 0.24, h), m, 0)
            else:
                b = box("livre", (cx, cy + u + w / 2, z + 0.013 + h / 2), (0.24, w, h), m, 0)
            b.rotation_euler = (0, random.uniform(-0.03, 0.03), 0) if axe == "X" else (random.uniform(-0.03, 0.03), 0, 0)
            u += w + 0.003
            if random.random() < 0.05:
                u += random.uniform(0.06, 0.18)


for i in range(4):                                   # mur nord
    rayonnage(X0 + 1.4 + i * 2.35, Y1 - 0.22, 2.2, "X", brule=(not HUM and i == 2))
for i in range(4):                                   # mur sud
    if i == 0:
        continue                                     # près de la porte : le bureau de la bibliothécaire
    rayonnage(X0 + 1.4 + i * 2.35, Y0 + 0.22, 2.2, "X", brule=(not HUM and i == 1))
for y in ((WIN_Y[0] + WIN_Y[1]) / 2, (WIN_Y[1] + WIN_Y[2]) / 2):   # mur est, entre les fenêtres
    rayonnage(X1 - 0.22, y, 2.0, "Y", brule=False)

# échelle roulante contre le mur nord
EX = X0 + 4.9
for sx in (-0.22, 0.22):
    m = box("echelleMontant", (EX + sx, Y1 - 0.75, 1.55), (0.05, 0.05, 3.2), M_WOOD, 0.004)
    m.rotation_euler = (math.radians(-11), 0, 0)
for k in range(10):
    z = 0.3 + k * 0.3
    box("echelleBarreau", (EX, Y1 - 0.75 + (z - 1.55) * math.tan(math.radians(11)), z), (0.44, 0.04, 0.03), M_WOOD, 0)

# ------------------------------------------------------------------ tables de lecture et lampes vertes
TABLES = [(XC + 0.2, YC - 2.0), (XC + 0.2, YC + 2.0)]
for tx, ty in TABLES:
    box("tablePlateau", (tx, ty, 0.78), (3.2, 1.2, 0.06), M_WOOD, 0.012)
    for sx in (-1.45, 1.45):
        for sy in (-0.48, 0.48):
            box("tablePied", (tx + sx, ty + sy, 0.38), (0.08, 0.08, 0.76), M_WOOD, 0.006)
    for k, sx in enumerate((-1.0, 0.0, 1.0)):
        for sy in (-1, 1):
            cx, cy = tx + sx, ty + sy * 0.95
            if not HUM and k == 2 and sy == 1:       # une chaise renversée chez les fantômes
                c = box("chaiseAssise", (cx, cy + 0.3, 0.2), (0.42, 0.42, 0.04), M_WOOD, 0.008)
                c.rotation_euler = (1.4, 0, 0.3)
                continue
            box("chaiseAssise", (cx, cy, 0.46), (0.42, 0.42, 0.04), M_WOOD, 0.008)
            box("chaiseDossier", (cx, cy + sy * 0.2, 0.82), (0.4, 0.03, 0.62), M_WOOD, 0.008)
            for dx in (-0.18, 0.18):
                for dy in (-0.18, 0.18):
                    box("chaisePied", (cx + dx, cy + dy, 0.22), (0.035, 0.035, 0.44), M_WOOD, 0.004)
    for sx in (-0.8, 0.8):                           # lampes de banquier
        cyl("lampePied", (tx + sx, ty, 0.82), 0.07, 0.02, M_BRASS, seg=16)
        cyl("lampeTige", (tx + sx, ty, 0.98), 0.012, 0.3, M_BRASS, seg=8)
        a = box("lampeAbat", (tx + sx, ty, 1.15), (0.36, 0.14, 0.08), M_LAMPE, 0.03)
        box("lampeAmpoule", (tx + sx, ty, 1.1), (0.26, 0.06, 0.02), M_AMPOULE, 0)
        ld = bpy.data.lights.new("lampeL", "POINT")
        ld.energy = 22 if not HUM else 8
        ld.color = (1.0, 0.75, 0.45)
        ld.shadow_soft_size = 0.08
        lo = bpy.data.objects.new("lampeL", ld)
        col.objects.link(lo)
        lo.location = (tx + sx, ty, 1.05)
    # livres ouverts et piles sur les tables
    ecole("livres", tx - 0.4, ty + 0.25, 0.81, random.uniform(-30, 30))
    ecole("livres", tx + 1.2, ty - 0.3, 0.81, random.uniform(60, 120))
box("tapis", (XC + 0.2, YC, 0.006), (5.0, 7.0, 0.012), M_TAPIS, 0)

# ------------------------------------------------------------------ le bureau de la bibliothécaire et le registre des prêts
DX, DY = X0 + 1.5, Y0 + 1.3
box("comptoir", (DX, DY, 0.55), (2.2, 0.7, 1.1), M_WOOD, 0.015)
box("comptoirPlateau", (DX, DY, 1.12), (2.36, 0.84, 0.05), M_WOOD, 0.012)
# le registre est un indice : il garde sa couleur chez les fantômes, pour rester repérable
box("registre", (DX + 0.3, DY + 0.05, 1.16), (0.42, 0.3, 0.03), mat("cuirRegistre", (0.45, 0.07, 0.05), 0.5, bump=0.15, bump_scale=60, sat=0.85, feu=0.15), 0.006)
box("registrePages", (DX + 0.3, DY + 0.05, 1.18), (0.4, 0.28, 0.01), M_PAGE, 0)
box("tiroirFiches", (DX - 0.6, DY + 0.05, 1.22), (0.4, 0.5, 0.16), M_WOOD, 0.008)
cyl("tampon", (DX - 0.1, DY + 0.15, 1.17), 0.03, 0.06, M_DARK, seg=12)
cyl("sonnette", (DX + 0.5, DY - 0.25, 1.16), 0.04, 0.03, M_BRASS, seg=16)

ecole("corbeille", DX + 1.45, DY - 0.1)
if HUM:
    ecole("lampe", DX + 0.88, DY + 0.12, 1.147)
for y in WIN_Y:                                          # radiateurs sous les ogives (pack « École de quartier »)
    ecole("radiateur", X1 - 0.13, y, 0.02, -90)

# globe terrestre sur pied, près des fenêtres
GX, GY = X1 - 1.3, Y0 + 1.1
cyl("globePied", (GX, GY, 0.45), 0.03, 0.9, M_WOOD, seg=10)
cyl("globeBase", (GX, GY, 0.03), 0.22, 0.06, M_WOOD, seg=16)
sphere("globe", (GX, GY, 1.05), 0.24, mat("globeCarte", (0.55, 0.45, 0.25), 0.4, bump=0.1, bump_scale=8, var=0.45), seg=24)

if HUM:
    for k in range(3):
        cyl("pot", (X1 - 0.5, WIN_Y[k], SILL + 0.12), 0.1, 0.22, M_LOCK[k % len(M_LOCK)], seg=12)
        sphere("plante", (X1 - 0.5, WIN_Y[k], SILL + 0.35), 0.16, mat("plante", (0.1, 0.24, 0.08), 0.7, bump=0.3, bump_scale=60), (1, 1, 1.2), 10)
else:
    # livres tombés, pages au sol, bougies
    for k in range(26):
        x, y = random.uniform(X0 + 1, X1 - 1), random.uniform(Y0 + 0.8, Y1 - 0.8)
        b = box("livreTombe", (x, y, 0.025), (0.2, 0.28, 0.045), random.choice(M_CUIR), 0.004)
        b.rotation_euler = (0, random.uniform(-0.2, 0.2), random.uniform(0, math.pi))
    for k in range(18):
        p = box("pageSol", (random.uniform(X0 + 1, X1 - 1), random.uniform(Y0 + 1, Y1 - 1), 0.004), (0.21, 0.29, 0.002), M_PAGE, 0)
        p.rotation_euler = (0, 0, random.uniform(0, math.pi))
    chandelier(DX + 0.75, DY + 0.1, 1.145)
    for tx, ty in TABLES:
        bougie_allumee(tx, ty, 0.81, 14, 0.12)

# ------------------------------------------------------------------ cendres (monde fantôme) : au sol, sur les tables et le comptoir
amas(6.2, 17.4, 0.95)
amas(11.2, 22.4, 1.05)
amas(11.8, 15.0, 0.75)
cendres_piece(X0, X1, Y0, Y1, 8, dessus=[(TABLES[0][0] - 1.2, TABLES[0][1] + 0.3, 0.81), (TABLES[1][0] + 1.1, TABLES[1][1] - 0.35, 0.81), (DX - 0.35, DY + 0.1, 1.147)])

# ------------------------------------------------------------------ lumière : le jour entre par les ogives est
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
d = bpy.data.lights.new("soleil", "SUN")
so = bpy.data.objects.new("soleil", d)
col.objects.link(so)
if HUM:
    direction, d.color, d.energy, d.angle = (-1.0, 0.4, -0.6), (1.0, 0.78, 0.52), 8.5, math.radians(1.2)
    bg.inputs["Color"].default_value = (1.0, 0.85, 0.65, 1)
    bg.inputs["Strength"].default_value = 0.5
    em.inputs["Color"].default_value = (1.0, 0.88, 0.68, 1)
    em.inputs["Strength"].default_value = 8.0
else:
    direction, d.color, d.energy, d.angle = (-1.0, 0.3, -0.7), (0.5, 0.66, 1.0), 5.0, math.radians(1.5)
    bg.inputs["Color"].default_value = (0.09, 0.14, 0.24, 1)
    bg.inputs["Strength"].default_value = 0.1
    em.inputs["Color"].default_value = (0.4, 0.52, 0.76, 1)
    em.inputs["Strength"].default_value = 2.0
so.rotation_euler = Vector(direction).normalized().to_track_quat("-Z", "Y").to_euler()
sky = box("cielPlan", (X1 + 7, YC, 4), (0.1, Y1 - Y0 + 30, 30), sky_m, 0)
sky.visible_shadow = False
cutter = None

vol = box("brume", (XC, YC, H / 2), (X1 - X0 - 0.02, Y1 - Y0 - 0.02, H - 0.02), None, 0)
vm = bpy.data.materials.new("brume")
vm.use_nodes = True
vm.node_tree.nodes.clear()
vs = vm.node_tree.nodes.new("ShaderNodeVolumeScatter")
vs.inputs["Density"].default_value = 0.02 if HUM else 0.03
vs.inputs["Anisotropy"].default_value = 0.55
vs.inputs["Color"].default_value = (1, 0.96, 0.9, 1) if HUM else (0.8, 0.88, 1.0, 1)
vo = vm.node_tree.nodes.new("ShaderNodeOutputMaterial")
vm.node_tree.links.new(vs.outputs[0], vo.inputs["Volume"])
vol.data.materials.append(vm)

# ------------------------------------------------------------------ caméra d'aperçu : depuis la porte, vers les fenêtres
cd = bpy.data.cameras.new("cam")
cd.lens = 20
cd.sensor_width = 36
cam = bpy.data.objects.new("cam", cd)
col.objects.link(cam)
cam.location = (X0 + 0.6, PORTE_Y - 1.5, 1.7)
cam.rotation_euler = (Vector((X1, YC + 2.5, 1.9)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam

sc.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "METAL"
prefs.get_devices()
for dv in prefs.devices:
    dv.use = True
sc.cycles.device = "GPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8
sc.cycles.sample_clamp_indirect = 8.0
sc.cycles.volume_bounces = 1
sc.render.resolution_x, sc.render.resolution_y = W, Hh
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = -0.7 if HUM else 0.9
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("RENDU", OUT)
