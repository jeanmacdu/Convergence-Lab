"""La salle de classe — derrière la première porte du mur droit du couloir. Une géométrie, deux mondes (Cycles).
Mêmes matières et mêmes outils que couloir.py, pour que les deux pièces se raccordent.
Usage : Blender -b -P salle_classe.py -- out.png <fantome|humain> W H SAMPLES
Export jeu : SCENE=salle_classe.py Blender -b -P export_glb.py -- web/salle_classe_humain.glb humain 2048 0 96
"""
import os

_ICI = os.path.dirname(os.path.abspath(__file__))
# matières, outils de géométrie et lecture des arguments : repris tels quels du couloir
exec(compile(open(os.path.join(_ICI, "couloir.py")).read().split("# dimensions")[0], "couloir.py", "exec"))

# ------------------------------------------------------------------ raccord avec le couloir (repère Blender, en mètres)
XR_COULOIR, WT_COULOIR = 2.6, 0.7       # mur droit du couloir et son épaisseur
PORTE_Y = 7.5                           # axe de la porte de classe
X0 = XR_COULOIR + WT_COULOIR            # face intérieure du mur côté couloir
P = 7.6                                 # profondeur de la salle (vers +X)
X1 = X0 + P                             # mur du tableau
Y0, Y1 = 3.6, 11.4                      # murs latéraux : 7,8 m de large
H = 4.2                                 # hauteur sous plafond
E = 0.6                                 # épaisseur des murs extérieurs
XC, YC = (X0 + X1) / 2, (Y0 + Y1) / 2

M_ARDOISE = mat("ardoise", (0.035, 0.075, 0.05) if HUM else (0.012, 0.014, 0.016), 0.75, bump=0.06, bump_scale=140, var=0.25)
M_CRAIE = mat("craie", (0.92, 0.9, 0.84), 0.9)
M_FEUTRE = mat("feutre", (0.12, 0.1, 0.08), 0.95)

# ------------------------------------------------------------------ sol, plafond, poutres
box("sol", (XC - 0.05, YC, -0.1), (P + 0.1, Y1 - Y0 + 2 * E, 0.2), M_FLOOR, 0)
box("plafond", (XC, YC, H + 0.1), (P + 2 * E, Y1 - Y0 + 2 * E, 0.2), M_CEIL, 0)
for i in range(4):
    box(f"poutre{i}", (X0 + 1.0 + i * 1.9, YC, H - 0.16), (0.24, Y1 - Y0, 0.32), M_WOOD, 0.02)
for y in (Y0 + 0.14, Y1 - 0.14):
    box("sabliere", (XC, y, H - 0.2), (P, 0.28, 0.4), M_WOOD, 0.02)

# ------------------------------------------------------------------ murs
# côté couloir : fine peau (le gros mur appartient au couloir), percée à l'endroit de la porte
peau = box("murOuest", (X0 + 0.06, YC, H / 2), (0.12, Y1 - Y0, H), M_PLASTER, 0)
baie = prism("baie", [(u + PORTE_Y, z) for u, z in arch_pts(1.25, -0.1, 2.05)], "YZ", X0 - 0.2, 0.6, None)
bb = peau.modifiers.new("baie", "BOOLEAN")
bb.object = baie
bb.solver = "EXACT"
with bpy.context.temp_override(object=peau, active_object=peau):
    bpy.ops.object.modifier_apply(modifier="baie")
bpy.data.objects.remove(baie, do_unlink=True)
ring("cadreClasse", [(u + PORTE_Y, z) for u, z in arch_pts(1.5, -0.05, 2.05)], "YZ", X0 + 0.12, 0.1, 0.14, M_WOOD)

box("murEst", (X1 + E / 2, YC, H / 2), (E, Y1 - Y0 + 2 * E, H), M_PLASTER, 0)
box("murSud", (XC, Y0 - E / 2, H / 2), (P + 2 * E, E, H), M_PLASTER, 0)

# mur nord : trois ogives, la lumière du jour entre par là
WIN_W, SILL, SPRING = 1.5, 1.0, 2.45
WIN_X = [X0 + 1.7, XC, X1 - 1.7]
murN = box("murNord", (XC, Y1 + E / 2, H / 2), (P + 2 * E, E, H), M_STONE, 0)
cut_pts = arch_pts(WIN_W, SILL, SPRING)
cutters = [prism("cut", [(u + x, z) for u, z in cut_pts], "XZ", Y1 - 0.2, E + 0.4, None) for x in WIN_X]
with bpy.context.temp_override(active_object=cutters[0], selected_editable_objects=cutters):
    bpy.ops.object.join()
cutter = cutters[0]
cutter.hide_render = True
cutter.display_type = "WIRE"
for o in (murN, box("enduitNord", (XC, Y1 - 0.01, H / 2), (P, 0.02, H), M_PLASTER, 0)):
    b = o.modifiers.new("bool", "BOOLEAN")
    b.object = cutter
    b.solver = "EXACT"
fm = M_WOOD if HUM else M_IRON
for x in WIN_X:
    ring("dormant", [(u + x, z) for u, z in cut_pts], "XZ", Y1 + E * 0.45, 0.09, 0.09, fm)
    box("meneau", (x, Y1 + E * 0.5, (SILL + SPRING + 1.1) / 2), (0.06, 0.06, SPRING + 1.1 - SILL), fm, 0.005)
    for z in (SPRING, 1.75):
        box("traverse", (x, Y1 + E * 0.5, z), (WIN_W, 0.05, 0.05), fm, 0.005)
    if not HUM:
        for k in range(1, 6):
            box("plomb", (x, Y1 + E * 0.5, SILL + k * 0.26), (WIN_W, 0.015, 0.015), M_IRON, 0)
    box("appui", (x, Y1 - 0.06, SILL - 0.04), (WIN_W + 0.3, 0.22, 0.08), M_STONE, 0.015)

# lambris à hauteur d'appui sur les trois murs pleins, plinthes et cimaise
for nom, c, s in (("lambrisS", (XC, Y0 + 0.03, 0.6), (P, 0.06, 1.2)),
                  ("lambrisE", (X1 - 0.03, YC, 0.6), (0.06, Y1 - Y0, 1.2))):
    box(nom, c, s, M_WOOD, 0.01)
for y0, y1 in ((Y0, PORTE_Y - 0.8), (PORTE_Y + 0.8, Y1)):
    box("lambrisO", (X0 + 0.15, (y0 + y1) / 2, 0.6), (0.06, y1 - y0, 1.2), M_WOOD, 0.01)
for nom, c, s in (("cimaiseS", (XC, Y0 + 0.05, 1.23), (P, 0.1, 0.06)),
                  ("cimaiseE", (X1 - 0.05, YC, 1.23), (0.1, Y1 - Y0, 0.06)),
                  ("plintheN", (XC, Y1 - 0.03, 0.11), (P, 0.06, 0.22))):
    box(nom, c, s, M_WOOD, 0.01)

# ------------------------------------------------------------------ le tableau noir, l'estrade, le bureau du maître
TZ0, TZ1 = 1.0, 2.35
box("tableauCadre", (X1 - 0.04, YC, (TZ0 + TZ1) / 2), (0.06, 3.9, TZ1 - TZ0 + 0.14), M_WOOD, 0.012)
box("tableauArdoise", (X1 - 0.075, YC, (TZ0 + TZ1) / 2), (0.01, 3.75, TZ1 - TZ0), M_ARDOISE, 0)
box("tableauAuget", (X1 - 0.12, YC, TZ0 - 0.04), (0.12, 3.8, 0.03), M_WOOD, 0.006)
for i, dy in enumerate((-1.2, -1.05, 0.4, 1.3)):
    c = cyl("craie", (X1 - 0.12, YC + dy, TZ0 - 0.015), 0.006, 0.07, M_CRAIE, "Y", 8)
    c.rotation_euler = (math.pi / 2, 0, random.uniform(-0.4, 0.4))
box("brosse", (X1 - 0.12, YC - 0.5, TZ0 - 0.005), (0.05, 0.14, 0.035), M_WOOD, 0.006)
box("brosseFeutre", (X1 - 0.12, YC - 0.5, TZ0 - 0.03), (0.05, 0.14, 0.012), M_FEUTRE, 0)

# horloge au-dessus du tableau : cadran sans aiguilles, le jeu les anime (boucle 9 h – 16 h)
HZ = 3.25
cyl("horlogeBord", (X1 - 0.06, YC, HZ), 0.32, 0.1, M_BRASS, "X", 48)
cyl("horlogeCadran", (X1 - 0.115, YC, HZ), 0.28, 0.01, M_FACE, "X", 48)
for h in range(12):                      # index des heures
    a = math.radians(h * 30)
    box("horlogeIndex", (X1 - 0.122, YC + 0.24 * math.sin(a), HZ + 0.24 * math.cos(a)), (0.004, 0.012, 0.04 if h % 3 else 0.06), M_DARK, 0)

# estrade et bureau
EX0 = X1 - 2.1
box("estrade", ((EX0 + X1) / 2, YC, 0.09), (X1 - EX0, 5.6, 0.18), M_WOOD, 0.01)
box("estradeNez", (EX0 + 0.02, YC, 0.09), (0.04, 5.62, 0.18), M_DARK, 0.004)
BX, BY, BZ = EX0 + 0.75, YC + 0.9, 0.18
box("bureauPlateau", (BX, BY, BZ + 0.76), (0.85, 1.6, 0.05), M_WOOD, 0.01)
box("bureauCaisson", (BX + 0.05, BY - 0.5, BZ + 0.37), (0.7, 0.5, 0.72), M_WOOD, 0.01)
box("bureauCaisson", (BX + 0.05, BY + 0.5, BZ + 0.37), (0.7, 0.5, 0.72), M_WOOD, 0.01)
box("bureauFond", (BX + 0.38, BY, BZ + 0.45), (0.03, 0.5, 0.55), M_WOOD, 0.006)
for dy in (-0.5, 0.5):
    for k in range(3):
        box("tiroir", (BX - 0.31, BY + dy, BZ + 0.15 + k * 0.22), (0.02, 0.44, 0.18), M_WOOD, 0.006)
        cyl("tiroirBouton", (BX - 0.33, BY + dy, BZ + 0.15 + k * 0.22), 0.012, 0.02, M_BRASS, "X", 12)
# chaise du maître, tournée vers la classe
box("chaiseAssise", (BX + 0.7, BY, BZ + 0.46), (0.42, 0.42, 0.04), M_WOOD, 0.008)
box("chaiseDossier", (BX + 0.9, BY, BZ + 0.82), (0.03, 0.4, 0.62), M_WOOD, 0.008)
for dx in (-0.18, 0.18):
    for dy in (-0.18, 0.18):
        box("chaisePied", (BX + 0.7 + dx, BY + dy, BZ + 0.22), (0.035, 0.035, 0.44), M_WOOD, 0.004)

# ------------------------------------------------------------------ pupitres doubles et bancs, face au tableau
ROWS = [X0 + 1.55, X0 + 2.85, X0 + 4.15]
COLS = [Y0 + 1.4, Y0 + 2.65, Y1 - 2.65, Y1 - 1.4]    # allée centrale dans l'axe de la porte
DW = 1.1


def pupitre(x, y, rz):
    e = bpy.data.objects.new("pupitre", None)
    col.objects.link(e)
    e.location = (x, y, 0)
    e.rotation_euler = (0, 0, rz)
    parts = [box("pupPlateau", (0, 0, 0.76), (0.5, DW, 0.035), M_WOOD, 0.008),
             box("pupCaisse", (-0.02, 0, 0.64), (0.44, DW - 0.08, 0.18), M_WOOD, 0.008),
             box("pupRainure", (-0.22, 0, 0.785), (0.06, DW, 0.012), M_WOOD, 0.004)]
    parts[0].rotation_euler = (0, 0.14, 0)
    for dx in (-0.2, 0.2):
        for dy in (-DW / 2 + 0.05, DW / 2 - 0.05):
            parts.append(box("pupPied", (dx, dy, 0.28), (0.04, 0.04, 0.56), M_IRON, 0.004))
    parts.append(box("pupBarre", (0, 0, 0.12), (0.03, DW - 0.1, 0.03), M_IRON, 0.004))
    # banc solidaire, côté élève
    parts.append(box("bancPlanche", (-0.52, 0, 0.43), (0.3, DW, 0.04), M_WOOD, 0.008))
    for dy in (-DW / 2 + 0.06, DW / 2 - 0.06):
        parts.append(box("bancPied", (-0.52, dy, 0.21), (0.26, 0.04, 0.42), M_IRON, 0.004))
    for p in parts:
        p.parent = e
    return e


for i, x in enumerate(ROWS):
    for j, y in enumerate(COLS):
        pupitre(x, y, random.uniform(-0.035, 0.035))

# ------------------------------------------------------------------ meubles et objets (deux mondes)
# armoire et étagère contre le mur sud
box("armoire", (X0 + 1.0, Y0 + 0.32, 1.1), (1.3, 0.56, 2.2), M_WOOD, 0.012)
box("armoirePorte", (X0 + 0.68, Y0 + 0.61, 1.1), (0.6, 0.02, 2.0), M_WOOD, 0.006)
box("armoirePorte", (X0 + 1.32, Y0 + 0.61, 1.1), (0.6, 0.02, 2.0), M_WOOD, 0.006)
for x in (X0 + 0.96, X0 + 1.04):
    cyl("armoireBouton", (x, Y0 + 0.63, 1.1), 0.014, 0.02, M_BRASS, "Y", 12)
EY = Y0 + 0.2
for k in range(4):
    box("etagere", (X0 + 3.6, EY, 0.4 + k * 0.45), (2.2, 0.32, 0.03), M_WOOD, 0.006)
for x in (X0 + 2.5, X0 + 4.7):
    box("etagereMontant", (x, EY, 0.95), (0.03, 0.32, 1.9), M_WOOD, 0.006)


def rangee(x0, x1, z, mats):
    """Livres debout sur une étagère."""
    x = x0
    while x < x1:
        w = random.uniform(0.03, 0.06)
        h = random.uniform(0.2, 0.3)
        b = box("livre", (x + w / 2, EY, z + h / 2), (w, 0.2, h), random.choice(mats), 0.003)
        b.rotation_euler = (0, random.uniform(-0.04, 0.04), 0)
        x += w + 0.004
        if random.random() < 0.08:
            x += random.uniform(0.08, 0.2)


for k in range(4):
    rangee(X0 + 2.55, X0 + 4.65, 0.415 + k * 0.45, M_CUIR if not HUM else M_PAPER[1:] + M_CUIR[:2])

if HUM:
    # cahiers ouverts et fermés sur les pupitres, sacs au pied des bancs, cartes au mur
    for i, x in enumerate(ROWS):
        for j, y in enumerate(COLS):
            if (i + j) % 2 == 0:
                pile(x + 0.02, y - 0.25, 0.79, random.randint(1, 3), M_PAPER, (0.21, 0.297, 0.01))
            if (i * 3 + j) % 4 == 1:
                sac(x - 0.75, y + 0.3, 0, random.choice(M_SAC))
    pile(BX, BY - 0.3, BZ + 0.785, 4, M_PAPER, (0.21, 0.297, 0.012))
    cyl("pot", (BX, BY + 0.45, BZ + 0.835), 0.04, 0.1, M_LOCK[1])
    for nom, c, s, m in (("carte", (X0 + 0.13, Y0 + 1.9, 2.4), (0.01, 1.8, 1.2), M_PAPER[0]),
                         ("carteBord", (X0 + 0.135, Y0 + 1.9, 2.4), (0.008, 1.86, 1.26), M_WOOD),
                         ("affiche", (XC, Y0 + 0.04, 2.55), (1.2, 0.01, 0.85), M_PAPER[3]),
                         ("affiche", (XC + 1.5, Y0 + 0.04, 2.45), (0.7, 0.01, 0.95), M_PAPER[2])):
        box(nom, c, s, m, 0)
    M_GLOBE = mat("globe", (0.95, 0.9, 0.8), 0.3, emit=(1.0, 0.85, 0.6), emit_s=1.2)
    for x in (X0 + 2.0, X1 - 2.6):
        for y in (Y0 + 2.0, Y1 - 2.0):
            cyl("tige", (x, y, H - 0.5), 0.012, 0.7, M_IRON)
            sphere("globe", (x, y, H - 1.0), 0.2, M_GLOBE, seg=32)
else:
    # livres anciens oubliés, bougies : les seules lumières chaudes du monde fantôme
    for i, x in enumerate(ROWS):
        for j, y in enumerate(COLS):
            if (i + 2 * j) % 3 == 0:
                pile(x + 0.02, y - 0.2, 0.79, random.randint(1, 3), M_CUIR)
    pile(BX, BY - 0.35, BZ + 0.785, 3, M_CUIR)
    chandelier(BX, BY + 0.35, BZ + 0.785)
    pile(X1 - 0.3, Y0 + 0.4, 0.18, 6, M_CUIR)
    for y in (Y0 + 1.2, Y1 - 1.2):           # appliques de part et d'autre du tableau
        z = 2.3
        box("applPlat", (X1 - 0.02, y, z), (0.03, 0.16, 0.34), M_BRASS, 0.01)
        box("applBras", (X1 - 0.13, y, z - 0.08), (0.22, 0.025, 0.025), M_BRASS, 0.006)
        cyl("applCoupe", (X1 - 0.24, y, z - 0.06), 0.055, 0.015, M_BRASS)
        bougie_allumee(X1 - 0.24, y, z - 0.05, 20, 0.22)
    # pupitre renversé près de la fenêtre du fond
    e = pupitre(ROWS[2] + 0.2, Y1 - 0.5, 1.7)
    e.rotation_euler = (0, 0, 1.7)

# ------------------------------------------------------------------ pack « École de quartier » : radiateurs, panneau, corbeille
for x in WIN_X:
    ecole("radiateur", x, Y1 - 0.12, 0.03)
ecole("affichage", X1 - 1.0, Y0 + 0.04, 1.3, 180)
ecole("corbeille", BX - 0.1, BY + 1.25, 0.18)
if HUM:
    ecole("cartable", ROWS[1] - 0.5, YC - 0.15, 0, 100)
    ecole("cartable", ROWS[2] - 0.45, YC + 0.25, 0, 75)

# ------------------------------------------------------------------ le cadre de la photo de classe (quête « La photo de classe »)
# Monde humain : la photo de rentrée, droite sur son clou. Monde fantôme : le cadre pend de travers, vide.
CX, CZ = X0 + 5.6, 1.78
cadre = bpy.data.objects.new("cadrePhoto", None)
col.objects.link(cadre)
cadre.location = (CX, Y0 + 0.05, CZ)
for nom, c, t, m in (("cadrePhotoHaut", (0, 0, 0.21), (0.62, 0.035, 0.045), M_WOOD), ("cadrePhotoBas", (0, 0, -0.21), (0.62, 0.035, 0.045), M_WOOD),
                     ("cadrePhotoG", (-0.29, 0, 0), (0.045, 0.035, 0.42), M_WOOD), ("cadrePhotoD", (0.29, 0, 0), (0.045, 0.035, 0.42), M_WOOD),
                     ("cadrePhotoFond", (0, -0.01, 0), (0.54, 0.01, 0.38), mat("photoClasse", (0.62, 0.52, 0.36), 0.7, var=0.25) if HUM else M_DARK)):
    box(nom, c, t, m, 0.004).parent = cadre
if not HUM:
    cadre.rotation_euler = (0, 0.21, 0)
    cadre.location.z -= 0.05

# ------------------------------------------------------------------ cendres (monde fantôme) : au sol, sur le bureau et l'estrade
amas(5.4, 5.2, 0.9)            # celui où l'on trouve la page brûlée
amas(8.1, 10.6, 1.1)
amas(9.6, 6.4, 0.65, 0.18)     # sur l'estrade
amas(4.3, 10.6, 0.6)
cendres_piece(X0, X1, Y0, Y1, 6, dessus=[(BX - 0.1, BY - 0.55, BZ + 0.785), (EX0 + 0.5, YC - 2.2, 0.18), (EX0 + 1.3, YC + 2.4, 0.18)])

# ------------------------------------------------------------------ lumière : le jour entre par les fenêtres nord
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
    direction, d.color, d.energy, d.angle = (0.35, -1.0, -0.62), (1.0, 0.78, 0.52), 9.0, math.radians(1.2)
    bg.inputs["Color"].default_value = (1.0, 0.85, 0.65, 1)
    bg.inputs["Strength"].default_value = 0.5
    em.inputs["Color"].default_value = (1.0, 0.88, 0.68, 1)
    em.inputs["Strength"].default_value = 9.0
else:
    direction, d.color, d.energy, d.angle = (0.35, -1.0, -0.7), (0.50, 0.68, 1.0), 6.5, math.radians(1.5)
    bg.inputs["Color"].default_value = (0.10, 0.16, 0.26, 1)
    bg.inputs["Strength"].default_value = 0.12
    em.inputs["Color"].default_value = (0.42, 0.56, 0.78, 1)
    em.inputs["Strength"].default_value = 2.2
so.rotation_euler = Vector(direction).normalized().to_track_quat("-Z", "Y").to_euler()
sky = box("cielPlan", (XC, Y1 + 6, 4), (P + 30, 0.1, 30), sky_m, 0)
sky.visible_shadow = False

vol = box("brume", (XC, YC, H / 2), (P - 0.02, Y1 - Y0 - 0.02, H - 0.02), None, 0)
vm = bpy.data.materials.new("brume")
vm.use_nodes = True
vm.node_tree.nodes.clear()
vs = vm.node_tree.nodes.new("ShaderNodeVolumeScatter")
vs.inputs["Density"].default_value = 0.022 if HUM else 0.030
vs.inputs["Anisotropy"].default_value = 0.55
vs.inputs["Color"].default_value = (1, 0.96, 0.9, 1) if HUM else (0.8, 0.88, 1.0, 1)
vo = vm.node_tree.nodes.new("ShaderNodeOutputMaterial")
vm.node_tree.links.new(vs.outputs[0], vo.inputs["Volume"])
vol.data.materials.append(vm)

# ------------------------------------------------------------------ caméra (rendu d'aperçu) : depuis la porte, vers le tableau
cd = bpy.data.cameras.new("cam")
cd.lens = 22
cd.sensor_width = 36
cam = bpy.data.objects.new("cam", cd)
col.objects.link(cam)
cam.location = (X0 + 0.5, PORTE_Y - 2.6, 1.6)
cam.rotation_euler = (Vector((X1, YC + 0.4, 1.5)) - cam.location).to_track_quat("-Z", "Y").to_euler()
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
sc.view_settings.exposure = -0.75 if HUM else 0.9
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("RENDU", OUT)
