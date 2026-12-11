#!/usr/bin/env python3
"""Generate the editable SolidCraft history.
--letters-at: place the letters with .lane/offsets.json (centred on each face), cut into the wood.
--colour: also colour the engraved letter faces (after measuring faces of that build)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
B = 'Dreidel'
WOOD = '#d8b27a'      # light maple/beech
INK = '#4a2a14'       # burnt, engraved letters
SIDES = [('Front','נ',[0,-20,30],[1,0,0]),('Right','ג',[20,0,30],[0,1,0]),('Back','ה',[0,20,30],[-1,0,0]),('Left','ש',[-20,0,30],[0,-1,0])]
cmds = []
def add(command, **params): cmds.append(dict(command=command, params=params))
add('solid.box', length=40, width=40, height=40, center=[0,0,30], body_name=B, name='Four sided body')
add('solid.vertex_chamfer', vertices=[[x,y,z] for x in (-20,20) for y in (-20,20) for z in (10,50)], distance=9, body=B, name='Eight corner views')
edges=[]
for a in (-1,1):
 for b in (-1,1): edges.extend([[20*a,20*b,30],[20*a,0,30+20*b],[0,20*a,30+20*b]])
add('solid.chamfer', edges=edges, distance=3.5, body=B, name='Twelve edge views')
# Rounded transitions between the edge flats and the sides.
soft=[]
for a in (-1,1):
 for b in (-1,1):
  soft += [[20*a,(20-3.5)*b,30],[(20-3.5)*a,20*b,30]]            # vertical edges
  soft += [[20*a,0,30+(20-3.5)*b],[(20-3.5)*a,0,30+20*b]]          # x-z edges
  soft += [[0,20*a,30+(20-3.5)*b],[0,(20-3.5)*a,30+20*b]]          # y-z edges
# Edge rounds cost about 4,500 triangles of the navigator's 10,000; the small edge flats read as rounded at
# navigator size instead.
# Turned handle with a knob; a rounded cone to the point.
add('solid.cylinder', radius=4, height=11, base=[0,0,49.5], axis='Z', operation='join', targets=[B], name='Handle')
add('solid.sphere', radius=5, center=[0,0,63], operation='join', targets=[B], name='Knob')
add('solid.cone', radius=15, top_radius=2.2, height=17, base=[0,0,10.5], axis=[0,0,-1], operation='join', targets=[B], name='Turned point')
add('solid.sphere', radius=2.6, center=[0,0,-5.2], operation='join', targets=[B], name='Rounded tip')
off = json.loads((ROOT/'.lane/offsets.json').read_text()) if '--letters-at' in sys.argv else {}
for side,letter,origin,xd in SIDES:
 dx,dz = off.get(side,[0,0])
 add('sketch.create', plane=dict(origin=origin,x_dir=xd,y_dir=[0,0,1]), name=side+' glyph')
 add('sketch.text', text=letter, at=[dx,dz], height=27, font=str(ROOT/'fonts/DroidSansHebrew-Bold.ttf'), align='center', vertical_align='middle')
 add('sketch.finish')
 if off:
  add('solid.extrude', distance=1.2, direction='reverse', operation='cut', targets=[B], name=side+' engraved letter')
 else:
  add('solid.extrude', distance=1.2, operation='join', targets=[B], name=side+' letter (measuring)')
add('appearance.assign', bodies=[B], color=WOOD, name='Light wood')
if '--colour' in sys.argv:
 faces=json.loads((ROOT/'.lane/faces.json').read_text())['faces']
 # Engraved faces: inside the 40 mm block on a side, within the letter area, recessed below the face.
 ink=[]
 for f in faces:
  c=f['centroid']
  for side,_,o,xd in SIDES:
   n=[o[0]/20,o[1]/20,0]
   depth=c[0]*n[0]+c[1]*n[1]
   if 18.7<depth<19.99 and abs(c[2]-30)<15 and abs(c[0]*xd[0]+c[1]*xd[1])<15:
    ink.append(f['point'])
 assert ink, 'No engraved faces found'
 add('appearance.assign', body=B, faces=ink, color=INK, name='Burnt letters')
(ROOT/'scripts/dreidel.json').write_text(json.dumps(cmds,ensure_ascii=False,indent=2)+'\n')
print('Generated',len(cmds),'commands')
