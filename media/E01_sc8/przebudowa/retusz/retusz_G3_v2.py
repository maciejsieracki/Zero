#!/usr/bin/env python3
"""Retusz lokalny 0 USD (ECHO-393, runda 2) G3: usuniecie dachu budynku w prawym oknie i wygladzenie plam.
Wejscie: G3_START_r1_lokalny_v1.png. Wynik: G3_START_r1_lokalny_v2.png (nie nadpisuje). Zmiana tylko w masce."""
import sys, json, hashlib, os
import numpy as np, cv2
from PIL import Image
D='media/E01_sc8/przebudowa/obrazy_A/'
IN=D+'G3_START_r1_lokalny_v1.png'; OUT=D+'G3_START_r1_lokalny_v2.png'; META=OUT[:-4]+'.meta.json'
if os.path.exists(OUT): sys.exit('STOP: istnieje '+OUT)
sha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
a=np.array(Image.open(IN).convert('RGB')); f=a.astype(np.float32); H,W=a.shape[:2]
rng=np.random.default_rng(3932)
lum=cv2.GaussianBlur(f,(0,0),1.5).mean(2)
head=(lum<185); head=cv2.dilate(head.astype(np.uint8),np.ones((15,15),np.uint8))>0
head[:690,:]=False
M=np.zeros((H,W),np.float32); M[411:772,2352:2560]=1; M[head]=0
M=cv2.GaussianBlur(M,(0,0),3); M=np.where(M>0.02,M,0)
# wagi znane: panel bez dachu (dach: x>=2488,y<=500) 
wk=np.zeros((H,W),np.float32); wk[411:772,2352:2560]=1; wk[395:505,2486:2560]=0; wk[head]=0
S=22
num=cv2.GaussianBlur(f*wk[...,None],(0,0),S); den=cv2.GaussianBlur(wk,(0,0),S)[...,None]
fill=num/np.maximum(den,1e-3)
num2=cv2.GaussianBlur(f*wk[...,None],(0,0),70); den2=cv2.GaussianBlur(wk,(0,0),70)[...,None]
fill2=num2/np.maximum(den2,1e-3)
t=np.clip(den/0.25,0,1)
fill=fill*t+fill2*(1-t)
# profil pionowy z lewej czesci szyby dla gornego prawego rogu (spojny horyzont)
hf=f-cv2.GaussianBlur(f,(0,0),2.0); sd=float(np.std(hf[600:700,2400:2480]))
fill=fill+rng.normal(0,sd*0.5,(H,W,1)).astype(np.float32)
res=f*(1-M[...,None])+fill*M[...,None]
out=np.clip(res.round(),0,255).astype(np.uint8)
mask=M>0
out=np.where(mask[...,None],out,a)
chg=np.any(out!=a,axis=2); outside=int((chg&~mask).sum()); assert outside==0
Image.fromarray(out).save(OUT)
json.dump(dict(klatka='G3',zadanie='ECHO-393 r2 retusz lokalny: dach w prawym oknie, plamy',plik_wejscia=IN,sha256_wejscia=sha(IN),plik_wyjscia=OUT,sha256_wyjscia=sha(OUT),skrypt='media/E01_sc8/przebudowa/retusz/retusz_G3_v2.py',maska_px=int(mask.sum()),zmienione_px=int(chg.sum()),pikseli_poza_maska_zmienionych=outside,koszt_usd=0.0,status_oceny='oczekuje na niezalezna ocene'),open(META,'w'),indent=1)
print(chg.sum(),outside)
