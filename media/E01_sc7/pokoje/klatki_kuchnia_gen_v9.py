#!/usr/bin/env python3
"""ECHO-380/381/383 (ECHO-389, prompty wersja 9 (runda 3 W1v2, R2 EVAL1: szafka 1 m od lodowki, plaska W4, ciemna kuchenka; reszta jak v8); rzut v6; poprzednio wersja 6): ściany kuchni sc7 W1, W2, W4 i klatki startowe UJ8-24, UJ8-28 (poprzednio wersja 4; klucze klatek i seria rejestru bez zmian: v2). Seedream 5.5.
Domyślnie DRY-RUN: nic nie wysyła, nie pisze rejestru, nie dotyka sieci. UWAGA OPERATORA: --generuj wolno uruchomić wyłącznie na zlecenie orkiestratora po pliku zgody i po EVAL/FC; nigdy jako test. Płatne wywołanie (--generuj) tylko gdy istnieje plik zgody
`ZGODA_LIMIT_KUCHNIA_V2.json` z polem "limit_usd" zapisanym przez orkiestratora po zgodzie właściciela; limit z pliku jest limitem łącznym serii v2.
Użycie:
  python3 -I klatki_kuchnia_gen_v9.py --wszystkie                (dry-run, tabela kosztów)
  python3 -I klatki_kuchnia_gen_v9.py --tylko W1v2 --prompt      (dry-run, pełny prompt)
  python3 -I klatki_kuchnia_gen_v9.py --tylko W1v2 --generuj     (płatne, tylko po zgodzie)
Serię v2 liczy osobny temat rejestru (rundy 1-3 na klatkę), bo właściciel zlecił poprawę wszystkich pięciu klatek (ECHO-381); uwaga: BG-527 zakazuje zerowania licznika, więc ten podział wymaga potwierdzenia FC."""
import importlib.util, json, os, sys
TU = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('kg', os.path.join(TU, 'klatki_kuchnia_gen.py'))
g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
ZGODA = os.path.join(TU, 'ZGODA_LIMIT_KUCHNIA_V2.json')
g.TEMAT = 'SEEDREAM-sc7-KLATKI-KUCHNIA-V2'
MAX_RUND = 3
T = g.TU
M10 = g.M10
GAP = 'a gap of about one metre (one hundred centimetres)'  # jedna wartość odstępu lodówka-szafka, jak w rzucie v6 (1,0 m)
REFTXT = ('The attached image is a reference ONLY for the room shape, proportions, wall colour, parquet floor, ceiling lamp and the painting style. '
          'Its furniture, its furniture positions and its worktop are NOT to be copied: every piece of furniture, its place and its count come only from the text below. ')

STYL = g.STYL
NEG = g.NEG.replace('extra furniture, ', '')
SZAFKA = ('a small STRAIGHT wooden base cabinet about forty-five centimetres wide: one single straight rectangular block flush against the wall with a flat straight worktop, square corners, two drawers and a door on one flat front face; '
          'NO corner unit, NO L-shape, NO diagonal, curved or angled front, it does not wrap around anything')
SZAFKA_KR = 'a small STRAIGHT low wooden cabinet, one straight block flush against the wall, flat worktop, two drawers and a door on one flat front'
KREDENS = ('the tall wooden hutch: upper part with one closed arched door on the left and an open shelf with folded linen on the right, a worktop ledge, two rows of small drawers, and two CLOSED lower cupboard doors with round knobs')
STOL = ('a round wooden dining table with a plate, a mug and a few sheets of paper and exactly three wooden chairs with cream cushions around it, all three fully in the frame')

ZLEC = {
 'W1v2': {'refs': [M10, T + 'KUCHNIA_W2v2_gen_r1.png'], 'tekst': STYL + REFTXT +
  'The SECOND image: painting style and furniture look only. '
  'CAMERA LOOKS AT WALL W1 (back wall), standing near the front wall, wide-angle lens. '
  'LEFT TO RIGHT ALONG THE BACK WALL W1: (1) the cream vintage fridge with a brass handle stands in the far left corner where W1 meets the left wall W4, its left side touching W4, its door facing the camera, a wicker basket and a small pot on top; '
  '(2) right of it a round red wall hanging, a framed landscape picture, a light switch; an empty wooden child high chair with a green seat stands against the wall below them; NO cabinet or counter on W1; (3) a wooden doorway frame with a closed door far inside a short corridor; '
  '(4) right of the doorway the tall wooden hutch in the corner with the right wall: arched upper door on the left, open shelf with folded linen on the right, drawers, two closed lower doors with round knobs, doors clearly visible. '
  f'IN THE FOREGROUND, lower right, on the parquet, its centre two point four metres (240 centimetres) in front of the wall: a round wooden table with a plate, a mug, papers and exactly three wooden chairs with cream cushions, all fully in frame: one chair at the left, one pulled back to the upper left, one in front nearest the camera, none in front of the hutch doors. '
  f'LEFT EDGE strip = the left wall W4 seen at a sharp angle: ONE perfectly flat plain ochre plaster plane running in one straight line from the fridge corner toward the camera, no step, pillar, projection or recess. '
  f'Along it: first {GAP} of bare plaster right beside the fridge, fridge completely free; only then {SZAFKA_KR}, with a shelf of cutting boards high above it; '
  'at the very edge only the front end of the electric stove, cut off by the frame, very dark charcoal grey enamel body, front and oven door nearly black-grey, NOT light steel, a black kettle on top. '
  'RIGHT EDGE strip = right wall W2: back end of the white sink on its wooden cabinet, curtain edge. '
  'W1 DOES NOT HAVE (NOT): no wall tiles anywhere, no cabinet on W1, none touching the fridge, no light steel or white stove front, no door leaf, no back-wall window, no fourth chair. ',
  'neg_extra': 'wall tiles, pillar, wall step, cabinet next to the fridge, cabinet on the back wall, white stove, door leaf, four chairs, people'},
 'W2v2': {'refs': [M10], 'tekst': STYL + REFTXT +
  'CAMERA LOOKS DIAGONALLY toward the corner of the back wall W1 and the right wall W2, standing near the front wall left of the centre, wide-angle lens: W1 recedes at a sharp angle on the left, W2 fills the right and the centre. '
  'LEFT TO RIGHT: (1) at the very left frame edge a slice of the cream vintage fridge, its side panel and a narrow strip of the door with the brass handle, cut off by the frame, standing against the back wall W1; '
  '(2) right of it a round red wall hanging, then the empty wooden child high chair with a green seat against the wall under a framed landscape picture, and a light switch; (3) the wooden doorway frame with a closed door far inside a short corridor; '
  f'(4) in the corner of W1 and W2, {KREDENS}, its doors clearly visible; '
  '(5) then the right wall W2: one window with a white sheer curtain on its left and a dark brown drape on its right, daylight, rooftops outside; under it a white sink with a steel tap on a wooden cabinet with closed doors, a crock of wooden spoons and a soap bottle; plain ochre plaster, NO wall tiles; at the right end a steel waste bin. '
  f'IN FRONT OF THE WALL on the parquet, centre of the frame: {STOL}, and a striped rug beside it. '
  'RIGHT EDGE = the rest of W2 continuing toward the front wall: plain ochre plaster only. '
  'W2 DOES NOT HAVE (NOT): no door leaf, no stove, no door or picture on W2 itself, no second window, no wall tiles. The hutch and the fridge and the picture and the high chair stand on the back wall W1 only. The room has no people. ',
  'neg_extra': 'door leaf, stove, second window, tiles, four chairs, people'},
 'W4v2': {'refs': [M10], 'tekst': STYL + REFTXT +
  'CAMERA IS OBLIQUE, NOT FRONTAL: it stands near the front wall W3 about a third of the way from the left wall, and looks diagonally ALONG the left wall W4 toward the far corner with the back wall W1, wide-angle lens. '
  'W4 recedes steeply from the left foreground to the far corner right of centre; W1 is a narrow slice at the right edge.'
  'ALONG THE LEFT WALL W4 FROM NEAREST TO FARTHEST: (1) in the near left foreground a grey-black electric stove with spiral burners, charcoal dark grey enamel body and dark grey oven door, a black kettle and a pot with a lid on the burners; '
  f'(2) next, further away along the wall, {SZAFKA}, carrying cutting boards, a crock of wooden spoons and a mug; high on the wall above it a wooden shelf with two cutting boards and a bowl; '
  f'(3) then a gap of one metre, about two cabinet widths, of bare ochre plaster wall, nothing on it; '
  '(4) in the far corner where W4 meets W1, standing on the floor: the cream vintage fridge with a brass handle, a wicker basket and a small pot on top. '
  'FRIDGE ORIENTATION: its back is against the back wall W1, its left side panel against the left wall W4, and its door with the brass handle faces TOWARD THE CAMERA (toward the front wall W3), so we see the whole door and a narrow strip of its right side panel. '
  'THE FRIDGE IS CLEARLY VISIBLE and complete from the floor to the basket: nothing stands in front of it or covers any part of it. '
  'RIGHT EDGE strip = the back wall W1 beyond the fridge: plain ochre plaster only, NO window, NO curtain, nothing on it; no wall, column or door frame in the foreground. On the parquet lies the striped rug, nothing else on the floor. '
  'W4 DOES NOT HAVE (NOT): no window, no door, no gas stove, no range hood, no wall cabinets, no wall tiles, no hutch, no table, no chairs, no wall hanging, no picture, no high chair, no doorway. ',
  'neg_extra': 'window on the back wall, curtain, frontal view of the wall, window, door, doorway, hutch, table, chairs, high chair, wall hanging, picture, corner cabinet, L-shaped worktop, curved cabinet, cabinet in front of the fridge, fridge hidden, fridge facing the left wall, fridge back toward the camera, people'},
}
KADR = ('LOCKED-OFF CAMERA at standing eye height looks at wall W1 (back wall: fridge in the left corner, a round red wall hanging, a framed landscape picture, a light switch, the doorway, tall hutch at the right corner); '
        'the left edge shows wall W4 with the stove, the kettle, the pot and a small straight cabinet, the right edge shows wall W2 with the back end of the sink and the window; '
        'a round table with three chairs, one of them in front of the table, stands in the lower right of the frame. '
        'THE FRIDGE IS FULLY VISIBLE with nothing in front of it, a small straight low cabinet on W4 stands about one metre (one hundred centimetres) away from it. The hutch has visible doors. '
        'Use the attached wall reference images as the exact room: same layout, same furniture, same positions. ')
VERA_OPIS = g.POSTACIE.split(' MAREK,')[0].replace('draw exactly as in the attached character reference images', 'draw exactly as in the first attached character reference image')
ZLEC['UJ8-24v2'] = {'refs': [g.VERA, T + 'KUCHNIA_W1v2_gen_r{R1}.png', T + 'KUCHNIA_W4v2_gen_r{R4}.png', T + 'KUCHNIA_W2v2_gen_r{R2}.png'], 'ludzie': True,
  'tekst': STYL.split(' FRAMING:')[0] + ' ' + KADR + VERA_OPIS +
  ' EXACTLY ONE person in the picture: Vera. FIRST FRAME OF A FOUR-SECOND CLIP: '
  'VERA stands at the stove at the left, in profile facing left, bent slightly over the pot, stirring with a wooden spoon in her RIGHT hand; a little steam; the pot lid lies on the worktop; her feet are on the floor in front of the stove. '
  'VERA IS NOT TALL IN THE FRAME: the top of her head is only a little above the top of the fridge body and clearly lower than the top of the wicker basket; her whole body is about one fifth taller than the fridge, not more. '
  'THE DOORWAY IS EMPTY: only the short empty corridor with the closed door far inside, nobody in or near the doorway. The high chair is empty against the wall, nobody else is in the room. ',
  'neg_extra': g.NEG_L + ', a second person, a child, a person in the doorway, Vera taller than the fridge basket, cabinet in front of the fridge'}
ZLEC['UJ8-28v2'] = {'refs': [g.VERA, g.MAREK, g.AGA, T + 'KUCHNIA_W1v2_gen_r{R1}.png', T + 'KUCHNIA_W4v2_gen_r{R4}.png', T + 'KUCHNIA_W2v2_gen_r{R2}.png'], 'ludzie': True,
  'tekst': STYL.split(' FRAMING:')[0] + ' ' + KADR + g.POSTACIE +
  'EXACTLY THREE people, each appears ONCE, nobody close to the camera. FIRST FRAME OF A SEVEN-SECOND CLIP: '
  'VERA stands at the stove at the far left, fully in frame, in profile facing left, stirring the pot with a wooden spoon in her RIGHT hand, the lid on the worktop, a little steam; she does not look at the others. '
  'MAREK stands in the middle of the kitchen on the parquet in front of the doorway, leaning slightly toward AGA, both hands reaching to take her gently under the arms, a warm face. '
  'AGA stands in front of him facing him, looking up, her head at the height of his waist, hands at her sides. '
  'Marek and Aga are separate bodies, clear floor around them; the high chair is empty; the table at the lower right has papers and a mug, the chairs are empty. ',
  'neg_extra': g.NEG_L + ', cabinet in front of the fridge'}
PLAN = ['W1v2', 'W2v2', 'W4v2', 'UJ8-24v2', 'UJ8-28v2']

def prompt(i):
    z = ZLEC[i]
    neg = z['neg_extra'] if z.get('ludzie') else NEG + ', ' + z['neg_extra']
    return z['tekst'] + ' AVOID (must not appear): ' + neg + '.'
def koszt(i): return round(g.M55['obraz'] + g.M55['wejscie'] * len(ZLEC[i]['refs']), 6)
def raport():
    print('DRY-RUN v6 (prompty v6, klucze klatek v2 bez zmian): 0 zadań sieciowych, rejestr nietknięty. Ceny wg cennika (kwota szacowana, nie rachunek dostawcy).')
    print(f'{"klatka":10} {"słowa":>6} {"wej.":>5} {"USD/runda":>10} {"USD 3 rundy":>12}  referencje')
    razem = 0
    for i in PLAN:
        pr = prompt(i); w = len(pr.split()); k = koszt(i); razem += k
        brak = [os.path.basename(r) for r in ZLEC[i]['refs'] if '{R' not in r and not os.path.exists(os.path.join(g.REPO, r))]
        plan = [os.path.basename(r) for r in ZLEC[i]['refs'] if '{R' in r]
        st = 'OK' if w <= g.LIMIT_SLOW and not brak else 'BŁĄD'
        print(f'{i:10} {w:6d} {len(ZLEC[i]["refs"]):5d} {k:10.3f} {3*k:12.3f}  {st}; brak istniejących: {brak or "-"}; powstaną po rundzie ścian: {len(plan)}')
    print(f'RAZEM jedna runda wszystkich pięciu: {razem:.3f} USD, 5 wywołań. Maksimum 3 rundy każdej: {3*razem:.3f} USD, 15 wywołań.')
    print(f'Zgoda właściciela na limit: {"JEST" if os.path.exists(ZGODA) else "BRAK (płatne wywołania zablokowane)"}')
    return 0
def main(a):
    if '--wszystkie' in a or '--tylko' not in a: return raport()
    i = a[a.index('--tylko') + 1]
    if i not in ZLEC: print('ODMOWA: nieznana klatka', PLAN); return 2
    pr = prompt(i)
    print(f'== {i}: {len(pr.split())} słów (limit {g.LIMIT_SLOW}), {len(ZLEC[i]["refs"])} referencji, {koszt(i):.3f} USD za rundę')
    if '--prompt' in a: print(pr); print('REFS:', ZLEC[i]['refs'])
    if len(pr.split()) > g.LIMIT_SLOW: print('ODMOWA: za dużo słów'); return 2
    if '--generuj' not in a: print('DRY-RUN: bez wywołania'); return 0
    if not os.path.exists(ZGODA): print('ODMOWA: brak pliku zgody na limit właściciela (ZGODA_LIMIT_KUCHNIA_V2.json); płatne wywołania zablokowane'); return 2
    lim = float(json.load(open(ZGODA, encoding='utf-8'))['limit_usd'])
    g.LIMIT_LACZNY = lim; g.MAX_RUND = MAX_RUND
    g.NEG = NEG  # ten sam prompt co w dry-runie v6 (bez 'extra furniture'); wczesniej g.buduj uzywal NEG bazowego (+2 slowa)
    refs = []
    for r in ZLEC[i]['refs']:
        for k in ('R1', 'R2', 'R4'):
            if '{' + k + '}' in r:
                v = os.environ.get('KUCHNIA_V2_' + k)
                if not v: print('ODMOWA: ustaw KUCHNIA_V2_' + k + ' = numer przyjętej rundy ściany'); return 2
                r = r.replace('{' + k + '}', v)
        refs.append(r)
    g.ZLEC[i] = {'refs': refs, 'tekst': ZLEC[i]['tekst'], 'neg_extra': ZLEC[i]['neg_extra'], 'ludzie': ZLEC[i].get('ludzie')}
    return g.main(['--tylko', i] + (['--runda', a[a.index('--runda') + 1]] if '--runda' in a else []) + ['--generuj'])
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
