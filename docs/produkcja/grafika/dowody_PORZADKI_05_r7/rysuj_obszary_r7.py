from PIL import Image, ImageDraw
import sys
base='media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_01/uj8_12_v3/'
out='docs/produkcja/grafika/dowody_PORZADKI_05_r7/'
N=dict(poly=[(762,531),(1465,531),(1465,566),(1487,566),(1487,678),(762,614)],
 r1a=[(925,562,1405,600),(1479,575,1489,588)], r1b=(980,560,1340,650), r2=(1310,580,1487,610), r3=(1248,390,1360,452), seam=1256,
 prot=[(1080,300,1255,530),(1075,530,1170,586),(1135,575,1185,602),(902,558,1060,600)],
 board=[(1466,0,1672,566),(1489,0,1672,941)], vera=762)
H=dict(poly=[(875,609),(1682,609),(1682,650),(1708,650),(1708,778),(875,705)],
 r1a=[(1062,645,1614,689),(1698,660,1710,675)], r1b=(1125,643,1539,746), r2=(1504,666,1708,700), r3=(1433,448,1562,519), seam=1442,
 prot=[(1240,344,1441,608),(1234,608,1344,673),(1303,660,1361,691),(1036,640,1217,689)],
 board=[(1684,0,1920,650),(1710,0,1920,1080)], vera=875)
def draw(fn,c,tag):
    im=Image.open(base+fn).convert('RGB'); print(fn,im.size)
    d=ImageDraw.Draw(im)
    d.polygon(c['poly'],outline=(0,255,0)); d.line(c['poly']+[c['poly'][0]],fill=(0,255,0),width=3)
    for r in c['r1a']: d.rectangle(r,outline=(255,0,255),width=2)
    d.rectangle(c['r1b'],outline=(255,255,0),width=2)
    d.rectangle(c['r2'],outline=(0,255,255),width=2)
    d.rectangle(c['r3'],outline=(0,128,255),width=3)
    d.line([(c['seam'],c['r3'][1]),(c['seam'],c['r3'][3])],fill=(0,128,255),width=1)
    for r in c['prot']: d.rectangle(r,outline=(255,0,0),width=2)
    for r in c['board']: d.rectangle(r,outline=(255,80,80),width=1)
    d.line([(c['vera'],0),(c['vera'],im.size[1])],fill=(255,0,0),width=1)
    im.save(out+f'r7_{tag}_full.jpg',quality=85)
    x0=int(c['vera']*0.9); y0=int(c['r3'][1]*0.8); im.crop((x0,y0,im.size[0],min(im.size[1],int(c['poly'][4][1]*1.12)))).save(out+f'r7_{tag}_crop.jpg',quality=88)
draw('E01_SC07_UJ8-12_start_v3_native.png',N,'native')
draw('E01_SC07_UJ8-12_start_v3.png',H,'HD')
