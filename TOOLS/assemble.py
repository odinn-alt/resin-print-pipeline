# Put a modular kit together: a base model plus parts placed by hand.
#
#   blender -b --python assemble.py -- spec.json out.stl [--preview] [--union]
#
# Multi-part packs are exported one part per file, each laid flat at its own print
# offset, so nothing lines up when loaded together. This places each part with an
# explicit scale, rotation and position, optionally mirrored to the other side - which
# only works if the base has been squared to the axes first (see align.py).
#
# spec.json:
#   {
#     "dir":   "folder the part files live in",
#     "base":  "torso_sq.stl",            # already at final size, centred, on z=0
#     "scale": 1.713,                     # native part units -> the base's size
#     "parts": [
#       {"file": "Shoulder Crux.stl", "rot": [0,-90,0], "loc": [13,0,46]},
#       {"file": "Shoulder Crux.stl", "rot": [0,-90,0], "loc": [13,0,46], "mirror": true}
#     ]
#   }
#
# rot is XYZ Euler degrees, applied before loc. mirror flips x last, so one solved
# placement serves both sides. --preview decimates heavily for fast turnaround;
# --union runs a real boolean instead of leaving the parts as overlapping solids.
import bpy, bmesh, sys, json, os, math

A = sys.argv[sys.argv.index("--") + 1:]
spec_path, out = A[0], A[1]
PREVIEW = "--preview" in A
UNION = "--union" in A
spec = json.load(open(spec_path))
root = spec.get("dir", os.path.dirname(spec_path))
part_scale = spec.get("scale", 1.0)

bpy.ops.wm.read_factory_settings(use_empty=True)


def sel(ob):
    bpy.ops.object.select_all(action='DESELECT')
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def box(ob):
    vs = [v.co for v in ob.data.vertices]
    return [min(v[i] for v in vs) for i in range(3)], [max(v[i] for v in vs) for i in range(3)]


def imp(path, name):
    before = set(bpy.data.objects)
    bpy.ops.wm.stl_import(filepath=path)
    new = [o for o in set(bpy.data.objects) - before if o.type == 'MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for o in new:
        o.select_set(True)
    bpy.context.view_layer.objects.active = new[0]
    if len(new) > 1:
        bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    ob.name = name
    return ob


def decimate(ob, target):
    if len(ob.data.polygons) <= target:
        return
    sel(ob)
    m = ob.modifiers.new("dec", 'DECIMATE')
    m.ratio = target / len(ob.data.polygons)
    bpy.ops.object.modifier_apply(modifier=m.name)


base = imp(os.path.join(root, spec["base"]) if not os.path.isabs(spec["base"]) else spec["base"],
           "base")
if PREVIEW:
    decimate(base, 120000)
blo, bhi = box(base)
print(f"base {bhi[0]-blo[0]:.1f} x {bhi[1]-blo[1]:.1f} x {bhi[2]-blo[2]:.1f} mm, "
      f"{len(base.data.polygons)} faces")

placed = []
for i, p in enumerate(spec["parts"]):
    ob = imp(os.path.join(root, p["file"]), f"part{i}")
    if PREVIEW:
        decimate(ob, 90000)
    s = part_scale * p.get("scale", 1.0)
    # the part's own origin is wherever the sculptor left it; work from its centre,
    # so loc means "put the middle of this part here"
    lo, hi = box(ob)
    ob.location = (-(lo[0]+hi[0])/2, -(lo[1]+hi[1])/2, -(lo[2]+hi[2])/2)
    sel(ob); bpy.ops.object.transform_apply(location=True)
    ob.scale = (s, s, s)
    # "order" says which axis turns first: standing an arm up needs the Y turn before
    # the X one that swings it forward, which the default XYZ cannot express.
    ob.rotation_mode = p.get("order", "XYZ")
    ob.rotation_euler = [math.radians(d) for d in p.get("rot", [0, 0, 0])]
    bpy.ops.object.transform_apply(scale=True, rotation=True)
    ob.location = p.get("loc", [0, 0, 0])
    sel(ob); bpy.ops.object.transform_apply(location=True)
    if p.get("mirror"):
        # mirror last, about x=0, so one solved placement serves the other side too
        ob.scale = (-1, 1, 1)
        bpy.ops.object.transform_apply(scale=True)
        sel(ob)
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.mesh.normals_make_consistent(inside=False)
        bpy.ops.object.mode_set(mode='OBJECT')
    lo, hi = box(ob)
    print(f"  {p['file']:22s} {'(mirrored) ' if p.get('mirror') else ''}"
          f"{hi[0]-lo[0]:5.1f} x {hi[1]-lo[1]:5.1f} x {hi[2]-lo[2]:5.1f} mm  at "
          f"x {lo[0]:6.1f}..{hi[0]:5.1f}  y {lo[1]:6.1f}..{hi[1]:5.1f}  z {lo[2]:5.1f}..{hi[2]:5.1f}")
    placed.append(ob)

if UNION:
    for ob in placed:
        sel(base)
        m = base.modifiers.new("u", 'BOOLEAN')
        m.operation = 'UNION'; m.object = ob; m.solver = 'EXACT'
        bpy.ops.object.modifier_apply(modifier=m.name)
        bpy.data.objects.remove(ob)
        print(f"  unioned -> {len(base.data.polygons)} faces")
    final = base
else:
    sel(base)
    for ob in placed:
        ob.select_set(True)
    bpy.ops.object.join()
    final = bpy.context.view_layer.objects.active

lo, hi = box(final)
print(f"out: {len(final.data.polygons)} faces, "
      f"{hi[0]-lo[0]:.1f} x {hi[1]-lo[1]:.1f} x {hi[2]-lo[2]:.1f} mm")
sel(final)
bpy.ops.wm.stl_export(filepath=out, export_selected_objects=True)
print("WROTE", out)
