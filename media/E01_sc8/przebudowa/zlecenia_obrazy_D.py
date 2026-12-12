#!/usr/bin/env python3
"""ECHO-394: poprawa referencji sali R6/R7/R9 (operator za plecami Marty siedzi bokiem; ma byc widoczny od tylu, jak w ujeciu 0-3,7 s filmu v8).
Nakladka na zlecenia_obrazy_A.py (te same kontrole: bramka kompletnosci ECHO-263 z zlecenia_seedream_G.py i bramka kontynuacji ECHO-388,
rejestr wydatkow, limit kwoty wspolny 1,50 USD, jedno wywolanie naraz, dry-run domyslnie). Edycja calego obrazu przez Seedream 5.5
(retusz lokalny postaci zakazany). Obraz bazowy podaje sie przez --zal ID=plik (oryginal zostaje bez zmian, wynik = nowy plik w obrazy_D/).
MAX_RUND = 2 na obraz (polecenie ECHO-394). BEZ klipow.
Uzycie: python3 -I media/E01_sc8/przebudowa/zlecenia_obrazy_D.py --id R7 --zal R7=media/referencje/miejsca/M02_PSE_SALA_PL_glowny_v6.jpg [--prompt] [--generuj]
"""
import importlib.util, os, sys
D = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('A', os.path.join(D, 'zlecenia_obrazy_A.py'))
A = importlib.util.module_from_spec(s); s.loader.exec_module(A)
G = A.G
A.TEMAT = 'SEEDREAM-sc8-PRZEBUDOWA-OBRAZY-D'
A.KAT = 'media/E01_sc8/przebudowa/obrazy_D/'
A.LOG_WYJATKOW = A.KAT + 'WYJATKI_KONTYNUACJI_D.jsonl'
A.MAX_RUND = 2

WZOR = A.N95   # klatka 3,67 s filmu v8: wzorzec ustawienia operatora (widok od tylu)

RULES_SALA = ('RULES: no person is added and no person is removed; all mouths closed; five fingers on each visible hand, no extra hands or limbs; '
              "frame-left and frame-right are the viewer's; furniture is solid; no readable text, letters, numbers or logos; static camera; "
              'exactly ONE green map on the wall screen.')
AVOID_D = ('text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, '
           'film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, extra chair, mobile phone, smartphone, '
           'L-shaped desk, desk standing sideways to the rows, man in profile, man facing the side, tower or large building in the window, '
           'changed room, changed camera, changed light')

ZMIANA = ('zmiana widoku: poprawa referencji sali, ten sam kadr; jedyna zmiana to ustawienie jednego operatora (widok od tylu zamiast z boku) '
          'wg wzorca z ujecia 0-3,7 s filmu, decyzja wlasciciela ECHO-394')

OPERATOR = (
    'ONE change only: the seated man in the white shirt at the right edge of the frame, working at the desk that stands behind and beside the '
    'central desk. In image 2 he sits sideways, seen in profile from his right side. Redraw him exactly as the man at the right edge of image 1 is '
    'drawn: he sits with his BACK toward the camera, in a three-quarter view from behind, the back of his short brown hair and the back of his '
    'white shirt clearly visible, his head turned slightly toward frame-left, his hands on his own desk in front of him, not in profile. '
    'He sits in the same black office chair, in the same place of the frame, in the same shirt and trousers. His desk stays where it is, a straight '
    'part of the same row placed directly behind the central desk, never standing sideways to the rows. He is seen from behind exactly like the '
    'seated people at the central desk, and everyone seated there faces the front wall.')


def prompt_fn(tresc_zachowaj, dodatek=''):
    def f():
        return '\n'.join([
            G.TRYB_ZDANIE + ' Draw ONE new picture.',
            'IMAGES: {IMAGES}',
            A.STYLE, A.LIGHT,
            'ROOM: ' + tresc_zachowaj,
            'CAMERA: static, standing eye height at the back of the room near the glass door, looking toward the front wall, exactly the same view as image 2. '
            'SHOT: wide shot of the whole dispatch room; image 2 is the picture to edit and EVERYTHING in it stays exactly as it is: the room, the '
            'camera, the light and sun streaks, the wall screen, windows, cabinet, plants, every desk, chair, monitor, telephone and headset, and '
            'every other seated operator with his or her pose. ' + OPERATOR + dodatek,
            RULES_SALA,
            'Avoid: ' + AVOID_D + '.'])
    return f


SALA_ZOSTAJE = ('the same dispatch room as in image 2: the front wall screen with its one green map of Poland, the grey cabinet at the left, all desks in '
                'straight parallel rows facing the screen, tall windows at the right showing only green treetops and sky, the glass door frame at the '
                'right edge, the central cable aisle on the left')
REF1 = ('R1', WZOR, 'frame of this same dispatch room seen from the back of the room: ONLY how the seated man at its right edge sits, in a three-quarter '
                    'view from behind with his back to the camera, and where his desk stands; not its camera, light, Marta or any other person')

A.KLATKI = {
 'R7': dict(cid='UJ9-REF-R7', zal='R7', zmiana=ZMIANA, refs=[REF1],
            ref_zal=('R2', 'the picture to edit (wide view of the dispatch room, main version): keep it exactly, change only the one man named below'),
            prompt=prompt_fn(SALA_ZOSTAJE)),
 'R6': dict(cid='UJ9-REF-R6', zal='R6', zmiana=ZMIANA, refs=[REF1],
            ref_zal=('R2', 'the picture to edit (wide view of the dispatch room, afternoon version with sun on the floor): keep it exactly, change only the one man named below'),
            prompt=prompt_fn(SALA_ZOSTAJE)),
 'R9': dict(cid='UJ9-REF-R9', zal='R9', zmiana=ZMIANA, refs=[REF1],
            ref_zal=('R2', 'the picture to edit (view of her desk with the empty chair beside it, a woman with a headset sitting at her desk and a man in a white shirt behind her): keep it exactly, change only the one man named below'),
            prompt=prompt_fn(SALA_ZOSTAJE.replace('the same dispatch room as in image 2', 'the same dispatch room as in image 2, the woman with the headset at her desk and the empty black chair beside her desk'),
                             ' The woman at her desk, her headset, her pose, the empty chair and the telephone stay exactly as in image 2.')),
}

if __name__ == '__main__':
    sys.exit(A.main(sys.argv[1:]))
