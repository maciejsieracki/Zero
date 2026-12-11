#!/usr/bin/env python3
"""EVAL_KLATKI_SCIAN_LAB (ECHO-366): poprawki LOKALNE klatek scian LAB, 0 USD, bez sieci i bez nadpisywania (zapis wylacznie nowych plikow _lokalny_vN).
W4 r1: lamperia olive->bez na brzegach, blat do naroznika lewego (rozciagniecie), prawy filar czytelny. W2 r1: klamka brzegu W3 usunieta, zawiasy od strony naroza (klamka od zachodu).
Uzycie: python3 -I klatki_scian_LAB_lokalny.py   (z katalogu glownego repo lub z dowolnego, sciezki wzgledem skryptu)"""
import os, sys, cv2, numpy as np
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = os.path.join(REPO, 'media/E01_sc7/pokoje/')
PODGLAD = TU + 'podglad/'
wynik = {}

def w4():
    a=cv2.imread(TU+'LAB_W4_gen_r1.png'); H,W=a.shape[:2]
    lab=cv2.cvtColor(a,cv2.COLOR_BGR2LAB).astype(np.float32)
    labs=cv2.GaussianBlur(lab,(0,0),4)
    sat=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2HSV)[...,1].astype(np.float32)/255,(0,0),3)
    def patch(x0,x1,y0,y1): return labs[y0:y1,x0:x1].reshape(-1,3).mean(0)
    def poly(pts,dy=0):
        m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],255); return m
    TOPL=[(0,880),(330,850),(350,828),(490,826),(575,804)]
    TOPR=[(2250,885),(2310,898),(2400,905),(2560,938)]
    restL=[(575,860),(515,900),(515,1255),(355,1255),(355,1258),(0,1422)]
    restR=[(2560,1405),(2380,1298),(2250,1296)]
    def build(top,rest,spb,spo,thr):
        outer=poly([(x,y-35) for x,y in top]+rest)
        inner=poly([(x,y+22) for x,y in top]+rest)
        band=cv2.subtract(outer,inner)
        m=cv2.bitwise_or(inner,cv2.bitwise_and(band,((sat>thr)*255).astype(np.uint8)))
        m=cv2.bitwise_and(m,((sat>0.12)*255).astype(np.uint8))
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
        return cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),2.0)
    def rep(m,B,O,out):
        new=lab.copy(); new[...,0]=lab[...,0]*(B[0]/O[0]); new[...,1]+=B[1]-O[1]; new[...,2]+=B[2]-O[2]
        return out*(1-m[...,None])+new*m[...,None]
    BL=patch(40,260,760,810); OL=patch(40,260,920,980)
    BR=patch(2430,2530,780,860); OR=patch(2430,2530,940,1000)
    mL=build(TOPL,restL,0,0,0.32); mR=build(TOPR,restR,0,0,0.53)
    out=rep(mL,BL,OL,lab); out=rep(mR,BR,OR,out)
    res=cv2.cvtColor(np.clip(out,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)

    # --- domkniecie naroznikow: rozciagniecie blatu ku narozom
    img=res.copy()
    mapx=np.tile(np.arange(W,dtype=np.float32),(H,1)); mapy=np.tile(np.arange(H,dtype=np.float32)[:,None],(1,W))
    XL,SL,XR,SR=352,495,2292,2250   # dst lewy narozn, src lewego konca; dst prawy narozn, src prawego konca
    mx=mapx.copy()
    sel=(mapx>=XL)&(mapx<=1300); mx[sel]=SL+(mapx[sel]-XL)*(1300-SL)/(1300-XL)
    warped=cv2.remap(img,mx,mapy,cv2.INTER_CUBIC)
    # maska pionowa: tylko pas blatu (y>=765), miekkie przejscie
    ym=np.clip((mapy[:,0]-772)/14,0,1)[:,None]
    blend=np.repeat(ym,W,1)
    blend[:, :XL-1]=0; blend[:, 1301:]=0
    blend=cv2.GaussianBlur(blend,(0,0),1.5)
    fin=(img*(1-blend[...,None])+warped*blend[...,None]).astype(np.uint8)
    wynik['LAB_W4_gen_r1_lokalny_v1.png']=fin
    return wynik

def w2():
    a=cv2.imread(TU+'LAB_W2_gen_r1.png')
    H,W=a.shape[:2]
    res=a.copy()
    # 1) usun klamke: nadpisz pasem czystego skrzydla/ramy z wysokosci y-130, miekka maska
    x0,x1,y0,y1=2414,2490,830,955
    src=a[y0-132:y1-132,x0:x1].astype(np.float32)
    m=np.zeros((H,W),np.float32); m[y0+6:y1-6,x0+6:x1-6]=1; m=cv2.GaussianBlur(m,(0,0),4)
    dst=a.astype(np.float32)
    dst[y0:y1,x0:x1]=dst[y0:y1,x0:x1]*(1-m[y0:y1,x0:x1,None])+src*m[y0:y1,x0:x1,None]
    res=dst.astype(np.uint8)
    # 2) zawiasy od strony narozni (wschod), jak w W3 r2: ciemny metal, jasniejsza krawedz
    lay=np.zeros((H,W,3),np.float32); al=np.zeros((H,W),np.float32)
    def hinge(cx,y,h,w=11):
        cv2.rectangle(lay,(cx-w//2,y),(cx+w//2,y+h),(40,40,42),-1)
        cv2.rectangle(lay,(cx+w//2-3,y+2),(cx+w//2,y+h-2),(70,72,76),-1)
        cv2.rectangle(al,(cx-w//2,y),(cx+w//2,y+h),1,-1)
    hinge(2437,455,62); hinge(2437,1238,66)
    al=cv2.GaussianBlur(al,(0,0),1.0)*0.9; lay=cv2.GaussianBlur(lay,(0,0),0.8)
    res=(res*(1-al[...,None])+lay*al[...,None]).astype(np.uint8)
    wynik['LAB_W2_gen_r1_lokalny_v1.png']=res
    return wynik

def main():
    w4(); w2()
    for nazwa, obraz in wynik.items():
        for dst in (TU + nazwa, PODGLAD + nazwa):
            if os.path.exists(dst): print('ODMOWA: juz istnieje', dst); return 2
        cv2.imwrite(TU + nazwa, obraz); cv2.imwrite(PODGLAD + nazwa, obraz); print('zapisano', nazwa)
    return 0
if __name__ == '__main__': sys.exit(main())
