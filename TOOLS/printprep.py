# Turn a raw generation into a printable solid at a real size.
# usage: blender -b --python printprep.py -- in.glb out.stl HEIGHT_MM [DEEP_WIDE]
#   HEIGHT_MM  final height in mm
#   DEEP_WIDE  optional: correct the single-image depth squash to this deep/wide ratio
#
# Keeps the largest shell (AI output often carries dust fragments), welds, drops loose
# geometry, fills holes, recalculates normals, then scales and sits the model on z=0.
import bpy, bmesh, sys, math

A = sys.argv[sys.argv.index("--") + 1:]
src, dst, height_mm = A[0], A[1], float(A[2])
deep_wide = float(A[3]) if len(A) > 3 else None

bpy.ops.wm.read_factory_settings(use_empty=True)
(bpy.ops.wm.stl_import(filepath=src) if src.lower().endswith('.stl')
 else bpy.ops.import_scene.gltf(filepath=src))
obs = [o for o in bpy.data.objects if o.type == 'MESH']
for o in obs:
    o.select_set(True)
bpy.context.view_layer.objects.active = obs[0]
if len(obs) > 1:
    bpy.ops.object.join()
ob = bpy.context.view_layer.objects.active
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
print(f"in: {len(ob.data.polygons)} faces")

# --- keep only the biggest shell
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.remove_doubles(threshold=0.0001)
bpy.ops.mesh.select_all(action='DESELECT')
bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.separate(type='LOOSE')
bpy.ops.object.mode_set(mode='OBJECT')
parts = [o for o in bpy.data.objects if o.type == 'MESH']
parts.sort(key=lambda o: len(o.data.polygons), reverse=True)
if len(parts) > 1:
    print(f"dropped {len(parts)-1} loose shell(s): "
          f"{[len(p.data.polygons) for p in parts[1:][:6]]} faces")
for p in parts[1:]:
    bpy.data.objects.remove(p)
ob = parts[0]
bpy.ops.object.select_all(action='DESELECT')
ob.select_set(True)
bpy.context.view_layer.objects.active = ob

# --- close remaining holes, make normals consistent
me = ob.data
bm = bmesh.new(); bm.from_mesh(me)
open_edges = [e for e in bm.edges if len(e.link_faces) < 2]
if open_edges:
    bmesh.ops.holes_fill(bm, edges=open_edges, sides=0)
    print(f"filled {len(open_edges)} open edges")
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(me); bm.free()

# second pass in edit mode: non-manifold edges that holes_fill cannot see
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='DESELECT')
bpy.ops.mesh.select_mode(type='EDGE')
bpy.ops.mesh.select_non_manifold(extend=False)
bpy.ops.mesh.fill_holes(sides=0)
bpy.ops.mesh.select_all(action='DESELECT')
bpy.ops.mesh.select_non_manifold(extend=False)
bpy.ops.mesh.remove_doubles(threshold=0.0005)
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode='OBJECT')
bm2 = bmesh.new(); bm2.from_mesh(me)
left = len([e for e in bm2.edges if len(e.link_faces) < 2]); bm2.free()
print(f"open edges after repair: {left}")

def ext():
    vs = [v.co for v in ob.data.vertices]
    return [max(v[i] for v in vs) - min(v[i] for v in vs) for i in range(3)]

# --- optional depth correction (single-image generations come out shallow)
if deep_wide:
    e = ext(); iz = e.index(max(e))
    others = [i for i in range(3) if i != iz]
    iw = others[0] if e[others[0]] >= e[others[1]] else others[1]
    idp = others[1] if iw == others[0] else others[0]
    f = deep_wide / (e[idp] / e[iw])
    s = [1.0, 1.0, 1.0]; s[idp] = f
    ob.scale = s; bpy.ops.object.transform_apply(scale=True)
    print(f"depth x{f:.2f} -> deep/wide {deep_wide:.2f}")

e = ext(); k = height_mm / max(e)
ob.scale = (k, k, k); bpy.ops.object.transform_apply(scale=True)
vs = [v.co for v in ob.data.vertices]
ob.location = (0, 0, -min(v.z for v in vs))
bpy.ops.object.transform_apply(location=True)
e = ext()
print(f"out: {len(ob.data.polygons)} faces, {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm")
bpy.ops.wm.stl_export(filepath=dst, export_selected_objects=True)
print("WROTE", dst)
