#!/usr/bin/env python3
"""Fala 0 generacji sc. 9-10 (zlecenie SEEDREAM-sc9-sc10-FALA0, runda 1): bazy K1, K2, K3 (Seedream 5.5)
i klatka UJ11-25 START (Seedream 5.0 Flash), po jednym wariancie (_v1), tryb "od nowa".

Dlaczego nie `zero_gen obraz`: ta komenda przyjmuje jako obrazy wejsciowe tylko wyniki zadan z tej samej listy
(reference_ids), a K1-K3 wymagaja plikow zewnetrznych (M10_mirrored.png, eksporty HD sc. 7) i zapisuje JPEG.
Wywolanie API jest takie samo jak w zlecenia_seedream_G.py (png, 2560x1440, b64_json); koszty wg cennika z README.

Uzycie (z korzenia repo):
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala0.py                      DRY-RUN: referencje, dlugosc promptu, koszt
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala0.py --generuj --limit-usd 0.60 --tylko K1[,K2,K3,UJ11-25]   PLATNE
Naglowek autoryzacji: stala `Bearer proxy-injected` (klucz wstrzykuje proxy). Zadnych zmiennych srodowiska z kluczem.
"""
import base64, hashlib, json, os, re, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
TEMAT = 'SEEDREAM-sc9-sc10-FALA0'
BRIEF = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_FALI = 0.60      # zlecenie
LIMIT_LACZNY = 7.0     # ECHO-254
LIMIT_SLOW = 650       # jak w zlecenia_seedream_G.py
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
FLASH = {'model': 'dola-seedream-5-0-flash-260915', 'obraz': 0.018, 'wejscie': 0.0}
M10 = 'media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png'
HD = 'media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_'
K1_OUT = TU + 'E01_SC10_BAZA_kuchnia_wieczor_KA_v1.png'
K3_OUT = TU + 'E01_SC10_BAZA_kuchnia_noc_KA_v1.png'

# Kolejnosc obrazow wejsciowych = kolejnosc z inwentarza (Tabela 0 / blok S10-26). Podstawienia: tylko spojnosc
# listy zalacznikow z inwentarzem (nie wolno dolaczac referencji spoza inwentarza); zadnych detali wygladu.
ZLECENIA = [
    {'id': 'K1', 'blok': 'Blok K1', 'model': M55, 'refs': [M10, HD + 'UJ8-22_start_1920x1080.png'],
     'zalaczniki': 'ATTACHED IMAGES, in order: image 1 = M10_mirrored.png (the kitchen, already mirrored); image 2 = the scene-7 frame UJ8-22 (use it only for the room, colour and light).',
     'podst': [('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as the attached input images'),
               ('the same kitchen as in the attached scene-7 frames UJ8-22, UJ8-26 and UJ8-30;', 'the same kitchen as in the attached scene-7 frame UJ8-22;'),
               ('match the stove wall, shelf, refrigerator, wall hanging and picture to the attached scene-7 frames UJ8-22, UJ8-26 and UJ8-30 (use those frames only for the room)',
                'match the stove wall, shelf, refrigerator, wall hanging and picture to the attached scene-7 frame UJ8-22 (use that frame only for the room)')],
     'out': K1_OUT},
    {'id': 'K2', 'blok': 'Blok K2', 'model': M55, 'refs': [K1_OUT, M10, HD + 'UJ8-30_start_1920x1080.png'],
     'zalaczniki': 'ATTACHED IMAGES, in order: image 1 = base image K1 (the same kitchen, evening); image 2 = M10_mirrored.png (already mirrored); image 3 = the scene-7 frame UJ8-30 (use it only for the room and the framing).',
     'podst': [('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as the attached input images'),
               ('the same kitchen as in the attached scene-7 frames UJ8-22 and UJ8-30, and as in the attached base image K1 from this chat;', 'the same kitchen as in the attached scene-7 frame UJ8-30, and as in the attached base image K1;'),
               ('the same framing family as the attached scene-7 frames UJ8-22 and UJ8-30:', 'the same framing family as the attached scene-7 frame UJ8-30:'),
               ('with the framing of the attached scene-7 frames UJ8-22 and UJ8-30 (use those frames only for the room)', 'with the framing of the attached scene-7 frame UJ8-30 (use that frame only for the room)')],
     'out': TU + 'E01_SC10_BAZA_kuchnia_wieczor_KC_v1.png'},
    {'id': 'K3', 'blok': 'Blok K3', 'model': M55, 'refs': [K1_OUT, M10, HD + 'UJ8-26_start_1920x1080.png'],
     'zalaczniki': 'ATTACHED IMAGES, in order: image 1 = base image K1 (the same kitchen, evening); image 2 = M10_mirrored.png (already mirrored); image 3 = the scene-7 frame UJ8-26 (use it only for the room, colour and light).',
     'podst': [('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as the attached input images'),
               ('the same kitchen as in the attached base image K1 from this chat;', 'the same kitchen as in the attached base image K1;')],
     'out': K3_OUT},
    {'id': 'UJ11-25', 'blok': 'Blok 26', 'model': FLASH, 'refs': [K3_OUT],
     'zalaczniki': 'ATTACHED IMAGE: image 1 = base image K3 (the same kitchen at night).',
     'podst': [('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as the attached input images'),
               ('(the window on the right wall of the attached kitchen image M10_mirrored.png, already mirrored — use as is; the same tenement houses as seen there in daylight)',
                '(the window on the right wall of the attached base image K3, the same kitchen)')],
     'out': TU + 'E01_SC10_UJ11-25_start_v1.png'},
]


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def prompt_z_briefu(blok):
    t = open(os.path.join(REPO, BRIEF), encoding='utf-8').read()
    i = t.index('#### ' + blok + ' ') if ('#### ' + blok + ' ') in t else t.index('#### ' + blok)
    seg = t[i:i + 14000]
    p = re.search(r'Prompt — (?:obraz bazowy|klatka startowa):\n```text\n(.*?)\n```', seg, re.S).group(1)
    n = re.search(r'Negative prompt:\n```text\n(.*?)\n```', seg, re.S).group(1)
    return p.strip(), n.strip()


def buduj(z):
    p, n = prompt_z_briefu(z['blok'])
    for a, b in z['podst']:
        if p.count(a) != 1:
            raise ValueError(f'{z["id"]}: fragment do podstawienia nie wystepuje dokladnie raz: {a[:60]}')
        p = p.replace(a, b)
    pelny = z['zalaczniki'] + ' ' + p
    # Seedream nie ma pola negative_prompt; blok "Negative prompt" z briefu dopisuje sie jako "AVOID" tylko wtedy,
    # gdy calosc miesci sie w LIMIT_SLOW (K1 i K2 sie nie mieszcza: tresc opisowa briefu ma 614 i 561 slow).
    z['negatyw_dopisany'] = False
    dod = pelny + ' AVOID (must not appear): ' + n + '.'
    if len(dod.split()) <= LIMIT_SLOW:
        z['negatyw_dopisany'] = True
        return dod
    return pelny


def koszt(z):
    m = z['model']
    return round(m['obraz'] + m['wejscie'] * len(z['refs']), 6)


def rejestr():
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        r = json.load(f)
    return r, round(sum(w.get('usd', 0) for w in r['wpisy']), 6)


def arg(a, n):
    return a[a.index(n) + 1] if n in a and a.index(n) + 1 < len(a) else None


def dry(zl):
    suma = 0
    for z in zl:
        pr = buduj(z)
        k = koszt(z)
        suma += k
        print(f'== {z["id"]}  model {z["model"]["model"]}  wyjscie {z["out"]}')
        for i, r in enumerate(z['refs'], 1):
            ex = os.path.exists(os.path.join(REPO, r))
            print(f'   ref {i}: {r}  {"istnieje" if ex else "OCZEKUJE (wynik wczesniejszej bazy)"}  {sha(r)[:16] if ex else ""}')
        print(f'   prompt: {len(pr.split())} slow (limit {LIMIT_SLOW}), {len(pr)} znakow, negatyw z briefu dopisany: {z["negatyw_dopisany"]}; koszt {k:.3f} USD; size {SIZE}')
    rj, wyd = rejestr()
    print(f'Suma planowana {suma:.3f} USD (limit fali {LIMIT_FALI}); rejestr dotad {wyd:.3f} USD; po fali {wyd + suma:.3f} z {LIMIT_LACZNY}')
    return suma


def main(a):
    tylko = [x for x in (arg(a, '--tylko') or '').split(',') if x]
    zl = [z for z in ZLECENIA if not tylko or z['id'] in tylko]
    if '--generuj' not in a:
        dry(zl)
        return 0
    try:
        lim = float(arg(a, '--limit-usd') or 0)
    except ValueError:
        lim = 0
    if lim <= 0 or not tylko or lim > LIMIT_FALI + 1e-9:
        print('ODMOWA: --generuj wymaga --limit-usd N (0 < N <= 0.60) i --tylko ID[,ID]. Nic nie wyslano.')
        return 2
    rj, wyd = rejestr()
    suma = sum(koszt(z) for z in zl)
    uzyte = sum(w['usd'] for w in rj['wpisy'] if w.get('temat') == TEMAT)
    if suma > lim + 1e-9 or uzyte + suma > LIMIT_FALI + 1e-9 or wyd + suma > LIMIT_LACZNY + 1e-9:
        print(f'ODMOWA: szacunek {suma:.3f} (fala dotad {uzyte:.3f}, rejestr {wyd:.3f}) przekracza limit. Nic nie wyslano.')
        return 3
    import urllib.request
    for z in zl:
        pr = buduj(z)
        if len(pr.split()) > LIMIT_SLOW:
            print(f'ODMOWA: prompt {z["id"]} ma {len(pr.split())} slow. Nic nie wyslano.')
            return 2
        brak = [r for r in z['refs'] if not os.path.exists(os.path.join(REPO, r))]
        if brak:
            print(f'ODMOWA: brak referencji {brak} (poprzednia baza nie powstala). Zatrzymano.')
            return 2
        out = os.path.join(REPO, z['out'])
        if os.path.exists(out):
            print(f'ODMOWA: {z["out"]} juz istnieje (nie nadpisuje). Zatrzymano.')
            return 2
        if any(w.get('id') == z['id'] and w.get('temat') == TEMAT for w in rj['wpisy']):
            print(f'ODMOWA: {z["id"]} ma juz wpis w rejestrze fali 0; ponowienie platne tylko jawnie. Zatrzymano.')
            return 2
        img = []
        for r in z['refs']:
            with open(os.path.join(REPO, r), 'rb') as f:
                raw = f.read()
            mime = 'png' if raw[:4] == b'\x89PNG' else 'jpeg'
            img.append(f'data:image/{mime};base64,' + base64.b64encode(raw).decode())
        body = {'model': z['model']['model'], 'prompt': pr, 'size': SIZE, 'response_format': 'b64_json',
                'watermark': False, 'output_format': 'png', 'image': img}
        req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': AUTH})
        t0 = time.time()
        try:   # jedna proba na obraz, bez ponawiania
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
            if dane[:4] != b'\x89PNG':
                raise ValueError('odpowiedz nie jest PNG')
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
            print(f'PRZERWANO na {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj['wpisy'].append({'id': z['id'], 'model': z['model']['model'], 'temat': TEMAT, 'status': 'blad',
                                'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                                'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
            with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
                json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
            return 5
        with open(out, 'xb') as f:
            f.write(dane)
        k = koszt(z)
        wpis = {'id': z['id'], 'model': z['model']['model'], 'temat': TEMAT, 'tryb': 'od_nowa', 'status': 'ok',
                'sha256': sha(z['out']), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': z['out'],
                'wejscia': len(z['refs']), 'uwaga': 'kwota wg cennika (obraz + wejscia), nie wg rachunku dostawcy'}
        rj['wpisy'].append(wpis)
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': wpis['czas'], 'id': z['id'], 'model': z['model']['model'], 'size': SIZE,
                                'refs': [{'plik': r2, 'sha256': sha(r2)} for r2 in z['refs']], 'slowa': len(pr.split()), 'negatyw_dopisany': z['negatyw_dopisany'],
                                'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k,
                                'usage': r.get('usage'), 'sek': round(time.time() - t0, 1), 'plik': z['out'],
                                'sha256': wpis['sha256']}, ensure_ascii=False) + '\n')
        print(z['out'], wpis['sha256'], f'{k:.3f} USD')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except ValueError as e:
        print(f'ODMOWA: {e}. Nic nie wyslano.')
        sys.exit(2)
