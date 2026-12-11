#!/usr/bin/env python3
"""TEST_FLASH (ECHO-281, bez limitu kwotowego wg ECHO-280): 6 przyjetych klatek wygenerowanych ponownie w modelu B (tanszy).
Prompt i referencje sa budowane DOKLADNIE kodem oryginalnych skryptow modelu A (importowane moduly) i weryfikowane
skrotem prompt_sha256 oraz sha256 referencji z log_wywolan.jsonl. Ten sam prompt, te same referencje (model B przyjmuje do 10; tu 1-6).
Tryb: generowanie od nowa z referencjami (NIE edit-mode obrazu z postaciami). Jedno wywolanie na klatke, bez ponowien.
Pliki: <oryginal bez .png>_flash.png w test_flash/, tworzone trybem 'xb' (nic nie nadpisuje).
Wpisy: log_wywolan.jsonl (runda TEST_FLASH) i rejestr wydatkow. Nie liczy sie do rund.
Uzycie (z korzenia repo):
  python3 -I media/grafika_seedream/E01_sc9_sc10/test_flash/fala_test_flash.py              (dry-run: weryfikacja, 0 USD)
  python3 -I media/grafika_seedream/E01_sc9_sc10/test_flash/fala_test_flash.py --generuj
Autoryzacja: stala `Bearer proxy-injected`.
"""
import base64, hashlib, importlib.util, json, os, subprocess, sys, tempfile, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
OUT = TU + 'test_flash/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
TEMAT = 'SEEDREAM-TEST-FLASH'
RUNDA = 'TEST_FLASH'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
FLASH = {'model': 'dola-seedream-5-0-flash-260915', 'obraz': 0.018, 'wejscie': 0.0, 'nazwa': 'Flash', 'limit_ref': 10}
A55 = {'obraz': 0.035, 'wejscie': 0.008}

# (skrypt modelu A, id w skrypcie, wersja, id w logu)
CEL = [
    ('fala3_klatki_b_r3', 'UJ11-22', 2, 'UJ11-22_START_v2'),
    ('fala3_klatki_b', 'UJ11-16', 1, 'UJ11-16_START_v1'),
    ('fala3_klatki_b', 'UJ11-18', 1, 'UJ11-18_START_v1'),
    ('fala3_klatki_b', 'UJ11-24', 1, 'UJ11-24_START_v1'),
    ('fala2_klatki_a', 'UJ13-04', 1, 'UJ13-04_START_v1'),
    ('fala2_klatki_a_r3', 'UJ10-04', 3, 'UJ10-04_START_v3'),
]


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def zaladuj(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(REPO, TU, n + '.py'))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def wczytaj_log():
    d = {}
    with open(os.path.join(REPO, LOG), encoding='utf-8') as f:
        for l in f:
            w = json.loads(l)
            if w.get('runda') != RUNDA:
                d[w['id']] = w
    return d


# Brief sc. 9/T-7 zmienil sie po wygenerowaniu klatki UJ10-04 v3 (telefony osob 5. i 10., commit 36fff31); prompt modelu A
# odtwarzamy z wersji sprzed tej zmiany, zeby byl IDENTYCZNY (weryfikuje to skrot z logu).
BRIEF_REV = {'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md': '82edd81'}


def brief_z_rewizji(sciezka):
    rev = BRIEF_REV[sciezka]
    tekst = subprocess.run(['git', '-C', REPO, 'show', f'{rev}:{sciezka}'], capture_output=True, check=True).stdout
    tmp = tempfile.NamedTemporaryFile(prefix='brief_', suffix='.md', delete=False)
    tmp.write(tekst)
    tmp.close()
    return tmp.name   # sciezka bezwzgledna: os.path.join(REPO, abs) == abs


def przygotuj():
    log = wczytaj_log()
    zl = []
    for skrypt, uj, wer, lid in CEL:
        m = zaladuj(skrypt)
        z = next(x for x in m.ZLECENIA if x['id'] == uj and (x.get('wer', wer) == wer))
        # klatka z wycinkiem lokalnym (r3): wycinek juz istnieje (0 USD), nie tworzymy go ponownie
        if z.get('brief') in BRIEF_REV:
            z['brief'] = brief_z_rewizji(z['brief'])
        pr = m.buduj(z)
        w = log[lid]
        zgodny_prompt = hashlib.sha256(pr.encode()).hexdigest() == w['prompt_sha256']
        zgodne_ref = [sha(r) for r in z['refs']] == [r['sha256'] for r in w['refs']]
        zl.append({'id': lid, 'oryg': z['plik'], 'prompt': pr, 'refs': z['refs'], 'zgodny_prompt': zgodny_prompt,
                   'zgodne_ref': zgodne_ref, 'usd_55': w['usd'],
                   'wyjscie': OUT + os.path.basename(z['plik'])[:-4] + '_flash.png'})
    return zl


def koszt(z):
    return round(FLASH['obraz'] + FLASH['wejscie'] * len(z['refs']), 6)


def main(a):
    zl = przygotuj()
    suma = 0.0
    for z in zl:
        k = koszt(z)
        suma += k
        print(f'{z["id"]}: refs {len(z["refs"])} (limit modelu B {FLASH["limit_ref"]}), prompt {len(z["prompt"].split())} slow, '
              f'prompt zgodny z modelem A: {z["zgodny_prompt"]}, referencje zgodne: {z["zgodne_ref"]}, koszt B {k:.3f} (A: {z["usd_55"]:.3f}) -> {z["wyjscie"]}')
    print(f'Suma planowana B: {suma:.3f} USD')
    if any(not (z['zgodny_prompt'] and z['zgodne_ref']) for z in zl):
        print('ODMOWA: prompt lub referencje nie zgadzaja sie z logiem modelu A. Nic nie wyslano.')
        return 2
    if '--generuj' not in a:
        return 0
    if any(len(z['refs']) > FLASH['limit_ref'] for z in zl) or any(os.path.exists(os.path.join(REPO, z['wyjscie'])) for z in zl):
        print('ODMOWA: za duzo referencji albo plik wyjsciowy juz istnieje. Nic nie wyslano.')
        return 2
    import urllib.request
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        rj = json.load(f)
    wydane = 0.0
    bledy = 0
    for z in zl:
        wid = z['id'] + '_TEST_FLASH'
        if any(w.get('id') == wid and w.get('status') == 'ok' for w in rj['wpisy']):
            print('POMINIETO (wpis juz jest):', wid)
            continue
        img = []
        for r in z['refs']:
            with open(os.path.join(REPO, r), 'rb') as f:
                raw = f.read()
            mime = 'png' if raw[:4] == b'\x89PNG' else 'jpeg'
            img.append(f'data:image/{mime};base64,' + base64.b64encode(raw).decode())
        body = {'model': FLASH['model'], 'prompt': z['prompt'], 'size': SIZE, 'response_format': 'b64_json',
                'watermark': False, 'output_format': 'png', 'image': img}
        req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': AUTH})
        t0 = time.time()
        try:   # jedna proba na klatke
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
            if dane[:4] != b'\x89PNG':
                raise ValueError('odpowiedz nie jest PNG')
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
            print(f'BLAD {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj['wpisy'].append({'id': wid, 'model': FLASH['model'], 'temat': TEMAT, 'runda': RUNDA, 'status': 'blad',
                                'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                                'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
            with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
                json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
            bledy += 1
            if bledy >= 3:
                return 5
            continue
        with open(os.path.join(REPO, z['wyjscie']), 'xb') as f:
            f.write(dane)
        k = koszt(z)
        wydane += k
        wpis = {'id': wid, 'model': FLASH['model'], 'temat': TEMAT, 'runda': RUNDA, 'tryb': 'test_flash_od_nowa_z_referencjami',
                'status': 'ok', 'sha256': sha(z['wyjscie']), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k,
                'plik': z['wyjscie'], 'wejscia': len(z['refs']),
                'uwaga': 'TEST_FLASH, nie runda klatek; kwota wg cennika (obraz + wejscia), nie wg rachunku dostawcy'}
        rj['wpisy'].append(wpis)
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': wpis['czas'], 'id': wid, 'runda': RUNDA, 'model': FLASH['model'], 'size': SIZE,
                                'refs': [{'plik': r2, 'sha256': sha(r2)} for r2 in z['refs']],
                                'slowa': len(z['prompt'].split()), 'negatyw_dopisany': True,
                                'prompt_sha256': hashlib.sha256(z['prompt'].encode()).hexdigest(), 'usd': k,
                                'usd_model_A': z['usd_55'], 'usage': r.get('usage'), 'sek': round(time.time() - t0, 1),
                                'plik': z['wyjscie'], 'sha256': wpis['sha256']}, ensure_ascii=False) + '\n')
        print(z['wyjscie'], wpis['sha256'][:16], f'{k:.3f} USD (razem {wydane:.3f})', flush=True)
    print(f'Wydane razem (B): {wydane:.3f} USD')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
