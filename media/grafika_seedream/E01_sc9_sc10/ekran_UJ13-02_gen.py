#!/usr/bin/env python3
"""ECHO-335: UJ13-02, obraz ekranu portalu. Seedream 5.5, DOKLADNIE jedno wywolanie na wariant (A, B), bez referencji obrazem, nowe pliki.
Uzycie: python3 -I ekran_UJ13-02_gen.py [--prompt] [--tylko A,B] [--generuj]
Limit zlecenia 0,40 USD (dwa wywolania po 0,035 USD wg cennika); naglowka TE01 generator NIE rysuje (osobna warstwa lokalna).
Autoryzacja: stala `Bearer proxy-injected`."""
import base64, hashlib, json, os, sys, time
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_SLOW = 650
LIMIT_ZLECENIA = 0.40
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}

UKLAD = ('LAYOUT (top to bottom, full frame, the web page fills the whole image edge to edge, no device frame, no laptop, no desk, no room): '
 '(1) a thin top bar in dark slate blue with a small invented abstract emblem at the left and a few short pale menu dashes at the right, all unreadable, no real brand; '
 '(2) directly under it ONE large news photograph spanning the full page width, about half of the page height, sharp-edged rectangle, with a thin light border; '
 '(3) under the photo a wide PLAIN empty flat off-white band, about one fifth of the page height, completely blank: nothing is drawn on it, it is kept free for a headline added later; '
 '(4) under that band four to five short pale grey horizontal lines standing for body text, plain grey strokes, no letters; on a white page background. ')
PHOTO_A = ('THE PHOTO: a deliberately out-of-focus, soft, blurred documentary news photograph of a hospital corridor in cold bluish-white fluorescent light: long corridor with doors, '
 'in the background a blurred ambulance stretcher on wheels and a parked trolley, two or three tiny blurred figures far away in pale medical clothing, faces completely indistinct, no one close to the camera; '
 'heavy defocus blur and slight motion blur, muted cold desaturated colours, no blood, no injuries, nothing gruesome. ')
PHOTO_B = ('THE PHOTO: the blurred front page of a printed newspaper, photographed and heavily out of focus: grey newsprint, a thick blurred headline block of smudged black bars, a blurred halftone photograph under it showing indistinct pale shapes, columns of smudged grey text; '
 'it is a photo of paper lying on a surface, soft focus, completely unreadable print, no real newspaper, no real title, no names; cold muted tones; nothing gruesome. ')
STYL = ('STYLE: modern Japanese anime background art, hand-painted, clean soft shading, muted cold palette, the page drawn as a flat web page screenshot; the photo area looks like a soft-focus painted reportage still. '
        'FORMAT: one single still image, landscape 16:9, full frame, no black bars. ')
NEG = ('any text, letters, numbers, words, headline text, captions, watermark, real logo, real brand, real newspaper title, readable names, clear faces, close-up people, blood, corpse, injury, '
       'laptop, keyboard, desk, room, window, hands, black bars, speech bubble, cursor')
ZLEC = {
 'A': {'wpis': 'UJ13-02_EKRAN_A_5.5_v1', 'plik': TU + 'E01_SC09_UJ13-02_ekran_A_v1.png', 'tekst': STYL + UKLAD + PHOTO_A},
 'B': {'wpis': 'UJ13-02_EKRAN_B_5.5_v1', 'plik': TU + 'E01_SC09_UJ13-02_ekran_B_v1.png', 'tekst': STYL + UKLAD + PHOTO_B},
}
def sha(p):
    return hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
def buduj(z): return z['tekst'] + ' AVOID (must not appear): ' + NEG + '.'
def main(a):
    ids = a[a.index('--tylko') + 1].split(',') if '--tylko' in a else list(ZLEC)
    rjp = os.path.join(REPO, REJESTR)
    rj = json.load(open(rjp, encoding='utf-8'))
    k = M55['obraz']
    if k * len(ids) > LIMIT_ZLECENIA: print('ODMOWA: limit zlecenia'); return 2
    for i in ids:
        z = ZLEC[i]; pr = buduj(z)
        print(f'== {i} {z["plik"]} prompt {len(pr.split())} slow koszt {k} USD')
        if '--prompt' in a: print(pr)
        if len(pr.split()) > LIMIT_SLOW: print('ODMOWA slowa'); return 2
        if '--generuj' not in a: continue
        out = os.path.join(REPO, z['plik'])
        if os.path.exists(out) or any(w['id'] == z['wpis'] for w in rj['wpisy']): print('ODMOWA: juz istnieje'); return 2
        import urllib.request
        body = {'model': M55['model'], 'prompt': pr, 'size': SIZE, 'response_format': 'b64_json', 'watermark': False, 'output_format': 'png'}
        req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'Authorization': AUTH})
        t0 = time.time()
        try:
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
            if dane[:4] != b'\x89PNG': raise ValueError('odpowiedz nie jest PNG')
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
            print(f'PRZERWANO {i}: {type(e).__name__} {info}')
            rj['wpisy'].append({'id': z['wpis'], 'model': M55['model'], 'temat': 'SEEDREAM-sc9-UJ13-02-EKRAN', 'runda': 1, 'status': 'blad', 'blad': type(e).__name__,
                                'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None, 'uwaga': 'koszt nieznany; 0 USD w sumie rejestru'})
            json.dump(rj, open(rjp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            return 5
        with open(out, 'xb') as f: f.write(dane)
        w = {'id': z['wpis'], 'model': M55['model'], 'temat': 'SEEDREAM-sc9-UJ13-02-EKRAN', 'tryb': 'od_nowa', 'status': 'ok', 'runda': 1, 'sha256': sha(z['plik']),
             'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': z['plik'], 'wejscia': 0, 'uwaga': 'ECHO-335; kwota wg cennika, nie wg rachunku dostawcy'}
        rj['wpisy'].append(w)
        with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': w['czas'], 'id': z['wpis'], 'runda': 'EKRAN-UJ13-02', 'model': M55['model'], 'size': SIZE, 'refs': [], 'slowa': len(pr.split()),
                                'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k, 'usage': r.get('usage'), 'sek': round(time.time() - t0, 1),
                                'plik': z['plik'], 'sha256': w['sha256']}, ensure_ascii=False) + '\n')
        print(z['plik'], w['sha256'][:16], f'{k:.3f} USD')
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
