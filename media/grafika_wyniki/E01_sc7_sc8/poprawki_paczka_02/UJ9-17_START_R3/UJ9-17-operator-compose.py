from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np, hashlib, sys, io, base64
P=Path('/tmp/zero-fc-current-20261210')
A=P/'E01_SC08_UJ9-15_start_v2_native.png'; D=P/'UJ9-17-iris-donor.png'
for f,h in [(A,'b50929eba49a2e1b6ba172a8dcd5d42aa833755b39f90c2686459507c2a80274'),(D,'01d4957917d5fa11612689f14c8d79af2ebde83c0bf37f3688d30fe5eb264a4a')]:assert hashlib.sha256(f.read_bytes()).hexdigest()==h
a=Image.open(A).convert('RGB'); d=Image.open(D).convert('RGB'); assert a.size==d.size==(1672,941)
av=np.array(a).astype(np.float32); dv=np.array(d).astype(np.float32); w,h=a.size
paths=[[(1009,408),(1016,408),(1024,410),(1032,414),(1037,417),(1040,421),(1040,426),(1036,428),(1028,432),(1021,433),(1016,431),(1012,427),(1009,421),(1008,414)],[(1112,404),(1121,403),(1132,403),(1144,403),(1157,404),(1168,405),(1167,409),(1160,415),(1152,420),(1143,424),(1133,425),(1124,426),(1118,424),(1114,420),(1111,414)]]
allm=np.zeros((h,w),dtype=bool)
c=av.copy()
for i,points in enumerate(paths):
 m=Image.new('L',a.size); ImageDraw.Draw(m).polygon(points,fill=255); pm=np.asarray(m)>0
 # Both donor corners share nearly the same native landmarks. Translate donor right by 1 and down by 4
 # to keep donor iris rims inside the exact BASE apertures while retaining the actual upward/leftward iris move.
 shifted=np.roll(dv,shift=(4,1),axis=(0,1))
 alpha=np.where(pm,np.asarray(m.filter(ImageFilter.GaussianBlur(1.9))).astype(np.float32)/255,0)
 yy,xx=np.ogrid[:h,:w]
 x0,x1,y0,y1 = (1015,1029,421,432) if i==0 else (1113,1140,413,425)
 clean=pm&(xx>=x0)&(xx<=x1)&(yy>=y0)&(yy<=y1)&(av[:,:,0]<135)&(shifted[:,:,0]>150)&(shifted[:,:,0]-shifted[:,:,2]<64)
 alpha=np.maximum(alpha,np.where(clean,.94,0))
 c+=(shifted-av)*alpha[:,:,None]
 allm|=pm
out=np.uint8(np.round(c)); chg=np.any(out!=np.uint8(av),axis=2);assert not np.any(chg&~allm)
im=Image.fromarray(out)
if '--preview' in sys.argv:
 B=(980,365,1195,450); v=Image.new('RGB',(645,526))
 v.paste(a.crop(B).resize((645,255),Image.Resampling.NEAREST),(0,0));v.paste(im.crop(B).resize((645,255),Image.Resampling.NEAREST),(0,265))
 b=io.BytesIO();v.save(b,format='JPEG',quality=84);print(base64.b64encode(b.getvalue()).decode())
else:
 outpath=P/'UJ9-17-operator-native.png';maskpath=P/'UJ9-17-operator-eyes-mask.png'
 im.save(outpath,optimize=True);Image.fromarray(np.uint8(allm)*255).save(maskpath,optimize=True)
 im.crop((980,365,1195,450)).resize((645,255),Image.Resampling.NEAREST).save(P/'UJ9-17-operator-native-eyes.png',optimize=True)
 print('changed',np.count_nonzero(chg),'outside',np.count_nonzero(chg&~allm))
 for f in (outpath,maskpath): print(f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest())

