
import bpy

class BDU_PT_panel(bpy.types.Panel):
    bl_label = "DressForge ULTIMATE"
    bl_idname = "BDU_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Badasya Cloth"
    def draw(self, ctx):
        p = ctx.scene.bdu
        l = self.layout
        pnl = l.box(); pnl.label(text="Silhouette Preset"); pnl.prop(p, "silhouette", text=""); pnl.operator("bdu.apply_preset", icon="PRESET")
        maid = l.box(); maid.label(text="Maid Outfit"); maid.operator("bdu.create_maid", icon="OUTLINER_OB_ARMATURE")
        b = l.box(); b.label(text="Measurements (m)"); b.prop(p,"waist"); b.prop(p,"hip"); b.prop(p,"length"); b.prop(p,"waist_height"); b.prop(p,"flare"); b.prop(p,"panels"); b.operator("bdu.forge", icon="MESH_CIRCLE")
        opt = l.box(); opt.label(text="Auto Options"); opt.prop(p, "wings_on_forge", text="Shoulder Wings"); opt.prop(p, "autofit_to_body", text="Auto-Fit to Body")
        locb = l.box(); locb.label(text="Waist Locator (Imba Fit)"); locb.prop(p, "use_waist_locator", toggle=True)
        row = locb.row(align=True); row.enabled = p.use_waist_locator; row.prop(p, "waist_locator"); row.prop(p, "waist_locator_offset_z")
        row2 = locb.row(align=True); row2.enabled = p.use_waist_locator; row2.operator("bdu.make_waist_locator", icon="AUTOMERGE_ON"); row2.operator("bdu.loc_to_cursor", icon="PIVOT_CURSOR")
        b2 = l.box(); b2.label(text="Neckline & Sleeves"); b2.prop(p,"neckline"); b2.prop(p,"neckline_depth"); b2.prop(p,"neckline_width"); b2.prop(p,"sleeve_type")
        if p.sleeve_type!="NONE": b2.prop(p,"sleeve_len"); b2.prop(p,"sleeve_width")
        if p.sleeve_type=="BELL": b2.prop(p,"bell_flare")
        if p.sleeve_type=="PUFF": b2.prop(p,"puff_bulge")
        b3 = l.box(); b3.label(text="Train"); b3.prop(p,"use_train")
        if p.use_train: b3.prop(p,"train_len"); b3.prop(p,"train_curve")
        b4 = l.box(); b4.label(text="Fabric & Physics"); b4.prop(p,"fabric"); rowp = b4.row(align=True); rowp.prop(p,"self_collision"); rowp.prop(p,"auto_solidify");
        if p.auto_solidify: b4.prop(p,"solidify_thickness"); b4.prop(p,"body_collision_outer")
        row = l.row(align=True); row.operator("bdu.auto_bind", icon="MOD_PHYSICS"); row.operator("bdu.one_click", icon="FUND")
        b6 = l.box(); b6.label(text="Simulation"); b6.prop(p,"bake_start"); b6.prop(p,"bake_end")
        row = b6.row(align=True); row.operator("bdu.bake", icon="REC"); row.operator("bdu.clear_cache", icon="TRASH")
        l.operator("bdu.finalize", icon="CHECKMARK")

CLASSES = (BDU_PT_panel,)
