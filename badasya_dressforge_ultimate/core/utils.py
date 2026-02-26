
import bpy

def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v

def even(v, base=2, min_v=6):
    v = int(round(v / base) * base)
    return max(v, min_v)

def ensure_active_mesh():
    ob = bpy.context.active_object
    if not ob or ob.type != "MESH":
        raise RuntimeError("Активний об'єкт має бути MESH.")
    return ob

def get_body_from_selection(exclude_obj):
    sel = [o for o in bpy.context.selected_objects if o.type == 'MESH' and o != exclude_obj]
    return sel[0] if sel else None
