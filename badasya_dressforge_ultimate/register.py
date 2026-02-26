
import bpy

# Import modules that define CLASSES tuples
from .ui.props import BDU_Props
from .ops.presets_apply import CLASSES as _PRESET_CLASSES
from .ops.forge import CLASSES as _FORGE_CLASSES
from .ops.bake import CLASSES as _BAKE_CLASSES
from .fit.waist_locator import CLASSES as _LOCATOR_CLASSES
from .features.maid import CLASSES as _MAID_CLASSES
from .ui.panel import CLASSES as _UI_CLASSES

_CLASSES = (
    BDU_Props,
    *_PRESET_CLASSES,
    *_FORGE_CLASSES,
    *_BAKE_CLASSES,
    *_LOCATOR_CLASSES,
    *_MAID_CLASSES,
    *_UI_CLASSES,
)

def register():
    for c in _CLASSES:
        bpy.utils.register_class(c)
    bpy.types.Scene.bdu = bpy.props.PointerProperty(type=BDU_Props)

def unregister():
    del bpy.types.Scene.bdu
    for c in reversed(_CLASSES):
        bpy.utils.unregister_class(c)
