#!/usr/bin/env python3
"""ETAP 1 (ZERO-E01-S6-WIDEO-007): generowanie klipow sceny 6 przez narzedzia/zero_gen (Seedance 2.5 Flash 480p, first_frame).
Twardy limit 7,00 USD LACZNIE (z ponowieniami): przed kazdym klipem suma kosztow faktycznych z logu + szacunek klipu
musi byc <= limitu, inaczej przerwanie BEZ wysylania. Zero_gen dostaje --budget-usd = pozostala kwota.
Klucz tylko ze zmiennej ARK_API_KEY (w chmurze wartosc podmienia proxy). Wynik: media/scena5/wideo/<plik>_v1.mp4 + .meta.json,
log: media/scena5/wideo/S6_wideo_koszt_log.json.
Uzycie: python3 -I media/scena5/wideo/gen_wideo_S6.py <id_w_spec> [nazwa_wyjsciowa]   (z katalogu repozytorium)"""
import json, os, shutil, subprocess, sys
sys.path.insert(0, 'narzedzia/zero_gen')
import budget_guard as B
LIMIT = 7.00
SPEC = 'media/scena5/spec_S6_flash480.json'
WD = 'media/scena5/wideo/'
LOG = WD + 'S6_wideo_koszt_log.json'
OUT = os.environ.get('ZERO_GEN_OUT', '/tmp/s6_zero_gen_out')

def main():
    cid = sys.argv[1]; name = sys.argv[2] if len(sys.argv) > 2 else cid + '_v1'
    log = json.load(open(LOG)) if os.path.exists(LOG) else {'limit_usd': LIMIT, 'pozycje': []}
    spent = round(sum(p.get('actual_usd') or (p.get('estimated_usd') if p.get('task_id') else 0) or 0 for p in log['pozycje']), 6)
    c = next(x for x in json.load(open(SPEC))['clips'] if x['id'] == cid)
    est = B.estimate_seedance(c['model'], '480p', '16:9', c['duration_s'])['usd']
    print(f'[{cid}] wydano {spent:.4f} USD, szacunek {est:.4f}, limit {LIMIT:.2f}')
    if spent + est > LIMIT:
        print('STOP: przekroczylby limit 7,00 USD - nie wysylam'); sys.exit(3)
    r = subprocess.run([sys.executable, '-I', 'narzedzia/zero_gen/zero_gen.py', 'klip', SPEC, '--id', cid, '--execute',
                        '--budget-usd', f'{LIMIT - spent:.4f}', '--jakosc', 'draft', '--out', OUT, '--timeout', '900'])
    m = os.path.join(OUT, 'klip', cid, cid + '.meta.json')
    meta = json.load(open(m)) if os.path.exists(m) else {}
    poz = {'id': cid, 'plik': name + '.mp4', 'kod_wyjscia': r.returncode, 'status': meta.get('status'),
           'task_id': meta.get('task_id'), 'duration_s': c['duration_s'], 'estimated_usd': meta.get('estimated_usd', est),
           'actual_usd': meta.get('actual_usd'), 'finished_at': meta.get('finished_at')}
    if meta.get('status') == 'succeeded' and os.path.exists(os.path.join(OUT, 'klip', cid, cid + '.mp4')):
        shutil.copy(os.path.join(OUT, 'klip', cid, cid + '.mp4'), WD + name + '.mp4')
        meta['video_file'] = name + '.mp4'
        json.dump(meta, open(WD + name + '.meta.json', 'w'), ensure_ascii=False, indent=2)
    log['pozycje'] = [p for p in log['pozycje'] if p['plik'] != poz['plik']] + [poz]
    log['wydano_usd'] = round(sum(p.get('actual_usd') or (p.get('estimated_usd') if p.get('task_id') else 0) or 0 for p in log['pozycje']), 6)
    json.dump(log, open(LOG, 'w'), ensure_ascii=False, indent=1)
    print(f"[{cid}] status {poz['status']}, koszt {poz['actual_usd']}, lacznie {log['wydano_usd']:.4f} USD")
    sys.exit(r.returncode)

if __name__ == '__main__':
    main()
