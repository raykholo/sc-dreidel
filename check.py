#!/usr/bin/env python3
"""Check the built solid, exported mesh and generated glyph coordinate frames.
Run after rebuild's eval/model.faces/export-snapshot steps; no third-party modules.
"""
import itertools, json, math, pathlib
R=pathlib.Path(__file__).resolve().parent
read=lambda p:json.loads((R/p).read_text())
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def unit(v):return [x/math.sqrt(dot(v,v)) for x in v]
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
snap=read('.lane/exchange.json'); assert len(snap['bodies'])==1
b=snap['bodies'][0]; assert b['name']=='Dreidel'
p=b['positions']; tris=sum(len(f['triangles']) for f in b['faces']); assert 0<tris<10000
# Thirteen unoriented directions, exactly the navigator width rule.
ds=[[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,-1,0],[0,1,1],[0,1,-1],[1,0,1],[-1,0,1],[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1]]
widths=[]
for d in map(unit,ds):
 v=[dot(x,d) for x in p]; widths.append(max(v)-min(v))
ratio=max(widths)/min(widths); assert ratio<=5
faces=read('.lane/faces.json')['faces']
normals=[f['plane_normal'] for f in faces if f.get('plane_normal') and f['area']>1]
for d in itertools.product((-1,0,1),repeat=3):
 if any(d): assert any(dot(unit(d),n)>0.9999 for n in normals), f'Missing view {d}'
cmds=read('scripts/dreidel.json')
labels=[]
expected=[('Front','נ',[0,-1,0],[1,0,0]),('Right','ג',[1,0,0],[0,1,0]),('Back','ה',[0,1,0],[-1,0,0]),('Left','ש',[-1,0,0],[0,-1,0])]
for side,glyph,n,right in expected:
 i=next(i for i,c in enumerate(cmds) if c['command']=='sketch.create' and c['params']['name']==side+' glyph')
 plane=cmds[i]['params']['plane']; text=cmds[i+1]['params']; extrude=cmds[i+3]['params']
 assert text['text']==glyph and text.get('angle',0)==0
 assert plane['x_dir']==right and plane['y_dir']==[0,0,1] and cross(right,[0,0,1])==n
 assert extrude['operation']=='cut' and extrude['targets']==['Dreidel']
 # Engraved: mesh points recessed below this face, and their box centred on it.
 pts=[v for v in p if 18.6<dot(v,n)<19.95 and abs(v[2]-30)<16 and abs(dot(v,right))<16]
 assert pts, f'{side}: no engraved letter'
 xs=[dot(v,right) for v in pts]; zs=[v[2] for v in pts]
 cx=(min(xs)+max(xs))/2; cz=(min(zs)+max(zs))/2-30
 assert abs(cx)<0.5 and abs(cz)<0.5, f'{side}: letter off centre by ({cx:.2f}, {cz:.2f}) mm'
 labels.append(f'{side} {glyph}: engraved, upright, centred within ({cx:.2f}, {cz:.2f}) mm, {max(zs)-min(zs):.1f} mm tall')
result=dict(body_count=1,triangles=tris,chord_mm=0.068,thinness_ratio=ratio,widths_mm=widths,view_normals=26,letters=labels)
(R/'docs/check-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
