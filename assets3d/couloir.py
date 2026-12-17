"""Couloir de l'école — une seule géométrie, deux époques (Cycles).
Usage : Blender -b -P couloir.py -- out.png <fantome|humain> W H SAMPLES
"""
import bpy, bmesh, math, sys, random, os
from mathutils import Vector

# Pour le jeu : l'horloge est animée par le moteur (boucle 9 h – 16 h), on ne cuit pas ses aiguilles.
AIGUILLES = os.environ.get("AIGUILLES", "1") == "1"
# Porte de la salle de classe (mur droit, y = 7.5) : percée dans le mur, battant séparé pour pouvoir l'ouvrir dans le jeu.
PORTE_CLASSE_Y = 7.5
PORTE_BIBLIO_Y = 18.2
BATTANTS = {PORTE_CLASSE_Y: "Classe", PORTE_BIBLIO_Y: "Biblio"}   # portes que le jeu ouvre
ARCHE_HALL = (2.8, 0.0, 2.7)        # passage vers le hall d'entrée (largeur, appui, naissance de l'arc)

argv = sys.argv[sys.argv.index("--") + 1:]
OUT, WORLD, W, Hh, SAMPLES = argv[0], argv[1], int(argv[2]), int(argv[3]), int(argv[4])
HUM = WORLD == "humain"
random.seed(4)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
col = sc.collection

# ------------------------------------------------------------------ matières
# Monde fantôme : tout le décor est désaturé vers un gris bleuté et garde les marques de l'incendie.
# PROPOSITION — le feu est parti de l'horloge du fond du couloir, à 16 h (l'heure où elle s'est arrêtée) : la suie est
# donc la plus dense autour de ce point, et s'éclaircit en s'éloignant. Les coordonnées sont celles de la scène, pour que
# les traces se suivent d'un objet à l'autre et d'une pièce à l'autre.
FOYER = (0.0, 29.9, 3.8)
FEU = float(os.environ.get("FEU", "1.0")) if "os" in globals() else 1.0     # intensité générale des traces (0 : aucune)


def fantomiser(m, feu=0.6, sat=0.32, val=1.0):
    """Désature, refroidit et noircit par endroits la couleur d'un matériau (monde fantôme seulement)."""
    if HUM or m.get("fantome"):
        return m
    m["fantome"] = True
    nt = m.node_tree
    b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if not b:
        return m
    hs = nt.nodes.new("ShaderNodeHueSaturation")
    hs.inputs["Saturation"].default_value = sat
    hs.inputs["Value"].default_value = val               # le papier, jauni et enfumé, ne reste pas blanc
    lien = b.inputs["Base Color"].links
    if lien:
        nt.links.new(lien[0].from_socket, hs.inputs["Color"])
    else:
        hs.inputs["Color"].default_value = b.inputs["Base Color"].default_value
    froid = nt.nodes.new("ShaderNodeMix")
    froid.data_type, froid.blend_type = "RGBA", "MULTIPLY"
    froid.inputs[0].default_value = 1.0
    froid.inputs[7].default_value = (0.88, 0.96, 1.12, 1)
    nt.links.new(hs.outputs["Color"], froid.inputs[6])
    geo = nt.nodes.new("ShaderNodeNewGeometry")

    def bruit(echelle, detail, lo, hi, fort):
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = echelle
        n.inputs["Detail"].default_value = detail
        n.inputs["Roughness"].default_value = 0.65
        nt.links.new(geo.outputs["Position"], n.inputs["Vector"])
        r = nt.nodes.new("ShaderNodeMapRange")
        r.inputs["From Min"].default_value, r.inputs["From Max"].default_value = lo, hi
        r.inputs["To Min"].default_value, r.inputs["To Max"].default_value = 0.0, fort
        nt.links.new(n.outputs["Fac"], r.inputs["Value"])
        return r.outputs["Result"]

    voile = bruit(0.45, 4, 0.5, 0.8, 0.5 * FEU)                 # voile de suie, large et léger
    brule = bruit(1.7, 8, 0.63, 0.71, min(1.0, feu * FEU))      # plaques carbonisées, nettes et locales
    d = nt.nodes.new("ShaderNodeVectorMath")
    d.operation = "DISTANCE"
    d.inputs[1].default_value = FOYER
    nt.links.new(geo.outputs["Position"], d.inputs[0])
    pres = nt.nodes.new("ShaderNodeMapRange")                    # près du foyer : presque tout est noir
    pres.inputs["From Min"].default_value, pres.inputs["From Max"].default_value = 1.5, 11.0
    pres.inputs["To Min"].default_value, pres.inputs["To Max"].default_value = 0.92 * min(1.0, FEU), 0.0
    nt.links.new(d.outputs["Value"], pres.inputs["Value"])
    grain = bruit(2.6, 6, 0.3, 0.7, 1.0)
    foyer = nt.nodes.new("ShaderNodeMath")
    foyer.operation = "MULTIPLY"
    nt.links.new(pres.outputs["Result"], foyer.inputs[0])
    nt.links.new(grain, foyer.inputs[1])
    m1 = nt.nodes.new("ShaderNodeMath")
    m1.operation = "MAXIMUM"
    nt.links.new(voile, m1.inputs[0])
    nt.links.new(brule, m1.inputs[1])
    m2 = nt.nodes.new("ShaderNodeMath")
    m2.operation = "MAXIMUM"
    m2.use_clamp = True
    nt.links.new(m1.outputs[0], m2.inputs[0])
    nt.links.new(foyer.outputs[0], m2.inputs[1])
    suie = nt.nodes.new("ShaderNodeMix")
    suie.data_type = "RGBA"
    suie.inputs[7].default_value = (0.007, 0.007, 0.009, 1)
    nt.links.new(m2.outputs[0], suie.inputs[0])
    nt.links.new(froid.outputs[2], suie.inputs[6])
    nt.links.new(suie.outputs[2], b.inputs["Base Color"])
    return m


def mat(name, base, rough=0.6, metal=0.0, bump=0.0, bump_scale=30.0, var=0.0, emit=None, emit_s=0.0, feu=None, sat=0.32):
    """feu : force des plaques brûlées dans le monde fantôme (papier et bois brûlent plus que la pierre et le fer).
    sat : part de couleur gardée chez les fantômes ; plus haut pour ce qui doit rester reconnaissable (indices)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = emit_s
    if bump or var:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = bump_scale
        n.inputs["Detail"].default_value = 8
        n.inputs["Roughness"].default_value = 0.6
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump")
            bp.inputs["Strength"].default_value = bump
            bp.inputs["Distance"].default_value = 0.02
            nt.links.new(n.outputs["Fac"], bp.inputs["Height"])
            nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        if var:
            n2 = nt.nodes.new("ShaderNodeTexNoise")
            n2.inputs["Scale"].default_value = 1.3
            n2.inputs["Detail"].default_value = 6
            nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
            mx = nt.nodes.new("ShaderNodeMix")
            mx.data_type = "RGBA"
            mx.inputs[6].default_value = (*base, 1)
            mx.inputs[7].default_value = (*[c * (1 - var) for c in base], 1)
            nt.links.new(n2.outputs["Fac"], mx.inputs[0])
            nt.links.new(mx.outputs[2], b.inputs["Base Color"])
            # rugosité qui varie : reflets cassés
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.inputs["To Min"].default_value = max(0.05, rough - 0.15)
            mr.inputs["To Max"].default_value = min(1.0, rough + 0.2)
            nt.links.new(n2.outputs["Fac"], mr.inputs["Value"])
            nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    if not emit:
        if feu is None:
            feu = 0.35 if metal > 0.5 else 0.95 if any(k in name.lower() for k in ("papier", "page", "bois", "banc", "liege", "cuir", "affiche", "plaid", "sac")) else 0.6
        fantomiser(m, feu, sat, 0.62 if any(k in name.lower() for k in ("papier", "page")) else 1.0)
    return m


def mat_floor():
    m = bpy.data.materials.new("sol")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 2.2
    noise.inputs["Detail"].default_value = 9
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
    fine = nt.nodes.new("ShaderNodeTexNoise")
    fine.inputs["Scale"].default_value = 60
    fine.inputs["Detail"].default_value = 6
    nt.links.new(tc.outputs["Object"], fine.inputs["Vector"])
    if HUM:
        tex = nt.nodes.new("ShaderNodeTexBrick")
        tex.offset = 0.5
        tex.inputs["Scale"].default_value = 1.0
        tex.inputs["Color1"].default_value = (0.42, 0.22, 0.10, 1)
        tex.inputs["Color2"].default_value = (0.33, 0.16, 0.07, 1)
        tex.inputs["Mortar"].default_value = (0.10, 0.05, 0.02, 1)
        tex.inputs["Mortar Size"].default_value = 0.006
        tex.inputs["Brick Width"].default_value = 2.2
        tex.inputs["Row Height"].default_value = 0.2
        base_r = 0.28
    else:
        tex = nt.nodes.new("ShaderNodeTexChecker")
        tex.inputs["Scale"].default_value = 1.6
        tex.inputs["Color1"].default_value = (0.20, 0.22, 0.24, 1)
        tex.inputs["Color2"].default_value = (0.035, 0.04, 0.05, 1)
        base_r = 0.16
    nt.links.new(tc.outputs["Object"], tex.inputs["Vector"])
    mx = nt.nodes.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    mx.blend_type = "MULTIPLY"
    mx.inputs[0].default_value = 0.55
    nt.links.new(tex.outputs["Color"], mx.inputs[6])
    nt.links.new(noise.outputs["Color"], mx.inputs[7])
    nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = base_r
    mr.inputs["To Max"].default_value = base_r + 0.4
    nt.links.new(noise.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.04 if HUM else 0.12
    nt.links.new(fine.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return fantomiser(m, 0.7)


if HUM:
    M_PLASTER = mat("platre", (0.80, 0.70, 0.52), 0.85, bump=0.08, bump_scale=90, var=0.14)
    M_STONE = mat("pierre", (0.62, 0.55, 0.44), 0.8, bump=0.12, bump_scale=60, var=0.2)
    M_WOOD = mat("bois", (0.30, 0.17, 0.08), 0.45, bump=0.2, bump_scale=18, var=0.3)
    M_DOOR = mat("porte", (0.05, 0.17, 0.11), 0.4, bump=0.1, var=0.15)
    M_CEIL = mat("plafond", (0.85, 0.80, 0.70), 0.9, bump=0.2, var=0.1)
else:
    M_PLASTER = mat("platre", (0.16, 0.19, 0.21), 0.9, bump=0.45, bump_scale=40, var=0.45)
    M_STONE = mat("pierre", (0.20, 0.21, 0.22), 0.85, bump=0.6, bump_scale=22, var=0.35)
    M_WOOD = mat("bois", (0.045, 0.035, 0.03), 0.5, bump=0.3, bump_scale=18, var=0.4)
    M_DOOR = mat("porte", (0.03, 0.03, 0.035), 0.45, bump=0.2, var=0.3)
    M_CEIL = mat("plafond", (0.07, 0.075, 0.08), 0.9, bump=0.3, var=0.3)
M_FLOOR = mat_floor()
M_IRON = mat("fer", (0.02, 0.02, 0.022), 0.4, metal=1.0, var=0.3)
M_BRASS = mat("laiton", (0.55, 0.38, 0.12), 0.3, metal=1.0, var=0.25)
M_WAX = mat("cire", (0.85, 0.80, 0.68), 0.5)
M_FLAME = mat("flamme", (1, 0.5, 0.1), 0.5, emit=(1.0, 0.42, 0.08), emit_s=60)
M_FACE = mat("cadran", (0.9, 0.86, 0.75), 0.5, emit=(0.9, 0.86, 0.75), emit_s=0.15 if HUM else 0.5)
M_PAPER = [mat(f"papier{i}", c, 0.8) for i, c in enumerate([(0.9, 0.86, 0.75), (0.75, 0.3, 0.15), (0.12, 0.35, 0.24), (0.8, 0.58, 0.1), (0.85, 0.82, 0.8)])]
LOCKER_COLS = [(0.72, 0.47, 0.05), (0.06, 0.22, 0.14), (0.72, 0.47, 0.05), (0.50, 0.14, 0.06), (0.72, 0.47, 0.05), (0.06, 0.22, 0.14)]
# chez les fantômes, la peinture des casiers est ternie et enfumée
M_LOCK = [mat(f"casier{i}", c if HUM else tuple(v * 0.3 for v in c), 0.38 if HUM else 0.6, metal=0.0, bump=0.05 if HUM else 0.25, var=0.22 if HUM else 0.5, feu=0.95)
          for i, c in enumerate(LOCKER_COLS)]
M_DARK = mat("noir", (0.01, 0.01, 0.01), 0.6)


# ------------------------------------------------------------------ géométrie
def add(me, name, m, bevel=0.0, smooth=False):
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    if m:
        me.materials.append(m)
    if bevel:
        md = ob.modifiers.new("bev", "BEVEL")
        md.width = bevel
        md.segments = 2
        md.limit_method = "ANGLE"
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return ob


def box(name, c, s, m, bevel=0.012):
    """Boîte de taille s centrée en c. Son origine est son centre : une rotation la fait pivoter sur place."""
    x = y = z = 0.0
    a, b, d = s[0] / 2, s[1] / 2, s[2] / 2
    v = [(x-a, y-b, z-d), (x+a, y-b, z-d), (x+a, y+b, z-d), (x-a, y+b, z-d),
         (x-a, y-b, z+d), (x+a, y-b, z+d), (x+a, y+b, z+d), (x-a, y+b, z+d)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    ob = add(me, name, m, bevel)
    ob.location = c
    return ob


def cyl(name, c, r, h, m, axis="Z", seg=32, smooth=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = add(me, name, m, smooth=smooth)
    ob.location = c
    if axis == "X":
        ob.rotation_euler = (0, math.pi / 2, 0)
    if axis == "Y":
        ob.rotation_euler = (math.pi / 2, 0, 0)
    return ob


def arch_pts(w, sill, spring, n=14):
    """Profil d'ogive dans le plan (u, z), centré sur u = 0."""
    pts = [(-w / 2, sill), (w / 2, sill), (w / 2, spring)]
    for i in range(1, n + 1):           # arc droit, centre (-w/2, spring)
        a = math.radians(60 * i / n)
        pts.append((-w / 2 + w * math.cos(a), spring + w * math.sin(a)))
    for i in range(n - 1, 0, -1):       # arc gauche, centre (w/2, spring)
        a = math.radians(60 * i / n)
        pts.append((w / 2 - w * math.cos(a), spring + w * math.sin(a)))
    pts.append((-w / 2, spring))
    return pts


def prism(name, pts2d, plane, pos, depth, m, bevel=0.0):
    """Extrude un profil. plane 'YZ' : profil (y, z) extrudé en x ; 'XZ' : (x, z) extrudé en y."""
    bm = bmesh.new()
    vs = []
    for u, z in pts2d:
        vs.append(bm.verts.new((pos, u, z) if plane == "YZ" else (u, pos, z)))
    f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    dv = Vector((depth, 0, 0)) if plane == "YZ" else Vector((0, depth, 0))
    bmesh.ops.translate(bm, vec=dv, verts=[e for e in ext["geom"] if isinstance(e, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return add(me, name, m, bevel)


def ring(name, pts2d, plane, pos, depth, thick, m):
    """Cadre qui suit un profil (dormant de fenêtre ou de porte)."""
    cu = sum(p[0] for p in pts2d) / len(pts2d)
    cz = sum(p[1] for p in pts2d) / len(pts2d)
    inner = []
    for u, z in pts2d:
        d = math.hypot(u - cu, z - cz)
        k = (d - thick) / d
        inner.append((cu + (u - cu) * k, cz + (z - cz) * k))
    bm = bmesh.new()
    n = len(pts2d)

    def V(u, z, off):
        return bm.verts.new((pos + off, u, z) if plane == "YZ" else (u, pos + off, z))
    o0 = [V(u, z, 0) for u, z in pts2d]
    i0 = [V(u, z, 0) for u, z in inner]
    o1 = [V(u, z, depth) for u, z in pts2d]
    i1 = [V(u, z, depth) for u, z in inner]
    for k in range(n):
        j = (k + 1) % n
        bm.faces.new((o0[k], o0[j], i0[j], i0[k]))
        bm.faces.new((o1[k], i1[k], i1[j], o1[j]))
        bm.faces.new((o0[k], o1[k], o1[j], o0[j]))
        bm.faces.new((i0[k], i0[j], i1[j], i1[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return add(me, name, m)


# ------------------------------------------------------------------ détails (tous tirés du moodboard)
M_CUIR = [mat(f"cuir{i}", c, 0.55, bump=0.15, bump_scale=60, var=0.3)
          for i, c in enumerate([(0.28, 0.05, 0.04), (0.05, 0.14, 0.09), (0.16, 0.09, 0.04), (0.05, 0.07, 0.16)])]
M_PAGE = mat("page", (0.82, 0.76, 0.6), 0.8, var=0.12)
M_SAC = [mat("sacVert", (0.05, 0.2, 0.13), 0.7, bump=0.2, bump_scale=200), mat("sacNoir", (0.02, 0.02, 0.025), 0.7, bump=0.2, bump_scale=200)]


def sphere(name, c, r, m, scale=(1, 1, 1), seg=16):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = add(me, name, m, smooth=True)
    ob.location = c
    ob.scale = scale
    return ob


def bougie_allumee(x, y, z, energie, h=0.14):
    cyl("bougie", (x, y, z + h / 2), 0.014, h, M_WAX)
    sphere("flamme", (x, y, z + h + 0.03), 0.012, M_FLAME, (1, 1, 2.4))
    if energie:
        ld = bpy.data.lights.new("bougieL", "POINT")
        ld.energy = energie
        ld.color = (1.0, 0.45, 0.12)
        ld.shadow_soft_size = 0.04
        lo = bpy.data.objects.new("bougieL", ld)
        col.objects.link(lo)
        lo.location = (x + 0.06, y, z + h + 0.05)


def chandelier(x, y, z):
    cyl("candPied", (x, y, z + 0.008), 0.075, 0.016, M_BRASS)
    cyl("candPied2", (x, y, z + 0.03), 0.04, 0.03, M_BRASS)
    cyl("candTige", (x, y, z + 0.19), 0.011, 0.3, M_BRASS)
    sphere("candNoeud", (x, y, z + 0.2), 0.024, M_BRASS)
    box("candBras", (x, y, z + 0.3), (0.018, 0.3, 0.014), M_BRASS, 0.004)
    for dy, dz, e in ((-0.14, 0.31, 0), (0.0, 0.35, 14), (0.14, 0.31, 0)):
        cyl("candCoupe", (x, y + dy, z + dz), 0.03, 0.012, M_BRASS)
        bougie_allumee(x, y + dy, z + dz + 0.006, e)


def pile(x, y, z, n, mats, s=(0.2, 0.28, 0.045)):
    for i in range(n):
        k = random.uniform(0.85, 1.0)
        h = s[2] * random.uniform(0.8, 1.3)
        rz = random.uniform(-0.35, 0.35)
        loc = (x + random.uniform(-0.015, 0.015), y + random.uniform(-0.015, 0.015), z + h / 2)
        b = box("livre", (0, 0, 0), (s[0] * k, s[1] * k, h), random.choice(mats), 0.004)
        t = box("tranche", (0, 0, 0), (s[0] * k * 0.96, s[1] * k * 0.96, h * 0.7), M_PAGE, 0)
        for o, dec in ((b, 0.0), (t, 0.012)):     # la tranche des pages dépasse du côté opposé au dos
            o.location = (loc[0] + dec * math.cos(rz), loc[1] + dec * math.sin(rz), loc[2])
            o.rotation_euler = (0, 0, rz)
        z += h
    return z

def sac(x, y, z, m):
    box("sacCorps", (x, y, z + 0.21), (0.17, 0.30, 0.42), m, 0.05)
    box("sacPoche", (x - 0.1, y, z + 0.14), (0.06, 0.22, 0.2), m, 0.025)
    box("sacPoignee", (x, y, z + 0.435), (0.03, 0.09, 0.03), M_DARK, 0.008)


# ------------------------------------------------------------------ mobilier du pack « École de quartier » (assets3d/ecole/*.glb)
# Modèles fournis par l'équipe, en mètres, face avant vers -Y. Importés une fois, puis copiés ; chez les fantômes,
# leurs couleurs sont assombries et refroidies pour rester dans la même lumière que le reste du lycée.
_ECOLE = {}


def _ecole_source(nom):
    if nom not in _ECOLE:
        avant = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else _ICI, "ecole", nom + ".glb"))
        neufs = [o for o in bpy.data.objects if o not in avant]
        mesh = next(o for o in neufs if o.type == "MESH")
        mw = mesh.matrix_world.copy()
        mesh.parent = None
        mesh.matrix_world = mw
        for o in neufs:
            if o is not mesh:
                bpy.data.objects.remove(o, do_unlink=True)
        if not HUM:
            for m in mesh.data.materials:
                if m and m.use_nodes and not m.get("terni"):
                    m["terni"] = True
                    nt = m.node_tree
                    b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
                    if not b:
                        continue
                    mix = nt.nodes.new("ShaderNodeMix")
                    mix.data_type = "RGBA"
                    mix.blend_type = "MULTIPLY"
                    mix.inputs[0].default_value = 1.0
                    mix.inputs[7].default_value = (0.32, 0.34, 0.4, 1)
                    lien = b.inputs["Base Color"].links
                    if lien:
                        nt.links.new(lien[0].from_socket, mix.inputs[6])
                    else:
                        mix.inputs[6].default_value = b.inputs["Base Color"].default_value
                    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
                    fantomiser(m, 0.8)
        mesh.hide_render = True
        mesh.hide_viewport = True
        for c in mesh.users_collection:
            c.objects.unlink(mesh)
        _ECOLE[nom] = mesh
    return _ECOLE[nom]


M_CENDRE = mat("cendre", (0.2, 0.2, 0.21), 1.0, bump=0.7, bump_scale=70, var=0.55, feu=0.3)


def cendre(x, y, z=0.0, r=0.14):
    """Petit dépôt de cendre : un tas aplati et quelques éclats autour (monde fantôme seulement)."""
    if HUM:
        return
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=9, radius1=r, radius2=r * 0.25, depth=r * 0.3)
    for v in bm.verts:
        v.co.x += random.uniform(-0.18, 0.18) * r
        v.co.y += random.uniform(-0.18, 0.18) * r
    me = bpy.data.meshes.new("cendreTas")
    bm.to_mesh(me)
    bm.free()
    ob = add(me, "cendreTas", M_CENDRE, smooth=True)
    ob.location = (x, y, z + r * 0.15)
    ob.rotation_euler = (0, 0, random.uniform(0, 6.28))
    for k in range(random.randint(3, 6)):
        a, d = random.uniform(0, 6.28), random.uniform(1.1, 2.2) * r
        e = box("cendreEclat", (x + math.cos(a) * d, y + math.sin(a) * d, z + 0.004), (r * random.uniform(0.15, 0.4), r * random.uniform(0.1, 0.25), 0.008), M_CENDRE, 0)
        e.rotation_euler = (0, 0, random.uniform(0, 6.28))


def amas(x, y, r, z=0.0):
    """Grand amas de cendre, là où le feu a le plus pris : dôme bas, éclats et débris calcinés. Ces amas sont ceux
    que le jeu fait disparaître quand la pièce est réparée (tout objet « cendre… » part dans un maillage à part)."""
    if HUM:
        return
    bm = bmesh.new()
    g = bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r)
    for v in g["verts"]:
        k = 1 + random.uniform(-0.16, 0.16)
        v.co.x *= k
        v.co.y *= k * 0.85
        v.co.z = max(0.0, v.co.z) * 0.16 * (1 + random.uniform(-0.3, 0.3))
    me = bpy.data.meshes.new("cendreAmas")
    bm.to_mesh(me)
    bm.free()
    ob = add(me, "cendreAmas", M_CENDRE, smooth=True)
    ob.location = (x, y, z + 0.004)
    ob.rotation_euler = (0, 0, random.uniform(0, 6.28))
    for k in range(int(26 * r) + 8):                      # éclats projetés autour
        a, d = random.uniform(0, 6.28), r * random.uniform(0.9, 1.9)
        e = box("cendreEclat", (x + math.cos(a) * d, y + math.sin(a) * d, z + 0.005), (random.uniform(0.03, 0.09), random.uniform(0.02, 0.06), 0.01), M_CENDRE, 0)
        e.rotation_euler = (0, 0, random.uniform(0, 6.28))
    for k in range(3):                                    # morceaux de bois calciné pris dans le tas
        a, d = random.uniform(0, 6.28), r * random.uniform(0.1, 0.6)
        e = box("cendreDebris", (x + math.cos(a) * d, y + math.sin(a) * d, z + 0.05), (random.uniform(0.18, 0.4), 0.05, 0.04), M_DARK, 0.004)
        e.rotation_euler = (random.uniform(-0.2, 0.2), random.uniform(-0.25, 0.25), random.uniform(0, 6.28))


def cendres_piece(x0, x1, y0, y1, n, dessus=()):
    """n dépôts au sol, le long des murs et dans les angles, plus ceux posés sur des meubles : (x, y, z)."""
    if HUM:
        return
    for k in range(n):
        if random.random() < 0.5:
            x, y = random.choice((x0 + random.uniform(0.25, 0.7), x1 - random.uniform(0.25, 0.7))), random.uniform(y0 + 0.3, y1 - 0.3)
        else:
            x, y = random.uniform(x0 + 0.3, x1 - 0.3), random.choice((y0 + random.uniform(0.25, 0.7), y1 - random.uniform(0.25, 0.7)))
        cendre(x, y, 0.0, random.uniform(0.09, 0.2))
    for x, y, z in dessus:
        cendre(x, y, z, random.uniform(0.05, 0.09))


def ecole(nom, x, y, z=0.0, rz=0.0, s=1.0):
    """Pose un modèle du pack : origine à la base, rz en degrés (0 : face vers -Y)."""
    o = _ecole_source(nom).copy()
    o.data = o.data.copy()
    o.name = "ecole_" + nom
    o.hide_render = o.hide_viewport = False
    col.objects.link(o)
    o.location = (x, y, z)
    o.rotation_mode = "XYZ"                 # l'import glTF laisse les objets en quaternions : l'angle serait ignoré
    o.rotation_euler = (0, 0, math.radians(rz))
    o.scale = (s, s, s)
    return o


# dimensions
CW, CH, L = 5.2, 4.7, 30.0          # largeur, hauteur, longueur
XL, XR = -CW / 2, CW / 2
WT = 0.7                             # épaisseur du mur
WIN_W, SILL, SPRING = 1.7, 1.05, 2.75
WIN_Y = [3.2 + i * 4.3 for i in range(7)]

# sol, plafond
box("sol", (0, L / 2, -0.1), (CW + 2 * WT, L + 4, 0.2), M_FLOOR, 0)
box("plafond", (0, L / 2, CH + 0.1), (CW + 2 * WT, L + 4, 0.2), M_CEIL, 0)
# poutres
for i in range(15):
    box(f"poutre{i}", (0, 1.0 + i * 2.15, CH - 0.16), (CW, 0.24, 0.32), M_WOOD, 0.02)
for x in (XL + 0.14, XR - 0.14):
    box("sabliere", (x, L / 2, CH - 0.2), (0.28, L, 0.4), M_WOOD, 0.02)

# mur gauche percé d'ogives
wall = box("murG", (XL - WT / 2, L / 2, CH / 2), (WT, L + 4, CH), M_STONE, 0)
cut_pts = arch_pts(WIN_W, SILL, SPRING)
cutters = []
for y in WIN_Y:
    c = prism("cut", [(u + y, z) for u, z in cut_pts], "YZ", XL - WT - 0.2, WT + 0.4, None)
    cutters.append(c)
ctx = {"active_object": cutters[0], "selected_editable_objects": cutters}
with bpy.context.temp_override(**ctx):
    bpy.ops.object.join()
cutter = cutters[0]
cutter.hide_render = True
cutter.display_type = "WIRE"
bo = wall.modifiers.new("bool", "BOOLEAN")
bo.object = cutter
bo.solver = "EXACT"
# enduit intérieur : fine peau de plâtre devant la pierre, percée pareil
skin = box("enduitG", (XL + 0.01, L / 2, CH / 2), (0.02, L + 4, CH), M_PLASTER, 0)
b2 = skin.modifiers.new("bool", "BOOLEAN")
b2.object = cutter
b2.solver = "EXACT"

for y in WIN_Y:
    pts = [(u + y, z) for u, z in cut_pts]
    ring("dormant", pts, "YZ", XL - WT * 0.55, 0.09, 0.09, M_IRON if not HUM else M_WOOD)
    fm = M_IRON if not HUM else M_WOOD
    box("meneau", (XL - WT * 0.5, y, (SILL + SPRING + 1.3) / 2), (0.06, 0.06, SPRING + 1.3 - SILL), fm, 0.005)
    for z in (SPRING, 1.9):
        box("traverse", (XL - WT * 0.5, y, z), (0.05, WIN_W, 0.05), fm, 0.005)
    if not HUM:  # résille de plomb
        for k in range(1, 6):
            box("plomb", (XL - WT * 0.5, y, SILL + k * 0.28), (0.015, WIN_W, 0.015), M_IRON, 0)
        for u in (-0.42, 0.42):
            box("plomb", (XL - WT * 0.5, y + u, (SILL + SPRING) / 2 + 0.3), (0.015, 0.015, SPRING - SILL + 0.6), M_IRON, 0)
    box("appui", (XL + 0.06, y, SILL - 0.04), (0.22, WIN_W + 0.3, 0.08), M_STONE, 0.015)

# mur droit et mur du fond
murD = box("murD", (XR + WT / 2, L / 2, CH / 2), (WT, L + 4, CH), M_PLASTER, 0)
# baies des portes de la classe et de la bibliothèque, traversant tout le mur (même profil que le battant)
def percer(obj, coupe):
    bb = obj.modifiers.new("baie", "BOOLEAN")
    bb.object = coupe
    bb.solver = "EXACT"
    with bpy.context.temp_override(object=obj, active_object=obj):
        bpy.ops.object.modifier_apply(modifier="baie")
    bpy.data.objects.remove(coupe, do_unlink=True)


for y in BATTANTS:
    percer(murD, prism("baie", [(u + y, z) for u, z in arch_pts(1.25, -0.1, 2.05)], "YZ", XR - 0.3, WT + 0.6, None))
box("murFond", (0, L + WT / 2, CH / 2), (CW + 2 * WT, WT, CH), M_PLASTER, 0)
# mur du départ : une grande arche donne sur le hall d'entrée
murDos = box("murDos", (0, -2.2, CH / 2), (CW + 2 * WT, 0.4, CH), M_PLASTER, 0)
percer(murDos, prism("baie", arch_pts(*ARCHE_HALL), "XZ", -2.6, 0.8, None))
ring("cadreHall", arch_pts(ARCHE_HALL[0] + 0.3, -0.05, ARCHE_HALL[2]), "XZ", -2.05, 0.1, 0.15, M_STONE)


def le_long(nom, x, z, ep, h, m, bev, marge=0.8):
    """Élément courant le long du mur droit, interrompu devant les portes qui s'ouvrent."""
    bornes = [0.0] + [v for y in sorted(BATTANTS) for v in (y - marge, y + marge)] + [L]
    for y0, y1 in zip(bornes[0::2], bornes[1::2]):
        box(nom, (x, (y0 + y1) / 2, z), (ep, y1 - y0, h), m, bev)


# plinthes et cimaise
box("plinthe", (XL + 0.03, L / 2, 0.11), (0.06, L, 0.22), M_WOOD, 0.01)
le_long("plinthe", XR - 0.03, 0.11, 0.06, 0.22, M_WOOD, 0.01)
box("cimaise", (XR - 0.03, L / 2, 3.25), (0.06, L, 0.07), M_WOOD, 0.01)

# porte du fond + horloge à 15 h 59
dpts = arch_pts(1.9, 0.0, 1.55)
prism("porteFond", dpts, "XZ", L - 0.06, 0.08, M_DOOR, 0.01)
ring("cadreFond", arch_pts(2.2, -0.05, 1.55), "XZ", L - 0.16, 0.16, 0.17, M_WOOD)
box("battement", (0, L - 0.09, 1.25), (0.05, 0.05, 2.5), M_WOOD, 0.005)
for x in (-0.12, 0.12):
    cyl("poignee", (x, L - 0.14, 1.05), 0.03, 0.06, M_BRASS, "Y")
ckz = 4.0
cyl("horlogeBord", (0, L - 0.08, ckz), 0.36, 0.12, M_BRASS, "Y", 48)
cyl("horlogeCadran", (0, L - 0.145, ckz), 0.31, 0.01, M_FACE, "Y", 48)
for ang, ln, wd in (((3 + 59 / 60) * 30, 0.17, 0.045), (59 * 6, 0.27, 0.028)) if AIGUILLES else ():
    h = box("aiguille", (0, 0, ln / 2), (wd, 0.008, ln), M_DARK, 0)
    e = bpy.data.objects.new("pivot", None)
    col.objects.link(e)
    e.location = (0, L - 0.16, ckz)
    h.parent = e
    e.rotation_euler = (0, math.radians(ang), 0)    # vu depuis -Y : sens horaire

# mur droit : portes de classe en ogive (les deux époques)
DOOR_Y = [7.5, 18.2]
for y in DOOR_Y:
    p = [(u + y, z) for u, z in arch_pts(1.25, 0.0, 2.05)]
    # le battant de la salle de classe porte le préfixe « battant » : l'export le garde à part, le jeu l'ouvre
    nom = "battant" + BATTANTS[y] if y in BATTANTS else "porteClasse"
    prism(nom, p, "YZ", XR - 0.07, 0.07, M_DOOR, 0.008)
    ring("cadreClasse", [(u + y, z) for u, z in arch_pts(1.5, -0.05, 2.05)], "YZ", XR - 0.13, 0.13, 0.14, M_WOOD)
    cyl("battantPoignee" + BATTANTS[y] if y in BATTANTS else "poigneeC", (XR - 0.1, y - 0.45, 1.05), 0.028, 0.06, M_BRASS, "X")

if HUM:
    # casiers
    runs = [(1.0, 6.4), (8.6, 17.1), (19.3, 28.5)]
    k = 0
    for y0, y1 in runs:
        y = y0
        while y + 0.46 <= y1:
            m = M_LOCK[k % len(M_LOCK)]
            dz = random.uniform(-0.004, 0.004)
            box("casier", (XR - 0.26, y + 0.23, 1.0 + dz), (0.5, 0.445, 1.9), m, 0.012)
            box("casierPorte", (XR - 0.52, y + 0.23, 1.0 + dz), (0.02, 0.40, 1.82), m, 0.006)
            for j in range(4):
                box("ouie", (XR - 0.535, y + 0.23, 1.72 - j * 0.045), (0.006, 0.26, 0.016), M_DARK, 0)
            box("poigneeCasier", (XR - 0.54, y + 0.39, 1.05), (0.02, 0.025, 0.12), M_BRASS, 0.004)
            box("etiquette", (XR - 0.533, y + 0.23, 1.45), (0.004, 0.1, 0.045), M_PAPER[0], 0)
            y += 0.46
            k += 1
        box("socleCasier", (XR - 0.26, (y0 + y) / 2, 0.03), (0.5, y - y0, 0.06), M_DARK, 0)
    # panneau d'affichage
    box("panneau", (XR - 0.03, 12.8, 2.65), (0.05, 3.4, 0.95), M_WOOD, 0.01)
    box("liege", (XR - 0.06, 12.8, 2.65), (0.02, 3.25, 0.8), mat("liege", (0.45, 0.30, 0.16), 0.95, bump=0.5, bump_scale=120), 0)
    for i in range(11):
        b = box("affiche", (XR - 0.075, 11.35 + i * 0.29 + random.uniform(-0.03, 0.03), 2.65 + random.uniform(-0.18, 0.18)),
                (0.004, random.uniform(0.18, 0.26), random.uniform(0.24, 0.34)), random.choice(M_PAPER), 0)
        b.rotation_euler = (random.uniform(-0.06, 0.06), 0, 0)
    # suspensions
    M_GLOBE = mat("globe", (0.95, 0.9, 0.8), 0.3, emit=(1.0, 0.85, 0.6), emit_s=1.2)
    for i in range(5):
        y = 3.2 + i * 5.6
        cyl("tige", (0, y, CH - 0.55), 0.012, 0.8, M_IRON)
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=0.2)
        me = bpy.data.meshes.new("globe")
        bm.to_mesh(me)
        bm.free()
        g = add(me, "globe", M_GLOBE, smooth=True)
        g.location = (0, y, CH - 1.05)
    # banc
    box("bancAssise", (XL + 0.42, 9.6, 0.45), (0.42, 2.2, 0.06), M_WOOD, 0.012)
    for y in (8.7, 10.5):
        box("bancPied", (XL + 0.42, y, 0.21), (0.36, 0.06, 0.42), M_IRON, 0.006)
else:
    # lambris
    le_long("lambris", XR - 0.03, 0.85, 0.06, 1.5, M_WOOD, 0.01)
    le_long("lambrisCouv", XR - 0.05, 1.62, 0.1, 0.06, M_WOOD, 0.01)
    y = 0.6
    while y < L - 1:
        if all(abs(y + 0.45 - d) > 1.3 for d in DOOR_Y):
            box("panneauL", (XR - 0.065, y + 0.45, 0.88), (0.02, 0.72, 1.1), M_WOOD, 0.02)
        y += 0.95
    # casiers restés debout entre les deux portes, ternis et noircis ; celui d'Inès (le 4e) garde un reste de couleur
    M_CASIER_INES = mat("casierInes", (0.05, 0.19, 0.14), 0.45, bump=0.1, var=0.3, sat=0.85, feu=0.2)
    for i in range(7):
        y = 9.0 + i * 0.46
        m = M_CASIER_INES if i == 3 else M_LOCK[i % len(M_LOCK)]
        box("casier", (XR - 0.26, y + 0.23, 1.0), (0.5, 0.445, 1.9), m, 0.012)
        pt = box("casierPorte", (XR - 0.52, y + 0.23, 1.0), (0.02, 0.40, 1.82), m, 0.006)
        if i in (1, 5):                                   # portes faussées par la chaleur
            pt.rotation_euler = (0, 0, 0.16 if i == 1 else -0.11)
            pt.location.x -= 0.03
        for j in range(4):
            box("ouie", (XR - 0.535, y + 0.23, 1.72 - j * 0.045), (0.006, 0.26, 0.016), M_DARK, 0)
        box("poigneeCasier", (XR - 0.54, y + 0.39, 1.05), (0.02, 0.025, 0.12), M_BRASS, 0.004)
        if i != 5:
            box("etiquette", (XR - 0.533, y + 0.23, 1.45), (0.004, 0.1, 0.045), M_PAPER[0], 0)
    box("socleCasier", (XR - 0.26, 9.0 + 3.5 * 0.46, 0.03), (0.5, 7 * 0.46, 0.06), M_DARK, 0)
    cendre(XR - 0.75, 9.4, 0.0, 0.16)
    cendre(XR - 0.7, 11.9, 0.0, 0.12)
    # appliques à bougie : la seule couleur chaude
    for y in (3.6, 10.8, 14.6, 21.6, 26.0):
        z = 2.25
        box("applPlat", (XR - 0.02, y, z), (0.03, 0.16, 0.34), M_BRASS, 0.01)
        box("applBras", (XR - 0.13, y, z - 0.08), (0.22, 0.025, 0.025), M_BRASS, 0.006)
        cyl("applCoupe", (XR - 0.24, y, z - 0.06), 0.055, 0.015, M_BRASS)
        cyl("bougie", (XR - 0.24, y, z + 0.06), 0.02, 0.22, M_WAX)
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=0.016)
        me = bpy.data.meshes.new("flamme")
        bm.to_mesh(me)
        bm.free()
        f = add(me, "flamme", M_FLAME, smooth=True)
        f.location = (XR - 0.24, y, z + 0.2)
        f.scale = (1, 1, 2.4)
        ld = bpy.data.lights.new("bougieL", "POINT")
        ld.energy = 22
        ld.color = (1.0, 0.45, 0.12)
        ld.shadow_soft_size = 0.05
        lo = bpy.data.objects.new("bougieL", ld)
        col.objects.link(lo)
        lo.location = (XR - 0.3, y, z + 0.22)
    # pupitres abandonnés le long des fenêtres
    for y, rz in ((6.0, 0.12), (10.4, -0.2), (15.0, 0.05)):
        e = bpy.data.objects.new("pupitre", None)
        col.objects.link(e)
        e.location = (XL + 0.75, y, 0)
        e.rotation_euler = (0, 0, rz)
        parts = [box("pupPlateau", (0, 0, 0.78), (0.6, 0.85, 0.04), M_WOOD, 0.008),
                 box("pupCaisse", (0, 0, 0.66), (0.5, 0.75, 0.2), M_WOOD, 0.008)]
        parts[0].rotation_euler = (0, -0.18, 0)
        for dx in (-0.22, 0.22):
            for dy in (-0.34, 0.34):
                parts.append(box("pupPied", (dx, dy, 0.28), (0.04, 0.04, 0.56), M_IRON, 0.004))
        for p in parts:
            p.parent = e


# ------------------------------------------------------------------ détails (tous tirés du moodboard)
SX = XL - 0.03                      # milieu de l'appui de fenêtre

if HUM:
    # sacs à dos au pied des casiers et sur le banc
    sac(XR - 0.66, 4.1, 0, M_SAC[0])
    sac(XR - 0.66, 14.3, 0, M_SAC[1])
    sac(XL + 0.42, 10.2, 0.48, M_SAC[0])
    # cahiers sur le banc et sur un appui
    pile(XL + 0.42, 9.1, 0.48, 4, M_PAPER, (0.21, 0.297, 0.012))
    pile(SX, WIN_Y[2] + 0.3, SILL, 3, M_PAPER, (0.21, 0.297, 0.012))
    # pots à crayons sur les appuis
    for y in (WIN_Y[1] + 0.4, WIN_Y[3] - 0.35):
        cyl("pot", (SX, y, SILL + 0.05), 0.04, 0.1, M_LOCK[1])
        for i in range(6):
            c = cyl("crayon", (SX + random.uniform(-0.02, 0.02), y + random.uniform(-0.02, 0.02), SILL + 0.11),
                    0.004, 0.17, random.choice(M_PAPER), seg=8)
            c.rotation_euler = (random.uniform(-0.2, 0.2), random.uniform(-0.2, 0.2), 0)
else:
    # chandeliers sur les appuis : là où le monde humain pose ses pots à crayons
    chandelier(SX, WIN_Y[1] + 0.4, SILL)
    chandelier(SX, WIN_Y[3] - 0.35, SILL)
    # livres anciens : là où le monde humain pose ses cahiers
    pile(SX, WIN_Y[2] + 0.3, SILL, 5, M_CUIR)
    pile(XR - 0.3, 5.2, 0, 5, M_CUIR)
    pile(XR - 0.32, 12.6, 0, 8, M_CUIR)
    pile(XR - 0.3, 13.0, 0, 3, M_CUIR)
    pile(XL + 0.35, 11.4, 0, 4, M_CUIR)
    # livre ouvert, plume et encrier sur le premier appui
    by = WIN_Y[0] + 0.25
    box("livreOuvert", (SX, by, SILL + 0.006), (0.23, 0.33, 0.012), M_CUIR[2], 0.004)
    for sgn in (-1, 1):
        pg = box("pageBloc", (0, 0, 0), (0.21, 0.15, 0.022), M_PAGE, 0.006)
        pg.location = (SX, by + sgn * 0.078, SILL + 0.026)
        pg.rotation_euler = (sgn * 0.1, 0, 0)
    pl = sphere("plume", (SX + 0.02, by + 0.02, SILL + 0.05), 1.0, M_PAPER[0], (0.016, 0.004, 0.13), 12)
    pl.rotation_euler = (1.25, 0.0, 0.6)
    cyl("encrier", (SX, by - 0.26, SILL + 0.025), 0.028, 0.05, M_DARK)

# ------------------------------------------------------------------ cendres : de plus en plus vers l'horloge, où le feu a pris
amas(0.8, 24.0, 0.8)
amas(-1.2, 11.5, 0.65)
cendres_piece(XL, XR, 1.0, 22.0, 5)
cendres_piece(XL, XR, 22.0, 29.6, 11)
for k in range(5):
    cendre(random.uniform(-0.9, 0.9), random.uniform(28.6, 29.5), 0.0, random.uniform(0.16, 0.3))

# ------------------------------------------------------------------ lumière
def sun(direction, color, strength, angle):
    d = bpy.data.lights.new("soleil", "SUN")
    d.energy = strength
    d.color = color
    d.angle = math.radians(angle)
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
    sun((1.0, 0.42, -0.62), (1.0, 0.78, 0.52), 9.0, 1.2)
    bg.inputs["Color"].default_value = (1.0, 0.85, 0.65, 1)
    bg.inputs["Strength"].default_value = 0.5
    em.inputs["Color"].default_value = (1.0, 0.88, 0.68, 1)
    em.inputs["Strength"].default_value = 9.0
else:
    sun((1.0, 0.42, -0.70), (0.50, 0.68, 1.0), 6.5, 1.5)
    bg.inputs["Color"].default_value = (0.10, 0.16, 0.26, 1)
    bg.inputs["Strength"].default_value = 0.12
    em.inputs["Color"].default_value = (0.42, 0.56, 0.78, 1)
    em.inputs["Strength"].default_value = 2.2
sky = box("cielPlan", (XL - 6, L / 2, 4), (0.1, L + 30, 30), sky_m, 0)
sky.visible_shadow = False

# brume : c'est elle qui dessine les rayons
vol = box("brume", (0, L / 2, CH / 2), (CW - 0.02, L + 3.5, CH - 0.02), None, 0)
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

# ------------------------------------------------------------------ caméra
cd = bpy.data.cameras.new("cam")
cd.lens = 26
cd.sensor_width = 36
cam = bpy.data.objects.new("cam", cd)
col.objects.link(cam)
cam.location = (0.55, -0.9, 1.35)
tgt = Vector((-0.15, 16.0, 1.75))
cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
cd.dof.use_dof = True
cd.dof.focus_distance = 9.0
cd.dof.aperture_fstop = 5.6
import os
if os.environ.get("CAM") == "horloge":
    cam.location = (0.0, L - 2.2, 3.2)
    cam.rotation_euler = (Vector((0, L, ckz)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd.lens = 50
    cd.dof.use_dof = False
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
sc.cycles.max_bounces = 8
sc.cycles.sample_clamp_indirect = 8.0
sc.cycles.sample_clamp_direct = 0.0
sc.cycles.volume_bounces = 1
sc.cycles.volume_step_rate = 1.0
sc.render.resolution_x, sc.render.resolution_y = W, Hh
sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = -0.75 if HUM else 0.9
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("RENDU", OUT)
