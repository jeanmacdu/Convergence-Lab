import bpy, sys, math, mathutils
a = sys.argv[sys.argv.index("--") + 1:]; src, out, az, el, rx, ry = a[0], a[1], float(a[2]), float(a[3]), int(a[4]), int(a[5])
perso = len(a) > 6 and a[6] == 'p'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
sc = bpy.context.scene
try: sc.render.engine = "BLENDER_EEVEE_NEXT"
except Exception: sc.render.engine = "BLENDER_EEVEE"
mn = mathutils.Vector((1e9,) * 3); mx = mathutils.Vector((-1e9,) * 3)
for o in sc.objects:
    if o.type != "MESH": continue
    for c in o.bound_box:
        w = o.matrix_world @ mathutils.Vector(c)
        for i in range(3): mn[i] = min(mn[i], w[i]); mx[i] = max(mx[i], w[i])
for m in bpy.data.materials:
    m.use_backface_culling = False
    if not m.use_nodes or perso: continue
    nt = m.node_tree; bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None); outn = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None)
    if not bsdf or not outn: continue
    em = nt.nodes.new("ShaderNodeEmission"); l = bsdf.inputs["Base Color"].links
    if l: nt.links.new(l[0].from_socket, em.inputs["Color"])
    else: em.inputs["Color"].default_value = bsdf.inputs["Base Color"].default_value
    nt.links.new(em.outputs[0], outn.inputs["Surface"])
import bmesh
if not perso:
    coupe = bpy.data.materials.new("coupe"); coupe.use_nodes = True; nt = coupe.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (0.045, 0.06, 0.11, 1); o_ = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o_.inputs["Surface"])
    haut = float(a[6]) if len(a) > 6 and a[6] != "p" else 2.7; ep = 1.1
    sx = 1 if math.cos(math.radians(az)) > 0 else -1; sy = 1 if math.sin(math.radians(az)) > 0 else -1
    plans = [((0, 0, mn.z + haut), (0, 0, 1)), (((mx.x - ep) if sx > 0 else (mn.x + ep), 0, 0), (sx, 0, 0)), ((0, (mx.y - ep) if sy > 0 else (mn.y + ep), 0), (0, sy, 0))]
    for o in list(sc.objects):
        if o.type != "MESH": continue
        bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); o.matrix_world = mathutils.Matrix.Identity(4)
        o.data.materials.append(coupe); ci = len(o.data.materials) - 1
        for co, no in plans:
            r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no, clear_outer=True)
            ed = [g for g in r["geom_cut"] if isinstance(g, bmesh.types.BMEdge)]
            if ed:
                try:
                    f = bmesh.ops.edgeloop_fill(bm, edges=ed)
                    for fa in f["faces"]: fa.material_index = ci
                except Exception: pass
        bm.to_mesh(o.data); bm.free()
ctr = (mn + mx) / 2; size = (mx - mn).length
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
d = mathutils.Vector((math.cos(math.radians(el)) * math.cos(math.radians(az)), math.cos(math.radians(el)) * math.sin(math.radians(az)), math.sin(math.radians(el))))
cam.location = ctr + d * size * 2; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
cam.data.type = "ORTHO"; cam.data.clip_end = size * 6
sc.render.resolution_x, sc.render.resolution_y = rx, ry; sc.render.film_transparent = True
# cadrage : projette les 8 coins
bpy.context.view_layer.update(); inv = cam.matrix_world.inverted(); xs = []; ys = []
for x in (mn.x, mx.x):
    for y in (mn.y, mx.y):
        for z in (mn.z, mx.z):
            p = inv @ mathutils.Vector((x, y, z)); xs.append(p.x); ys.append(p.y)
w = max(xs) - min(xs); h = max(ys) - min(ys); cam.data.ortho_scale = max(w, h * rx / ry) * 1.06
off = cam.matrix_world.to_3x3() @ mathutils.Vector(((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, 0)); cam.location += off
if perso:
    w_ = bpy.data.worlds.new("w"); sc.world = w_; w_.use_nodes = True; w_.node_tree.nodes["Background"].inputs[1].default_value = 0.9
    for nom, loc, en, col in (("cle", (2, -3, 4), 900, (1, 0.93, 0.85)), ("contre", (-3, 3, 3), 700, (0.6, 0.72, 1.0))):
        L = bpy.data.objects.new(nom, bpy.data.lights.new(nom, "AREA")); L.data.energy = en; L.data.color = col; L.data.size = 3; L.location = ctr + mathutils.Vector(loc); L.rotation_euler = (ctr - L.location).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(L)
sc.view_settings.view_transform = "Standard"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"; sc.render.filepath = out
bpy.ops.render.render(write_still=True); print("RENDU", out, [round(v, 1) for v in (mx - mn)])
