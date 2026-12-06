import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
SP,out=sys.argv[1],sys.argv[2]
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
W=1708; im=Image.new('RGB',(W,1240),'white'); d=ImageDraw.Draw(im)
d.text((20,10),'Scena 4 — poprawka wejścia Agi do sali (ok. 22,5–27,5 s, ujęcie UJ5-06b → nowe UJ5-06c)',font=F(28),fill='black')
a=Image.open(SP+'/e1.jpg').resize((560,315)); b=Image.open(SP+'/e2.jpg').resize((560,315))
im.paste(a,(20,60)); im.paste(b,(600,60))
d.text((20,380),'TERAZ (odrzucamy): kamera z boku wzdłuż ściany (§18), drzwi z okienkiem (od środka są gładkie),\nklamka niezgodna z widokiem od środka, drzwi otwierają się na korytarz i na końcu zamykają się SAME.',font=F(20),fill=(180,0,0))
m=ImageOps.mirror(Image.open('klatki/UJ5-16_start.jpg')).resize((560,315))
im.paste(m,(20,470))
d.text((600,470),'CEL — te same drzwi co w UJ5-16, widziane od KORYTARZA\n(lustrzane odbicie widoku od środka):\n\n• gładkie szare drzwi BEZ okienka, metalowa ościeżnica\n• zawiasy na PRAWEJ krawędzi, klamka na LEWEJ\n• drzwi otwierają się OD kamery, do wnętrza sali\n• kamera na wprost drzwi, nieruchoma (§18)\n• Aga bez rękawiczek (zakłada je dopiero w UJ5-07),\n  białe papiery w LEWEJ ręce\n\n(obrazek z lewej = UJ5-16 odbity w lustrze, tylko\npoglądowo: tło będzie korytarzem, bez łóżka)',font=F(20),fill='black')
y=810
for t in ['0,0–0,7 s  Aga stoi przodem do drzwi, tyłem do kamery; PRAWA dłoń na klamce (obejmuje dźwignię od góry), papiery w LEWEJ.',
 '0,7–1,8 s  PRAWĄ ręką naciska klamkę i PCHA drzwi od siebie; skrzydło obraca się na zawiasach PRAWEJ krawędzi do sali,',
 '              szpara rośnie po LEWEJ stronie; w środku widać tylko jasną ścianę sali.',
 '1,8–3,0 s  wchodzi spokojnie (dwa kroki) przez otwór do sali; prawa ręka puszcza klamkę.',
 '3,0–3,8 s  tuż za progiem odwraca się przodem do korytarza; w trakcie obrotu przekłada papiery z LEWEJ do PRAWEJ ręki.',
 '3,8–4,3 s  LEWĄ ręką chwyta WEWNĘTRZNĄ klamkę (od strony sali); klamki od korytarza nie dotyka.',
 '4,3–5,6 s  LEWĄ ręką domyka drzwi ku korytarzowi; w zwężającej się szparze widać jej twarz i lewą dłoń na klamce.',
 '5,6–7,0 s  drzwi zamknięte i nieruchome, korytarz pusty. Drzwi NIE zamykają się same.']:
    d.text((20,y),t,font=F(19),fill='black'); y+=34
d.text((20,y+20),'Koszt: klatka startowa Seedream ok. 0,035 USD + klip 7 s ok. 0,47 USD = ok. 0,51 USD.',font=F(20),fill=(0,0,150))
im.save(out,quality=90)
