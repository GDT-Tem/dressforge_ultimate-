
import bpy, bmesh
from math import pi, sin

def make_plane(name, sx=0.4, sy=0.7, loc=(0,0,0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc)
    ob = bpy.context.active_object; ob.name = name
    ob.scale = (sx, sy, 1)
    return ob

def make_strip_ruffle(name, length=0.8, height=0.08, waves=24, amp=0.02, z=0.0, y=0.0):
    mesh = bpy.data.meshes.new(name+"_mesh")
    ob = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(ob)
    bm = bmesh.new(); seg = waves
    prev_top = None; prev_bot = None
    for i in range(seg+1):
        t = i/seg
        x = (t-0.5)*length
        w = amp * sin(2*pi*t)
        top = bm.verts.new((x, y, z))
        bot = bm.verts.new((x, y, z - height - w))
        if prev_top and prev_bot:
            bm.faces.new((prev_top, top, bot, prev_bot))
        prev_top, prev_bot = top, bot
    bm.to_mesh(mesh); bm.free()
    return ob

def make_cross_strap(name, length=0.9, width=0.03, tilt=30.0, side=1):
    bpy.ops.mesh.primitive_plane_add()
    ob = bpy.context.active_object; ob.name = name
    ob.scale=(width, length*0.5, 1)
    ob.rotation_euler[2] = side * (tilt*pi/180.0)
    ob.location = (0, 0.0, 0.45)
    return ob
