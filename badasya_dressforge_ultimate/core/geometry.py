
from math import pi, cos, sin
import bpy, bmesh
from .cloth import mark_boundary_seams
from .utils import even

def build_rings(bm, segments, radii, zs):
    rings = []
    two_pi = 2*pi
    for r, z in zip(radii, zs):
        rv = []
        for i in range(segments):
            a = two_pi * (i/segments)
            v = bm.verts.new((r*cos(a), r*sin(a), z))
            rv.append(v)
        rings.append(rv)
    bm.verts.ensure_lookup_table()
    return rings

def connect_rings(bm, ringA, ringB):
    seg = len(ringA)
    for i in range(seg):
        v0 = ringA[i]; v1 = ringA[(i+1)%seg]
        v2 = ringB[(i+1)%seg]; v3 = ringB[i]
        bm.faces.new((v0,v1,v2,v3))

def cut_panel_seams(obj, segments, panels):
    me = obj.data
    bm = bmesh.new(); bm.from_mesh(me)
    bm.verts.ensure_lookup_table(); bm.edges.ensure_lookup_table()
    edge_by_pair = {(min(e.verts[0].index, e.verts[1].index), max(e.verts[0].index, e.verts[1].index)): e for e in bm.edges}
    step = max(1, segments // panels)
    ring0 = list(range(0, segments))
    ring1 = list(range(segments, 2*segments))
    ring2 = list(range(2*segments, 3*segments))
    def set_vcut(i):
        for a,b in ((ring0[i], ring1[i]), (ring1[i], ring2[i])):
            e = edge_by_pair.get((min(a,b), max(a,b)))
            if e: e.seam = True
    for p in range(panels):
        set_vcut((p*step) % segments)
    bm.to_mesh(me); bm.free(); me.update()
    mark_boundary_seams(obj)

def make_parametric_dress(name, waist, hip, length, flare, panels, waist_h):
    mesh = bpy.data.meshes.new(name + "_mesh")
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)

    bm = bmesh.new()
    panels = even(panels, base=2, min_v=6)
    segments = max(panels*4, 32)
    waist = max(waist, 0.40); hip = max(hip, waist*0.85)
    length = max(length, 0.40); flare = max(flare, 0.25)
    waist_r = waist/(2*pi); hip_r = hip/(2*pi); hem_r = hip_r*(1.0+flare)
    zs = [waist_h, 0.0, -length]
    rs = [waist_r*0.95, waist_r, hem_r]
    rings = build_rings(bm, segments, rs, zs)
    connect_rings(bm, rings[0], rings[1]); connect_rings(bm, rings[1], rings[2])
    bm.to_mesh(mesh); bm.free()
    bpy.context.view_layer.objects.active = obj; obj.select_set(True)
    cut_panel_seams(obj, segments, panels)
    obj["segments_hint"] = segments
    return obj, segments
