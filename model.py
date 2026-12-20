import numpy as np,sys,io,base64,json
from PIL import Image,ImageDraw
# x east y south z up, meters; center x y bottom z size xyz
m=int(sys.argv[1])
a="""window 2.45 0 1 3.2 .04 1.65
radiator 4.85 .1 .1 1.4 .2 .75
books 0.26 2.5 0 .5 3.6 2.35
cabinet 1.16 1.25 0 .9 1 .74
desk 2.62 1.25 .68 2 1 .08
drawers 3.34 1.48 0 .56 .52 .68
lamp 1.95 1.05 .76 .24 .24 .5
laptop 2.65 1.18 .76 .48 .05 .33
chair 2.65 2.27 0 .72 .64 1.08
rug 2.39 2.98 0 2.9 2.16 .015
lowcase 5.52 1.22 0 .94 .95 .85
teapot 5.5 1 .85 .22 .22 .2
plant 5.52 1.45 .85 .28 .28 .41
armchair 5.22 2.85 0 1 .9 .95
table 5.16 3.71 0 .76 .49 .48
books 5.37 4.53 0 1.18 .75 2.25
door 1.05 5.39 0 1.05 .04 2.2
hooks 2.85 5.32 1.55 1 .11 .22
cork 4.17 5.37 1.2 .94 .06 .74""" if m==18 else """window 2.95 0 2 3.85 .04 .8
board 1.35 .05 1 1.76 .08 .91
poster 3 .03 1 .82 .06 .9
shelves 4.83 .22 .91 1.7 .43 1
rack .28 2.08 0 .54 2.2 2.2
island 1.53 2.64 0 1.18 1.36 .9
scopes 1.53 2.5 .9 .78 .36 .38
desk 4.14 1.62 .79 2.5 1.06 .09
return 5.02 2.56 0 .73 .95 .88
monitor 3.55 1.34 .88 .75 .14 .46
keyboard 3.55 1.9 .88 .61 .25 .04
scope 4.6 1.4 .88 .32 .45 .45
lamp 5 1.8 .88 .22 .22 .55
stool 3.93 2.66 0 .47 .47 .57
pillar 5.77 2.6 0 .46 .64 3
sink 3.25 4.72 0 2.48 .6 .9
bottles 4 4.7 .9 .53 .3 .25"""
objs=[(s.split()[0],*map(float,s.split()[1:])) for s in a.splitlines()]
cams=[(3,5.25),(0.1,2.7),(3,.15),(5.9,2.7)]
film={'A':[4.48,2.29,1.26],'B':[2.17,.35,1.35],'C':[1.05,4.7,1.55],'D':[4.5,.48,1.57]} if m==18 else {'14':[5.4,3.23,1.24],'16':[4.37,1.91,1.45],'17':[4.27,1.3,1.31],'18':[1.35,1.43,1.46]}
route=[[2.65,2.27],[2.65,2.86],[4.12,2.86],[4.12,.52],[3.75,.52]] if m==18 else []
if len(sys.argv)==2: print(json.dumps(dict(objects=objs,cameras=cams,film=film,route=route)));quit()
w=int(sys.argv[2]);im=Image.new('RGB',(960,540),'#f4efe6');d=ImageDraw.Draw(im)
if not w:
 def pt(x,y):return (175+x*90,25+y*90)
 d.rectangle([pt(0,0),pt(6,5.4)],outline='black',width=3)
 for n,x,y,z,b,h,t in sorted(objs,key=lambda o:o[3]+o[6]):
  d.rectangle([pt(x-b/2,y-h/2),pt(x+b/2,y+h/2)],fill='#aed3d7' if n in ['window','rug','sink'] else '#e4bd8d',outline='#495363');d.text(pt(x,y),n,fill='black',anchor='mm')
 if route:d.line([pt(*p) for p in route],fill='red',width=3)
 for n,(x,y,z) in film.items():d.text(pt(x,y),n,fill='blue',anchor='mm')
 for i,p in enumerate([(3,0),(6,2.7),(3,5.4),(0,2.7)]):d.text(pt(*p),'W'+str(i+1),fill='navy',anchor='mm',stroke_width=1)
else:
 cx,cy=cams[w-1];fx,fy=[(0,-1),(1,0),(0,1),(-1,0)][w-1]
 def proj(x,y,z):
  dep=(x-cx)*fx+(y-cy)*fy
  return (480+720*((y-cy)*fx-(x-cx)*fy)/dep,245+720*(1.55-z)/dep)
 faces=[]
 for n,x,y,z,b,h,t in objs:
  pts=[(x+i*b/2,y+j*h/2,z+k*t) for k in (0,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  if min((X-cx)*fx+(Y-cy)*fy for X,Y,Z in pts)<.2:continue
  for i,ids in enumerate([[0,1,2,3],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]]):
   faces.append((sum((pts[j][0]-cx)**2+(pts[j][1]-cy)**2+(pts[j][2]-1.55)**2 for j in ids),[proj(*pts[j]) for j in ids],['#667d87','#759ba1','#9cbebd','#8fa5af','#748d99','#eac899'][i],n if i in (3,4,1,2) else ''))
 for _,p,c,n in sorted(faces,reverse=True):
  d.polygon(p,fill=c,outline='black')
  if max(x for x,y in p)-min(x for x,y in p)>55:d.text(tuple(np.mean(p,axis=0)),n,fill='black',anchor='mm')
buf=io.BytesIO();im.save(buf,format='PNG');print(base64.b64encode(buf.getvalue()).decode())