#!/usr/bin/env python3
"""Runda 2 (ECHO-175/177): jeden zestaw statystow dla kamery 'glowny' - wzor PL_mapa_czerwona_v2.
Bez wywolan API (koszt 0). Wszystkie oryginaly kamery glowny maja te sama geometrie (przesuniecie 0,0; roznice tylko
w swietle), wiec ludzi z wzoru przenosimy na oryginal docelowy:
  maska M = |wzor_v2 - wzor_oryginal| (osoby), oczyszczona, poszerzona i zmiekczona; tylko ponizej telebimu,
  w masce: wzor_v2 * (rozmyte(cel_oryginal) / rozmyte(wzor_oryginal))  - przeniesienie swiatla celu (np. popoludnie),
  poza maska: piksele oryginalu docelowego bez zmian (geometria, telebim, biurka jak w oryginale).
Uzycie (z katalogu media/referencje/miejsca): python3 -I przenies_obsade_glowny_v3.py
Wynik: <cel>_v3.jpg + <cel>_v3.meta.json"""
import hashlib, json, time
import numpy as np
from PIL import Image, ImageFilter

WZOR_OR, WZOR_V2 = 'M02_PSE_SALA_PL_mapa_czerwona.jpg', 'M02_PSE_SALA_PL_mapa_czerwona_v2.jpg'
CELE = ['M02_PSE_SALA_PL_glowny', 'M02_PSE_SALA_PL_popoludnie', 'M02_PSE_SALA_PL_mapa_pomaranczowa',
        'M02_PSE_SALA_PL_mapa_czerwona_v1_mapa_pomaranczowa', 'M02_PSE_SALA_glowny', 'M02_PSE_SALA_wariant_swiatla']
PRZES = {'M02_PSE_SALA_glowny': 1}   # zmierzone przesuniecie poziome (px) oryginalu wzgledem wzoru
Y0 = 740            # gorna granica maski (dolna krawedz telebimu ok. y 770)
PROG, POSZ, MIEKK, SWIATLO = 22, 31, 9, 40

def f32(im): return np.asarray(im, dtype=np.float32)

def maska():
    a = Image.open(WZOR_OR).convert('RGB'); b = Image.open(WZOR_V2).convert('RGB')
    d = np.abs(f32(a.filter(ImageFilter.GaussianBlur(2))) - f32(b.filter(ImageFilter.GaussianBlur(2)))).max(axis=2)
    m = (d > PROG).astype(np.uint8) * 255
    m[:Y0] = 0
    im = Image.fromarray(m).filter(ImageFilter.MedianFilter(7))             # usun szum
    im = im.filter(ImageFilter.MaxFilter(POSZ))                              # poszerz o kontury i cienie
    im = im.filter(ImageFilter.MinFilter(POSZ // 2 | 1)).filter(ImageFilter.MaxFilter(POSZ // 2 | 1))
    im = im.filter(ImageFilter.GaussianBlur(MIEKK))
    r = f32(im) / 255.0
    r[:Y0 + 20] *= np.clip((np.arange(Y0 + 20) - Y0) / 20.0, 0, 1)[:, None]   # lagodne wejscie maski od gory
    return r

def main():
    m = maska()
    wo = Image.open(WZOR_OR).convert('RGB'); wv = f32(Image.open(WZOR_V2).convert('RGB'))
    wo_lf = f32(wo.filter(ImageFilter.GaussianBlur(SWIATLO)))
    for c in CELE:
        t = Image.open(c + '.jpg').convert('RGB')
        tl = f32(t.filter(ImageFilter.GaussianBlur(SWIATLO)))
        k = PRZES.get(c, 0)
        wvk, wok, mk = (np.roll(a, -k, axis=1) for a in (wv, wo_lf, m))
        prz = np.clip(wvk * (tl + 4) / (wok + 4), 0, 255)
        out = f32(t) * (1 - mk[..., None]) + prz * mk[..., None]
        out = Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))
        out.save(c + '_v3.jpg', quality=93)
        b = open(c + '_v3.jpg', 'rb').read()
        json.dump({'id': c + '_v3', 'kind': 'obraz', 'temat': 'ZERO-E01-REF-001-sala-pse-pelna', 'runda': 2,
                   'decyzja': ['ECHO-175', 'ECHO-177'], 'metoda': 'kompozycja lokalna bez API: osoby z wzoru '
                   'PL_mapa_czerwona_v2 (maska roznicy v2-oryginal), swiatlo z oryginalu docelowego, poza maska oryginal',
                   'wzor': [WZOR_OR, WZOR_V2], 'baza': c + '.jpg',
                   'parametry': {'przesuniecie_px': PRZES.get(c, 0), 'Y0': Y0, 'prog': PROG, 'poszerzenie': POSZ, 'miekkosc': MIEKK, 'swiatlo_blur': SWIATLO},
                   'size': '%dx%d' % t.size, 'file': c + '_v3.jpg', 'bytes': len(b),
                   'sha256': hashlib.sha256(b).hexdigest(), 'usd': 0.0,
                   'created_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())},
                  open(c + '_v3.meta.json', 'w'), indent=1, ensure_ascii=False)
        print(c + '_v3.jpg', 'maska %.1f%% kadru' % (100 * m.mean()))

if __name__ == '__main__':
    main()
