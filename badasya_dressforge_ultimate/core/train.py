
import bmesh

def add_train(obj, segments, length=0.5, curve=0.6):
    me = obj.data
    bm = bmesh.new(); bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    hem_ids = list(range(2*segments, 3*segments))
    mid = int(segments*0.75)
    half = max(2, int(segments*0.15))
    sector = [(mid+k)%segments for k in range(-half, half+1)]
    for k, idx in enumerate(sector):
        t = abs(k-half)/max(1,half)
        shift = length*(1.0 - curve*t)
        bm.verts[hem_ids[idx]].co.y -= shift
    bm.to_mesh(me); bm.free(); me.update()
