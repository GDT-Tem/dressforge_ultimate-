
from math import pi, cos, sin
import bpy
from ..core.cloth import add_collision

def add_boned_corset(body, waist_radius, height=0.18, count=10, rib_width=0.012, clearance=0.006):
    ribs = []
    two_pi = 2*pi
    for i in range(count):
        a = two_pi*(i/count)
        x = (waist_radius + clearance) * cos(a)
        y = (waist_radius + clearance) * sin(a)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, 0.0))
        rib = bpy.context.active_object
        rib.name = f"CorsetRib_{i:02d}"
        rib.scale = (rib_width*0.5, 0.005, height*0.5)
        rib.rotation_euler[2] = a
        add_collision(rib, thickness_outer=0.004, damping=0.5)
        rib.parent = body
        ribs.append(rib)
    return ribs
