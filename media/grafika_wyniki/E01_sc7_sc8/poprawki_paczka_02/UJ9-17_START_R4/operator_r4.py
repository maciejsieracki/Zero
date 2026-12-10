from pathlib import Path
from PIL import Image
import numpy as np
import hashlib, json, PIL
root=Path(__file__).resolve().parent
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
load=lambda name: Image.open(root/name)
r3=root/'E01_SC08_UJ9-17_start_v3_native.png'
base=root/'E01_SC08_UJ9-15_start_v2_native.png'
assert digest(r3)=='4c3dbda8737c6d305a7413a3e3c19f8ee62ab2a882f903e2ab063d4df2841509'
assert digest(base)=='b50929eba49a2e1b6ba172a8dcd5d42aa833755b39f90c2686459507c2a80274'
native=np.array(Image.open(r3)); repaired=native.copy()
# Each row specifies the continuous scleral transition or lower-lid contour in §4.
# RGB chroma is sampled from the adjacent intact tissue in this same native frame.
rows={423:(1135,[161,164,167,169],(1131,423)),424:(1133,[162,163,164,166,168,170],(1131,424)),425:(1130,[154,157,160,161,162,163,165,166,167],(1131,424)),426:(1132,[132,132,131,130,129,128,126],(1132,426))}
for y,(x0,levels,(sx,sy)) in rows.items():
 rgb=native[sy,sx].astype(float); lum=np.dot(rgb,[.299,.587,.114])
 for dx,value in enumerate(levels):
  repaired[y,x0+dx]=np.uint8(np.clip(np.rint(rgb+value-lum),0,255))
mask=np.zeros(native.shape[:2],dtype=np.uint8);mask[420:428,1130:1139]=255
cumulative=np.maximum(np.asarray(load('E01_SC08_UJ9-17_start_v3_mask.png')),mask)
changes=np.any(repaired!=native,axis=2)
overall=np.any(repaired!=np.asarray(Image.open(base)),axis=2)
assert not np.any(changes & (mask==0)) and not np.any(overall & (cumulative==0))
out=Image.fromarray(repaired)
for suffix,img in [('native',out),('mask',Image.fromarray(cumulative)),('delta_mask',Image.fromarray(mask))]:
 img.save(root/('E01_SC08_UJ9-17_start_v4_'+suffix+'.png'))
hd=out.resize((1920,1080),Image.Resampling.LANCZOS);hd.save(root/'E01_SC08_UJ9-17_start_v4.png')
L=np.asarray(out.convert('L'));H=np.asarray(hd.convert('L'))
print(json.dumps(dict(changed=int(changes.sum()),outside_vs_r3=int(np.count_nonzero(changes&(mask==0))),outside_vs_base=int(np.count_nonzero(overall&(cumulative==0))),lid=L[426,1132:1138].tolist(),sclera=L[425,1132:1139].tolist(),hd_lid_patch=H[485:490,1298:1308].tolist(),pillow=PIL.__version__,numpy=np.__version__,scale=[1920/1672,1080/941]),indent=2))
