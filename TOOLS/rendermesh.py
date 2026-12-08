import bpy, sys, math, os
A=sys.argv[sys.argv.index("--")+1:]
src, out = A[0], A[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=560; sc.render.resolution_y=740
sc.display.shading.light='STUDIO'; sc.display.shading.show_shadows=True
(bpy.ops.wm.stl_import(filepath=src) if src.lower().endswith('.stl') else bpy.ops.import_scene.gltf(filepath=src))
obs=[o for o in bpy.data.objects if o.type=='MESH']
for o in obs:
    o.select_set(True)
bpy.context.view_layer.objects.active=obs[0]
if len(obs)>1: bpy.ops.object.join()
ob=bpy.context.view_layer.objects.active
vs=[ob.matrix_world @ v.co for v in ob.data.vertices]
mnx=min(v.x for v in vs); mxx=max(v.x for v in vs); mny=min(v.y for v in vs); mxy=max(v.y for v in vs); mnz=min(v.z for v in vs); mxz=max(v.z for v in vs)
cx,cy,cz=(mnx+mxx)/2,(mny+mxy)/2,(mnz+mxz)/2; size=max(mxx-mnx,mxy-mny,mxz-mnz)
cam_data=bpy.data.cameras.new("c"); cam=bpy.data.objects.new("c",cam_data); sc.collection.objects.link(cam); sc.camera=cam; cam_data.lens=50
for name,ang in {"front":0,"side":90,"back":180}.items():
    r=math.radians(ang)
    cam.location=(cx+math.sin(r)*size*2.3, cy-math.cos(r)*size*2.3, cz+size*0.12)
    d=(cam.location[0]-cx,cam.location[1]-cy,cam.location[2]-cz)
    cam.rotation_euler=(math.atan2(math.hypot(d[0],d[1]),d[2]),0,math.atan2(d[1],d[0])+math.pi/2)
    sc.render.filepath=f"{out}_{name}.png"; bpy.ops.render.render(write_still=True)
print("rendered",out)
