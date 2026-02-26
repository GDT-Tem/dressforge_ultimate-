
import bpy
from math import pi
from ..core.presets import sanitize_props
from ..core.geometry import make_parametric_dress
from ..core.neckline import apply_neckline
from ..core.sleeves import add_sleeves
from ..core.train import add_train
from ..features.wings import add_shoulder_wings
from ..core.cloth import add_collision, add_solidify, add_cloth_with_preset, add_surface_deform
from ..core.utils import get_body_from_selection
from ..features.corset import add_boned_corset
from ..fit.autofit import autofit_dress_by_locator, autofit_dress_to_body

def forge_geometry_from_props(p):
    sanitize_props(p)
    dress, seg = make_parametric_dress("Dress_UL", p.waist, p.hip, p.length, p.flare, p.panels, p.waist_height)
    apply_neckline(dress, seg, p.neckline, p.neckline_depth, p.neckline_width)
    add_sleeves(dress, seg, sleeve_mode=p.sleeve_type, len_m=p.sleeve_len, width_scale=p.sleeve_width,
                bell_flare=p.bell_flare, puff_bulge=p.puff_bulge, make_elastic=True)
    if p.use_train:
        add_train(dress, seg, p.train_len, p.train_curve)
    if p.wings_on_forge:
        add_shoulder_wings(dress)
    return dress, seg

class BDU_OT_forge(bpy.types.Operator):
    bl_idname = "bdu.forge"
    bl_label = "Forge Dress"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        p = ctx.scene.bdu
        dress, seg = forge_geometry_from_props(p)
        locator = p.waist_locator if p.use_waist_locator else None
        if locator:
            try: autofit_dress_by_locator(dress, locator, p.waist_height, p.waist_locator_offset_z)
            except Exception as e: print("Locator fit failed:", e)
        else:
            body = get_body_from_selection(dress)
            if body and p.autofit_to_body:
                try: autofit_dress_to_body(dress, body, p.waist_height)
                except Exception as e: print("Body fit failed:", e)
        self.report({'INFO'}, "Dress forged (Z-up, wings, locator-fit).")
        return {'FINISHED'}

class BDU_OT_auto_bind(bpy.types.Operator):
    bl_idname = "bdu.auto_bind"
    bl_label = "Auto Bind to Body (Safe)"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        p = ctx.scene.bdu
        dress = bpy.context.active_object
        body = get_body_from_selection(dress)
        if not body: raise RuntimeError("Виділи сукню (активна) + тіло (другим).")
        add_collision(body, p.body_collision_outer)
        pin_vg = "ElasticTop" if "ElasticTop" in [vg.name for vg in dress.vertex_groups] else None
        add_cloth_with_preset(dress, p.fabric, p.self_collision, use_sewing=True, pin_vg=pin_vg, pin_stiff=1.0)
        if p.auto_solidify: add_solidify(dress, p.solidify_thickness)
        add_surface_deform(dress, body)
        if p.corset == "BONED":
            waist_r = p.waist/(2*pi)
            add_boned_corset(body, waist_radius=waist_r, height=p.boned_height,
                             count=p.boned_count, rib_width=p.boned_width, clearance=p.boned_clearance)
        self.report({'INFO'}, "Auto Bind готово. У модифікаторі Surface Deform натисни Bind вручну перед Bake.")
        return {'FINISHED'}

class BDU_OT_oneclick(bpy.types.Operator):
    bl_idname = "bdu.one_click"
    bl_label = "One-Click EPIC"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        from ..core.cloth import bake_scene
        p = ctx.scene.bdu
        dress, seg = forge_geometry_from_props(p)
        body = get_body_from_selection(dress)
        locator = p.waist_locator if p.use_waist_locator else None
        if locator:
            try: autofit_dress_by_locator(dress, locator, p.waist_height, p.waist_locator_offset_z)
            except Exception as e: print("Locator fit failed (one-click):", e)
        else:
            if body and p.autofit_to_body:
                try: autofit_dress_to_body(dress, body, p.waist_height)
                except Exception as e: print("Body fit failed (one-click):", e)
        if not body:
            self.report({'WARNING'}, "Сукня згенерована. Виділи сукню + тіло і натисни Auto Bind.")
            return {'FINISHED'}
        add_collision(body, p.body_collision_outer)
        pin_vg = "ElasticTop" if "ElasticTop" in [vg.name for vg in dress.vertex_groups] else None
        add_cloth_with_preset(dress, p.fabric, p.self_collision, use_sewing=True, pin_vg=pin_vg, pin_stiff=1.0)
        if p.auto_solidify: add_solidify(dress, p.solidify_thickness)
        add_surface_deform(dress, body)
        if p.corset == "BONED":
            waist_r = p.waist/(2*pi)
            add_boned_corset(body, waist_radius=waist_r, height=p.boned_height,
                             count=p.boned_count, rib_width=p.boned_width, clearance=p.boned_clearance)
        bake_scene(p.bake_start, p.bake_end)
        self.report({'INFO'}, "One-Click EPIC: baked (переконайся, що Surface Deform був Bound).")
        return {'FINISHED'}

CLASSES = (BDU_OT_forge, BDU_OT_auto_bind, BDU_OT_oneclick)
