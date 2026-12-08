import bpy, sys, math
from mathutils import Matrix, Vector
A=sys.argv[sys.argv.index("--")+1:]
for src in A:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if src.lower().endswith(".glb"): bpy.ops.import_scene.gltf(filepath=src)
    else: bpy.ops.wm.stl_import(filepath=src)
    obs=[o for o in bpy.data.objects if o.type=='MESH']
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
    if len(obs)>1: bpy.ops.object.join()
    ob=bpy.context.view_layer.objects.active
    vs=[ob.matrix_world @ v.co for v in ob.data.vertices]
    ext=[max(v[i] for v in vs)-min(v[i] for v in vs) for i in range(3)]
    # these models are tilted 45 for printing; undo a 45 deg X rotation and re-measure
    R=Matrix.Rotation(math.radians(45),4,'X')
    vs2=[R @ v for v in vs]
    ext2=[max(v[i] for v in vs2)-min(v[i] for v in vs2) for i in range(3)]
    import os
    print(f"{os.path.basename(src)[:48]:48} as-is {ext[0]:6.1f} x {ext[1]:6.1f} x {ext[2]:6.1f} | +45X {ext2[0]:6.1f} x {ext2[1]:6.1f} x {ext2[2]:6.1f}")
