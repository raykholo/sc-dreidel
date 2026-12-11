#!/usr/bin/env python3
"""From a measuring build (raised letters), find each letter's box on its face from the raised faces'
corner points and write the shift that centres it: .lane/offsets.json {side: [dx, dz]} (sketch frame)."""
import json, pathlib
R=pathlib.Path(__file__).resolve().parent
SIDES=[('Front',[0,-1,0],[1,0,0]),('Right',[1,0,0],[0,1,0]),('Back',[0,1,0],[-1,0,0]),('Left',[-1,0,0],[0,-1,0])]
verts=json.loads((R/'.lane/exchange.json').read_text())['bodies'][0]['positions']
out={}
for side,n,xd in SIDES:
    pts=[v for v in verts if 20.3 < v[0]*n[0]+v[1]*n[1] < 21.5]
    xs=[v[0]*xd[0]+v[1]*xd[1] for v in pts]; zs=[v[2] for v in pts]
    assert pts, side
    cx=(min(xs)+max(xs))/2; cz=(min(zs)+max(zs))/2-30
    out[side]=[round(-cx,3), round(-cz,3)]
    print(side, 'box x', round(min(xs),2), round(max(xs),2), 'z', round(min(zs),2), round(max(zs),2), 'shift', out[side])
(R/'.lane/offsets.json').write_text(json.dumps(out)+'\n')
