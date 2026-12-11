#!/usr/bin/env python3
"""Sc. 9, wydruk (ECHO-340/351): klatki A (plan ogolny), B (naglowek), C (przypis). Seedream 5.5, jedno wywolanie na klatke i probe,
max 2 proby na klatke, limit zlecenia 0,30 USD lacznie z rejestru. Prompty z media/E01_sc9/PROMPTY_KLATKI_WYDRUK_SC9.md (linie od 'STYLE:').
Uzycie: python3 -I wydruk_UJ13-04_gen.py --tylko A|B|C --runda 1|2 [--generuj]   (bez --generuj dry-run, 0 USD)
Autoryzacja: stala `Bearer proxy-injected`. Tekst w obrazie: zakaz (ECHO-339)."""
import base64, hashlib, json, os, sys, time
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
MD = 'media/E01_sc9/PROMPTY_KLATKI_WYDRUK_SC9.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_SLOW, LIMIT_ZLECENIA, MAX_PROB = 650, 0.30, 2
TEMAT = 'SEEDREAM-sc9-WYDRUK-UJ13-04'
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
LOK = TU + 'E01_SC09_UJ13-04_start_v1_lokalny.png'
ZLEC = {'A': ('UJ13-04A_plan_ogolny', [TU + 'E01_SC09_BAZA_widok_z_naroznika_v2.png', LOK]),
        'B': ('UJ13-04B_naglowek', [LOK]), 'C': ('UJ13-04C_przypis', [LOK])}
def sha(p): return hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
def prompty():
    return [l.strip() for l in open(os.path.join(REPO, MD), encoding='utf-8') if l.startswith('STYLE:')]
def main(a):
    k = a[a.index('--tylko') + 1]; r = int(a[a.index('--runda') + 1])
    nazwa, refs = ZLEC[k]; pr = prompty()['ABC'.index(k)]
    wid = f'{nazwa}_5.5_r{r}'; plik = f'{TU}E01_SC09_{nazwa}_start_r{r}.png'
    koszt = round(M55['obraz'] + M55['wejscie'] * len(refs), 6)
    rjp = os.path.join(REPO, REJESTR); rj = json.load(open(rjp, encoding='utf-8'))
    wyd = sum(w.get('usd', 0) for w in rj['wpisy'] if w.get('temat') == TEMAT)
    prob = [w for w in rj['wpisy'] if w.get('temat') == TEMAT and w['id'].startswith(nazwa + '_')]
    print(f'== {wid} {len(pr.split())} slow, koszt {koszt} USD, wydane w temacie {wyd:.3f}, proby klatki {len(prob)}/{MAX_PROB}')
    if len(pr.split()) > LIMIT_SLOW: print('ODMOWA slowa'); return 2
    if len(prob) >= MAX_PROB or r > MAX_PROB or r != len(prob) + 1: print('ODMOWA: licznik prob/runda'); return 2
    if wyd + koszt > LIMIT_ZLECENIA + 1e-9: print('ODMOWA: limit zlecenia'); return 3
    if '--generuj' not in a: return 0
    out = os.path.join(REPO, plik)
    if os.path.exists(out): print('ODMOWA: plik istnieje'); return 2
    img = ['data:image/png;base64,' + base64.b64encode(open(os.path.join(REPO, x), 'rb').read()).decode() for x in refs]
    import urllib.request
    body = {'model': M55['model'], 'prompt': pr, 'size': SIZE, 'response_format': 'b64_json', 'watermark': False, 'output_format': 'png', 'image': img}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'Authorization': AUTH})
    t0 = time.time()
    try:
        resp = json.loads(urllib.request.urlopen(req, timeout=300).read())
        dane = base64.b64decode(resp['data'][0]['b64_json'])
        if dane[:4] != b'\x89PNG': raise ValueError('nie PNG')
    except Exception as e:
        info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
        print(f'PRZERWANO {wid}: {type(e).__name__} {info}')
        rj['wpisy'].append({'id': wid, 'model': M55['model'], 'temat': TEMAT, 'runda': r, 'status': 'blad', 'blad': type(e).__name__, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None, 'uwaga': 'koszt nieznany; 0 USD w sumie rejestru'})
        json.dump(rj, open(rjp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return 5
    with open(out, 'xb') as f: f.write(dane)
    w = {'id': wid, 'model': M55['model'], 'temat': TEMAT, 'tryb': 'od_nowa', 'status': 'ok', 'runda': r, 'sha256': sha(plik), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': koszt, 'plik': plik, 'wejscia': len(refs), 'uwaga': 'ECHO-340/351; kwota wg cennika'}
    rj['wpisy'].append(w)
    with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
    with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'czas': w['czas'], 'id': wid, 'runda': 'WYDRUK-UJ13-04', 'model': M55['model'], 'size': SIZE, 'refs': [{'plik': x, 'sha256': sha(x)} for x in refs], 'slowa': len(pr.split()), 'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': koszt, 'usage': resp.get('usage'), 'sek': round(time.time() - t0, 1), 'plik': plik, 'sha256': w['sha256']}, ensure_ascii=False) + '\n')
    print(plik, w['sha256'][:16], f'{koszt:.3f} USD'); return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
