
import bpy, bmesh
from math import pi, sin
from .cloth import mark_boundary_seams

def create_cyl_sleeve(seg=24, r_top=0.12, r_mid=0.12, r_bot=0.12, length=0.28, name="Sleeve",
                      z_off=0.15, y_off=0.06):
    mesh = bpy.data.meshes.new(name+"_mesh")
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new(); two_pi = 2*pi
    xs = [0.0, length*0.5, length]; rs = [r_top, r_mid, r_bot]
    rings = []
    for xi, ri in zip(xs, rs):
        ring=[]
        for i in range(seg):
            a = two_pi*(i/seg)
            v = bm.verts.new((xi, ri*sin(a)+y_off, ri*cos(a)+z_off))
            ring.append(v)
        rings.append(ring)
    for i in range(len(rings)-1):
        ra, rb = rings[i], rings[i+1]
        for k in range(seg):
            bm.faces.new((ra[k], ra[(k+1)%seg], rb[(k+1)%seg], rb[k]))
    bm.to_mesh(mesh); bm.free()
    return obj

def add_sleeves(dress, segments_hint, sleeve_mode="SHORT", len_m=0.28, width_scale=0.45,
                bell_flare=1.6, puff_bulge=1.35, make_elastic=True):
    if sleeve_mode == "NONE": return
    minx,maxx = (min(v.co.x for v in dress.data.vertices), max(v.co.x for v in dress.data.vertices))
    minz,maxz = (min(v.co.z for v in dress.data.vertices), max(v.co.z for v in dress.data.vertices))
    base_r = max((maxx-minx),(maxz-minz))/2.0 * width_scale
    seg = max(24, int(segments_hint)//2)
    if sleeve_mode == "BELL":
        r_top = base_r*0.85; r_mid = base_r*1.10; r_bot = base_r*bell_flare
    elif sleeve_mode == "PUFF":
        r_top = base_r*0.60; r_mid = base_r*puff_bulge; r_bot = base_r*0.60
    else:
        r_top = r_mid = r_bot = base_r
    def mk_one(name, side=1):
        sl = create_cyl_sleeve(seg=seg, r_top=r_top, r_mid=r_mid, r_bot=r_bot, length=len_m, name=name)
        sl.location.x = side*((maxx-minx)/2.2 + r_top + 0.02)
        sl.location.z = (maxz+minz)/4.0
        sl.location.y = 0.06
        return sl
    L = mk_one("Sleeve_L", side=-1); R = mk_one("Sleeve_R", side=+1)
    prev_active = bpy.context.view_layer.objects.active
    try:
        for o in (dress, L, R): o.select_set(False)
        dress.select_set(True); L.select_set(True); R.select_set(True)
        bpy.context.view_layer.objects.active = dress
        bpy.ops.object.join()
    finally:
        try: bpy.context.view_layer.objects.active = prev_active
        except Exception: pass
    mark_boundary_seams(dress)
    if sleeve_mode == "PUFF" and make_elastic:
        me = dress.data
        vg_top = dress.vertex_groups.new(name="ElasticTop")
        vg_cuf = dress.vertex_groups.new(name="ElasticCuff")
        xs = [v.co.x for v in me.vertices]
        x_min, x_max = min(xs), max(xs)
        top_ids  = [i for i,v in enumerate(me.vertices) if abs(v.co.x - (x_min)) < 0.002]
        cuff_ids = [i for i,v in enumerate(me.vertices) if abs(v.co.x - (x_max)) < 0.002]
        if top_ids:  vg_top.add(top_ids, 1.0, 'REPLACE')
        if cuff_ids: vg_cuf.add(cuff_ids, 1.0, 'REPLACE')
