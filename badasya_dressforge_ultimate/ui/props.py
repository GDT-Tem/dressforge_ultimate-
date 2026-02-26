
import bpy
from ..core.presets import FABRIC_PRESETS

class BDU_Props(bpy.types.PropertyGroup):
    waist: bpy.props.FloatProperty(name="Waist (m)", default=0.72, min=0.3, max=1.4)
    hip:   bpy.props.FloatProperty(name="Hip (m)",   default=0.96, min=0.4, max=2.0)
    length: bpy.props.FloatProperty(name="Skirt Length (m)", default=0.95, min=0.2, max=2.5)
    flare: bpy.props.FloatProperty(name="Flare", default=1.25, min=0.0, max=2.5)
    panels: bpy.props.IntProperty(name="Panels", default=12, min=6, max=48)
    waist_height: bpy.props.FloatProperty(name="Bodice Height (m)", default=0.22, min=0.1, max=0.6)

    fabric: bpy.props.EnumProperty(name="Fabric", items=[(k,k.title(),k.title()) for k in FABRIC_PRESETS.keys()], default="COTTON")
    self_collision: bpy.props.BoolProperty(name="Self Collision", default=True)
    auto_solidify: bpy.props.BoolProperty(name="Auto Solidify", default=True)
    solidify_thickness: bpy.props.FloatProperty(name="Thickness", default=0.002, min=0.0, max=0.02, subtype='DISTANCE')
    body_collision_outer: bpy.props.FloatProperty(name="Body Collision", default=0.010, min=0.0, max=0.05)

    neckline: bpy.props.EnumProperty(name="Neckline", items=[("U","U","U-shape"),("V","V","V-shape"),("STRAPLESS","Strapless","Straight strapless")], default="U")
    neckline_depth: bpy.props.FloatProperty(name="Depth (m)", default=0.10, min=0.0, max=0.35)
    neckline_width: bpy.props.FloatProperty(name="Width (0..1)", default=0.55, min=0.1, max=0.9)

    sleeve_type: bpy.props.EnumProperty(name="Sleeves", items=[("NONE","None",""),("SHORT","Short",""),("LONG","Long",""),("BELL","Bell","Flared bell sleeve"),("PUFF","Puff","Elastic top/cuff; bulged middle")], default="SHORT")
    sleeve_len: bpy.props.FloatProperty(name="Sleeve Length (m)", default=0.28, min=0.05, max=1.2)
    sleeve_width: bpy.props.FloatProperty(name="Sleeve Width scale", default=0.45, min=0.2, max=0.9)
    bell_flare: bpy.props.FloatProperty(name="Bell Flare", default=1.6, min=1.1, max=3.0)
    puff_bulge: bpy.props.FloatProperty(name="Puff Bulge", default=1.35, min=1.05, max=2.2)

    use_train: bpy.props.BoolProperty(name="Train", default=False)
    train_len: bpy.props.FloatProperty(name="Train Length (m)", default=0.5, min=0.1, max=2.5)
    train_curve: bpy.props.FloatProperty(name="Train Curve", default=0.6, min=0.0, max=1.0)

    corset: bpy.props.EnumProperty(name="Corset", items=[("OFF","Off",""), ("SOFT","Soft","Thicker bodice only"), ("BONED","Boned","Collision ribs around waist")], default="OFF")
    boned_count: bpy.props.IntProperty(name="Boned Ribs", default=10, min=6, max=24)
    boned_height: bpy.props.FloatProperty(name="Rib Height (m)", default=0.18, min=0.08, max=0.35)
    boned_width: bpy.props.FloatProperty(name="Rib Width (m)", default=0.012, min=0.006, max=0.03)
    boned_clearance: bpy.props.FloatProperty(name="Clearance (m)", default=0.006, min=0.002, max=0.02)

    silhouette: bpy.props.EnumProperty(name="Silhouette Preset", items=[("PRINCESS","Princess",""), ("MERMAID","Mermaid",""), ("BALL_GOWN","Ball Gown",""), ("MAID_CLASSIC","Maid Classic","")], default="MAID_CLASSIC")

    wings_on_forge: bpy.props.BoolProperty(name="Shoulder Wings", default=True, description="Додавати плечові волани автоматично після Forge")
    autofit_to_body: bpy.props.BoolProperty(name="Auto-Fit to Body", default=True, description="Після Forge підсаджувати сукню на манекен, якщо він виділений другим")

    use_waist_locator: bpy.props.BoolProperty(name="Use Waist Locator", default=True, description="Якщо заданий об'єкт 'талії' — сукня сідає по ньому")
    waist_locator: bpy.props.PointerProperty(name="Locator", type=bpy.types.Object, description="Будь-який об'єкт/Empty на талії персонажа; по ньому центр та висота")
    waist_locator_offset_z: bpy.props.FloatProperty(name="Offset Z", default=0.0, min=-0.3, max=0.3, subtype='DISTANCE', description="Дрібне підстроювання по висоті відносно локатора")

    bake_start: bpy.props.IntProperty(name="Bake Start", default=1, min=1)
    bake_end: bpy.props.IntProperty(name="Bake End", default=180, min=2)
