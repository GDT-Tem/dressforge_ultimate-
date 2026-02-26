
import bmesh
from .utils import clamp

def apply_neckline(obj, segments, style="U", depth=0.10, width=0.55):
    me = obj.data
    bm = bmesh.new(); bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    top_ids = list(range(0, segments))
    mid = int(segments*0.25)
    half_w = max(1, int((segments*clamp(width, 0.1, 0.9))/2))
    sector = [(mid+k)%segments for k in range(-half_w, half_w+1)]
    for i in sector:
        v = bm.verts[top_ids[i]]
        t = abs(i-mid)/max(1,half_w)
        if style == "U":
            drop = depth*(1 - (t*t))
        elif style == "V":
            drop = depth*(1 - t)
        else:
            drop = depth*0.8
        v.co.z -= drop
    if style == "STRAPLESS":
        for i in top_ids:
            bm.verts[i].co.z -= depth*0.2
    bm.to_mesh(me); bm.free(); me.update()
