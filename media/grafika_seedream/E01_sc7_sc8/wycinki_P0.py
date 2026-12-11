#!/usr/bin/env python3
"""P0 (ECHO-279): lokalne wycinki referencji kadru dla paczek A-E (0 USD, bez sieci).

Wycinek = prostokat z przyjetej referencji (PIL, bez skalowania, PNG bezstratnie), 16:9. Nic nie jest nadpisywane:
istniejacy plik o innym SHA = blad. Kazdy wycinek ma <nazwa>.meta.json (zrodlo, SHA zrodla, ramka, SHA wyniku).
Uzycie z katalogu glownego repo:  python3 -I media/grafika_seedream/E01_sc7_sc8/wycinki_P0.py
"""
import hashlib, json, os, sys
Image = None

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
OUT = 'media/grafika_seedream/E01_sc7_sc8/ref_pochodne/'
MI = 'media/referencje/miejsca/'
W = 'media/grafika_wyniki/E01_sc7_sc8/'
M09 = MI + 'M09_UW_LABORATORIUM_TABLICA_'
SALA = MI + 'REF_sala_pelna_FINAL_do_akceptacji.jpg'
# nazwa -> (zrodlo, (x0, y0, x1, y1), po co)
CROPS = {
    'WYC_K1_tablica_krzesla': (M09 + 'K1_r2_v1.jpg', (1180, 250, 2560, 1026), 'lab K1: tablica z prawej, krzesla, blat, drzwi (paczka A: UJ8-03, -05/06, -09)'),
    'WYC_K1_blat': (M09 + 'K1_r2_v1.jpg', (760, 560, 1720, 1100), 'lab K1: blat z szufladami i lampa za Vera (UJ8-12)'),
    'WYC_K1_drzwi_blat': (M09 + 'K1_r2_v1.jpg', (180, 100, 1780, 1000), 'lab K1: sciana z drzwiami i blat (UJ8-17 S/K)'),
    'WYC_K2_szeroki': (M09 + 'K2_v2.jpg', (0, 0, 2000, 1125), 'lab K2: tablica z lewej, okna, stolik z lampa, drzwi; bez blatu (UJ8-07 S/K)'),
    'WYC_K2_okna': (M09 + 'K2_v2.jpg', (560, 70, 1760, 745), 'lab K2: dwa okna z jednym filarem i stolik z lampa (UJ8-13)'),
    'WYC_K2_okno_filar': (M09 + 'K2_v2.jpg', (860, 115, 1340, 385), 'lab K2: tylko wyzsza czesc dwoch okien i filar, bez mebli, drzwi i prawie bez sylwet miasta (UJ8-13 r2)'),
    'WYC_UJ8-10_okna': (W + 'eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png', (0, 0, 960, 540),
                        'przyjety UJ8-10: tylko proporcja filara do okien (UJ8-04), bez twarzy'),
    'WYC_K2_bez_krzesel_bez_kredy': (M09 + 'K2_v2.jpg', (570, 0, 1886, 740), 'lab K2: okna, stolik z lampa i drzwi; przyciete nad oparciami krzesel i bez tablicy z polka, wiec bez krzesel i bez kredy (UJ8-08 r3)'),
    'WYC_K4_pokoj': (M09 + 'K4_v3.jpg', (200, 120, 2440, 1380), 'lab K4: okna z lewej, stolik, krzesla, drzwi, blat z prawej (UJ8-08, -15 S, -16, -18)'),
    'WYC_K4_okno_drzwi': (M09 + 'K4_v3.jpg', (640, 200, 1910, 914), 'lab K4: skraj okna, sciana i drzwi (UJ8-11)'),
    'WYC_K4_okno_drzwi_bez_krzesel': (M09 + 'K4_v3.jpg', (640, 200, 1689, 790), 'lab K4: okno, sciana i drzwi, przyciete nad siedziskami krzesel (UJ8-11 r2)'),
    'WYC_M09_tablica_A': (M09 + 'glowny.jpg', (430, 200, 1510, 808), 'tablica w stanie A z pólka (UJ8-01)'),
    'WYC_M09_blat': (M09 + 'glowny.jpg', (0, 520, 640, 880), 'blat z szufladami i lampa (UJ8-16, -18)'),
    'WYC_M10_kuchnia_blizej': ('media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png', (0, 120, 2000, 1245),
                               'kuchnia po odbiciu, kadr KA blizej: kuchenka z lewej, lodowka, krzeselko, przejscie, kredens, stol (UJ8-21, -23, -24)'),
    'WYC_M10_stol_przejscie': ('media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png', (700, 240, 2400, 1196),
                               'kuchnia po odbiciu, kadr KB: stol, przejscie bez drzwi, kredens (UJ8-21, -27 K, -28)'),
    'WYC_M10_okno_zaslony': ('media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png', (960, 60, 2560, 960),
                             'kuchnia po odbiciu: cale okno z biala firanka i brazowa zaslona na karniszu, zlew, kredens, futryna przejscia; bez osob (UJ8-28 r4, ECHO-285)'),
    'WYC_M10_podloga_parkiet': ('media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png', (700, 540, 2300, 1440),
                                'kuchnia po odbiciu: podloga z drewnianego parkietu, dywanik, krzeselko, stol, dolna czesc przejscia i kredensu; bez osob, bez kartek (UJ8-28 r4, ECHO-285)'),
    'WYC_M10_okno_bez_plytek': ('media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png', (960, 60, 2480, 915),
                                'kuchnia po odbiciu: okno z biala firanka i brazowa zaslona, zlew, kredens, futryna; przyciete z prawej tak, ze nie ma pasa plytek ani obrazu przy oknie; bez osob (UJ8-28 r5, ECHO-285)'),
    'WYC_M10_kuchenka_blat_lodowka': ('media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png', (0, 400, 1440, 1210),
                                      'kuchnia po odbiciu: ciemnoszara kuchenka, drewniany blat z szufladami miedzy kuchenka a lodowka, zloty pojemnik i kosz na lodowce, polka, goly musztardowy tynk bez plytek, krzeselko; bez osob (UJ8-28 r5, ECHO-285)'),
    'WYC_UJ8-30_lodowka': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png', (960, 0, 1920, 540),
                           'przyjety UJ8-30: lodowka, makata, krzeselko, bez osob (kuchnia lewa strona)'),
    'WYC_SALA_popoludnie_v6': (SALA, (1331, 5737, 2533, 6413), 'plansza sali, widok PL_popoludnie_v6: telebim, szafa, rzedy biurek'),
    'WYC_SALA_widok_N_v3': (SALA, (1331, 8920, 2533, 9596), 'plansza sali, widok PL_widok_N_v3: przejscie srodkowe ku telebimowi'),
    'WYC_SALA_widok_S_v5': (SALA, (1331, 10512, 2533, 11188), 'plansza sali, widok PL_widok_S_v5: tylna sciana'),
    'WYC_K2_drzwi_blat': (M09 + 'K2_v2.jpg', (960, 180, 2560, 1080), 'lab K2: prawa czesc tylnej sciany: koniec okien, stolik, krzesla, jedne drzwi i blat z lampa przy prawej scianie (UJ8-16, -18)'),
    'WYC_SALA_popoludnie_v6_bez_drzwi': (SALA, (1331, 5737, 2387, 6331), 'plansza sali, widok PL_popoludnie_v6 bez szklanych drzwi (z prawej): telebim, szafa, rzedy biurek (UJ9-03 S, UJ9-16)'),
    'WYC_SALA_widok_S_v5_bez_drzwi': (SALA, (1763, 10662, 2307, 10968), 'plansza sali, widok PL_widok_S_v5: tylna sciana z oknem wewnetrznym, bez telebimu i bez szklanych drzwi (UJ9-02)'),
    'WYC_TABLICA_B_pole': (MI + 'M09_UW_LABORATORIUM_tablica_B_v3.jpg', (230, 0, 2354, 1195), 'tablica stan B: tylko pole z rysunkiem, przyciete nad polka, wiec bez kredy, drzwi i okien (UJ8-19 r2)'),
    'WYC_UJ8-11_krzesla': ('media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-11_START_5.5_r2.png', (880, 960, 1700, 1421),
                           'UJ8-11 START r2 (przyjety z zastrzezeniem): dolna czesc dwoch drewnianych krzesel (kwadratowe ciemne nogi, bez metalu); TYLKO wzor krzesla (UJ8-08 r4, ECHO-297)'),
    'WYC_UJ7-01_stanowisko': ('media/scena5/klatki/UJ7-01_start_v5.jpg', (330, 470, 1130, 920), 'przyjety UJ7-01 v5: biurka z monitorami i czarnym telefonem biurkowym'),
}


def sha(p):
    h = hashlib.sha256()
    with open(os.path.join(REPO, p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    global Image
    from PIL import Image as _I
    Image = _I
    Image.MAX_IMAGE_PIXELS = None
    os.makedirs(os.path.join(REPO, OUT), exist_ok=True)
    for nazwa, (zr, box, po_co) in CROPS.items():
        w, h = box[2] - box[0], box[3] - box[1]
        if abs(w * 9 - h * 16) > 16 * 3:
            print(f'BLAD {nazwa}: ramka {w}x{h} nie jest 16:9'); return 2
        cel = OUT + nazwa + '.png'
        with Image.open(os.path.join(REPO, zr)) as im:
            if box[2] > im.width or box[3] > im.height:
                print(f'BLAD {nazwa}: ramka poza obrazem {im.size}'); return 2
            wyn = im.convert('RGB').crop(box)
        meta = {'plik': cel, 'pochodna': True, 'zrodlo': zr, 'sha256_zrodla': sha(zr), 'ramka_x0_y0_x1_y1': list(box),
                'rozmiar': [w, h], 'operacja': 'PIL crop, bez skalowania, PNG bezstratnie; 0 USD', 'po_co': po_co,
                'decyzja': 'ECHO-279, PLAN-sc7-sc8-PRZEJECIE (P0); ECHO-260 (ponowne uzycie referencji)'}
        if os.path.exists(os.path.join(REPO, cel)):
            with Image.open(os.path.join(REPO, cel)) as ex:
                same = ex.convert('RGB').tobytes() == wyn.tobytes()
            print(('JEST (bez zmian) ' if same else 'BLAD: istnieje i ROZNI SIE, nie nadpisuje ') + cel)
            if not same:
                return 2
        else:
            wyn.save(os.path.join(REPO, cel), format='PNG')
            print('NOWY', cel, f'{w}x{h}')
        meta['sha256'] = sha(cel)
        with open(os.path.join(REPO, cel[:-4] + '.meta.json'), 'w', encoding='utf-8') as f:
            json.dump(meta, f, ensure_ascii=False, indent=1)
            f.write('\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
