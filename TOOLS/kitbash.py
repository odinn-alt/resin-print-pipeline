# Head-swap kitbash: put another model's head on this model's body.
#
#   blender -b --python kitbash.py -- body.stl donor.stl out.stl [options]
#
# A plain horizontal cut through the neck is the obvious idea and it does not work on
# chunky armour, where the helmet is fused to the shoulder pads: the whole top of the
# model comes away as one lump. So instead a *socket* is bored out - a vertical cylinder
# over the head only, boolean-differenced away. The body stays watertight, the pads stay
# whole, and the new head is then seated in the socket with a deliberate overlap so there
# is solid material through the joint, and unioned on.
#
# Where the old head is, and how big it is, is measured rather than guessed: cut high
# enough that the head is its own island (--find-cut), and the piece nearest the centre
# line is it.
#
# Everything is in final millimetres - the body is scaled to --height before any cutting,
# so --rise, --forward and --overlap mean what they say on the finished figure.
import bpy, bmesh, sys, argparse
from mathutils import Vector

A = sys.argv[sys.argv.index("--") + 1:]
ap = argparse.ArgumentParser()
ap.add_argument("body"); ap.add_argument("donor"); ap.add_argument("out")
ap.add_argument("--height", type=float, default=65.0, help="final height of the figure, mm")
ap.add_argument("--find-cut", type=float, default=0.88,
                help="fraction of body height at which the old head stands alone; --probe to find it")
ap.add_argument("--socket-z", type=float, default=0.78,
                help="fraction of body height for the socket floor, i.e. the neck line")
ap.add_argument("--socket-shape", default="cylinder", choices=["cylinder", "sphere"],
                help="sphere lifts a helmet out without boring down into the chest; "
                     "with sphere, --socket-z is the centre of the hollow, not its floor")
ap.add_argument("--socket-margin", type=float, default=1.05,
                help="socket radius as a multiple of the old head's half-width")
ap.add_argument("--match", default="width", choices=["width", "depth", "height"],
                help="which dimension of the old head the new one is matched to")
ap.add_argument("--head-scale", type=float, default=1.0, help="multiplier on the auto-matched head size")
ap.add_argument("--donor-cut", type=float, default=0.82, help="cut the donor at this fraction of its height")
ap.add_argument("--rise", type=float, default=0.0, help="mm to lift the head out of the collar")
ap.add_argument("--forward", type=float, default=0.0, help="mm to shift the head forward (-Y)")
ap.add_argument("--overlap", type=float, default=1.5, help="mm the head plugs down past the socket floor")
ap.add_argument("--body-faces", type=int, default=250000)
ap.add_argument("--head-faces", type=int, default=150000)
ap.add_argument("--probe", action="store_true",
                help="report how the body's top splits at a range of cut heights, then stop")
ap.add_argument("--socket-xy", type=float, nargs=2, metavar=("X", "Y"),
                help="place the socket here by hand instead of finding the old head automatically "
                     "(use gridview.py to read the coordinates off the model)")
ap.add_argument("--socket-d", type=float, help="socket diameter in mm, with --socket-xy")
ap.add_argument("--head-size", type=float,
                help="new head's --match dimension in mm, instead of matching the old head")
ap.add_argument("--keep-frame", action="store_true",
                help="do not re-centre in x/y: the model is already squared up by align.py")
ap.add_argument("--no-socket", action="store_true",
                help="do not bore the socket; just union the new head over the old one")
a = ap.parse_args(A)

bpy.ops.wm.read_factory_settings(use_empty=True)


def sel(ob):
    bpy.ops.object.select_all(action='DESELECT')
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def box(ob):
    vs = [v.co for v in ob.data.vertices]
    lo = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
    hi = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    return lo, hi, hi - lo


def imp(path, name):
    before = set(bpy.data.objects)
    (bpy.ops.wm.stl_import(filepath=path) if path.lower().endswith('.stl')
     else bpy.ops.import_scene.gltf(filepath=path))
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


def scale_to_height(ob, mm):
    _, _, e = box(ob)
    k = mm / e.z
    sel(ob); ob.scale = (k, k, k)
    bpy.ops.object.transform_apply(scale=True)
    return k


def centre(ob, xy=True):
    """Centre in x/y and sit on z=0 - the same frame gridview.py reports, so coordinates
    read off those views can be passed straight to --socket-xy. xy=False only drops it
    onto z=0, for a model already squared up by align.py, whose x origin is its plane of
    symmetry rather than the middle of its bounding box."""
    lo, hi, _ = box(ob)
    ob.location = (-(lo.x + hi.x) / 2 if xy else 0, -(lo.y + hi.y) / 2 if xy else 0, -lo.z)
    sel(ob); bpy.ops.object.transform_apply(location=True)


def seal(ob):
    """Close the open boundary a cut leaves behind and fix the normals."""
    me = ob.data
    bm = bmesh.new(); bm.from_mesh(me)
    open_edges = [e for e in bm.edges if len(e.link_faces) < 2]
    if open_edges:
        bmesh.ops.holes_fill(bm, edges=open_edges, sides=0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    sel(ob)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_mode(type='EDGE')
    bpy.ops.mesh.select_all(action='DESELECT')
    bpy.ops.mesh.select_non_manifold(extend=False)
    bpy.ops.mesh.fill_holes(sides=0)
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode='OBJECT')


def bisect(ob, z, keep):
    """keep='below' or 'above'."""
    me = ob.data
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-6,
                           plane_co=(0, 0, z), plane_no=(0, 0, 1),
                           clear_inner=(keep == 'above'), clear_outer=(keep == 'below'))
    bm.to_mesh(me); bm.free()
    seal(ob)


def loose(ob):
    sel(ob)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.separate(type='LOOSE')
    bpy.ops.object.mode_set(mode='OBJECT')
    return [o for o in bpy.context.selected_objects if o.type == 'MESH']


def decimate(ob, target):
    if len(ob.data.polygons) <= target:
        return
    sel(ob)
    m = ob.modifiers.new("dec", 'DECIMATE')
    m.ratio = target / len(ob.data.polygons)
    bpy.ops.object.modifier_apply(modifier=m.name)


def clean(ob):
    """Sculpt STLs arrive with duplicate vertices and degenerate faces, and the exact
    boolean solver quietly produces nonsense on those - typically handing back the
    cutter itself. Weld and tidy before going anywhere near a boolean."""
    sel(ob)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.remove_doubles(threshold=1e-5)
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode='OBJECT')


def volume(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    v = bm.calc_volume(signed=False); bm.free()
    return v


def boolean(target, cutter, op):
    before_e, before_f = box(target)[2], len(target.data.polygons)
    before_v, cut_v = volume(target), volume(cutter)
    sel(target)
    m = target.modifiers.new("b", 'BOOLEAN')
    m.operation = op; m.object = cutter; m.solver = 'EXACT'
    bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.data.objects.remove(cutter)
    after, nf = box(target)[2], len(target.data.polygons)
    after_v = volume(target)
    print(f"  {op.lower()} -> {nf} faces, {after.x:.1f} x {after.y:.1f} x {after.z:.1f} mm, "
          f"volume {before_v:.0f} -> {after_v:.0f} mm3")
    # The exact solver fails silently where the cutter's surface runs exactly along the
    # model's: it hands back the cutter, or the union, or almost nothing. Bounding boxes
    # miss a cutter that sits wholly inside the model, so check the volume, which cannot.
    if op == 'DIFFERENCE':
        grew = (after.x > before_e.x + 0.01 or after.y > before_e.y + 0.01
                or after.z > before_e.z + 0.01)
        # a real difference removes something, but never more than the cutter holds
        removed = before_v - after_v
        if grew or nf < before_f * 0.4 or removed <= cut_v * 0.02 or removed > cut_v * 1.02:
            return False
    return True


def cutter_at(shape, x, y, z0, z1, r):
    if shape == 'sphere':
        # A helmet is a ball, not a shaft. A sphere lifts it out without boring a hole
        # down through the chest behind it. z0 is its centre height here.
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r,
                                             location=(x, y, z0))
    else:
        depth = z1 - z0
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=depth,
                                            location=(x, y, z0 + depth / 2))
    return bpy.context.view_layer.objects.active


def bore(target, shape, x, y, z0, z1, r):
    """Difference the cutter out, nudging the radius until the solver stops choking on a
    surface that lies exactly along the model's own."""
    snap = target.data.copy()
    for i, dr in enumerate((0.0, 0.17, -0.21, 0.41, -0.46, 0.83)):
        if i:
            target.data = snap.copy()
            print(f"  retrying the socket at radius {r + dr:.2f} mm")
        if boolean(target, cutter_at(shape, x, y, z0, z1, r + dr), 'DIFFERENCE'):
            return r + dr
    sys.exit("could not bore the socket: the boolean solver failed at every radius tried.")


def pieces_at(src, z, cx, cy):
    """Cut a throwaway copy of src at z and return (offset-from-centre, lo, hi, ext) per piece."""
    sel(src); bpy.ops.object.duplicate()
    tmp = bpy.context.view_layer.objects.active
    bisect(tmp, z, 'above')
    ps = loose(tmp)
    rows = []
    for p in ps:
        plo, phi, pe = box(p)
        d = (((plo.x + phi.x) / 2 - cx) ** 2 + ((plo.y + phi.y) / 2 - cy) ** 2) ** 0.5
        rows.append((d, plo, phi, pe))
    for p in ps:
        bpy.data.objects.remove(p)
    rows.sort(key=lambda t: t[0])
    return rows


# ---------------------------------------------------------------- body
body = imp(a.body, "body")
clean(body)
scale_to_height(body, a.height)
centre(body, xy=not a.keep_frame)
lo, hi, e = box(body)
cx, cy = (lo.x + hi.x) / 2, (lo.y + hi.y) / 2
print(f"body {e.x:.1f} x {e.y:.1f} x {e.z:.1f} mm, {len(body.data.polygons)} faces")

decimate(body, a.body_faces)
sel(body); bpy.ops.object.duplicate()
probe = bpy.context.view_layer.objects.active
probe.name = "probe"
decimate(probe, 120000)

if a.probe:
    # The old head can only be *found* where the cut leaves it as its own island. Too low
    # and it is still joined to the torso and the pads, and the whole top comes off as one.
    for i in range(16):
        f = 0.70 + 0.015 * i
        rows = pieces_at(probe, lo.z + e.z * f, cx, cy)
        print(f"  cut {f:.3f} (z={lo.z + e.z * f:5.2f}): {len(rows)} piece(s)  "
              + "  ".join(f"[{r[3].x:.1f}x{r[3].y:.1f}x{r[3].z:.1f} @{r[0]:.1f}off]" for r in rows[:4]))
    sys.exit(0)

if a.socket_xy:
    # Deeply recessed heads never come away as their own island at any cut height -
    # the collar ring or the backpack keeps them attached - so they are placed by hand.
    nx, ny = a.socket_xy
    d = a.socket_d or 11.0
    hext = Vector((d, d, d))
    print(f"socket placed by hand at x={nx:.2f} y={ny:.2f}, {d:.2f} mm across")
else:
    rows = pieces_at(probe, lo.z + e.z * a.find_cut, cx, cy)
    print(f"at {a.find_cut:.1%} the top splits into {len(rows)} piece(s):")
    for d, plo, phi, pe in rows[:5]:
        print(f"   {pe.x:5.2f} x {pe.y:5.2f} x {pe.z:5.2f} mm, {d:5.2f} mm off centre")
    if len(rows) == 1:
        print("   !! nothing separated - --find-cut is too low, or the old head stays joined to "
              "the collar or backpack at every height.\n      Run --probe; if no small central "
              "piece ever appears, place the socket by hand with --socket-xy / --socket-d.")
        sys.exit(1)
    hd, hlo, hhi, hext = rows[0]
    nx, ny = (hlo.x + hhi.x) / 2, (hlo.y + hhi.y) / 2
    print(f"taking the centre piece as the old head, at x={nx:.2f} y={ny:.2f}")
bpy.data.objects.remove(probe)

zsock = lo.z + e.z * a.socket_z
if not a.no_socket:
    r = max(hext.x, hext.y) / 2 * a.socket_margin
    print(f"boring a {2*r:.2f} mm {a.socket_shape} socket at ({nx:.2f}, {ny:.2f}), "
          f"z={zsock:.2f}")
    r = bore(body, a.socket_shape, nx, ny, zsock, hi.z + 5, r)
    if a.socket_shape == 'sphere':
        zsock -= r * 0.55          # seat the new head against the bottom of the hollow

# ---------------------------------------------------------------- donor head
donor = imp(a.donor, "donor")
dlo, _, de = box(donor)
bisect(donor, dlo.z + de.z * a.donor_cut, 'above')
hparts = loose(donor)
hparts.sort(key=lambda o: len(o.data.polygons), reverse=True)
for p in hparts[1:]:
    bpy.data.objects.remove(p)
head = hparts[0]
head.name = "head"
clean(head)
_, _, he = box(head)
print(f"donor head cut at {a.donor_cut:.1%}: {he.x:.2f} x {he.y:.2f} x {he.z:.2f} (donor units)")

DIM = {"width": 0, "depth": 1, "height": 2}[a.match]
target = (a.head_size if a.head_size else hext[DIM]) * a.head_scale
k = target / he[DIM]
sel(head); head.scale = (k, k, k)
bpy.ops.object.transform_apply(scale=True)
hlo2, hhi2, he = box(head)
print(f"head scaled x{k:.3f} -> {he.x:.2f} x {he.y:.2f} x {he.z:.2f} mm "
      f"(matching the old head's {a.match} of {target:.2f} mm)")

head.location = (nx - (hlo2.x + hhi2.x) / 2,
                 ny - (hlo2.y + hhi2.y) / 2 - a.forward,
                 zsock - a.overlap - hlo2.z + a.rise)
sel(head); bpy.ops.object.transform_apply(location=True)
hlo2, hhi2, _ = box(head)
print(f"head seated z {hlo2.z:.2f} -> {hhi2.z:.2f} (socket floor {zsock:.2f})")

decimate(head, a.head_faces)
boolean(body, head, 'UNION')
seal(body)

bm = bmesh.new(); bm.from_mesh(body.data)
openx = len([e for e in bm.edges if len(e.link_faces) < 2]); bm.free()
scale_to_height(body, a.height)
centre(body, xy=not a.keep_frame)
_, _, e = box(body)
print(f"out: {len(body.data.polygons)} faces, {e.x:.1f} x {e.y:.1f} x {e.z:.1f} mm, open edges {openx}")
sel(body)
bpy.ops.wm.stl_export(filepath=a.out, export_selected_objects=True)
print("WROTE", a.out)
