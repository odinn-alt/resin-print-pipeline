# Clean reference view for multiview conditioning: square, black background, FOV 20 (rig framing).
import bpy, sys, math
A=sys.argv[sys.argv.index("--")+1:]
src, out, ang = A[0], A[1], float(A[2])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=1024; sc.render.resolution_y=1024
sc.display.shading.light='STUDIO'; sc.display.shading.show_shadows=False
sc.display.shading.background_type='VIEWPORT'; sc.display.shading.background_color=(0,0,0)
sc.world = bpy.data.worlds.new("w"); sc.world.color=(0,0,0)
bpy.ops.wm.stl_import(filepath=src)
obs=[o for o in bpy.data.objects if o.type=='MESH']
for o in obs: o.select_set(True)
bpy.context.view_layer.objects.active=obs[0]
if len(obs)>1: bpy.ops.object.join()
ob=bpy.context.view_layer.objects.active
vs=[ob.matrix_world @ v.co for v in ob.data.vertices]
cx=(max(v.x for v in vs)+min(v.x for v in vs))/2; cy=(max(v.y for v in vs)+min(v.y for v in vs))/2; cz=(max(v.z for v in vs)+min(v.z for v in vs))/2
size=max(max(v[i] for v in vs)-min(v[i] for v in vs) for i in range(3))
cam_data=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",cam_data); sc.collection.objects.link(cam); sc.camera=cam
fov=math.radians(20.0); cam_data.lens = 18.0/math.tan(fov/2)      # 36mm sensor -> 20 deg horizontal
dist = (size*0.62)/math.tan(fov/2)                                 # object spans ~80% of frame
r=math.radians(ang)
cam.location=(cx+math.sin(r)*dist, cy-math.cos(r)*dist, cz)
d=(cam.location[0]-cx, cam.location[1]-cy, cam.location[2]-cz)
cam.rotation_euler=(math.atan2(math.hypot(d[0],d[1]),d[2]),0,math.atan2(d[1],d[0])+math.pi/2)
sc.render.filepath=out
bpy.ops.render.render(write_still=True)
print("ref rendered", out)
