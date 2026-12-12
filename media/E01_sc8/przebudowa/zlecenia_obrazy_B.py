#!/usr/bin/env python3
"""ECHO-392, ETAP B obrazow przebudowy sceny 8: R-ST (referencja stanowiska bez postaci) i G6 (K3, Marta stoi, Tomka brak).
Nakladka na zlecenia_obrazy_A.py (te same kontrole, rejestr, limit 1,50 USD wspolny, max 3 rundy, jedno wywolanie, dry-run domyslnie).
Bramka zlecenia_seedream_G.py nietknieta. UJ9-12 i W4: patrz RAPORT_OBRAZY_B.md (nie generowane).
Uzycie: python3 -I media/E01_sc8/przebudowa/zlecenia_obrazy_B.py --id G6 [--prompt] [--generuj]
"""
import importlib.util, os, sys
D = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('A', os.path.join(D, 'zlecenia_obrazy_A.py'))
A = importlib.util.module_from_spec(s); s.loader.exec_module(A)
G = A.G
A.TEMAT = 'SEEDREAM-sc8-PRZEBUDOWA-OBRAZY-B'
A.KAT = 'media/E01_sc8/przebudowa/obrazy_B/'
A.LOG_WYJATKOW = A.KAT + 'WYJATKI_KONTYNUACJI_B.jsonl'

G2R3 = 'media/E01_sc8/przebudowa/obrazy_A/G2_START_r3.png'
G5R1 = 'media/E01_sc8/przebudowa/obrazy_A/G5_START_r1.png'
N124 = 'media/E01_sc8/przebudowa/klatki/UJ9-11-12_n124_ostatnia_klatka_film_59s875.png'
MARTA_ST = 'media/referencje/postacie/MARTA_38_sc2_H_37s.png'

AVOID_B = ('text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, '
           'film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, second woman, extra chair, '
           'mobile phone, smartphone, second telephone on her desk, L-shaped desk, desk standing sideways to the rows, '
           'monitor with its back to the camera, loose monitor at the desk edge, tower or large building in the window, '
           'wall telephone, second wall screen')

RULES_B = ('RULES: furniture is solid; no readable text, letters, numbers or logos; static camera; exactly ONE black desk '
           "telephone on Marta's desk, no mobile phone anywhere; every monitor on every desk faces its seated user; "
           'the windows show only green treetops and sky.')

A.KLATKI = {
 'RST': dict(
    cid='REF-RST', zal='RST',
    zmiana='zmiana widoku: referencja stanowiska bez postaci, pokoj od przejscia srodkowego na wschod (okna za biurkiem) ze stanem po zdjeciu sluchawek nausznych; to nie klip, wiec brak klatki poprzedniej',
    refs=[('R1', G2R3, 'accepted frame of this dispatch room seen looking east: keep its camera, framing, windows, floor, '
                       'desk, keyboard, black desk telephone and the over-ear headset; the woman is removed'),
          ('R2', G5R1, 'the same room from the back: ONLY the parallel desk rows and black chairs, not its camera or people'),
          ('R3', A.R8, 'model of the black desk telephone with a spiral cord: ONLY the telephone model, not its camera or desk')],
    ref_zal=('R4', 'a nearly correct picture of this same shot, to be corrected: keep exactly its camera, framing, room, light, windows, '
                   'chair and the telephone and headset in front; make ONLY the corrections named below'),
    prompt=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        A.STYLE, A.LIGHT, A.SALA_E,
        'CAMERA: static, seated eye height, in the central aisle about three metres west of the desk, looking east, exactly the framing of image 1. '
        'SHOT: medium shot of the empty workstation of Marta in the fourth row, with NO person at it and none in the aisle: the same '
        'continuous straight desk top, two monitors facing the empty black office chair, one keyboard, one mouse, ONE black desk '
        'telephone beside the keyboard with its handset resting in the cradle and its spiral cord, and an over-ear headset lying on '
        'the desk beside the keyboard. The black office chair stands slightly turned and pushed back from the desk. The desk of the absent colleague beside it is '
        'also empty with its black chair pulled back. Further rows behind stay softly out of focus with small seated operators. '
        'CORRECTIONS to image 4: keep its telephone in front at the frame-left of the keyboard and its ONE headset right of the keyboard; the telephone '
        'standing behind the keyboard beside the far monitor, and the pad, are removed, only bare desk top remains there; '
        'the desk has exactly TWO monitors, both facing the chair, and the loose dark monitor standing at the left front corner of the desk is removed, '
        'leaving only bare desk top and floor; the windows show only green trees and sky, no buildings.',
        RULES_B,
        'Avoid: ' + AVOID_B + ', any person at the foreground desk, handset at an ear, headset on a head, second telephone on the desk, third monitor, building in the window.'])),
 'G6': dict(
    cid='UJ9-N6', zal='G6',
    zmiana='zmiana widoku: po zblizeniach Tomka (widok z przejscia, Tomek mowi) kamera wraca na plan sredni szeroki z tylu sali na polnoc, Marta stoi przy swoim biurku, Tomka w kadrze brak; tlo wg ostatniej klatki 59 s',
    refs=[('R1', N124, 'last frame of the preceding shot: ONLY the room, wall screen, cabinet, windows, desks and light; ignore the man'),
          ('R2', G5R1, 'the same room from the back: ONLY the parallel desk rows and her desk, not its camera or people'),
          ('R3', MARTA_ST, 'Marta standing: figure, hair, jacket only, not its camera'),
          ('R4', A.UJ915, 'Marta: face and hair only, not its camera')],
    ref_zal=('R5', 'a nearly correct picture of this same shot: keep exactly its camera, room, woman, chair, monitors and operators; make ONLY the corrections named below'),
    prompt=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        A.STYLE, A.LIGHT, A.SALA_N,
        'CHARACTERS (the same as in the attached references): ' + A.MARTA + '.',
        'CAMERA: static, standing eye height, behind the fifth row about two metres south of Marta, looking north toward the front wall. '
        'SHOT: medium wide shot. Marta STANDS at her desk in the fourth row in the RIGHT half of the frame, seen from behind and the '
        'side in three-quarter view, turned toward frame-LEFT, one hand resting on the back of her black chair pushed back from the '
        'desk; she looks toward the central aisle, serious and thoughtful, lips together. On her desk: two '
        'monitors, a keyboard, ONE black desk telephone with its handset in the cradle, and an over-ear headset. The front wall screen '
        'with its ONE green map fills the background at the left, the tall windows with warm sun at the right. The aisle and the area '
        'in front of the wall screen are EMPTY: no Tomek, no other standing person. All others are small seated operators, softly out of focus. '
        'CORRECTIONS to image 5: on her desk only ONE telephone remains, at the frame-left of her keyboard with the headset beside it; the telephone to the right of her monitors '
        'is removed, bare desk top remains; the empty black chair at the right end of her desk and the dark monitor seen from behind at the far right edge are removed.',
        A.RULES, 
        'Avoid: ' + A.AVOID_SZEROKI + ', Marta sitting, Tomek, second standing person, person in the aisle, monitor with its back to the camera, building in the window.']))
}
if __name__ == '__main__':
    sys.exit(A.main(sys.argv[1:]))
