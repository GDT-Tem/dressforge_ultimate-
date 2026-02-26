
import bpy

def _assign_color_material(obj, name, color=(1,1,1,1), roughness=0.6):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Roughness"].default_value = roughness
    if obj.data.materials: obj.data.materials[0] = mat
    else: obj.data.materials.append(mat)

def add_white_material(obj, name="Mat_White"):
    _assign_color_material(obj, name, (1,1,1,1), 0.6)

def add_black_material(obj, name="Mat_Black"):
    _assign_color_material(obj, name, (0.02,0.02,0.02,1), 0.7)
