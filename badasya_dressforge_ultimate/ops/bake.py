
import bpy
from ..core.cloth import bake_scene
from ..core.utils import ensure_active_mesh

class BDU_OT_bake(bpy.types.Operator):
    bl_idname = "bdu.bake"
    bl_label = "Bake"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        p = ctx.scene.bdu
        bake_scene(p.bake_start, p.bake_end)
        self.report({'INFO'}, "Baked.")
        return {'FINISHED'}

class BDU_OT_clear(bpy.types.Operator):
    bl_idname = "bdu.clear_cache"
    bl_label = "Clear Cache"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        try:
            bpy.ops.ptcache.free_bake_all(); self.report({'INFO'}, "Cache cleared.")
        except Exception:
            self.report({'WARNING'}, "Нема що чистити.")
        return {'FINISHED'}

class BDU_OT_finalize(bpy.types.Operator):
    bl_idname = "bdu.finalize"
    bl_label = "Finalize (Apply Solidify)"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        ob = ensure_active_mesh()
        mod = ob.modifiers.get("Solidify")
        if mod:
            bpy.ops.object.modifier_apply(modifier=mod.name); self.report({'INFO'}, "Solidify applied.")
        else:
            self.report({'WARNING'}, "Нема Solidify.")
        return {'FINISHED'}

CLASSES = (BDU_OT_bake, BDU_OT_clear, BDU_OT_finalize)
