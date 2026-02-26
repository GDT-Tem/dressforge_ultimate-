
import bpy
from ..core.presets import SILHOUETTE_PRESETS, sanitize_props

class BDU_OT_apply_preset(bpy.types.Operator):
    bl_idname = "bdu.apply_preset"
    bl_label = "Apply Preset"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        p = ctx.scene.bdu
        pr = SILHOUETTE_PRESETS[p.silhouette]
        for k,v in pr.items():
            if hasattr(p, k): setattr(p, k, v)
        sanitize_props(p)
        self.report({'INFO'}, f"Applied {p.silhouette} preset.")
        return {'FINISHED'}

CLASSES = (BDU_OT_apply_preset,)
