#!/usr/bin/env python3
"""Generate the editable SolidCraft history; pass --colour after measuring faces."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
B = 'Dreidel'
cmds = []
def add(command, **params): cmds.append(dict(command=command, params=params))
add('solid.box', length=40, width=40, height=40, center=[0,0,30], body_name=B, name='Four sided body')
add('solid.vertex_chamfer', vertices=[[x,y,z] for x in (-20,20) for y in (-20,20) for z in (10,50)], distance=12, body=B, name='Eight corner views')
edges=[]
for a in (-1,1):
 for b in (-1,1): edges.extend([[20*a,20*b,30],[20*a,0,30+20*b],[0,20*a,30+20*b]])
add('solid.chamfer', edges=edges, distance=5, body=B, name='Twelve edge views')
# Slight overlap makes both additions part of the same solid. Small flat at tip selects Bottom.
add('solid.cone', radius=0.9, top_radius=14, height=17, base=[0,0,-6], axis='Z', operation='join', targets=[B], name='Spinning point')
add('solid.box', length=9, width=9, height=13, center=[0,0,55.5], operation='join', targets=[B], name='Stem')
for side,letter,origin,xd in [('Front','נ',[0,-19.8,30],[1,0,0]),('Right','ג',[19.8,0,30],[0,1,0]),('Back','ה',[0,19.8,30],[-1,0,0]),('Left','ש',[-19.8,0,30],[0,-1,0])]:
 add('sketch.create', plane=dict(origin=origin,x_dir=xd,y_dir=[0,0,1]), name=side+' glyph')
 add('sketch.text', text=letter, at=[0,0], height=27, font=str(ROOT/'fonts/DroidSansHebrew-Bold.ttf'), align='center', vertical_align='middle')
 add('sketch.finish')
 add('solid.extrude', distance=1.2, operation='join', targets=[B], name=side+' silver letter')
add('appearance.assign', bodies=[B], color='#1856b5', name='Classic blue')
if '--colour' in sys.argv:
 faces=json.loads((ROOT/'.lane/faces.json').read_text())['faces']
 # Four glyph extrudes have feature ids 7,9,11,13 (sketches also consume ids).
 names=[f['name'] for f in faces if f['name'].split(':')[0] in {'F7','F9','F11','F13'}]
 assert names, 'No letter faces found'
 add('appearance.assign', body=B, faces=names, color='#d7dce5', name='Silver letters')
(ROOT/'scripts/dreidel.json').write_text(json.dumps(cmds,ensure_ascii=False,indent=2)+'\n')
print('Generated',len(cmds),'commands')
