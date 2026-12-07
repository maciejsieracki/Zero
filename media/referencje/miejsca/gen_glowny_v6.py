#!/usr/bin/env python3
"""Runda 5 (ocena r4): 6 wariantow kamery glowny _v6 z bazy _v5, bez wywolan API.
W dwoch obszarach piksele wzoru PL_mapa_czerwona_v5 z PELNYM kryciem (twarda maska, piorko 2 px):
  A: przednie prawe biurko z siwym mezczyzna i krzeslo blondynki, x 1800-2300, y 950-1440
     (bez krzesla Marty: wielokat KRZESLO poszerzony 9 px, tam v6 = v5 bit w bit),
  B: glowa lewego mezczyzny w sluchawkach, x 40-160, y 780-860.
Kolejnosc warstw jak we wzorze (postac i biurko przeniesione razem). Potem tylko korekta jasnosci/barwy do wariantu:
mnozenie przez stosunek rozmytego (r 25) oryginalu wariantu do oryginalu wzoru (popoludnie cieplej itd.).
Poza maskami piksele = _v5.
Uzycie (z media/referencje/miejsca): python3 -I gen_glowny_v6.py"""
import hashlib, json, os, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
WZ_OR, WZ_V5 = 'M02_PSE_SALA_PL_mapa_czerwona.jpg', 'M02_PSE_SALA_PL_mapa_czerwona_v5.jpg'
OBSZARY = [(1800, 950, 2300, 1440), (40, 780, 160, 860)]
KRZESLO = [(1615, 1040), (1710, 1020), (1715, 935), (1855, 925), (1862, 965), (1845, 1060), (1828, 1180),
           (1822, 1250), (1800, 1268), (1625, 1272), (1612, 1200), (1610, 1100)]
CELE = ['M02_PSE_SALA_PL_glowny', 'M02_PSE_SALA_PL_popoludnie', 'M02_PSE_SALA_PL_mapa_pomaranczowa',
        'M02_PSE_SALA_PL_mapa_czerwona_v1_mapa_pomaranczowa', 'M02_PSE_SALA_glowny', 'M02_PSE_SALA_wariant_swiatla']
PRZES = {'M02_PSE_SALA_glowny': 1}

def f32(im): return np.asarray(im, dtype=np.float32)
def u8(a): return Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8))
def blur(a, r): return f32(u8(a).filter(ImageFilter.GaussianBlur(r)))
def sciezka(f): return f if os.path.exists(f) else os.path.join('odrzucone', f)

def maska(shape):
    m = Image.new('L', (shape[1], shape[0]), 0); d = ImageDraw.Draw(m)
    for x1, y1, x2, y2 in OBSZARY: d.rectangle((x1, y1, x2 - 1, y2 - 1), fill=255)
    m = f32(m.filter(ImageFilter.GaussianBlur(2))) / 255
    for x1, y1, x2, y2 in OBSZARY:                       # krawedz kadru bez piorka
        if y2 >= shape[0]: m[y2 - 4:, x1 + 3:x2 - 3] = 1
    k = Image.new('L', (shape[1], shape[0]), 0); ImageDraw.Draw(k).polygon(KRZESLO, fill=255)
    k = f32(k.filter(ImageFilter.MaxFilter(9))) / 255
    return m * (1 - k)                                   # krzeslo Marty: twarde 0

if __name__ == '__main__':
    w, o = f32(Image.open(WZ_V5).convert('RGB')), f32(Image.open(WZ_OR).convert('RGB'))
    m = maska(w.shape[:2])
    for c in CELE:
        k = PRZES.get(c, 0)
        t = f32(Image.open(c + '.jpg').convert('RGB')); b5 = f32(Image.open(sciezka(c + '_v5.jpg')).convert('RGB'))
        wk, ok, mk = np.roll(w, -k, axis=1), np.roll(o, -k, axis=1), np.roll(m, -k, axis=1)[..., None]
        ratio = np.clip(blur(t, 25) / np.maximum(blur(ok, 25), 8), 0.3, 3.0)
        out = np.where(mk > 0, b5 * (1 - mk) + wk * ratio * mk, b5)
        f = c + '_v6.jpg'; u8(out).save(f, quality=97, subsampling=0)   # jeden zapis z pikseli v5 + wklejek
        b = open(f, 'rb').read()
        json.dump({'id': c + '_v6', 'kind': 'obraz', 'temat': 'ZERO-E01-REF-001-sala-pse-pelna', 'runda': 5,
                   'baza': c + '_v5.jpg', 'wzor': WZ_V5, 'obszary_xyxy': OBSZARY, 'przesuniecie_px': k,
                   'metoda': 'w obszarach piksele wzoru _v5 z pelnym kryciem (twarda maska, piorko 2 px), korekta swiatla: '
                   'rozmyty (r 25) oryginal wariantu / oryginal wzoru; krzeslo Marty i reszta kadru = _v5; bez API',
                   'file': f, 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest(),
                   'created_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())},
                  open(c + '_v6.meta.json', 'w'), indent=1, ensure_ascii=False)
        print(f)
