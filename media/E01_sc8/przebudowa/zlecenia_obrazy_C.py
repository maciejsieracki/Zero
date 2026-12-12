#!/usr/bin/env python3
"""ECHO-393, ETAP C: dodatkowe rundy platne TYLKO dla G5k i G6 (zgoda wlasciciela: max 2 dodatkowe rundy na obraz, lacznie w limicie 1,50 USD).
Nakladka na zlecenia_obrazy_A.py/B (te same kontrole: bramka kompletnosci ECHO-263 z zlecenia_seedream_G.py i bramka kontynuacji ECHO-388,
rejestr wydatkow, limit kwoty wspolny, jedno wywolanie naraz, dry-run domyslnie). Jedyna zmiana wzgledem A: MAX_RUND 3 -> 5 (3 + 2 dodatkowe z ECHO-393),
dostepne wylacznie dla G5k i G6. Bramki zlecenia_seedream_G.py i bramka_kontynuacji nietkniete. BEZ klipow.
Uzycie: python3 -I media/E01_sc8/przebudowa/zlecenia_obrazy_C.py --id G5k --zal G5k=<plik bliski poprawnemu> [--prompt] [--generuj]
"""
import importlib.util, os, sys
D = os.path.dirname(os.path.abspath(__file__))
def load(n, f):
    s = importlib.util.spec_from_file_location(n, os.path.join(D, f)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A = load('A', 'zlecenia_obrazy_A.py')
B = load('B', 'zlecenia_obrazy_B.py')   # zaladowanie B ustawia na A m.in. TEMAT/KAT B; ponizej nadpisujemy
G = A.G
A.TEMAT = 'SEEDREAM-sc8-PRZEBUDOWA-OBRAZY-C'
A.KAT = 'media/E01_sc8/przebudowa/obrazy_C/'
A.LOG_WYJATKOW = A.KAT + 'WYJATKI_KONTYNUACJI_C.jsonl'
A.MAX_RUND = 5   # 3 + 2 dodatkowe (ECHO-393), tylko G5k i G6 (tylko one sa w KLATKI nizej)

G5R1 = 'media/E01_sc8/przebudowa/obrazy_A/G5_START_r1.png'
N124 = B.N124
MARTA_ST = B.MARTA_ST

A.KLATKI = {
 'G5k': dict(
    cid='UJ9-N5-koniec', zal='G5k',
    zmiana='klatka koncowa klipu N5 (tryb klatek): ten sam widok co G5, zmienia sie poza (Marta wstaje, Tomek podchodzi)',
    refs=[('R1', A.DWOJKA, 'accepted frame of the two of them from another scene, standing close and looking at each other: ONLY their faces, '
                           'hair, clothes and the way they face each other, not its camera or room'),
          ('R2', G5R1, 'the first frame of this same shot: keep exactly its camera, room, light, desks, rows, background operators and props')],
    ref_zal=('R3', 'a nearly correct picture of this same shot, to be corrected: keep exactly its camera, room, light, desks, rows, background '
                   'operators, Marta with her pose and her black chair, the ONE telephone and the headset on her desk; make ONLY the one correction named below'),
    prompt=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        A.STYLE, A.LIGHT, A.SALA_N,
        'CHARACTERS (the same as in the attached references): ' + A.MARTA + '. ' + A.TOMEK_OPIS + '.',
        'CAMERA: static, standing eye height at the back of the room near the glass doors, looking toward the front wall, exactly the same '
        'view as images 2 and 3. SHOT: wide shot. Image 3 already shows the right room and the right Marta: she STANDS at '
        'her desk in the fourth row, in the RIGHT half of the frame, her black office chair clearly visible beside her, one hand on its back; ONE black desk telephone '
        'with its handset in the cradle and the over-ear headset on her desk. ONE correction only: Tomek does NOT stand at the wall screen any more. '
        'He stands close to Marta, on the floor right beside the pulled-back black chair of the empty desk next to hers, only about one metre to the '
        'frame-LEFT of Marta, facing frame-RIGHT toward her, arms relaxed at his sides; the two look at each other. '
        'The floor in front of the wall screen is EMPTY. All others are seated operators.',
        A.RULES,
        'Avoid: ' + A.AVOID_SZEROKI + ', Marta sitting, Tomek at the wall screen, Tomek far from Marta, Tomek touching Marta, second telephone, missing chair.'])),
 'G6': dict(
    cid='UJ9-N6', zal='G6',
    zmiana='zmiana widoku: po zblizeniach Tomka (widok z przejscia, Tomek mowi) kamera wraca na plan sredni z tylu sali na polnoc, Marta stoi przy swoim biurku, Tomka w kadrze brak; tlo wg ostatniej klatki 59 s',
    refs=[('R1', N124, 'last frame of the preceding shot: ONLY the room, wall screen, cabinet, windows, desks and light; ignore the man'),
          ('R2', G5R1, 'the same room from the back: ONLY the parallel desk rows and her desk, not its camera or people'),
          ('R3', MARTA_ST, 'Marta standing: figure, hair, jacket only, not its camera'),
          ('R4', A.UJ915, 'Marta: face and hair only, not its camera')],
    ref_zal=('R5', 'a nearly correct picture of this same shot: keep its room, light, wall screen, windows, her desk with two monitors, keyboard, headset and ONE telephone; make ONLY the corrections named below'),
    prompt=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        A.STYLE, A.LIGHT,
        'ROOM: as in images 1 and 5: the front wall screen with its ONE green map and a grey cabinet at the left, ALL desks in straight PARALLEL rows facing the screen, '
        'tall windows with afternoon sun at the right, seated operators softly out of focus.',
        'CHARACTERS (the same as in the attached references): ' + A.MARTA + '.',
        'CAMERA: static, standing eye height, behind the fifth row about two metres south of Marta, looking north. SHOT: MEDIUM shot, clearly closer than image 5: '
        'frame from the wall screen at the far left to the windows at the far right, with Marta large in the right half, cut at the hips. '
        'Marta STANDS at her desk in the fourth row, her body and her FACE turned about three-quarters toward frame-LEFT: both her cheek, her eye, her nose and her lips '
        'are clearly visible, lips together, serious and thoughtful; one hand rests on the back of her black chair. '
        'At the left of her stands the rest of her desk with two monitors, one keyboard, ONE black desk telephone at the frame-left of the keyboard with its handset in the cradle, and the headset; '
        'her black chair stands pulled back from it. '
        'The black chair at her right is occupied by a small seated operator with his back to the camera, working at the neighbouring desk of the same row. '
        'The aisle and the floor in front of the wall screen are EMPTY: no Tomek, no other standing person.',
        'CORRECTIONS to image 5: keep her face and pose; the dark monitor standing with its back to the camera at the right edge of the frame, with its desk, is removed: only floor and the glass wall remain there; a seated operator now sits in the black chair at her right.',
        A.RULES,
        'Avoid: ' + A.AVOID_SZEROKI + ', Marta sitting, Tomek, second standing person, person in the aisle, second telephone, monitor with its back to the camera, building in the window.']))
}
if __name__ == '__main__':
    sys.exit(A.main(sys.argv[1:]))
