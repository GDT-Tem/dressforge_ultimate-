
import bpy
from ..core.utils import get_body_from_selection

def _detect_waist_xyz_from_mesh(body_obj, samples=40, band=0.02, margin=0.15):
    deps = bpy.context.evaluated_depsgraph_get()
    eval_ob = body_obj.evaluated_get(deps)
    me = eval_ob.to_mesh()
    try:
        if not me or not me.vertices:
            return body_obj.location.x, body_obj.location.y, body_obj.location.z
        zs = [v.co.z for v in me.vertices]
        zmin, zmax = min(zs), max(zs)
        z0 = zmin + margin*(zmax - zmin)
        z1 = zmax - margin*(zmax - zmin)
        best_z = (z0+z1)/2.0; best_span = 1e9
        for i in range(samples):
            z = z0 + (z1 - z0) * (i/(samples-1))
            xs = [v.co.x for v in me.vertices if abs(v.co.z - z) <= band]
            if len(xs) < 12: continue
            span = max(xs) - min(xs)
            if span < best_span:
                best_span = span; best_z = z
        xs = [v.co.x for v in me.vertices if abs(v.co.z - best_z) <= band]
        ys = [v.co.y for v in me.vertices if abs(v.co.z - best_z) <= band]
        cx = sum(xs)/len(xs) if xs else body_obj.location.x
        cy = sum(ys)/len(ys) if ys else body_obj.location.y
        return cx, cy, best_z
    finally:
        if me: eval_ob.to_mesh_clear()

class BDU_OT_make_waist_locator(bpy.types.Operator):
    bl_idname = "bdu.make_waist_locator"
    bl_label = "Create/Detect Waist Locator"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        p = ctx.scene.bdu
        active = bpy.context.active_object
        body = get_body_from_selection(active) or (active if active and active.type=='MESH' else None)
        if not body:
            self.report({'WARNING'}, "Виділи MESH персонажа (тіло).")
            return {'CANCELLED'}
        loc = p.waist_locator
        if not loc or loc.name not in bpy.data.objects:
            bpy.ops.object.empty_add(type='PLAIN_AXES')
            loc = bpy.context.active_object; loc.name = "Waist_Locator"; p.waist_locator = loc
        x, y, z = _detect_waist_xyz_from_mesh(body)
        loc.location = (x, y, z)
        self.report({'INFO'}, "Waist Locator поставлено автоматично по тілу.")
        return {'FINISHED'}

class BDU_OT_loc_to_cursor(bpy.types.Operator):
    bl_idname = "bdu.loc_to_cursor"
    bl_label = "Snap Locator to 3D Cursor"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        p = ctx.scene.bdu
        loc = p.waist_locator
        if not loc or loc.name not in bpy.data.objects:
            bpy.ops.object.empty_add(type='PLAIN_AXES')
            loc = bpy.context.active_object; loc.name = "Waist_Locator"; p.waist_locator = loc
        loc.location = ctx.scene.cursor.location.copy()
        self.report({'INFO'}, "Waist Locator переміщено в 3D Cursor.")
        return {'FINISHED'}

CLASSES = (BDU_OT_make_waist_locator, BDU_OT_loc_to_cursor)
