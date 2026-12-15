"""Personnages générés avec MPFB (MakeHuman, contenus CC0) : deux élèves en uniforme et la jeune fille fantôme.
Sorties par personnage : un GLB pour le web (squelette + animations Repos, Marche, Course) et une planche de contrôle.
Usage : Blender -b -P gen_personnages.py -- dossier_web dossier_controle [nom]
"""
import bpy, sys, os, math, json, struct, traceback
import numpy as np
from mathutils import Vector, Matrix
from bl_ext.blender_org.mpfb.services.humanservice import HumanService

argv = sys.argv[sys.argv.index("--") + 1:]
WEB, CTRL = argv[0], argv[1]
SEUL = argv[2] if len(argv) > 2 else None
os.makedirs(os.path.join(CTRL, "textures"), exist_ok=True)

# Tenues d'après la planche « Personnages » de l'équipe DA : gilet gris, chemise blanche, bas anthracite.
GRIS, CHEMISE_GRISE, BLANC, ANTHRACITE = (150, 150, 146), (112, 116, 117), (230, 230, 224), (44, 50, 54)
BORDEAUX = (104, 30, 40)
SPECS = {
    "eleve_garcon": dict(pheno=dict(gender=1.0, age=0.36, muscle=0.4, weight=0.4, height=0.6, proportions=0.65),
                         skin="young_caucasian_male", hair="short02", brows="eyebrow001", cheveux=(74, 48, 36),
                         clothes=["male_casualsuit02", "shoes01"], tenue=dict(pull=GRIS, manches=CHEMISE_GRISE, bas=ANTHRACITE)),
    "eleve_fille": dict(pheno=dict(gender=0.0, age=0.34, muscle=0.38, weight=0.38, height=0.4, proportions=0.65),
                        skin="young_caucasian_female", hair="bob02", brows="eyebrow001", cheveux=(98, 58, 42),
                        clothes=["female_elegantsuit01", "shoes04"], tenue=dict(pull=GRIS, manches=BLANC, bas=ANTHRACITE)),
    "jeune_fille_fantome": dict(pheno=dict(gender=0.0, age=0.31, muscle=0.35, weight=0.38, height=0.4, proportions=0.6),
                                skin="young_caucasian_female", hair="long01", brows="eyebrow001",
                                clothes=["female_elegantsuit01"], spectre=True),
    # La bibliothécaire, d'après la planche de personnages de l'équipe (cardigan bordeaux, lunettes, cheveux gris).
    "bibliothecaire": dict(pheno=dict(gender=0.0, age=0.74, muscle=0.35, weight=0.5, height=0.42, proportions=0.5),
                           skin="middleage_caucasian_female", hair="ponytail01", brows="eyebrow001", cheveux=(150, 146, 140),
                           clothes=["female_elegantsuit01", "shoes04"], tenue=dict(pull=BORDEAUX, manches=BORDEAUX, bas=ANTHRACITE),
                           lunettes=True),
}


def lunettes(arm, yeux):
    """Monture ronde, posée devant les yeux et liée à l'os de la tête."""
    pts = [yeux.matrix_world @ v.co for v in yeux.data.vertices]
    cx = sum(p.x for p in pts) / len(pts)
    y = min(p.y for p in pts) - 0.014
    morceaux = []

    def piece(op, **kw):
        op(**kw)
        morceaux.append(bpy.context.active_object)

    xs = []
    for cote in (-1, 1):
        oeil = [p for p in pts if (p.x - cx) * cote > 0]
        ex, ez = sum(p.x for p in oeil) / len(oeil), sum(p.z for p in oeil) / len(oeil)
        xs.append(ex)
        piece(bpy.ops.mesh.primitive_torus_add, location=(ex, y, ez), rotation=(math.pi / 2, 0, 0), major_radius=0.023, minor_radius=0.0022,
              major_segments=20, minor_segments=6)
        piece(bpy.ops.mesh.primitive_cylinder_add, location=(ex + cote * 0.03, y + 0.045, ez + 0.003), rotation=(math.pi / 2, 0, 0),
              radius=0.0018, depth=0.095, vertices=6)                      # branche
    piece(bpy.ops.mesh.primitive_cylinder_add, location=(cx, y, ez + 0.004), rotation=(0, math.pi / 2, 0), radius=0.0018,
          depth=abs(xs[1] - xs[0]) - 0.046, vertices=6)                    # pont
    with bpy.context.temp_override(active_object=morceaux[0], selected_objects=morceaux, selected_editable_objects=morceaux):
        bpy.ops.object.join()
    ob = morceaux[0]
    ob.name = ob.data.name = "lunettes"
    with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    m = bpy.data.materials.new("lunettes"); m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.05, 0.035, 0.03, 1)
    ob.data.materials.append(m)
    os_tete = next(b.name for b in arm.data.bones if b.name.lower() in ("head", "tete")) 
    ob.vertex_groups.new(name=os_tete).add(range(len(ob.data.vertices)), 1.0, "REPLACE")
    ob.parent = arm
    ob.modifiers.new("Armature", "ARMATURE").object = arm
    return ob


def lire(img):
    w, h = img.size
    a = np.empty(w * h * 4, dtype=np.float32)
    img.pixels.foreach_get(a)
    return a.reshape(h, w, 4)[::-1].copy(), w, h          # lignes du haut vers le bas


def ecrire(a, w, h, nom, alpha=False):
    new = bpy.data.images.new(nom, w, h, alpha=alpha)
    new.pixels.foreach_set(np.clip(a, 0, 1)[::-1].ravel())
    return new


def teinter_cheveux(img, couleur, nom):
    a, w, h = lire(img)
    lum = a[:, :, :3].mean(axis=2)
    vis = a[:, :, 3] > 0.3
    med = np.median(lum[vis]) if vis.any() else 0.3
    t = np.clip(lum / max(med, 0.02), 0.4, 1.35)
    a[:, :, :3] = (np.array(couleur) / 255.0)[None, None, :] * t[:, :, None]
    return ecrire(a, w, h, nom, alpha=True)


def uniforme_jupe(img, tenue, nom):
    """Tailleur CC0 recoloré : gilet gris uni, manches et col blancs, jupe anthracite."""
    a, w, h = lire(img)
    yy, xx = np.mgrid[0:h, 0:w]
    y, x = yy / h, xx / w
    rng = np.random.default_rng(3)
    grain = 1 + (rng.random((h, w)) - 0.5) * 0.06
    manches = (x > 0.53) & (y > 0.56)
    col = (x > 0.76) & (x < 0.84) & (y < 0.33)
    jupe = (y > 0.13) & (y < 0.545) & (x < 0.79) & ~((x < 0.15) & (y > 0.52))
    gilet = ~(manches | col | jupe)
    for masque, c in ((gilet, tenue["pull"]), (manches | col, tenue["manches"]), (jupe, tenue["bas"])):
        a[masque, :3] = (np.array(c) / 255.0)[None, :] * grain[masque][:, None]
    return ecrire(a, w, h, nom)


def uniforme(img, tenue, nom):
    """Recolore la tenue CC0 en uniforme du moodboard : pull noir, col et poignets blancs, bas vert ou moutarde."""
    a, w, h = lire(img)
    rgb = a[:, :, :3]
    R, G, B = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    lum = 0.299 * R + 0.587 * G + 0.114 * B
    yy, xx = np.mgrid[0:h, 0:w]
    y, x = yy / h, xx / w
    haut = ((y < 0.405) & (x < 0.72)) | ((x > 0.70) & (y < 0.42)) | ((x > 0.73) & (y > 0.59))
    orange = haut & (R > B + 0.12)
    logo = haut & (x > 0.49) & (x < 0.63) & (y > 0.10) & (y < 0.23) & (np.abs(R - B) < 0.12) & (lum > 0.45)
    zone_col = (y < 0.075) & (((x > 0.09) & (x < 0.25)) | ((x > 0.49) & (x < 0.63)))
    zone_poignet = (x > 0.78) & (((y > 0.375) & (y < 0.40)) | ((y > 0.915) & (y < 0.935)))
    bande = haut & (zone_col | zone_poignet) & (B - R > 0.42) & (G < 0.36)
    tissu = haut & ~orange & ~logo & ~bande
    med = np.median(lum[tissu])
    t = np.clip(lum / med, 0.7, 1.4)
    t = 1 + (t - 1) * 0.4
    t[orange | logo] = 1.0
    t[haut & (x > 0.44) & (x < 0.68) & (y > 0.06) & (y < 0.28)] = 1.0      # motif imprimé de la tenue d'origine
    out = rgb.copy()
    manches = haut & (x > 0.70)
    out[haut] = ((np.array(tenue["pull"]) / 255.0)[None, :] * t[haut][:, None])
    out[manches] = ((np.array(tenue["manches"]) / 255.0)[None, :] * t[manches][:, None])
    out[bande] = np.array(BLANC) / 255.0
    bas = tenue["bas"]
    if bas is not None:
        jean = ~haut
        medj = np.median(lum[jean & (y > 0.45) & (x < 0.7)])
        tj = 1 + (np.clip(lum / medj, 0.5, 1.6) - 1) * 0.32
        out[jean] = (np.array(bas) / 255.0)[None, :] * tj[jean][:, None]
    a[:, :, :3] = out
    return ecrire(a, w, h, nom)


def simplifier_materiaux(objs, spectre):
    """Matériaux réduits à ce que le format glTF sait porter : couleur, transparence, relief."""
    alpha_mats = []
    S = None
    if spectre:
        S = bpy.data.materials.new("spectre")
        S.use_nodes = True
        b = S.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (0.55, 0.78, 1.0, 1)
        b.inputs["Emission Color"].default_value = (0.45, 0.7, 1.0, 1)
        b.inputs["Emission Strength"].default_value = 0.9
        b.inputs["Roughness"].default_value = 0.5
    for ob in objs:
        for slot in ob.material_slots:
            m = slot.material
            if m is None:
                continue
            fin = any(k in ob.name for k in ("eyebrow", "eyelash", "short", "long", "ponytail", "bob", "braid", "afro"))
            if spectre and not any(k in ob.name for k in ("eyebrow", "eyelash")):
                slot.material = S
                continue
            nt = m.node_tree
            diff = norm = None
            for n in nt.nodes:
                if n.bl_idname == "ShaderNodeTexImage" and n.image:
                    nm = n.image.name.lower()
                    if "normal" in nm:
                        norm = n.image
                    elif "_ao" in nm:
                        pass
                    elif diff is None:
                        diff = n.image
            if diff is not None and not spectre:
                if "casualsuit" in ob.name:
                    diff = uniforme(diff, SPECS[NOM]["tenue"], "uniforme_" + NOM)
                elif "elegantsuit" in ob.name:
                    diff = uniforme_jupe(diff, SPECS[NOM]["tenue"], "uniforme_" + NOM)
                elif fin and "eye" not in ob.name and "cheveux" in SPECS[NOM]:
                    diff = teinter_cheveux(diff, SPECS[NOM]["cheveux"], "cheveux_" + NOM)
            nt.nodes.clear()
            out = nt.nodes.new("ShaderNodeOutputMaterial")
            b = nt.nodes.new("ShaderNodeBsdfPrincipled")
            b.inputs["Roughness"].default_value = 0.55 if "body" in ob.name else 0.8
            nt.links.new(b.outputs[0], out.inputs["Surface"])
            if diff:
                t = nt.nodes.new("ShaderNodeTexImage")
                t.image = diff
                nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
                if fin:
                    nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
                    alpha_mats.append(m.name)
            if norm:
                if max(norm.size) > 1024:
                    norm.scale(1024, 1024)
                t2 = nt.nodes.new("ShaderNodeTexImage")
                t2.image = norm
                norm.colorspace_settings.name = "Non-Color"
                nm = nt.nodes.new("ShaderNodeNormalMap")
                nt.links.new(t2.outputs["Color"], nm.inputs["Color"])
                nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    # textures allégées pour le web : JPEG 1024 sans transparence, PNG seulement pour cheveux, cils et sourcils
    vus = set()
    for ob in objs:
        for slot in ob.material_slots:
            m = slot.material
            if m is None or not m.node_tree:
                continue
            for n in m.node_tree.nodes:
                if n.bl_idname != "ShaderNodeTexImage" or not n.image or n.image.name in vus:
                    continue
                img = n.image
                vus.add(img.name)
                a = m.name in alpha_mats and "normal" not in img.name.lower()
                lim = 1024 if not any(k in img.name for k in ("eyebrow", "eyelash", "teeth", "eye")) else 512
                if max(img.size) > lim:
                    img.scale(lim, lim)
                base = os.path.join(CTRL, "textures", NOM + "_" + img.name.split(".")[0])
                img.filepath_raw = base + (".png" if a else ".jpg")
                img.file_format = "PNG" if a else "JPEG"
                bpy.context.scene.render.image_settings.quality = 88
                img.save()
    return alpha_mats


def animer(arm, spectre):
    pb = arm.pose.bones
    for b in pb:
        b.rotation_mode = "QUATERNION"
    cote = {}
    for b in pb:
        if b.name.endswith(("_l", "_r")):
            cote[b.name] = 1.0 if b.bone.head_local.x > 0 else -1.0

    def pose(n, M):
        B = pb[n].bone.matrix_local.to_3x3()
        pb[n].rotation_quaternion = (B.inverted() @ M @ B).to_quaternion()

    def rot(axe, a):
        return Matrix.Rotation(a, 3, axe)

    def bassin(v):
        B = pb["pelvis"].bone.matrix_local.to_3x3()
        pb["pelvis"].location = B.inverted() @ Vector(v)

    def bras(sfx, ecart, balance, pli):
        # la pose de départ a les bras écartés et le coude déjà plié : on amène le bras le long du corps,
        # on redresse le coude, puis on applique le balancement et le pli voulus (pli > 0 : main vers l'avant)
        s = cote["upperarm_" + sfx]
        bo, bf = pb["upperarm_" + sfx].bone, pb["lowerarm_" + sfx].bone
        d0 = (bo.tail_local - bo.head_local).normalized()
        df = (bf.tail_local - bf.head_local).normalized()
        d1 = Vector((s * math.sin(ecart), 0.0, -math.cos(ecart))).normalized()
        D = d0.rotation_difference(d1).to_matrix()
        S = df.rotation_difference(d0).to_matrix()
        pose("upperarm_" + sfx, rot("X", balance) @ D)
        pose("lowerarm_" + sfx, D.inverted() @ rot("X", -pli) @ D @ S)

    def repos(ph):
        bassin((0.006 * math.sin(ph), 0, 0))
        pose("pelvis", rot("Y", 0.012 * math.sin(ph)))
        pose("spine_01", rot("X", 0.0))
        pose("spine_02", rot("X", 0.012 * math.sin(2 * ph)))
        pose("spine_03", rot("X", 0.014 * math.sin(2 * ph)))
        pose("neck_01", rot("X", 0))
        pose("head", rot("Z", 0.07 * math.sin(ph)) @ rot("X", -0.01 * math.sin(2 * ph)))
        for sfx in ("l", "r"):
            bras(sfx, 0.13 + 0.01 * math.sin(2 * ph), 0.03, 0.2)
            pose("thigh_" + sfx, rot("Y", cote["thigh_" + sfx] * 0.05))
            pose("calf_" + sfx, rot("X", 0))
            pose("foot_" + sfx, rot("X", 0))

    def pas(ph, A, K, Bb, coude0, coude1, penche, saut, vrille):
        # le bassin tourne avec la jambe qui avance, le buste tourne à l'inverse, la tête reste droite
        bassin((0.012 * math.sin(ph), 0, saut * math.cos(2 * ph) - saut))
        pose("pelvis", rot("Z", vrille * math.sin(ph)) @ rot("Y", 0.035 * math.sin(ph)))
        pose("spine_01", rot("X", penche * 0.5))
        pose("spine_02", rot("Z", -vrille * 1.1 * math.sin(ph)) @ rot("X", penche * 0.3))
        pose("spine_03", rot("Z", -vrille * 0.9 * math.sin(ph)) @ rot("X", penche * 0.2))
        pose("neck_01", rot("X", -penche * 0.4))
        pose("head", rot("Z", vrille * 1.0 * math.sin(ph)) @ rot("X", -penche * 0.4))
        for sfx in ("l", "r"):
            s = cote["thigh_" + sfx]
            cuisse = -s * A * math.sin(ph) - 0.06
            genou = 0.1 + K * max(0.0, s * math.cos(ph)) ** 1.3 + 0.12 * max(0.0, -s * math.sin(ph))
            pose("thigh_" + sfx, rot("X", cuisse))
            pose("calf_" + sfx, rot("X", genou))
            pose("foot_" + sfx, rot("X", -(cuisse + genou) * 0.55 + 0.25 * max(0.0, s * math.sin(ph - 0.6))))
            bal = s * Bb * math.sin(ph - 0.25)
            bras(sfx, 0.12, bal, coude0 + coude1 * max(0.0, -bal / max(Bb, 0.01)))
            pose("thigh_" + sfx, rot("X", cuisse) @ rot("Y", s * 0.07))

    ANIMS = [("Repos", 96, repos)]
    if not spectre:
        ANIMS += [("Marche", 28, lambda ph: pas(ph, 0.46, 0.95, 0.36, 0.22, 0.3, 0.05, 0.012, 0.07)),
                  ("Course", 18, lambda ph: pas(ph, 0.85, 1.5, 0.8, 1.35, 0.2, 0.3, 0.035, 0.13))]
    arm.animation_data_create()
    for an, N, fn in ANIMS:
        act = bpy.data.actions.new(an)
        arm.animation_data.action = act
        for f in range(0, N + 1, 2):
            fn(2 * math.pi * f / N)
            for b in pb:
                if b.name.startswith(("index", "middle", "ring", "pinky", "thumb", "ball", "Root", "clavicle", "hand")):
                    continue
                b.keyframe_insert("rotation_quaternion", frame=f + 1)
            pb["pelvis"].keyframe_insert("location", frame=f + 1)
        tr = arm.animation_data.nla_tracks.new()
        tr.name = an
        tr.strips.new(an, 1, act)
        arm.animation_data.action = None
    repos(0.0)                      # pose de repos visible à l'ouverture du fichier
    return ANIMS


def controle(nom):
    sc = bpy.context.scene
    w = bpy.data.worlds.new("w"); w.use_nodes = True; sc.world = w
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.78, 0.8, 0.85, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.7
    sd = bpy.data.lights.new("s", "SUN"); sd.energy = 3.2; sd.angle = 0.3
    so = bpy.data.objects.new("s", sd); sc.collection.objects.link(so); so.rotation_euler = (0.95, 0.15, 0.75)
    cd = bpy.data.cameras.new("c"); cd.lens = 70
    cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam
    sc.render.engine = "CYCLES"; sc.cycles.samples = 40; sc.cycles.use_denoising = True
    sc.cycles.device = "CPU"      # petits rendus de contrôle : le processeur suffit et laisse la carte graphique libre
    sc.cycles.samples = 24
    sc.render.resolution_x, sc.render.resolution_y = 560, 900
    vues = [("face", 1, (0.0, -5.6, 0.95), (0, 0, 0.8)), ("profil", 1, (5.6, 0.0, 0.95), (0, 0, 0.8)),
            ("marche", 8, (5.6, -0.6, 0.95), (0, 0, 0.8)), ("visage", 1, (0.35, -1.5, 1.5), (0, 0, 1.42))]
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    for v, frame, pos, tgt in vues:
        tr = arm.animation_data.nla_tracks
        for t in tr:
            t.mute = not ((v == "marche" and t.name == "Marche") or (v != "marche" and t.name == "Repos"))
        sc.frame_set(frame)
        cam.location = pos
        cam.rotation_euler = (Vector(tgt) - cam.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(CTRL, f"{nom}_{v}.png")
        bpy.ops.render.render(write_still=True)
    for t in arm.animation_data.nla_tracks:
        t.mute = False


for NOM, spec in SPECS.items():
    if SEUL and NOM != SEUL:
        continue
    bpy.ops.wm.read_homefile(app_template="")
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    spectre = spec.get("spectre", False)
    info = HumanService._create_default_human_info_dict()
    info["name"] = NOM
    info["phenotype"].update(spec["pheno"])
    info["phenotype"]["race"] = {"asian": 0.2, "caucasian": 0.6, "african": 0.2}
    info["rig"] = "game_engine"
    info["eyes"] = "low-poly/low-poly.mhclo"
    info["eyebrows"] = f"{spec['brows']}/{spec['brows']}.mhclo"
    info["eyelashes"] = "eyelashes01/eyelashes01.mhclo"
    info["teeth"] = "teeth_base/teeth_base.mhclo"
    info["hair"] = f"{spec['hair']}/{spec['hair']}.mhclo"
    info["clothes"] = [f"{c}/{c}.mhclo" for c in spec["clothes"]]
    info["skin_mhmat"] = f"{spec['skin']}/{spec['skin']}.mhmat"
    info["skin_material_type"] = "MAKESKIN"
    info["clothes_material_type"] = "MAKESKIN"
    info["alternative_materials"] = {}
    HumanService.deserialize_from_dict(info, HumanService.get_default_deserialization_settings())
    bpy.context.view_layer.update()
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    objs = [o for o in bpy.data.objects if o.type == "MESH"]
    for ob in objs:                                    # géométrie figée : plus de clés de forme, masques appliqués
        with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
            if ob.data.shape_keys:
                bpy.ops.object.shape_key_remove(all=True, apply_mix=True)
            for md in list(ob.modifiers):
                if md.type == "SUBSURF":
                    ob.modifiers.remove(md)
                elif md.type == "MASK":
                    bpy.ops.object.modifier_apply(modifier=md.name)
            for p in ob.data.polygons:
                p.use_smooth = True
    alpha_mats = simplifier_materiaux(objs, spectre)
    if spec.get("lunettes"):
        objs.append(lunettes(arm, next(o for o in objs if "low-poly" in o.name or "eye" in o.name.lower() and "brow" not in o.name.lower() and "lash" not in o.name.lower())))
    anims = animer(arm, spectre)
    bpy.context.scene.render.fps = 24
    try:
        controle(NOM)
    except Exception:
        traceback.print_exc()
    out = os.path.join(WEB, NOM + ".glb")
    for o in bpy.data.objects:
        o.select_set(o.type in ("MESH", "ARMATURE"))
    bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", use_selection=True, export_yup=True, export_animations=True,
                              export_skins=True, export_animation_mode="NLA_TRACKS", export_image_format="AUTO",
                              export_def_bones=False, export_apply=False)
    raw = open(out, "rb").read()
    jl = struct.unpack_from("<I", raw, 12)[0]
    j = json.loads(raw[20:20 + jl]); rest = raw[20 + jl:]
    for m in j["materials"]:
        if any(m["name"].startswith(a) or a in m["name"] for a in alpha_mats):
            m["alphaMode"] = "MASK"; m["alphaCutoff"] = 0.35; m["doubleSided"] = True
    jb = json.dumps(j, separators=(",", ":")).encode(); jb += b" " * (-len(jb) % 4)
    with open(out, "wb") as f:
        f.write(b"glTF" + struct.pack("<II", 2, 20 + len(jb) + len(rest)) + struct.pack("<I4s", len(jb), b"JSON") + jb + rest)
    tris = sum(len(p.vertices) - 2 for o in objs for p in o.data.polygons)
    print("PERSO", NOM, "triangles", tris, "octets", os.path.getsize(out), [a["name"] for a in j.get("animations", [])],
          "taille", [round(x, 2) for x in arm.dimensions], "images", [(i.get("name"), i.get("mimeType")) for i in j.get("images", [])])
