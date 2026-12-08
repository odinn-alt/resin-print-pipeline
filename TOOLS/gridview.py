# Orthographic front/side/top views with a known millimetre scale, for reading
# coordinates straight off a model - where a neck sits, where an arm socket is.
#
#   blender -b --python gridview.py -- model.stl out_prefix [HEIGHT_MM]
#
# Prints the mapping from pixel to millimetre for each view, so a feature spotted in
# the image can be turned back into the number the kitbash tools want.
import bpy, sys, math

A = sys.argv[sys.argv.index("--") + 1:]
src, out = A[0], A[1]
height_mm = float(A[2]) if len(A) > 2 else None
RES = 700

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_WORKBENCH'
sc.render.resolution_x = sc.render.resolution_y = RES
sc.display.shading.light = 'STUDIO'
sc.display.shading.show_shadows = False
sc.display.shading.show_cavity = True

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

vs = [v.co for v in ob.data.vertices]
lo = [min(v[i] for v in vs) for i in range(3)]
hi = [max(v[i] for v in vs) for i in range(3)]
if height_mm:
    k = height_mm / (hi[2] - lo[2])
    ob.scale = (k, k, k)
    bpy.ops.object.transform_apply(scale=True)
    vs = [v.co for v in ob.data.vertices]
    lo = [min(v[i] for v in vs) for i in range(3)]
    hi = [max(v[i] for v in vs) for i in range(3)]
# sit on z=0 and centre in x/y, so the printed numbers are the ones to use later
ob.location = (-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2])
bpy.ops.object.transform_apply(location=True)
vs = [v.co for v in ob.data.vertices]
lo = [min(v[i] for v in vs) for i in range(3)]
hi = [max(v[i] for v in vs) for i in range(3)]
ext = [hi[i] - lo[i] for i in range(3)]
cz = (lo[2] + hi[2]) / 2
span = max(ext) * 1.15
print(f"model {ext[0]:.2f} x {ext[1]:.2f} x {ext[2]:.2f} mm, "
      f"x {lo[0]:.2f}..{hi[0]:.2f}  y {lo[1]:.2f}..{hi[1]:.2f}  z {lo[2]:.2f}..{hi[2]:.2f}")

cam_data = bpy.data.cameras.new("c")
cam_data.type = 'ORTHO'
cam_data.ortho_scale = span
cam = bpy.data.objects.new("c", cam_data)
sc.collection.objects.link(cam)
sc.camera = cam
mm_px = span / RES

VIEWS = {
    "front": ((0, -span, cz), (math.pi / 2, 0, 0), "x", "z"),
    "side":  ((span, 0, cz), (math.pi / 2, 0, math.pi / 2), "-y", "z"),
    "top":   ((0, 0, hi[2] + span), (0, 0, 0), "x", "-y"),
}
for name, (loc, rot, ax, ay) in VIEWS.items():
    cam.location = loc
    cam.rotation_euler = rot
    sc.render.filepath = f"{out}_{name}.png"
    bpy.ops.render.render(write_still=True)
    if name == "top":
        c_h, c_v = 0.0, 0.0
    else:
        c_h, c_v = 0.0, cz
    print(f"{name:5s}: {RES}px across {span:.2f} mm -> {mm_px:.4f} mm/px.  "
          f"horizontal axis {ax}, centre of image = {ax} {c_h:.2f}; "
          f"vertical axis {ay}, centre of image = {ay} {c_v:.2f} "
          f"(up in the image is +{ay.lstrip('-') if ay.startswith('-') else ay})")
print("done", out)
