from PIL import Image, ImageDraw, ImageFont
import math
W,H=1600,1100
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
def F(s): 
    try: return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
    except: return ImageFont.load_default()
f,fb,fs=F(20),F(26),F(16)
# room
R=(80,110,1100,1000); d.rectangle(R,outline='black',width=4)
d.rectangle((250,112,930,140),fill=(150,210,150)); d.text((420,145),'TELEBIM — zielona mapa Polski (północ)',font=f,fill='black')
for y in range(220,900,140): d.rectangle((1096,y,1104,y+100),fill=(120,170,255))
d.text((1115,450),'OKNA\n(popołudniowe\nsłońce)',font=f,fill=(30,80,200))
d.rectangle((1000,996,1098,1004),fill=(100,200,255)); d.text((930,1010),'SZKLANE DRZWI — ZAMKNIĘTE cały czas',font=fs,fill='black')
# rows
for y in (300,470,640):
    d.rectangle((200,y,1000,y+50),fill=(200,200,200),outline='black')
    for x in range(230,1000,110): d.ellipse((x,y+60,x+34,y+94),outline='gray',width=2)
# Marta desk = row y=640 right part
d.rectangle((760,640,980,690),fill=(255,230,180),outline='black',width=3)
d.text((770,600),'biurko Marty (jak S2-L v3)',font=fs,fill='black')
d.rectangle((790,645,830,660),fill='black'); d.rectangle((850,645,890,660),fill='black'); d.text((790,622),'monitory L  P',font=fs,fill='black')
d.rectangle((820,668,880,680),fill='gray')  # keyboard
d.rectangle((895,667,910,684),fill='black'); d.text((912,662),'S',font=fs,fill='black')  # sluzbowy
d.rectangle((795,667,810,684),fill=(220,195,150),outline='black'); d.text((770,662),'P',font=fs,fill='black')
d.rectangle((765,646,785,664),fill=(80,80,80)); d.text((935,692),'stacjonarny: lewy tylny róg',font=fs,fill='black')
d.ellipse((835,705,875,745),fill=(255,150,150),outline='red',width=3); d.text((830,750),'MARTA\n(twarzą na północ;\nod UJ7-06 obrócona\n~30° w lewo, ku K2–K5)',font=fs,fill='red')
d.line((855,705,855,690),fill='red',width=3)
d.text((640,610),'słuchawki po UJ7-03 ↓',font=fs,fill='black'); d.rectangle((770,686,800,694),fill=(60,60,60))
def cam(x,y,tx,ty,name,col):
    d.ellipse((x-14,y-14,x+14,y+14),fill=col); d.text((x+16,y-30),name,font=fb,fill=col)
    a=math.atan2(ty-y,tx-x)
    for s in (-0.35,0.35): d.line((x,y,x+120*math.cos(a+s),y+120*math.sin(a+s)),fill=col,width=2)
cam(1060,960,700,300,'K1',(0,120,0))
cam(600,700,855,725,'K2–K4',(0,0,200))
cam(720,800,855,725,'K5',(150,0,150))
cam(1040,770,880,676,'K6',(200,100,0))
x0=1240; y=640
for t in ['K1 ogólny od drzwi: UJ7-01','K2 średni (od pasa): UJ7-02, UJ7-15','K3 zbliżony (od piersi): -03,-06,-08,-11','K4 zbliżenie (od ramion): -05,-12','K5 duże zbliżenie prawie en face:','     -07, -09/10, -13 (wyżej)','K6 detal blatu z góry: -04, -14','','Marta patrzy w LEWO kadru','telefon: PRAWA ręka, PRAWE ucho','(strona dalsza od kamery)','obrót krzesła: w JEJ lewo (UJ7-06),','powrót w JEJ prawo (UJ7-15)']:
    d.text((x0,y),t,font=fs,fill='black'); y+=26
d.text((80,40),'Scena 5 — plan z góry: stanowisko Marty i pozycje kamery (bez skali)',font=fb,fill='black')
d.text((200,180),'S = smartfon służbowy (czarny, ekranem w górę)   P = prywatny (beżowe etui, ekranem w dół)',font=fs,fill='black')
im.save('/home/user/Zero/media/scena5/plansze/S5_plan_stanowiska_kamery.jpg',quality=90)
