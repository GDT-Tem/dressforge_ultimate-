
import bpy
from ..core.geo_helpers import make_strip_ruffle
from ..core.materials import add_white_material
from ..core.cloth import add_solidify, add_cloth_with_preset
from ..core.cloth import mark_boundary_seams

def add_shoulder_wings(base_obj, length=0.45, height=0.06, waves=24, amp=0.012, y=0.02, z=0.45, x_off=0.18):
    lvol = make_strip_ruffle("Wings_Shoulder_L", length=length, height=height, waves=waves, amp=amp, y=y, z=z)
    rvol = make_strip_ruffle("Wings_Shoulder_R", length=length, height=height, waves=waves, amp=amp, y=y, z=z)
    lvol.location.x = -x_off; rvol.location.x = x_off
    add_white_material(lvol); add_white_material(rvol)
    add_solidify(lvol, 0.0012); add_solidify(rvol, 0.0012)
    add_cloth_with_preset(lvol, "SILK", True, False)
    add_cloth_with_preset(rvol, "SILK", True, False)
    prev_active = bpy.context.view_layer.objects.active
    try:
        for o in (base_obj, lvol, rvol): o.select_set(False)
        base_obj.select_set(True); lvol.select_set(True); rvol.select_set(True)
        bpy.context.view_layer.objects.active = base_obj
        bpy.ops.object.join()
    finally:
        try: bpy.context.view_layer.objects.active = prev_active
        except Exception: pass
    mark_boundary_seams(base_obj)
