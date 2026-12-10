from pathlib import Path
import numpy as np
import PIL, shutil, hashlib, json
from PIL import Image, ImageDraw
from tempfile import mkdtemp
root=Path('/tmp/zero-fc-current-20261210')
dest=Path(mkdtemp(prefix='zero-uj917-R3-',dir='/workspace/scratch/1a8bbdc85755'))
out=dest
sources=['E01_SC08_UJ9-15_start_v2_native.png','UJ9-17-iris-donor.png','UJ9-17-operator-eyes-mask.png','UJ9-17-operator-native.png','UJ9-17-operator-compose.py']
for name in sources: shutil.copyfile(root/name,out/name)
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
expected=['b50929eba49a2e1b6ba172a8dcd5d42aa833755b39f90c2686459507c2a80274','01d4957917d5fa11612689f14c8d79af2ebde83c0bf37f3688d30fe5eb264a4a','afa0b5bbc3f562186eea647159fafbba42b56ca4199970a9c14aff933e79fb3c','295f3da58f5750081b49b9149b503a9e4a452e34b0556764179b0a5e17c27eac','5d9ab07f2453863a5aff93f140f8f96897ded1633c921c26576f28fda8e0dc69']
assert [digest(out/n) for n in sources]==expected
a=np.array(Image.open(out/sources[3]).convert('RGB'))
base=np.array(Image.open(out/sources[0]).convert('RGB'))
mask=Image.open(out/sources[2]).convert('L')
draw=ImageDraw.Draw(mask)
for rect in [(1017,431,1028,435),(1124,425,1134,428)]: draw.rectangle(rect,fill=255)
before=a.copy()
# Use the neighbouring lid's colour, retaining the variation along the existing dark contour.
for x in range(1019,1027):
 shade=[112,105,102,98,100,103,106,111][x-1019]
 rgb=before[433,1027].astype(float)
 a[433,x]=np.clip(np.rint(rgb+shade-float(np.dot(rgb,[.299,.587,.114]))),0,255)
for x in range(1126,1133):
 shade=[130,128,125,124,125,129,134][x-1126]
 rgb=before[426,1136].astype(float)
 a[426,x]=np.clip(np.rint(rgb+shade-float(np.dot(rgb,[.299,.587,.114]))),0,255)
m=np.asarray(mask)>0
changed=(a!=base).any(axis=2)
assert not np.any(changed & ~m)
img=Image.fromarray(a)
img.save(out/'E01_SC08_UJ9-17_start_v3_native.png')
mask.save(out/'E01_SC08_UJ9-17_start_v3_mask.png')
img.resize((1920,1080),Image.Resampling.LANCZOS).save(out/'E01_SC08_UJ9-17_start_v3.png')
prefix='E01_SC08_UJ9-17_start_v3'
checks=dict(pillow=PIL.__version__,numpy=np.__version__,modified_from_v2=int((a!=before).any(axis=2).sum()),modified_from_base=int(changed.sum()),outside_mask_from_base=int((changed&~m).sum()),scale=[1920/1672,1080/941],rectangles_inclusive=[[1017,431,1028,435],[1124,425,1134,428]],changed_left_L=np.asarray(img.convert('L'))[433,1019:1027].tolist(),changed_right_L=np.asarray(img.convert('L'))[426,1126:1133].tolist())
(out/'production.json').write_text(json.dumps(checks,indent=2))
(out/(prefix+'_produkcja.md')).write_text('# UJ9-17 START R3 — wykonanie operatora\n\nWłaściciel wykonania: AutoBot /root/uj916. Przejęcie dd3ef624. Baza: zatwierdzony UJ9-15 v2 native; pośredni obraz i maska z 9cc295d, oryginalny dawca i skrypt kompozycji w paczce. Dyspozycja: GRAF-API-012 FC §6, linie dolnych powiek. R3 to deterministyczna poprawka RGB w Python/Pillow/NumPy. Generator, prompt i negatyw dla R3: nie użyto. Historycznego promptu dawcy v2 nie odnaleziono. Dokładne polecenie: python operator_r3.py. Skrypt zawiera wszystkie współrzędne, jasności i parametry. production.json podaje pomiary oraz skalę pełnokadrowego eksportu Lanczos 1920×1080. Niezależna ocena oczekuje.\n')
shutil.copyfile(__file__,out/'operator_r3.py')
(out/'SHA256SUMS.txt').write_text(''.join(digest(p)+'  '+p.name+'\n' for p in sorted(out.iterdir())))
print(str(out),checks,digest(out/(prefix+'.png')),digest(out/(prefix+'_native.png')))
