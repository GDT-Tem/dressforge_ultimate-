
import bpy
from .presets import FABRIC_PRESETS

def add_collision(obj, thickness_outer=0.010, damping=0.2):
    mod = obj.modifiers.get("Collision") or obj.modifiers.new("Collision", 'COLLISION')
    mod.settings.thickness_outer = thickness_outer
    mod.settings.damping = damping
    return mod

def add_solidify(obj, thickness=0.002):
    mod = obj.modifiers.get("Solidify") or obj.modifiers.new("Solidify", 'SOLIDIFY')
    mod.thickness = thickness
    mod.offset = 0.0
    return mod

def add_surface_deform(cloth_obj, body_obj):
    sdef = cloth_obj.modifiers.get("SurfaceDeform") or cloth_obj.modifiers.new("SurfaceDeform", 'SURFACE_DEFORM')
    sdef.target = body_obj
    return sdef

def add_cloth_with_preset(obj, preset_key="COTTON", self_col=True, use_sewing=True, pin_vg=None, pin_stiff=1.0):
    mod = obj.modifiers.get("Cloth") or obj.modifiers.new("Cloth", 'CLOTH')
    p = FABRIC_PRESETS[preset_key]
    s = mod.settings; c = mod.collision_settings
    s.quality = p["quality"]
    s.tension_stiffness = p["tension"]; s.compression_stiffness = p["compression"]
    s.shear_stiffness = p["shear"]; s.bending_stiffness = p["bending"]
    c.collision_quality = min(12, int(p["quality"] * 0.75))
    c.use_self_collision = self_col
    if self_col:
        c.self_friction = p["friction"]
        if hasattr(c, "self_distance_min"): c.self_distance_min = 0.002
        elif hasattr(c, "self_distance"):   c.self_distance = 0.002
    s.use_sewing_springs = bool(use_sewing)
    if pin_vg:
        s.vertex_group_mass = pin_vg; s.pin_stiffness = pin_stiff
    return mod

def bake_scene(start=1, end=180):
    sc = bpy.context.scene
    sc.frame_start = start; sc.frame_end = end
    try: bpy.ops.ptcache.free_bake_all()
    except Exception: pass
    bpy.ops.ptcache.bake_all(bake=True)

def mark_boundary_seams(obj):
    me = obj.data
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me)
    for e in bm.edges:
        if len(e.link_faces) == 1:
            e.seam = True
    bm.to_mesh(me); bm.free(); me.update()
