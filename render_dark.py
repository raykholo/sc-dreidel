#!/usr/bin/env python3
"""Composite a CLI transparent RGBA snapshot on a charcoal background, stdlib only."""
import pathlib, subprocess, os, struct, zlib, binascii
R=pathlib.Path(__file__).resolve().parent
subprocess.run([os.environ.get('SOLIDCRAFT_CLI','/var/home/ray/.local/bin/solidcraft-cli'),'snapshot',str(R/'dreidel.sc'),'--out',str(R/'.lane/transparent.png'),'--view','iso','--width','900','--height','900','--transparent','--no-grid','--no-axes'],check=True)
b=(R/'.lane/transparent.png').read_bytes(); pos=8; data=b''
while pos<len(b):
 n=struct.unpack('>I',b[pos:pos+4])[0]; t=b[pos+4:pos+8]; c=b[pos+8:pos+8+n];pos+=12+n
 if t==b'IHDR': w,h,depth,colour,_,_,interlace=struct.unpack('>IIBBBBB',c)
 if t==b'IDAT':data+=c
assert (depth,colour,interlace)==(8,6,0)
raw=zlib.decompress(data); stride=w*4; prev=bytearray(stride); out=bytearray(); at=0
def paeth(a,b,c):
 p=a+b-c; ds=[abs(p-a),abs(p-b),abs(p-c)];return (a,b,c)[ds.index(min(ds))]
for y in range(h):
 f=raw[at];at+=1; row=bytearray(raw[at:at+stride]);at+=stride
 for i in range(stride):
  a=row[i-4] if i>=4 else 0;b=prev[i];c=prev[i-4] if i>=4 else 0
  row[i]=(row[i]+(0,a,b,(a+b)//2,paeth(a,b,c))[f])%256
 out.append(0)
 for i in range(0,stride,4):
  alpha=row[i+3];out.extend((row[i+j]*alpha+bg*(255-alpha)+127)//255 for j,bg in enumerate((24,29,40)))
 prev=row

def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',binascii.crc32(t+d)&0xffffffff)
(R/'docs/dark-iso.png').write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(out))+chunk(b'IEND',b''))
