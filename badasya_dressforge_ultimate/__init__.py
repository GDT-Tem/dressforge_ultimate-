
bl_info = {
    "name": "Badasya DressForge ULTIMATE",
    "author": "Badasya Labs",
    "version": (1, 8, 0),
    "blender": (4, 0, 0),
    "location": "3D Viewport > N-panel > Badasya Cloth",
    "description": "Z-up parametric dresses with presets, sleeves, train, boned corset, maid outfit; safe auto bind; wings & auto-fit; Waist Locator tooling.",
    "category": "Object",
}

from .register import register as _register, unregister as _unregister

def register():
    _register()

def unregister():
    _unregister()
