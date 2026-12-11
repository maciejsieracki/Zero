#!/usr/bin/env python3
"""UJ8-24 START runda 2/3 (ECHO-372, EVAL R2 + FC ZWROT pkt 2). Nowy prompt, reszta logiki jak klatki_kuchnia_gen.py (limit, rejestr, log, jedno wywolanie).
Referencje: Vera, W1 r2 (przyjeta), W2 r2 lokalny_v1 (PWN: tylko plaszczyzna W2), W4 lokalny_v2.
Uzycie: python3 -I media/E01_sc7/pokoje/klatki_kuchnia_gen_uj24_r2.py [--prompt] [--generuj]   (domyslnie dry-run)"""
import importlib.util, os, sys
TU = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('kg', os.path.join(TU, 'klatki_kuchnia_gen.py')); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
os.environ['KUCHNIA_SCIANA_W1'] = g.TU + 'KUCHNIA_W1_gen_r2.png'
os.environ['KUCHNIA_SCIANA_W2'] = g.TU + 'KUCHNIA_W2_gen_r2_lokalny_v1.png'
os.environ['KUCHNIA_SCIANA_W4'] = g.TU + 'KUCHNIA_W4_gen_r1_lokalny_v2.png'
g.ZLEC['UJ8-24']['refs'] = [g.VERA, 'W1', 'W4', 'W2']  # Aga wchodzi dopiero w klipie; klatka startowa ma tylko Vere (pusty prog, karta KP2)
VERA_OPIS = g.POSTACIE.split(' MAREK,')[0].replace('draw exactly as in the attached character reference images', 'draw exactly as in the first attached character reference image')
g.ZLEC['UJ8-24']['tekst'] = (g.STYL.split(' FRAMING:')[0] + ' ' + g.KADR_SC +
  'WALL DETAILS THAT MUST BE VISIBLE (copy them from the attached wall reference images): on the back wall W1 the cream fridge in the corner carries a wicker basket and a small pot on top; '
  'to the right of the fridge a round red wall hanging, then the framed landscape picture, then the light switch; then the empty doorway; '
  'on the left wall W4 a wooden shelf with two cutting boards and a bowl high up above the worktop, right next to the fridge corner. Do not omit the red wall hanging, the basket with the pot, or the shelf with the cutting boards. ' + VERA_OPIS +
  ' EXACTLY ONE person in the picture: Vera. FIRST FRAME OF A FOUR-SECOND CLIP: '
  'VERA stands at the stove at the left, in profile facing left, bent slightly over the pot, stirring with a wooden spoon in her RIGHT hand; a little steam over the pot; the pot lid lies on the worktop; her feet are on the floor in front of the stove. '
  'VERA IS NOT TALL IN THE FRAME: the top of her head is only a little above the top of the fridge body and clearly lower than the top of the wicker basket; her whole body is about one fifth taller than the fridge, not more. '
  'THE DOORWAY IS EMPTY: only the short empty corridor with the closed door far inside is visible, nobody stands in or near the doorway. '
  'The high chair is empty against the wall, the table has papers and a mug, nobody else is in the room. ')
g.ZLEC['UJ8-24']['neg_extra'] = g.NEG_L + ', a second person, a child, a person in the doorway or corridor, Vera taller than the fridge basket'
sys.exit(g.main(['--tylko', 'UJ8-24'] + sys.argv[1:]))
