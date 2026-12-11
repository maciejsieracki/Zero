#!/usr/bin/env python3
"""Sc. 9, runda platna P1 (ECHO-297/298/302/303): B2 v3, UJ13-01 v2, UJ13-06 v2, UJ13-10 START v2.
Po jednej probie na klatke, Seedream 5.5, nowe pliki (bez nadpisywania). Wady wg FC_SC9_r1.md; poza nimi wszystko ma zostac.
Obraz obowiazujacej wersji = pierwsza referencja. Definicje, bramki (limit 650 slow, limit rund 3, rejestr, log) z fala_q106_b1b2_sc9.py bez zmian.
Uzycie: python3 -I media/grafika_seedream/E01_sc9_sc10/zlecenia_sc9_runda_p1.py [--prompt] [--tylko B2v3,01b] [--generuj]
Autoryzacja: stala `Bearer proxy-injected`."""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NS = {'__name__': 'fala_q106_base', '__file__': os.path.join(HERE, 'fala_q106_b1b2_sc9.py')}
exec(compile(open(NS['__file__'], encoding='utf-8').read(), NS['__file__'], 'exec'), NS)
TU, STYL, NEG, NEG_V, VF, MP, P, V5 = (NS[k] for k in ('TU', 'STYL', 'NEG', 'NEG_V', 'VF', 'MP', 'P', 'V5'))
BIURKO, VERA, RULES, Z = NS['BIURKO'], NS['VERA'], NS['RULES'], NS['Z']
POK10, CAM10 = NS['POK10'], NS['CAM10']
B2V2 = TU + 'E01_SC09_BAZA_widok_z_naroznika_v2.png'

TB2 = (STYL + 'IMAGES: 1 = the current view of this room: copy the camera, the framing, the window with the night view, the curtain, the bookshelf, the closed door, the carpet, the lamp, the laptop, the phone, the light and every object on the desk exactly; 2 = ONLY a reference for two details: the stack of books on the floor and the shorter desk. '
       'TASK: repaint image 1 with exactly TWO changes and nothing else. CHANGE 1: a stack of about eight books lies on the floor at the foot of the bookshelf, at the lower left of the frame, as in image 2, partly visible beside the near end of the desk. '
       'CHANGE 2: the desk is SHORTER, as in image 2: its near end (lower left of the frame) stops about half a metre before the bookshelf, so a strip of dark carpet is visible between the desk end and the bookshelf; the desk still stands lengthwise under the window; the laptop, the lamp and the phone keep their places on the desk, the left stack of printouts stays on the desk at its near end. '
       'ON THE DESK (exact counts, as in image 1): ONE black laptop, open, screen ON (content unreadable); ONE black desk lamp on an arm, switched on; THREE stacks of A4 printouts; ONE flat loose bundle of blank sheets; ONE black smartphone, screen up. No other objects. NO people. No text, letters, numbers or logos anywhere.')
NEGB2 = NEG + NS['NEG_PUSTY']

T01 = (STYL + 'IMAGES: 1 = the current frame: copy the room, the window, the lamp, the closed door, the light, the drawing style, Vera (face, short grey hair with blond streaks, dark knit T-shirt over a black long-sleeve top, dark trousers, posture on the chair) and ALL desk objects exactly; 2-3 = Vera, face references. '
       'REPAINT image 1 with exactly TWO changes. CHANGE 1, CAMERA: move the camera about 35 percent closer along the same axis, so the shot is a MEDIUM shot: Vera from the waist up together with the desk, the lamp, the laptop and the window; no wide view of the room (the door may remain partly visible at the right edge). '
       'CHANGE 2, HANDS (the sides of the hands are swapped now): the hand NEARER the camera (her LEFT hand) lies relaxed and flat on the desk beside the laptop, NOT on the touchpad; the FARTHER hand (her RIGHT hand) rests on the touchpad of the laptop. Five fingers on each hand. She sits facing frame-LEFT in three-quarter view, eyes on the laptop screen. '
       + BIURKO.format(tel='SCREEN UP, dark') + RULES)
T01 = T01.replace('; a bookshelf with books at the left end of the window and a stack of books on the floor', '')

T06 = (STYL + 'IMAGES: 1 = the current frame: copy the camera, the framing, the room, the window, the lamp, the laptop, the printouts, the closed door, the light, the drawing style, Vera (face, hair, clothes, posture) exactly; 2-3 = Vera, face references. '
       'REPAINT image 1 with exactly TWO changes. CHANGE 1, GAZE: Vera\'s head is tilted slightly DOWN and her eyes look at the laptop screen at the lower left, NOT horizontally toward the window. '
       'CHANGE 2, PHONE: the black phone is moved: it now lies screen-up and dark on the desk directly beside her RIGHT hand (the hand FARTHER from the camera), the fingertips of that right hand almost touching its edge, NOT holding it; the hand NEARER the camera (her LEFT hand) lies flat on the printouts, with no phone near it. Exactly ONE phone in the frame; it is no longer at the front edge of the desk. '
       'Mouth CLOSED. Five fingers on each hand. EXACTLY ONE person, she appears ONCE; no reflection of a person in the window or on the screen. Static camera, no motion blur. No text, letters, numbers, logos or icons anywhere (screen and printouts are unreadable plain shapes).')

T10 = (STYL + 'IMAGES: 1 = the current frame: copy the room, the window with the night city and the tower, the curtain, the bookshelf, the closed door at the left edge, the framed pictures on the right wall, the carpet, the desk with ALL its objects, the chair and Vera (seen from behind, short grey hair with blond streaks, dark knit T-shirt over a black long-sleeve top, dark trousers) with her pose exactly; 2-3 = Vera from behind, references. '
        'REPAINT image 1 with exactly ONE change, SCALE: the camera is pulled back (about 1.4 times farther along the same axis, still looking from the door side at the window) so that the whole figure of Vera, head to feet, takes only about ONE THIRD of the frame height instead of one half; she stays on the same chair at the same desk, the chair and the desk shrink with her; the room around them is shown a little more fully, with the same walls, the same door, the same pictures and the same floor. '
        'Layout fixed: ONE dark wooden door CLOSED at the LEFT edge; the floor to the right of the end of the desk, in front of the right window pane and the lower edge of the curtain, stays free and empty (NO table, NO plant, NO floor lamp, NO chest, NO armchair); the stack of books and printouts stays on the floor at the foot of the bookshelf. '
        'ON THE DESK: ONE laptop, ONE lamp (switched on), THREE stacks of printouts, ONE flat loose bundle, ONE phone lying SCREEN DOWN. '
        + RULES)

ZL = {
    'B2v3': Z('B2v3', 'B2_v3_poprawka_stos_biurko', TU + 'E01_SC09_BAZA_widok_z_naroznika_v3.png', [B2V2, V5], TB2, NEGB2, 'poprawka_B2v2_stos_ksiazek_krotsze_biurko_r3',
              temat='SEEDREAM-sc9-sc10-FALA1-BAZY', klucz='B2_', runda='SC9-P1'),
    '01b': Z('01b', 'UJ13-01_START_v2', TU + 'E01_SC09_UJ13-01_start_v2.png', [TU + 'E01_SC09_UJ13-01_start_v1.png'] + VF, T01, NEG_V + ', standing, phone in hand, wide shot',
             'poprawka_v1_plan_sredni_dlonie_r2', klucz='UJ13-01_START_', runda='SC9-P1'),
    '06b': Z('06b', 'UJ13-06_START_v2', TU + 'E01_SC09_UJ13-06_start_v2.png', [TU + 'E01_SC09_UJ13-06_start_v1.png'] + VF, T06,
             NEG_V + ', phone in hand, phone at the ear, glowing phone screen, two phones, eyes looking at the window',
             'poprawka_v1_wzrok_na_laptop_telefon_przy_prawej_dloni_r2', klucz='UJ13-06_START_', runda='SC9-P1'),
    '10sb': Z('10sb', 'UJ13-10_START_v2', TU + 'E01_SC09_UJ13-10_start_v2.png', [TU + 'E01_SC09_UJ13-10_start_v1.png', MP + 'VERA_dzis64_tyl.jpg', MP + 'VERA_dzis64_sylwetka.jpg'], T10,
              NEG_V + ', phone screen up, glowing phone, plant table next to the desk, large figure, close-up, two women',
              'poprawka_v1_skala_Very_1_3_kadru_r2', klucz='UJ13-10_START_', runda='SC9-P1'),
}
NS['ZLECENIA'] = ZL


def meta(z):
    pl = os.path.join(NS['REPO'], z['plik'])
    if not os.path.exists(pl):
        return
    from PIL import Image
    pr = NS['buduj'](z)
    rj, _ = NS['rejestr']()
    w = [x for x in rj['wpisy'] if x['id'] == z['wpis']][-1]
    m = {'klatka': z['wpis'], 'generacja': True, 'model': z['model']['model'], 'runda': z['runda'], 'tryb': z['tryb'], 'koszt_usd': w['usd'],
         'licznik': w['uwaga'], 'skrypt': TU + 'zlecenia_sc9_runda_p1.py', 'plik': z['plik'], 'sha256': NS['sha'](z['plik']),
         'rozmiar': list(Image.open(pl).size), 'slowa_promptu': len(pr.split()), 'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(),
         'wejscia': [{'plik': r, 'sha256': NS['sha'](r)} for r in z['refs']],
         'zakres_poprawki': 'tylko wada z FC_SC9_r1.md; obowiazujaca wersja jako pierwsze wejscie'}
    with open(pl.rsplit('.', 1)[0] + '.meta.json', 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=1); f.write('\n')


if __name__ == '__main__':
    a = sys.argv[1:]
    kod = NS['main'](a)
    if '--generuj' in a:
        ids = [x for x in (NS['arg'](a, '--tylko') or '').split(',') if x] or list(ZL)
        for i in ids:
            meta(ZL[i])
    sys.exit(kod)
