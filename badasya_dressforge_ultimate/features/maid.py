
import bpy
from ..core.materials import add_white_material, add_black_material
from ..core.geo_helpers import make_plane, make_strip_ruffle, make_cross_strap
from ..core.cloth import add_solidify, add_cloth_with_preset
from ..core.geometry import make_parametric_dress
from ..core.neckline import apply_neckline
from ..core.sleeves import add_sleeves
from .wings import add_shoulder_wings
from ..core.utils import even, clamp

class BDU_OT_create_maid(bpy.types.Operator):
    bl_idname = "bdu.create_maid"
    bl_label = "Create Maid Outfit"
    bl_options = {'REGISTER','UNDO'}
    def execute(self, ctx):
        p = ctx.scene.bdu
        base_panels = max(16, even(p.panels))
        dress, seg = make_parametric_dress("MaidDress_Base", p.waist, p.hip, clamp(p.length, 0.55, 0.85), 0.9, base_panels, p.waist_height)
        apply_neckline(dress, seg, "U", 0.06, 0.45)
        add_sleeves(dress, seg, sleeve_mode="LONG", len_m=max(0.45, p.sleeve_len), width_scale=0.42)
        add_black_material(dress)
        apron = make_plane("Maid_Apron", sx=0.32, sy=0.55, loc=(0,0.03,0.05))
        add_white_material(apron); add_solidify(apron, 0.0016); add_cloth_with_preset(apron, preset_key="COTTON", self_col=True, use_sewing=False)
        belt = make_plane("Maid_Belt", sx=0.40, sy=0.04, loc=(0,0.031,0.30))
        add_white_material(belt); add_solidify(belt, 0.002)
        ruf = make_strip_ruffle("Maid_Ruffle_Hem", length=0.70, height=0.08, waves=36, amp=0.015, y=0.028, z=-0.25)
        add_white_material(ruf); add_solidify(ruf, 0.0012); add_cloth_with_preset(ruf, preset_key="SILK", self_col=True, use_sewing=False)
        add_shoulder_wings(dress)
        xs_l = make_cross_strap("Maid_Strap_L", side=+1); xs_r = make_cross_strap("Maid_Strap_R", side=-1)
        add_white_material(xs_l); add_white_material(xs_r); add_solidify(xs_l, 0.002); add_solidify(xs_r, 0.002)
        cuffL = make_plane("Maid_Cuff_L", sx=0.08, sy=0.03, loc=(-0.22,0.0,-0.12))
        cuffR = make_plane("Maid_Cuff_R", sx=0.08, sy=0.03, loc=( 0.22,0.0,-0.12))
        add_white_material(cuffL); add_white_material(cuffR); add_solidify(cuffL,0.002); add_solidify(cuffR,0.002)
        head = make_strip_ruffle("Maid_Headband", length=0.38, height=0.05, waves=18, amp=0.01, y=0.03, z=0.80)
        add_white_material(head); add_solidify(head, 0.0012); add_cloth_with_preset(head,"SILK",True,False)
        self.report({'INFO'}, "Maid outfit created (apron/ruffles have Cloth).")
        return {'FINISHED'}

CLASSES = (BDU_OT_create_maid,)
