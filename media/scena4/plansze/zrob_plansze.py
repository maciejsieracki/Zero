#!/usr/bin/env python3
"""Plansze (storyboard) ujęć sali sceny 4: jeden obraz Seedream z kadrami co 1 s + polskie podpisy (PIL).
Metoda: DECYZJE_karty_ujec.md 2026-12-06 (plansza przed klipem). Uruchamiać z media/scena4: python3 plansze/zrob_plansze.py [ID...]
Koszt ok. 0,035 USD za planszę."""
import os, sys, json, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
P = '../referencje/postacie/'; R = 'referencje/'
AGA = ("Aga: dark brown chin-length bob, long white doctor's coat, muted pink top, navy trousers, stethoscope, LIGHT BLUE "
       "nitrile gloves. ")
JO = "Joanna (nurse, 40+): dark brown hair in a low bun, light blue nurse tunic and trousers, white clogs. "
PAC = ("Patient (45): grey tousled hair, grey stubble, cream hospital gown, symmetrical dull-red spot rash on BOTH sides "
       "of his neck, lies on his back. ")
ROOM = ("Hospital room: door on the LEFT wall, bed with light blue sheets in the middle (head at the far wall), blue chair "
        "at the head of the bed on the left, window on the RIGHT wall, cold white light plus morning daylight. ")
# id: (sekundy, kadr EN, [akcja EN na kazda sekunde], [podpis PL na kazda sekunde], obrazy)
U = {
 'UJ5-09': (10, 'Medium close shot of JOANNA alone, chest up, three-quarter view looking LEFT, blurred window behind her, static camera, bed below the frame.',
   ['looks left, serious', 'starts speaking', 'speaking calmly', 'speaking', 'glances briefly left towards the door', 'looks back left at Aga, speaking',
    'speaking', 'speaking', 'finishes, mouth closed', 'looks left, mouth closed'],
   ['patrzy na Agę', 'zaczyna: „Wczoraj wieczór…”', 'mówi spokojnie', '„Doktor Bryk…”', 'zerka ku drzwiom („w sali ósmej”)',
    'wraca wzrokiem do Agi', '„I jeden na izbie…”', '„…od rana.”', 'koniec kwestii', 'patrzy, usta zamknięte'],
   [P + 'JOANNA_40plus_3_4_lewo.jpg', R + 'M07_SZPITAL_SALA_PACJENTA_widok_W_lustro.jpg']),
 'UJ5-10': (5, 'Close shot of AGA alone, chest up, three-quarter view looking RIGHT and DOWN (at the patient off-screen), blurred wall with the door behind, static camera.',
   ['looks down right at the neck', 'asks a short question', 'mouth closed, looking down', 'looking down, focused', 'looking down, focused'],
   ['patrzy na szyję pacjenta', '„Wszyscy mężczyźni?”', 'usta zamknięte', 'patrzy dalej', 'patrzy dalej'],
   [P + 'AGA_dzis34_3_4_prawo.jpg', R + 'M07_SZPITAL_SALA_PACJENTA_widok_S_lustro_poprawiony.jpg']),
 'UJ5-11': (5, 'Tight close-up of JOANNA, face and shoulders, three-quarter view looking LEFT, blurred window behind, static camera.',
   ['looks left', 'says one short word', 'mouth closed, still', 'still', 'still'],
   ['patrzy na Agę', '„Tak.”', 'usta zamknięte', 'nieruchoma', 'nieruchoma'],
   [P + 'JOANNA_40plus_3_4_lewo.jpg']),
 'UJ5-12a': (5, "Extreme close-up DETAIL of the patient's neck from ear to collarbone (chin at the top edge, face out of frame), seen from the side, static camera; exactly ONE right hand in a LIGHT BLUE nitrile glove.",
   ['gloved index finger touches the skin under the ear', 'finger slides slowly down along the rash', 'finger continues down along the rash', 'finger reaches the collarbone', 'finger lifts, hand leaves the frame to the left'],
   ['palec dotyka skóry pod uchem', 'przesuwa się wzdłuż wysypki', 'dalej w dół', 'dochodzi do obojczyka', 'dłoń wychodzi z kadru w lewo'],
   [R + 'PACJENT_45_wysypka_3_4_prawo.jpg']),
 'UJ5-12b': (4, 'Close-up of AGA\'s face from slightly below (from the head of the bed), she leans over the patient looking down, blurred ceiling light and wall behind, static camera.',
   ['looks down, eyes following the rash', 'eyes move slowly, focused (not afraid)', 'slowly straightens up', 'upright, still looking at the neck'],
   ['patrzy w dół, wodzi wzrokiem', 'skupienie, nie strach', 'powoli się prostuje', 'wyprostowana, wzrok na szyi'],
   [P + 'AGA_dzis34_3_4_prawo.jpg']),
 'UJ5-13': (8, 'Medium-wide shot across the bed from its foot (full-length bed): Aga on the LEFT side of the bed facing right, Joanna on the RIGHT side facing left, patient lying in the middle, static camera.',
   ['Aga looks up at Joanna', 'Aga gives an instruction, standing straight', 'Aga speaking, Joanna listening', 'Aga speaking', 'Aga speaking', 'Aga finishes, mouth closed', 'Joanna nods once', 'both stand still'],
   ['Aga podnosi wzrok na Joannę', '„Zgłoś do nadzoru…”', 'Joanna słucha', '„I zbierz wymazy…”', '„…od wszystkich trzech.”', 'koniec kwestii', 'Joanna kiwa głową', 'obie stoją'],
   [K for K in ['klatki/UJ5-08_start.jpg']]),
 'UJ5-14': (7, 'Medium close shot of JOANNA alone, lower angle and more from the side than before (three-quarter profile to the LEFT), blurred window behind, static camera.',
   ['looks left at Aga', 'speaks matter-of-factly', 'eyes start following Aga moving left', 'asks with worry, looking towards the door', 'asks, worried', 'mouth closed, looking at the door', 'looking at the door'],
   ['patrzy na Agę', '„Już zleciłam.”', 'wzrok podąża za Agą', '„Pani doktor — myśli pani…”', '„…że to poważne?”', 'patrzy ku drzwiom', 'patrzy ku drzwiom'],
   [P + 'JOANNA_40plus_profil_lewo.jpg', R + 'M07_SZPITAL_SALA_PACJENTA_widok_W_lustro.jpg']),
 'UJ5-15': (9, 'Medium shot inside the room facing the wall with the door straight ahead (door in the centre, hinges on its LEFT edge, handle on its RIGHT edge), static camera; only Aga, no gloves.',
   ['Aga stands at the closed door, back to camera, right hand on the handle, turns her head over her right shoulder', 'speaks over her shoulder', 'speaking, hand on the handle', 'finishes, turns head back to the door', 'presses the handle', 'pulls the door open INTO the room, steps half a step right', 'steps through the doorway into the bright empty corridor', 'pulls the door closed from the corridor', 'door closed, nobody in the frame'],
   ['ręka na klamce, odwraca głowę', '„Nie wiem jeszcze.”', '„Dlatego pytam.”', 'głowa wraca do drzwi', 'naciska klamkę', 'otwiera drzwi do środka sali', 'wychodzi na korytarz', 'zamyka drzwi za sobą', 'drzwi zamknięte, pusto'],
   [P + 'AGA_dzis34_tyl.jpg', R + 'M07_SZPITAL_SALA_PACJENTA_widok_S_lustro_poprawiony.jpg']),
}
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def plansza(uid):
    n, kadr, act, pl, imgs = U[uid]
    cols = 5 if n > 6 else n; rows = (n + cols - 1) // cols
    lines = ' '.join(f'Panel {i+1} (second {i}): {a}.' for i, a in enumerate(act))
    prompt = (f'A clean STORYBOARD SHEET for one anime film shot: exactly {n} panels of equal size in a {cols} x {rows} grid, '
              f'read left to right, top to bottom, thin white gutters, every panel the SAME camera framing (static camera) '
              f'showing the action one second apart. Modern Japanese anime style, simple but clear drawings. Shot: {kadr} '
              + ROOM + AGA + JO + PAC + lines + ' Every person has exactly ONE head and two hands. No text, no numbers, '
              'no captions, no speech bubbles anywhere.')
    os.makedirs('plansze/prompty', exist_ok=True)
    pf = f'plansze/prompty/{uid}.txt'; open(pf, 'w').write(prompt)
    raw = f'plansze/{uid}_plansza_surowa.jpg'
    subprocess.run(['python3', 'klatki/gen_obraz.py', raw, '2560x1440', pf, *imgs], check=True)
    im = Image.open(raw).convert('RGB'); W, H = im.size
    f = ImageFont.truetype(FONT, 30); fb = ImageFont.truetype(FONT, 38)
    lh = 44; extra = 80 + lh * ((n + 1) // 2) + 20
    out = Image.new('RGB', (W, H + extra), 'white'); out.paste(im, (0, 0)); d = ImageDraw.Draw(out)
    d.text((20, H + 15), f'{uid} — {n} s — kadry co 1 s (od lewej, rzędami)', fill='black', font=fb)
    for i, t in enumerate(pl):
        x = 20 + (i % 2) * (W // 2); y = H + 75 + (i // 2) * lh
        d.text((x, y), f'{i} s: {t}', fill='black', font=f)
    out.save(f'plansze/{uid}_plansza.jpg', quality=88); print(uid, 'ok')
if __name__ == '__main__':
    ids = sys.argv[1:] or list(U)
    with ThreadPoolExecutor(4) as ex: list(ex.map(plansza, ids))
