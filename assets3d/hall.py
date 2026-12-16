"""Le hall d'entrée — point de départ de chaque boucle. Une géométrie, deux mondes (Cycles).
Direction artistique : images de Sarah-Marie (15/12) — voûtes de pierre, grand escalier à rampe de fer, lanternes,
sol en damier, banc et plaid rouge, branches d'automne, blason au livre et aux lauriers. Inspiré, pas recopié.
Il s'ouvre au nord sur le couloir (grande arche du mur du départ, y = -2,4).
Usage : Blender -b -P hall.py -- out.png <fantome|humain> W H SAMPLES
Export jeu : SCENE=hall.py Blender -b -P export_glb.py -- web/hall_humain.glb humain 4096 0 96
"""
import os

_ICI = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_ICI, "couloir.py")).read().split("# dimensions")[0], "couloir.py", "exec"))
random.seed(11)

# ------------------------------------------------------------------ dimensions (repère Blender, en mètres)
X0, X1 = -7.0, 7.0            # largeur du hall
Y0, Y1 = -16.0, -2.7          # du mur d'entrée (sud) au mur du couloir (nord)
H = 7.2                       # nef
HB = 5.0                      # bas-côtés
E = 0.6
XA = 4.0                      # alignement des colonnes (arcades)
XC, YC = 0.0, (Y0 + Y1) / 2
ARCHE = (2.8, 0.0, 2.7)       # même arche que le couloir

M_MARBRE_C = mat("marbreClair", (0.78, 0.74, 0.66) if HUM else (0.36, 0.37, 0.4), 0.25, bump=0.04, bump_scale=6, var=0.18)
M_MARBRE_F = mat("marbreFonce", (0.07, 0.06, 0.055) if HUM else (0.03, 0.03, 0.035), 0.22, bump=0.04, bump_scale=6, var=0.2)
M_PIERRE_T = mat("pierreTaille", (0.66, 0.58, 0.47) if HUM else (0.24, 0.25, 0.27), 0.85, bump=0.35, bump_scale=9, var=0.28)
M_PLAID = mat("plaid", (0.42, 0.04, 0.05), 0.9, bump=0.3, bump_scale=300, var=0.2)
M_VERRE = mat("lanterneVerre", (0.9, 0.55, 0.22), 0.2, emit=(1.0, 0.5, 0.16), emit_s=1.6 if not HUM else 0.7)
M_FEUILLE = [mat(f"feuille{i}", c, 0.6, var=0.25) for i, c in enumerate([(0.62, 0.18, 0.04), (0.75, 0.32, 0.05), (0.45, 0.08, 0.04), (0.8, 0.5, 0.1)])]
M_LIEGE = mat("liege", (0.48, 0.32, 0.18), 0.9, bump=0.4, bump_scale=200, var=0.25)
M_GRAVAT = mat("gravat", (0.12, 0.115, 0.11), 0.95, bump=0.5, bump_scale=14, var=0.4)
M_TERRE = mat("terreCuite", (0.42, 0.2, 0.1), 0.8, var=0.2)

# ------------------------------------------------------------------ sol en damier (dalles de 1 m, en diagonale comme la référence)
box("solDessous", (XC, YC, -0.102), (X1 - X0 + 2 * E, Y1 - Y0 + 2 * E, 0.2), M_MARBRE_F, 0)   # affleure les dalles claires
for i in range(int(X0), int(X1)):
    for j in range(int(Y0), int(math.ceil(Y1))):
        if (i + j) % 2 == 0:
            y1 = min(j + 1, Y1)
            box("sol", (i + 0.5, (j + y1) / 2, -0.04), (0.995, y1 - j - 0.005, 0.08), M_MARBRE_C, 0)
box("plafond", (XC, YC, H + 0.1), (2 * XA, Y1 - Y0, 0.2), M_CEIL, 0)
for sgn in (-1, 1):
    box("plafond", (sgn * (XA + X1) / 2, YC, HB + 0.1), (X1 - XA + E, Y1 - Y0, 0.2), M_CEIL, 0)
for k in range(6):                                   # poutres de la nef
    box(f"poutre{k}", (XC, Y0 + 1.2 + k * 2.2, H - 0.2), (2 * XA, 0.3, 0.4), M_WOOD, 0.02)

# ------------------------------------------------------------------ murs
def percer(obj, coupe):
    b = obj.modifiers.new("baie", "BOOLEAN")
    b.object = coupe
    b.solver = "EXACT"
    with bpy.context.temp_override(object=obj, active_object=obj):
        bpy.ops.object.modifier_apply(modifier="baie")
    bpy.data.objects.remove(coupe, do_unlink=True)


# nord : l'arche vers le couloir
murN = box("murNord", (XC, Y1 - 0.15, H / 2), (X1 - X0 + 2 * E, 0.3, H), M_PIERRE_T, 0)
percer(murN, prism("baie", arch_pts(*ARCHE), "XZ", Y1 - 0.5, 1.0, None))
ring("cadreArche", arch_pts(ARCHE[0] + 0.5, -0.05, ARCHE[2]), "XZ", Y1 - 0.38, 0.12, 0.25, M_STONE)
# sud : la grande porte d'entrée (fermée pendant la boucle)
murS = box("murSud", (XC, Y0 - E / 2, H / 2), (X1 - X0 + 2 * E, E, H), M_PIERRE_T, 0)
PE = (3.0, 0.0, 3.4)
percer(murS, prism("baie", arch_pts(*PE), "XZ", Y0 - E - 0.2, E + 0.4, None))
for sx in (-1, 1):
    # « battantEntree » : un maillage à part, que le jeu retire quand la boucle est brisée (la porte s'ouvre sur la cour)
    # Les vantaux s'arrêtent sous le tympan (même plan : plus haut, les deux surfaces se disputaient l'affichage) et se touchent au milieu.
    box("battantEntree", (sx * PE[0] / 4, Y0 - 0.25, PE[2] / 2 - 0.005), (PE[0] / 2 - 0.004, 0.1, PE[2] - 0.01), M_DOOR, 0.004)
    for z in (1.1, 2.6):
        box("battantEntree", (sx * PE[0] / 4, Y0 - 0.19, z), (PE[0] / 2 - 0.2, 0.02, 0.07), M_IRON, 0.004)
    cyl("battantEntree", (sx * 0.25, Y0 - 0.17, 1.15), 0.07, 0.02, M_IRON, "Y", 20)
prism("tympan", [(u, z) for u, z in arch_pts(*PE) if z >= PE[2] - 0.01], "XZ", Y0 - 0.3, 0.1, M_DOOR)
# Le cadre dépasse de 6 cm dans le hall : à fleur du mur, sa face et celle du mur se disputaient l'affichage (traits noirs).
ring("cadreEntree", arch_pts(PE[0] + 0.5, -0.05, PE[2]), "XZ", Y0 - 0.06, 0.12, 0.25, M_STONE)
# est : trois grandes ogives, la lumière entre par là
WIN_W, SILL, SPRING = 1.7, 1.1, 3.4
WIN_Y = [Y0 + 2.6, YC, Y1 - 2.6]
murE = box("murEst", (X1 + E / 2, YC, HB / 2 + 0.6), (E, Y1 - Y0 + 2 * E, HB + 1.2), M_PIERRE_T, 0)
for y in WIN_Y:
    percer(murE, prism("baie", [(u + y, z) for u, z in arch_pts(WIN_W, SILL, SPRING)], "YZ", X1 - 0.2, E + 0.4, None))
fm = M_WOOD if HUM else M_IRON
for y in WIN_Y:
    pts = [(u + y, z) for u, z in arch_pts(WIN_W, SILL, SPRING)]
    ring("dormant", pts, "YZ", X1 + E * 0.4, 0.09, 0.1, fm)
    box("meneau", (X1 + E * 0.45, y, (SILL + SPRING + 1.4) / 2), (0.07, 0.07, SPRING + 1.4 - SILL), fm, 0.005)
    for z in (1.9, 2.7, SPRING):
        box("traverse", (X1 + E * 0.45, y, z), (0.06, WIN_W, 0.06), fm, 0.005)
    box("appui", (X1 - 0.08, y, SILL - 0.05), (0.26, WIN_W + 0.3, 0.1), M_STONE, 0.015)
# ouest : mur plein, derrière l'escalier
box("murOuest", (X0 - E / 2, YC, HB / 2 + 0.6), (E, Y1 - Y0 + 2 * E, HB + 1.2), M_PIERRE_T, 0)
# murs hauts de la nef, au-dessus des arcades
for sx in (-1, 1):
    box("murHaut", (sx * (XA + 0.3), YC, (HB + H) / 2 + 0.1), (0.6, Y1 - Y0, H - HB + 0.2), M_PIERRE_T, 0)

# ------------------------------------------------------------------ arcades : colonnes et arcs en plein cintre
COL_Y = [Y0 + 1.0, Y0 + 4.6, Y0 + 8.2, Y1 - 1.0]
for sx in (-1, 1):
    x = sx * XA
    for y in COL_Y:
        cyl("colonne", (x, y, HB / 2 - 0.4), 0.32, HB - 0.8, M_STONE, seg=24)
        box("base", (x, y, 0.15), (0.85, 0.85, 0.3), M_STONE, 0.02)
        box("chapiteau", (x, y, HB - 0.7), (0.85, 0.85, 0.3), M_STONE, 0.02)
    # bandeau d'arcs entre les colonnes
    bande = box("murArcade", (x, YC, HB - 0.05), (0.6, Y1 - Y0, 1.4), M_PIERRE_T, 0)
    for a, b in zip(COL_Y[:-1], COL_Y[1:]):
        w = b - a - 0.7
        pts = [((a + b) / 2 + w / 2 * math.cos(math.pi * k / 16), HB - 0.55 + w / 2 * math.sin(math.pi * k / 16) * 0.55) for k in range(17)]
        pts = [((a + b) / 2 - w / 2, HB - 0.9)] + pts[::-1] + [((a + b) / 2 + w / 2, HB - 0.9)]
        percer(bande, prism("baie", pts[::-1], "YZ", x - 0.5, 1.0, None))

# ------------------------------------------------------------------ le grand escalier (bas-côté ouest), rampe en fer forgé
SX0, SX1 = X0 + 0.2, X0 + 2.5       # largeur de la volée
N, RISE, TREAD = 18, 0.2, 0.34
SY0 = Y0 + 1.4                      # première marche (côté entrée), on monte vers le nord
for k in range(N):
    y = SY0 + k * TREAD
    box("marche", ((SX0 + SX1) / 2, y + TREAD / 2, (k + 1) * RISE / 2), (SX1 - SX0, TREAD + 0.01, (k + 1) * RISE), M_STONE, 0.01)
    box("nez", ((SX0 + SX1) / 2, y + 0.02, (k + 1) * RISE - 0.01), (SX1 - SX0 + 0.02, 0.05, 0.03), M_STONE, 0.008)
YP = SY0 + N * TREAD                # palier
box("palier", ((SX0 + SX1) / 2 + 0.3, YP + 1.0, N * RISE / 2), (SX1 - SX0 + 0.6, 2.0, N * RISE), M_STONE, 0.01)
box("porteGalerie", (X0 + 0.04, YP + 1.0, N * RISE + 1.1), (0.08, 1.1, 2.2), M_DOOR, 0.01)
# rampe : poteaux, barreaux, main courante inclinée
pente = math.atan2(RISE, TREAD)
lg = math.hypot(N * RISE, N * TREAD)
for k in range(0, N + 1):
    y = SY0 + k * TREAD
    z = k * RISE
    box("barreau", (SX1 - 0.05, y + 0.05, z + 0.5), (0.025, 0.025, 1.0), M_IRON, 0)
    if k % 3 == 0:
        sphere("volute", (SX1 - 0.05, y + 0.05, z + 0.55), 0.05, M_IRON, (0.4, 1.0, 1.0), 10)
mc = box("mainCourante", (SX1 - 0.05, SY0 + N * TREAD / 2 + 0.05, N * RISE / 2 + 1.0), (0.06, lg, 0.06), M_IRON, 0.01)
mc.rotation_euler = (pente, 0, 0)
cyl("poteauDepart", (SX1 - 0.05, SY0 - 0.15, 0.55), 0.06, 1.1, M_IRON, seg=16)
sphere("pommeau", (SX1 - 0.05, SY0 - 0.15, 1.15), 0.08, M_BRASS)
for k in range(8):                                   # garde-corps du palier
    box("barreau", (SX0 + 0.3 * k + 0.1, YP + 2.0, N * RISE + 0.5), (0.025, 0.025, 1.0), M_IRON, 0)
box("mainCourante", ((SX0 + SX1) / 2 + 0.3, YP + 2.0, N * RISE + 1.0), (SX1 - SX0 + 0.6, 0.06, 0.06), M_IRON, 0.01)

# ------------------------------------------------------------------ lanternes suspendues (nef) et appliques
def lanterne(x, y, z, chaine=0.0, energie=0):
    if chaine:
        cyl("chaine", (x, y, z + 0.35 + chaine / 2), 0.012, chaine, M_IRON, seg=8)
    box("lanterneToit", (x, y, z + 0.32), (0.36, 0.36, 0.06), M_IRON, 0.01)
    cyl("lanterneChapeau", (x, y, z + 0.4), 0.09, 0.1, M_IRON, seg=12)
    box("lanterneVerre", (x, y, z), (0.27, 0.27, 0.56), M_VERRE, 0)
    for dx in (-0.14, 0.14):
        for dy in (-0.14, 0.14):
            box("lanterneMontant", (x + dx, y + dy, z), (0.025, 0.025, 0.62), M_IRON, 0)
    box("lanterneFond", (x, y, z - 0.31), (0.32, 0.32, 0.05), M_IRON, 0.01)
    if energie:
        ld = bpy.data.lights.new("lanterneL", "POINT")
        ld.energy = energie
        ld.color = (1.0, 0.6, 0.28)
        ld.shadow_soft_size = 0.12
        lo = bpy.data.objects.new("lanterneL", ld)
        col.objects.link(lo)
        lo.location = (x, y, z - 0.42)


for y in (Y0 + 3.0, YC, Y1 - 3.0):
    lanterne(XC, y, 4.6, chaine=H - 5.2, energie=60 if not HUM else 25)
for sx in (-1, 1):                                   # appliques sur les colonnes, côté nef
    for y in COL_Y[1:3]:
        box("appliqueBras", (sx * (XA - 0.45), y, 3.1), (0.3, 0.03, 0.03), M_IRON, 0)
        lanterne(sx * (XA - 0.6), y, 2.85, energie=25 if not HUM else 0)

# ------------------------------------------------------------------ mobilier : banc et plaid, cartable, branches d'automne, blason
BY = Y1 - 4.2
box("bancAssise", (X1 - 0.55, BY, 0.46), (0.5, 2.2, 0.07), M_WOOD, 0.01)
box("bancDossier", (X1 - 0.33, BY, 0.85), (0.06, 2.2, 0.6), M_WOOD, 0.01)
for dy in (-0.95, 0.95):
    box("bancPied", (X1 - 0.55, BY + dy, 0.22), (0.45, 0.07, 0.44), M_WOOD, 0.008)
plaid = box("plaid", (X1 - 0.5, BY + 0.55, 0.52), (0.5, 0.7, 0.03), M_PLAID, 0.01)
box("plaidChute", (X1 - 0.79, BY + 0.55, 0.32), (0.03, 0.7, 0.4), M_PLAID, 0.01)
ecole("cartable", X1 - 0.95, BY - 0.6, 0, 80)

# grand vase de branches d'automne, au pied de l'escalier
VX, VY = SX1 + 0.6, SY0 - 0.5
cyl("vase", (VX, VY, 0.35), 0.22, 0.7, M_TERRE, seg=20)
cyl("vaseCol", (VX, VY, 0.74), 0.15, 0.1, M_TERRE, seg=20)
for k in range(9):
    a, inc = random.uniform(0, 2 * math.pi), random.uniform(0.15, 0.45)
    ln = random.uniform(0.9, 1.5)
    b = cyl("branche", (0, 0, 0), 0.012, ln, M_WOOD, seg=6)
    b.rotation_euler = (inc * math.cos(a), inc * math.sin(a), 0)
    b.location = (VX + math.sin(inc) * math.sin(a) * ln / 2 * -1, VY + math.sin(inc) * math.cos(a) * ln / 2, 0.75 + ln / 2 * math.cos(inc))
    tip = Vector((VX, VY, 0.75)) + Vector((-math.sin(inc) * math.sin(a), math.sin(inc) * math.cos(a), math.cos(inc))) * ln
    if HUM or k % 2 == 0:                            # chez les fantômes, des branches presque nues
        for f in range(7 if HUM else 2):
            p = tip + Vector((random.uniform(-0.25, 0.25), random.uniform(-0.25, 0.25), random.uniform(-0.35, 0.05)))
            sphere("feuille", tuple(p), 0.05, random.choice(M_FEUILLE), (1, 0.6, 0.12), 6)

# blason au livre ouvert et aux lauriers, sur le mur ouest au-dessus du palier
BLX, BLY, BLZ = X0 + 0.03, YP + 1.0, N * RISE + 3.0
box("blasonCadre", (BLX, BLY, BLZ), (0.06, 1.1, 1.3), M_WOOD, 0.02)
box("blasonFond", (BLX + 0.035, BLY, BLZ), (0.01, 0.95, 1.15), M_CUIR[0] if HUM else M_DARK, 0)
for sy in (-1, 1):                                   # le livre ouvert
    p = box("blasonLivre", (BLX + 0.05, BLY + sy * 0.13, BLZ + 0.05), (0.02, 0.25, 0.32), M_PAGE, 0)
    p.rotation_euler = (sy * 0.12, 0, 0)
for sy in (-1, 1):                                   # deux branches de laurier
    for k in range(7):
        a = math.radians(200 + k * 22) if sy < 0 else math.radians(-20 - k * 22)
        sphere("laurier", (BLX + 0.05, BLY + 0.36 * math.cos(a) * sy * -1, BLZ + 0.36 * math.sin(a) + 0.05), 0.035, M_BRASS, (0.3, 0.6, 1.2), 8)

# ------------------------------------------------------------------ ce qui sert au jeu
# le panneau d'affichage (indice : les horaires du jour), mur nord à droite de l'arche
PX, PZ = 4.9, 1.65
ecole("affichage", PX, Y1 - 0.33, PZ - 0.455)            # pack « École de quartier »
# console contre le mur nord, à gauche de l'arche : manuels et lampe
ecole("console", -5.7, Y1 - 0.58)
ecole("livres", -6.05, Y1 - 0.6, 0.862, 12)
if HUM:
    ecole("lampe", -5.3, Y1 - 0.6, 0.862)
else:
    bougie_allumee(-5.3, Y1 - 0.6, 0.862, 14, 0.2)
# radiateurs en fonte sous les ogives, corbeille près du banc
for y in WIN_Y:
    ecole("radiateur", X1 - 0.13, y, 0.02, -90)
ecole("corbeille", X1 - 0.6, BY + 1.5)
# la sonnerie, au-dessus de l'arche
cyl("sonnerieSocle", (XC, Y1 - 0.33, 5.2), 0.12, 0.04, M_WOOD, "Y", 20)
sphere("sonnerieTimbre", (XC, Y1 - 0.42, 5.2), 0.15, M_BRASS, (1, 0.55, 1), 24)
box("sonnerieMarteau", (XC + 0.18, Y1 - 0.45, 5.12), (0.02, 0.02, 0.18), M_IRON, 0)

if HUM:
    # feuilles mortes entrées par la porte, affiches, plantes
    for k in range(70):
        x, y = random.gauss(0, 1.8), Y0 + abs(random.gauss(0, 2.0)) + 0.3
        lf = box("feuilleSol", (x, y, 0.006), (0.09, 0.06, 0.004), random.choice(M_FEUILLE), 0)
        lf.rotation_euler = (0, 0, random.uniform(0, math.pi))
    for y in ((WIN_Y[0] + WIN_Y[1]) / 2, Y1 - 1.1):          # entre deux ogives, et dans l'angle nord-est
        ecole("plante", X1 - 0.6, y, 0, -90)
else:
    # gravats devant la porte d'entrée : on ne sort pas tant que la boucle tient
    for k in range(38):
        s = random.uniform(0.15, 0.55)
        g = box("gravat", (random.gauss(0, 1.0), Y0 + 0.4 + abs(random.gauss(0, 0.8)), s * 0.35), (s, s * random.uniform(0.6, 1.1), s * 0.7), M_GRAVAT, 0.02)
        g.rotation_euler = (random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6), random.uniform(0, math.pi))
    poutre = box("gravatPoutre", (0.4, Y0 + 1.0, 0.62), (3.4, 0.3, 0.3), M_WOOD, 0.02)   # posée sur les gravats, sans traverser le sol
    poutre.rotation_euler = (0, 0.32, 0.4)
    # bougies sur le banc et au pied de l'escalier
    bougie_allumee(X1 - 0.55, BY - 0.9, 0.5, 18, 0.18)
    bougie_allumee(VX + 0.35, VY + 0.2, 0.0, 14, 0.22)

# ------------------------------------------------------------------ cendres (monde fantôme) : au sol et sur le banc
cendres_piece(X0, X1, Y0, Y1, 7, dessus=[(X1 - 0.55, BY + 0.75, 0.495)])

# ------------------------------------------------------------------ lumière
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
if HUM:   # soleil bas d'automne
    direction, d.color, d.energy, d.angle = (-1.0, 0.35, -0.55), (1.0, 0.74, 0.46), 8.0, math.radians(1.2)
    bg.inputs["Color"].default_value = (1.0, 0.84, 0.64, 1)
    bg.inputs["Strength"].default_value = 0.45
    em.inputs["Color"].default_value = (1.0, 0.86, 0.66, 1)
    em.inputs["Strength"].default_value = 8.0
else:     # lune, les lanternes font le reste
    direction, d.color, d.energy, d.angle = (-1.0, 0.25, -0.7), (0.5, 0.66, 1.0), 4.5, math.radians(1.5)
    bg.inputs["Color"].default_value = (0.09, 0.13, 0.22, 1)
    bg.inputs["Strength"].default_value = 0.1
    em.inputs["Color"].default_value = (0.36, 0.48, 0.72, 1)
    em.inputs["Strength"].default_value = 1.8
so.rotation_euler = Vector(direction).normalized().to_track_quat("-Z", "Y").to_euler()
sky = box("cielPlan", (X1 + 8, YC, 4), (0.1, Y1 - Y0 + 40, 30), sky_m, 0)
sky.visible_shadow = False
cutter = None

vol = box("brume", (XC, YC, H / 2), (X1 - X0 - 0.02, Y1 - Y0 - 0.02, H - 0.02), None, 0)
vm = bpy.data.materials.new("brume")
vm.use_nodes = True
vm.node_tree.nodes.clear()
vs = vm.node_tree.nodes.new("ShaderNodeVolumeScatter")
vs.inputs["Density"].default_value = 0.018 if HUM else 0.028
vs.inputs["Anisotropy"].default_value = 0.55
vs.inputs["Color"].default_value = (1, 0.95, 0.88, 1) if HUM else (0.8, 0.88, 1.0, 1)
vo = vm.node_tree.nodes.new("ShaderNodeOutputMaterial")
vm.node_tree.links.new(vs.outputs[0], vo.inputs["Volume"])
vol.data.materials.append(vm)

# ------------------------------------------------------------------ caméra d'aperçu : depuis l'entrée, vers l'arche et l'escalier
cd = bpy.data.cameras.new("cam")
cd.lens = 20
cd.sensor_width = 36
cam = bpy.data.objects.new("cam", cd)
col.objects.link(cam)
cam.location = (2.6, Y0 + 1.6, 1.7)
cam.rotation_euler = (Vector((-1.6, Y1, 2.6)) - cam.location).to_track_quat("-Z", "Y").to_euler()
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
sc.view_settings.exposure = -0.6 if HUM else 0.9
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("RENDU", OUT)
