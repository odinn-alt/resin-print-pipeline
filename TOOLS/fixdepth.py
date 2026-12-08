# Correct the front-to-back squash in a single-image generation, then set real-world size.
# usage: blender -b --python fixdepth.py -- in.glb out.stl DEEP_WIDE_TARGET HEIGHT_MM
import bpy, sys, math
A=sys.argv[sys.argv.index("--")+1:]
src, dst, target_ratio, height_mm = A[0], A[1], float(A[2]), float(A[3])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
obs=[o for o in bpy.data.objects if o.type=='MESH']
for o in obs: o.select_set(True)
bpy.context.view_layer.objects.active=obs[0]
if len(obs)>1: bpy.ops.object.join()
ob=bpy.context.view_layer.objects.active
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

def ext():
    vs=[v.co for v in ob.data.vertices]
    return [max(v[i] for v in vs)-min(v[i] for v in vs) for i in range(3)]

e=ext(); iz=e.index(max(e))                      # tallest axis = height
others=[i for i in range(3) if i!=iz]
iw = others[0] if e[others[0]] >= e[others[1]] else others[1]   # wider of the remaining = width
idp = others[0] if iw==others[1] else others[1]                 # the other = depth
print(f"before: ext {[round(x,3) for x in e]}  deep/wide {e[idp]/e[iw]:.2f}")

factor = target_ratio / (e[idp]/e[iw])
s=[1.0,1.0,1.0]; s[idp]=factor
ob.scale=s; bpy.ops.object.transform_apply(scale=True)
e=ext(); print(f"depth x{factor:.2f} -> deep/wide {e[idp]/e[iw]:.2f}")

k = height_mm / e[iz]
ob.scale=(k,k,k); bpy.ops.object.transform_apply(scale=True)
e=ext()
print(f"scaled to {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm (height {e[iz]:.1f})")

# sit it on z=0
vs=[v.co for v in ob.data.vertices]; mnz=min(v.z for v in vs)
ob.location=(0,0,-mnz); bpy.ops.object.transform_apply(location=True)
bpy.ops.wm.stl_export(filepath=dst, export_selected_objects=True)
print("WROTE", dst)
