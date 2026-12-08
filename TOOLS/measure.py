import bpy, sys, os
A=sys.argv[sys.argv.index("--")+1:]
for src in A:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if src.lower().endswith(".stl"): bpy.ops.wm.stl_import(filepath=src)
    else: bpy.ops.import_scene.gltf(filepath=src)
    obs=[o for o in bpy.data.objects if o.type=='MESH']
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
    if len(obs)>1: bpy.ops.object.join()
    ob=bpy.context.view_layer.objects.active
    vs=[ob.matrix_world @ v.co for v in ob.data.vertices]
    ext=[max(v[i] for v in vs)-min(v[i] for v in vs) for i in range(3)]
    h=max(ext); i_h=ext.index(h); rest=sorted([e for k,e in enumerate(ext) if k!=i_h], reverse=True)
    print(f"{os.path.basename(src)[:44]:44} ext {ext[0]:7.2f} {ext[1]:7.2f} {ext[2]:7.2f} | height {h:7.2f}  wide {rest[0]:7.2f}  deep {rest[1]:7.2f}  deep/wide {rest[1]/rest[0]:.2f}  wide/height {rest[0]/h:.2f}")
