# Close-up of the top of a model (head), front and 3/4.
import bpy, sys, math
A=sys.argv[sys.argv.index("--")+1:]
src, out = A[0], A[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=640; sc.render.resolution_y=640
sc.display.shading.light='STUDIO'; sc.display.shading.show_shadows=True
(bpy.ops.wm.stl_import(filepath=src) if src.lower().endswith('.stl') else bpy.ops.import_scene.gltf(filepath=src))
obs=[o for o in bpy.data.objects if o.type=='MESH']
for o in obs: o.select_set(True)
bpy.context.view_layer.objects.active=obs[0]
if len(obs)>1: bpy.ops.object.join()
ob=bpy.context.view_layer.objects.active
vs=[ob.matrix_world @ v.co for v in ob.data.vertices]
mnz=min(v.z for v in vs); mxz=max(v.z for v in vs); H=mxz-mnz
head=[v for v in vs if v.z > mnz + 0.80*H]          # top 20% = head
cx=(max(v.x for v in head)+min(v.x for v in head))/2
cy=(max(v.y for v in head)+min(v.y for v in head))/2
cz=(max(v.z for v in head)+min(v.z for v in head))/2
size=max(max(v[i] for v in head)-min(v[i] for v in head) for i in range(3))
cam_data=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",cam_data); sc.collection.objects.link(cam); sc.camera=cam; cam_data.lens=85
for name,ang in {"face":0,"face34":35}.items():
    r=math.radians(ang); dist=size*4.2
    cam.location=(cx+math.sin(r)*dist, cy-math.cos(r)*dist, cz+size*0.15)
    d=(cam.location[0]-cx,cam.location[1]-cy,cam.location[2]-cz)
    cam.rotation_euler=(math.atan2(math.hypot(d[0],d[1]),d[2]),0,math.atan2(d[1],d[0])+math.pi/2)
    sc.render.filepath=f"{out}_{name}.png"; bpy.ops.render.render(write_still=True)
print("head rendered", out)
