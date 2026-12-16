import bpy, sys, numpy as np
argv = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=argv[0])
dg = bpy.context.evaluated_depsgraph_get(); out = {}
for o in bpy.context.scene.objects:
    if o.type != "MESH" or not o.data.materials: continue
    nom = o.data.materials[0].name.split(".")[-1]
    me = o.evaluated_get(dg).to_mesh(); me.calc_loop_triangles(); M = o.matrix_world
    uv = me.uv_layers.active.data; P = []; U = []; Nn = []
    for t in me.loop_triangles:
        P.append([list(M @ me.vertices[v].co) for v in t.vertices]); U.append([list(uv[l].uv) for l in t.loops]); Nn.append(list((M.to_3x3() @ t.normal)))
    out[nom + "_P"] = np.array(P, np.float32); out[nom + "_U"] = np.array(U, np.float32); out[nom + "_N"] = np.array(Nn, np.float32)
    print("MESH", nom, len(P), [round(x, 2) for x in np.array(P).reshape(-1, 3).min(0)], [round(x, 2) for x in np.array(P).reshape(-1, 3).max(0)])
np.savez(argv[1], **out)
