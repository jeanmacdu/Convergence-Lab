"""Dessins au trait d'après les modèles 3D (Freestyle), fond transparent.
- le dessin de Sam du journal d'Inès (crayon) : Blender -b -P dessin_sam.py -- web/eleve_garcon.glb web/dessin_sam.png
- le dessin d'Inès que Sam fait au tableau (craie) : Blender -b -P dessin_sam.py -- web/eleve_fille.glb web/dessin_ines.png craie
"""
import bpy, sys, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
SRC, OUT = argv[0], argv[1]
CRAIE = len(argv) > 2 and argv[2] == "craie"

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=SRC)
meshes = [o for o in sc.objects if o.type == "MESH"]

# seuls les traits restent, posés ensuite sur la page du journal
blanc = bpy.data.materials.new("papier")
blanc.use_nodes = True
nt = blanc.node_tree
nt.nodes.clear()
em = nt.nodes.new("ShaderNodeHoldout")             # le corps cache ce qui est derrière mais reste transparent : seul le trait reste
out = nt.nodes.new("ShaderNodeOutputMaterial")
nt.links.new(em.outputs[0], out.inputs["Surface"])
for o in meshes:
    o.data.materials.clear()
    o.data.materials.append(blanc)

# cadrage en buste, de trois quarts, d'après la taille réelle du modèle
bpy.context.view_layer.update()
pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
zmax = max(p.z for p in pts)
cx = sum(p.x for p in pts) / len(pts)
cy = sum(p.y for p in pts) / len(pts)
haut = zmax - min(p.z for p in pts)
cible = Vector((cx, cy, zmax - 0.1 * haut))
cd = bpy.data.cameras.new("cam")
cd.lens = 85
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
a = math.radians(-28)
cam.location = cible + Vector((math.sin(a) * -1.75, -math.cos(a) * 1.75, 0.04))
cam.rotation_euler = (cible - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam

sc.render.engine = "BLENDER_EEVEE"
sc.render.use_freestyle = True
sc.render.line_thickness_mode = "ABSOLUTE"
sc.render.line_thickness = 1.6
vl = sc.view_layers[0]
ls = vl.freestyle_settings.linesets[0] if vl.freestyle_settings.linesets else vl.freestyle_settings.linesets.new("traits")
ls.select_by_visibility = True
ls.select_silhouette = ls.select_border = ls.select_crease = True
ls.select_contour = True
style = ls.linestyle or bpy.data.linestyles.new("crayon")
ls.linestyle = style
style.color = (0.93, 0.92, 0.88) if CRAIE else (0.16, 0.14, 0.13)
style.thickness = 2.6 if CRAIE else 1.7
style.chaining = "PLAIN"
# trait de crayon : épaisseur qui varie et léger tremblé
mod = style.thickness_modifiers.new("bruit", "NOISE")
mod.amplitude = 1.1
mod.period = 14
geo = style.geometry_modifiers.new("trembler", "PERLIN_NOISE_1D")
geo.amplitude = 1.2
geo.frequency = 18

sc.view_settings.view_transform = "Standard"
sc.render.film_transparent = True
sc.render.resolution_x, sc.render.resolution_y = 700, 900
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("DESSIN", OUT)
