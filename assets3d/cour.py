"""La cour d'entrée et la façade du lycée — ce que l'on découvre quand la boucle est brisée.
Direction artistique : image de Sarah-Marie (15/12) — façade gothique, pignon, tourelles, arbres d'automne, grille.
Inspiré, pas recopié. La façade se plaque contre le mur sud du hall (y = -16,6) ; sa porte est celle du hall.
Usage : Blender -b -P cour.py -- out.png <fantome|humain> W H SAMPLES
Export jeu : SCENE=cour.py Blender -b -P export_glb.py -- web/cour_humain.glb humain 4096 0 96
"""
import os

_ICI = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_ICI, "couloir.py")).read().split("# dimensions")[0], "couloir.py", "exec"))
random.seed(23)

# ------------------------------------------------------------------ dimensions (repère Blender, en mètres)
FY = -16.6                    # nu extérieur du mur sud du hall
EP = 0.35                     # épaisseur du parement de façade
FA = FY - EP                  # nu de la façade, côté cour
X0, X1 = -16.0, 16.0          # largeur de la cour
YS = -38.0                    # fond de la cour (grille)
XC_ = 7.6                     # demi-largeur du corps central (le hall)
HC, HP = 9.4, 13.6            # corps central : corniche, pointe du pignon
HA = 7.4                      # ailes
PE = (3.0, 0.0, 3.4)          # la porte d'entrée, comme dans hall.py
ALLEE = 4.2

M_PIERRE_T = mat("pierreTaille", (0.66, 0.58, 0.47) if HUM else (0.24, 0.25, 0.27), 0.85, bump=0.35, bump_scale=9, var=0.28)
M_PIERRE_S = mat("pierreSombre", (0.5, 0.44, 0.36) if HUM else (0.17, 0.18, 0.2), 0.9, bump=0.4, bump_scale=12, var=0.3)
M_ARDOISE = mat("ardoise", (0.1, 0.12, 0.16) if HUM else (0.04, 0.05, 0.07), 0.45, bump=0.3, bump_scale=18, var=0.3)
M_ECORCE = mat("ecorce", (0.13, 0.09, 0.06) if HUM else (0.05, 0.045, 0.045), 0.95, bump=0.6, bump_scale=25, var=0.3)
M_VITRE = mat("vitre", (0.9, 0.6, 0.3), 0.15, emit=(1.0, 0.62, 0.3), emit_s=2.2 if HUM else 0.25)
M_VERRE = mat("lanterneVerre", (0.9, 0.55, 0.22), 0.2, emit=(1.0, 0.5, 0.16), emit_s=2.5)
M_FEUILLE = [mat(f"feuille{i}", c, 0.6, var=0.3) for i, c in enumerate([(0.62, 0.18, 0.04), (0.75, 0.32, 0.05), (0.45, 0.08, 0.04), (0.8, 0.5, 0.1)])]
M_BANC = mat("boisBanc", (0.3, 0.17, 0.08), 0.6, bump=0.2, bump_scale=30, var=0.25)


def percer(obj, coupe):
    b = obj.modifiers.new("baie", "BOOLEAN")
    b.object = coupe
    b.solver = "EXACT"
    with bpy.context.temp_override(object=obj, active_object=obj):
        bpy.ops.object.modifier_apply(modifier="baie")
    bpy.data.objects.remove(coupe, do_unlink=True)


def cone(name, c, r1, r2, h, m, seg=8):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = add(me, name, m)
    ob.location = c
    return ob


# ------------------------------------------------------------------ sol : pelouse, allée pavée, parvis
# Matières du pack « Végétation + sols » (exterieur/sols, dalles de 2 × 2 m faites pour se répéter).
ARBRES = [(-9.5, -22.5, 1.0), (9.8, -23.5, 1.1), (-11.5, -31.5, 1.15), (11.0, -32.5, 0.95), (-5.8, -28.0, 0.85), (6.2, -34.2, 0.9)]
_DOSSIER = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else _ICI


def mat_sol(nom, image, sous=None, rough=0.9):
    """Sol texturé, répété tous les 2 m en coordonnées de la scène. sous : seconde matière, mêlée au pied des arbres."""
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.5, 0.5, 0.5)
    nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])

    def tex(fichier):
        t = nt.nodes.new("ShaderNodeTexImage")
        t.image = bpy.data.images.load(os.path.join(_DOSSIER, "exterieur", "sols", fichier), check_existing=True)
        nt.links.new(mp.outputs["Vector"], t.inputs["Vector"])
        return t.outputs["Color"]

    couleur = tex(image)
    if sous:                                             # sous-bois autour de chaque tronc, au bord irrégulier
        pres = None
        for ax, ay, s_ in ARBRES:
            d = nt.nodes.new("ShaderNodeVectorMath")
            d.operation = "DISTANCE"
            d.inputs[1].default_value = (ax, ay, 0)
            nt.links.new(geo.outputs["Position"], d.inputs[0])
            r = nt.nodes.new("ShaderNodeMapRange")
            r.inputs["From Min"].default_value, r.inputs["From Max"].default_value = 1.2 * s_, 4.0 * s_
            r.inputs["To Min"].default_value, r.inputs["To Max"].default_value = 1.0, 0.0
            nt.links.new(d.outputs["Value"], r.inputs["Value"])
            if pres is None:
                pres = r.outputs["Result"]
            else:
                mx = nt.nodes.new("ShaderNodeMath")
                mx.operation = "MAXIMUM"
                nt.links.new(pres, mx.inputs[0])
                nt.links.new(r.outputs["Result"], mx.inputs[1])
                pres = mx.outputs[0]
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = 1.6
        n.inputs["Detail"].default_value = 6
        nt.links.new(geo.outputs["Position"], n.inputs["Vector"])
        seuil = nt.nodes.new("ShaderNodeMath")           # bord cassé par le bruit
        seuil.operation = "ADD"
        nt.links.new(pres, seuil.inputs[0])
        nt.links.new(n.outputs["Fac"], seuil.inputs[1])
        cr = nt.nodes.new("ShaderNodeMapRange")
        cr.inputs["From Min"].default_value, cr.inputs["From Max"].default_value = 0.85, 1.1
        nt.links.new(seuil.outputs[0], cr.inputs["Value"])
        mix = nt.nodes.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        nt.links.new(cr.outputs["Result"], mix.inputs[0])
        nt.links.new(couleur, mix.inputs[6])
        nt.links.new(tex(sous), mix.inputs[7])
        couleur = mix.outputs[2]
    nt.links.new(couleur, b.inputs["Base Color"])
    return fantomiser(m, 0.4)


M_HERBE = mat_sol("herbe", "pelouse.png", sous="sous-bois.png", rough=0.95)
M_PAVE = mat_sol("pave", "paves.png", rough=0.55)
M_GRAVIER = mat_sol("gravier", "gravier.png", rough=0.9)
box("solHerbe", (0, (YS + FY) / 2, -0.1), (X1 - X0 + 1.2, FY - YS + 1.2, 0.2), M_HERBE, 0)
box("solAllee", (0, (YS + FA) / 2, -0.097), (ALLEE, FA - YS, 0.2), M_PAVE, 0)
box("solParvis", (0, FA - 2.1, -0.094), (2 * XC_ - 1.0, 4.2, 0.2), M_PAVE, 0)
box("solSeuil", (0, FY + 0.05, -0.1), (PE[0], 2 * EP + 0.5, 0.2), M_PAVE, 0)
for sx in (-1, 1):                                       # bandes de gravier de part et d'autre de l'allée, sous les bancs
    box("solGravier", (sx * (ALLEE / 2 + 0.9), (YS + FA - 4.2) / 2, -0.0985), (1.8, FA - 4.2 - YS, 0.2), M_GRAVIER, 0)
for k in range(1, 22):                                   # joints de l'allée : une rangée de pavés plus sombres
    box("solJoint", (0, FA - k * 1.0, -0.0955), (ALLEE, 0.05, 0.2), M_PIERRE_S, 0)

# ------------------------------------------------------------------ façade : corps central à pignon
murC = box("murFacade", (0, FA + EP / 2, HC / 2), (2 * XC_, EP, HC), M_PIERRE_T, 0)
percer(murC, prism("baie", arch_pts(*PE), "XZ", FA - 0.2, EP + 0.4, None))
prism("murPignon", [(-XC_, HC), (XC_, HC), (0, HP)], "XZ", FA, EP, M_PIERRE_T)
ring("cadrePortail", arch_pts(PE[0] + 0.7, -0.05, PE[2]), "XZ", FA - 0.16, 0.16, 0.35, M_STONE)
ring("cadrePortail2", arch_pts(PE[0] + 1.5, -0.05, PE[2]), "XZ", FA - 0.07, 0.07, 0.3, M_PIERRE_S)
box("murCorniche", (0, FA - 0.08, HC), (2 * XC_ + 0.3, 0.5, 0.28), M_STONE, 0.02)
box("murBandeau", (0, FA - 0.05, 5.6), (2 * XC_ + 0.1, 0.42, 0.18), M_STONE, 0.02)
box("murSocle", (0, FA - 0.06, 0.45), (2 * XC_ + 0.1, 0.45, 0.9), M_PIERRE_S, 0.02)
percer(bpy.data.objects["murSocle"], box("baie", (0, FA - 0.06, 0.45), (PE[0] + 0.9, 1.0, 1.2), None, 0))
for sx in (-1, 1):                                       # rampants du pignon
    r = box("murRampant", (sx * XC_ / 2, FA - 0.06, (HC + HP) / 2 + 0.1), (math.hypot(XC_, HP - HC) + 0.3, 0.5, 0.22), M_STONE, 0.02)
    r.rotation_euler = (0, sx * math.atan2(HP - HC, XC_), 0)
    for x in (2.5, 5.2):                                 # lancettes aveugles de part et d'autre du portail
        box("niche", (sx * x, FA - 0.02, 3.3), (0.95, 0.12, 3.6), M_PIERRE_S, 0)
        prism("vitre", arch_pts(0.75, 1.75, 4.3), "XZ", FA - 0.1, 0.04, M_VITRE).location.x = sx * x
        ring("cadreLancette", [(u + sx * x, z) for u, z in arch_pts(0.95, 1.6, 4.35)], "XZ", FA - 0.14, 0.12, 0.1, M_STONE)
        box("meneau", (sx * x, FA - 0.12, 3.3), (0.05, 0.05, 3.2), M_STONE, 0)
    # contreforts
    for x in (XC_ - 0.45, 3.85):
        box("murContrefort", (sx * x, FA - 0.35, 3.6), (0.7, 0.7, 7.2), M_PIERRE_T, 0.02)
        prism("murContrefortToit", [(FA - 0.7, 7.2), (FA, 7.2), (FA, 8.1)], "YZ", sx * x - 0.35, 0.7, M_STONE)
# l'horloge du pignon : dans le monde humain, le temps a repris
cyl("horlogeCadre", (0, FA - 0.1, 10.9), 1.0, 0.2, M_STONE, "Y", 32)
cyl("horlogeCadran", (0, FA - 0.21, 10.9), 0.82, 0.03, M_FACE, "Y", 32)
if HUM:   # 16 h 05 : l'heure a passé le cap de la boucle
    a = box("horlogeAiguille", (0, FA - 0.24, 10.9), (0.05, 0.02, 0.5), M_DARK, 0)
    a.rotation_euler = (0, math.radians(122), 0); a.location.x += 0.21; a.location.z -= 0.13
    a = box("horlogeAiguille", (0, FA - 0.24, 10.9), (0.035, 0.02, 0.72), M_DARK, 0)
    a.rotation_euler = (0, math.radians(30), 0); a.location.x += 0.18; a.location.z += 0.31
else:     # arrêtée sur 16 h
    a = box("horlogeAiguille", (0, FA - 0.24, 10.9), (0.05, 0.02, 0.5), M_DARK, 0)
    a.rotation_euler = (0, math.radians(120), 0); a.location.x += 0.21; a.location.z -= 0.125
    box("horlogeAiguille", (0, FA - 0.24, 11.26), (0.035, 0.02, 0.72), M_DARK, 0)
# blason au-dessus du portail (livre ouvert), rappel du hall
cyl("blasonFond", (0, FA - 0.06, 7.4), 0.62, 0.12, M_PIERRE_S, "Y", 24)
for sx in (-1, 1):
    pg = box("blasonPage", (sx * 0.2, FA - 0.14, 7.4), (0.38, 0.03, 0.5), M_PAGE, 0)
    pg.rotation_euler = (0, 0, sx * 0.25)
# toit du corps central, derrière le pignon
prism("toitCentral", [(-XC_ - 0.2, HC), (XC_ + 0.2, HC), (0, HP - 0.15)], "XZ", FY, 7.0, M_ARDOISE)

# ------------------------------------------------------------------ ailes et tourelles
for sx in (-1, 1):
    xa, xb = sx * XC_, sx * X1
    xm, la = (xa + xb) / 2, abs(xb - xa)
    aile = box("murAile", (xm, FA + EP / 2 + 0.25, HA / 2), (la, EP, HA), M_PIERRE_T, 0)
    box("murAileSocle", (xm, FA + 0.2, 0.45), (la, 0.45, 0.9), M_PIERRE_S, 0.02)
    box("murAileCorniche", (xm, FA + 0.18, HA), (la + 0.2, 0.5, 0.25), M_STONE, 0.02)
    for k in range(3):                                   # trois ogives éclairées de l'intérieur
        x = xa + sx * (2.4 + k * 2.6)
        box("niche", (x, FA + 0.23, 3.6), (1.5, 0.1, 4.6), M_PIERRE_S, 0)
        prism("vitre", arch_pts(1.2, 1.5, 4.4), "XZ", FA + 0.16, 0.04, M_VITRE).location.x = x
        ring("cadreOgive", [(u + x, z) for u, z in arch_pts(1.4, 1.4, 4.45)], "XZ", FA + 0.1, 0.14, 0.12, M_STONE)
        box("meneau", (x, FA + 0.13, 3.2), (0.06, 0.06, 3.5), M_STONE, 0)
        box("traverse", (x, FA + 0.13, 3.0), (1.2, 0.06, 0.06), M_STONE, 0)
        box("appui", (x, FA + 0.08, 1.42), (1.7, 0.3, 0.12), M_STONE, 0.015)
    prism("toitAile", [(FA + 0.05, HA + 0.12), (FA + 6.5, HA + 0.12), (FA + 6.5, HA + 3.4)], "YZ", min(xa, xb), la, M_ARDOISE)
    # tourelle d'angle, entre le corps central et l'aile
    tx, ty = sx * (XC_ + 0.15), FA - 0.25
    cone("murTourelle", (tx, ty, 5.6), 1.05, 1.05, 11.2, M_PIERRE_T)
    cone("murTourelleBague", (tx, ty, 11.2), 1.2, 1.2, 0.3, M_STONE)
    cone("murTourelleSocle", (tx, ty, 0.5), 1.18, 1.18, 1.0, M_PIERRE_S)
    cone("toitTourelle", (tx, ty, 13.2), 1.25, 0.03, 3.8, M_ARDOISE)
    for z in (4.2, 8.4):
        box("vitre", (tx, ty - 1.0, z), (0.28, 0.06, 1.1), M_VITRE, 0)
    # applique de part et d'autre du portail
    lx = sx * (PE[0] / 2 + 0.75)
    box("lanterneBras", (lx, FA - 0.3, 2.95), (0.04, 0.5, 0.04), M_IRON, 0)
    box("lanterneToit", (lx, FA - 0.5, 2.9), (0.3, 0.3, 0.05), M_IRON, 0.01)
    box("lanterneVerre", (lx, FA - 0.5, 2.65), (0.22, 0.22, 0.44), M_VERRE, 0)
    box("lanterneFond", (lx, FA - 0.5, 2.41), (0.27, 0.27, 0.04), M_IRON, 0.01)
    ld = bpy.data.lights.new("lanterneL", "POINT")
    ld.energy, ld.color, ld.shadow_soft_size = (60 if HUM else 220), (1.0, 0.6, 0.28), 0.12
    lo = bpy.data.objects.new("lanterneL", ld)
    col.objects.link(lo)
    lo.location = (lx, FA - 0.5, 2.25)
    if HUM:
        ecole("plante", sx * (PE[0] / 2 + 0.85), FA - 0.75, 0, 0, 1.3)

# ------------------------------------------------------------------ clôture : muret, grille de fer, portail du fond
def grille(x0, y0, x1, y1):
    """Barreaux sur un muret, de (x0, y0) à (x1, y1), le long d'un axe."""
    L = math.hypot(x1 - x0, y1 - y0)
    lx, ly = (abs(x1 - x0) + 0.4, 0.4) if y0 == y1 else (0.4, abs(y1 - y0) + 0.4)
    box("murClos", ((x0 + x1) / 2, (y0 + y1) / 2, 0.45), (lx, ly, 0.9), M_PIERRE_T, 0.02)
    box("murClosChaperon", ((x0 + x1) / 2, (y0 + y1) / 2, 0.94), (lx + 0.1, ly + 0.1, 0.08), M_STONE, 0.015)
    n = int(L / 0.22)
    for i in range(n + 1):
        t = i / n
        box("grilleBarreau", (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 1.75), (0.03, 0.03, 1.55), M_IRON, 0)
        cone("grillePointe", (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 2.6), 0.035, 0.0, 0.16, M_IRON, 4)
    for z in (1.15, 2.4):
        box("grilleLisse", ((x0 + x1) / 2, (y0 + y1) / 2, z), (lx - 0.36 if y0 == y1 else 0.04, 0.04 if y0 == y1 else ly - 0.36, 0.04), M_IRON, 0)


GX = ALLEE / 2 + 0.35
grille(X0, YS, -GX - 0.35, YS)
grille(GX + 0.35, YS, X1, YS)
grille(X0, YS, X0, FA + 0.2)
grille(X1, YS, X1, FA + 0.2)
for sx in (-1, 1):                                       # piliers du portail
    box("murPilier", (sx * GX, YS, 1.6), (0.7, 0.7, 3.2), M_PIERRE_T, 0.02)
    box("murPilierChapeau", (sx * GX, YS, 3.27), (0.9, 0.9, 0.14), M_STONE, 0.02)
    sphere("murPilierBoule", (sx * GX, YS, 3.56), 0.24, M_STONE, seg=16)
    for i in range(9):                                   # vantaux du portail, fermés : la sortie n'est pas pour aujourd'hui
        box("grilleBarreau", (sx * (0.12 + i * 0.22), YS, 1.45), (0.03, 0.03, 2.8), M_IRON, 0)
    for z in (0.25, 1.5, 2.75):
        box("grilleLisse", (sx * GX / 2, YS, z), (GX - 0.36, 0.045, 0.045), M_IRON, 0)

# ------------------------------------------------------------------ arbres d'automne, bancs, réverbères
# Dans le jeu, les arbres et les massifs sont ceux, peints, du pack « Végétation + sols » : des images dressées face au
# joueur (web/vegetation), dont la liste part avec les collisions. Ici, des volumes « ombreSeule » tiennent leur place pour
# que la cuisson dessine leur ombre au sol ; export_glb.py ne les cuit pas et ne les exporte pas.
# VEGETATION : [image, x, y, hauteur en m, genre (face : tourné vers le joueur ; fixe : plan orienté), angle].
ESSENCES = ["erable", "chene", "bouleau", "erable", "sorbier", "chene"]
VEGETATION = []
for (ax, ay, s), essence in zip(ARBRES, ESSENCES):
    h = (8.6 if essence == "chene" else 7.6) * s
    VEGETATION.append([essence, ax, ay, round(h, 2), "face"])
    cone("ombreSeuleTronc", (ax, ay, h * 0.22), 0.3 * s, 0.2 * s, h * 0.44, M_ECORCE, 8)
    cone("troncPied", (ax, ay, 0.12), 0.75 * s, 0.7 * s, 0.24, M_PIERRE_S, 12)
    for k in range(9):                                   # le houppier, pour l'ombre portée seulement
        a, d = random.uniform(0, 2 * math.pi), random.uniform(0.2, 0.3 * h)
        sphere("ombreSeuleFeuillage", (ax + math.cos(a) * d, ay + math.sin(a) * d, h * random.uniform(0.5, 0.85)),
               random.uniform(0.11, 0.17) * h, M_FEUILLE[0], (1, 1, 0.8), seg=8)
    for k in range(46 if HUM else 70):                   # feuilles tombées autour du pied
        a, d = random.uniform(0, 2 * math.pi), random.uniform(0.5, 4.2) * s
        x, y = ax + math.cos(a) * d, ay + math.sin(a) * d
        if abs(x) > X1 - 0.5 or y < YS + 0.5 or y > FA - 0.6:
            continue
        f = box("feuille", (x, y, 0.006), (0.11, 0.08, 0.004), random.choice(M_FEUILLE), 0)
        f.rotation_euler = (random.uniform(-0.12, 0.12), random.uniform(-0.12, 0.12), random.uniform(0, 6.28))
for k in range(60):                                      # feuilles poussées par le vent sur l'allée et le parvis
    f = box("feuille", (random.uniform(-XC_ + 0.8, XC_ - 0.8), random.uniform(YS + 1, FA - 0.5), 0.006), (0.11, 0.08, 0.004), random.choice(M_FEUILLE), 0)
    f.rotation_euler = (0, 0, random.uniform(0, 6.28))

for sx, by in ((-1, -24.6), (1, -29.4)):                 # bancs le long de l'allée
    bx = sx * (ALLEE / 2 + 0.75)
    box("bancAssise", (bx, by, 0.45), (0.5, 1.8, 0.06), M_BANC, 0.01)
    box("bancDossier", (bx + sx * 0.25, by, 0.78), (0.05, 1.8, 0.36), M_BANC, 0.01)
    for dy in (-0.75, 0.75):
        box("bancPied", (bx, by + dy, 0.21), (0.46, 0.07, 0.42), M_IRON, 0.005)
        box("bancMontant", (bx + sx * 0.25, by + dy, 0.6), (0.05, 0.07, 0.75), M_IRON, 0.005)
    ecole("corbeille", bx, by + 1.35, 0)

for sx, ly in ((-1, -21.0), (1, -21.0), (-1, -27.0), (1, -27.0), (-1, -33.0), (1, -33.0)):   # réverbères
    lx = sx * (ALLEE / 2 + 0.3)
    cone("reverberePied", (lx, ly, 0.2), 0.14, 0.09, 0.4, M_IRON, 8)
    cone("reverbereFut", (lx, ly, 1.75), 0.05, 0.04, 3.1, M_IRON, 8)
    box("lanterneToit", (lx, ly, 3.72), (0.34, 0.34, 0.05), M_IRON, 0.01)
    cone("lanterneChapeau", (lx, ly, 3.82), 0.12, 0.02, 0.16, M_IRON, 4)
    box("lanterneVerre", (lx, ly, 3.5), (0.24, 0.24, 0.4), M_VERRE, 0)
    box("lanterneFond", (lx, ly, 3.29), (0.3, 0.3, 0.04), M_IRON, 0.01)
    ld = bpy.data.lights.new("reverbereL", "POINT")
    ld.energy, ld.color, ld.shadow_soft_size = (45 if HUM else 260), (1.0, 0.6, 0.28), 0.14
    lo = bpy.data.objects.new("reverbereL", ld)
    col.objects.link(lo)
    lo.location = (lx, ly, 3.12)

# massifs : haies le long des murets, buis et lierre au pied de la façade, fougères et herbes au pied des arbres
MASSIFS = [("buis", -5.7, FA - 0.9, 1.1), ("buis", 5.7, FA - 0.9, 1.1), ("lierre", -6.9, FA - 0.45, 0.7), ("lierre", 6.9, FA - 0.45, 0.7),
           ("arbuste-dore", -13.6, -19.6, 1.3), ("berberis", 13.4, -19.9, 1.1), ("rochers", -13.2, -26.8, 0.8), ("rochers", 12.6, -28.6, 0.7),
           ("berberis", -8.4, YS + 1.3, 1.1), ("arbuste-dore", 8.8, YS + 1.3, 1.3), ("graminee", -4.2, YS + 1.2, 1.0), ("graminee", 4.4, YS + 1.2, 1.0),
           ("feuilles", -7.6, -24.6, 0.4), ("feuilles", 8.2, -26.4, 0.4), ("feuilles", -9.8, -33.6, 0.4), ("feuilles", 4.6, -31.6, 0.4)]
for (ax, ay, s), plantes in zip(ARBRES, (("fougere", "herbes"), ("herbes", "fougere"), ("fougere", "graminee"), ("herbes",), ("fougere",), ("herbes", "fougere"))):
    for k, pl in enumerate(plantes):
        a = 0.9 + k * 2.6 + ax
        MASSIFS.append((pl, ax + math.cos(a) * 1.7 * s, ay + math.sin(a) * 1.7 * s, 0.75 if pl == "fougere" else 0.6))
for nom, x, y, h in MASSIFS:
    VEGETATION.append([nom, round(x, 2), round(y, 2), h, "face"])
    if nom != "feuilles":
        sphere("ombreSeuleMassif", (x, y, h * 0.45), h * 0.5, M_FEUILLE[0], (1.2, 1.2, 0.9), seg=8)
for sx in (-1, 1):                                       # haies taillées, parallèles aux murets latéraux
    for k in range(7):
        y = -20.4 - k * 2.5
        VEGETATION.append(["haie", sx * (X1 - 1.0), y, 1.25, "fixe", 90])
        box("ombreSeuleHaie", (sx * (X1 - 0.9), y, 0.6), (0.7, 2.4, 1.2), M_FEUILLE[0], 0)

# ------------------------------------------------------------------ lumière : fin d'après-midi d'automne (humain), lune (fantôme)
world = bpy.data.worlds.new("monde")
world.use_nodes = True
sc.world = world
bg = world.node_tree.nodes["Background"]
d = bpy.data.lights.new("soleil", "SUN")
so = bpy.data.objects.new("soleil", d)
col.objects.link(so)
if HUM:   # le soleil de 16 h vient du sud-ouest et dore la façade
    direction, d.color, d.energy, d.angle = (0.62, 0.7, -0.4), (1.0, 0.72, 0.44), 6.0, math.radians(1.6)
    bg.inputs["Color"].default_value = (0.62, 0.7, 0.95, 1)
    bg.inputs["Strength"].default_value = 0.9
else:
    direction, d.color, d.energy, d.angle = (0.5, 0.7, -0.6), (0.5, 0.66, 1.0), 2.2, math.radians(1.5)
    bg.inputs["Color"].default_value = (0.09, 0.13, 0.22, 1)
    bg.inputs["Strength"].default_value = 0.25
so.rotation_euler = Vector(direction).normalized().to_track_quat("-Z", "Y").to_euler()

# attendus par export_glb.py (pas de brume ni de plan de ciel à l'extérieur)
vol = box("brume", (0, YS - 30, -20), (0.1, 0.1, 0.1), None, 0)
vol.hide_render = True
sky = None
cutter = None

# ------------------------------------------------------------------ caméra d'aperçu : depuis la grille, vers la façade
cd = bpy.data.cameras.new("cam")
cd.lens = 20
cd.sensor_width = 36
cam = bpy.data.objects.new("cam", cd)
col.objects.link(cam)
cam.location = (2.4, YS + 3.0, 1.7)
cam.rotation_euler = (Vector((-0.6, FA, 5.6)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam

sc.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "METAL"
prefs.get_devices()
for dv in prefs.devices:
    dv.use = True
sc.cycles.device = "CPU" if os.environ.get("CPU") else "GPU"      # CPU=1 : aperçu sans toucher à la carte graphique
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.sample_clamp_indirect = 8.0
sc.render.resolution_x, sc.render.resolution_y = W, Hh
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = -0.9 if HUM else 1.2
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("RENDU", OUT)
