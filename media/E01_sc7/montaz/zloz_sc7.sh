#!/usr/bin/env bash
# zloz_sc7.sh [--dry-run]  —  montaz SCENY 7 (dawny blok P2, UJ8) z klipow Seedance i miksu audio v6. Koszt 0 (lokalny ffmpeg).
#
# Wejscia:  os       media/audio_scen/E01/E01_SCENA07_os_v6.json   (in/out kazdego ujecia, 24 kl./s - ZRODLO PRAWDY)
#           audio    media/audio_scen/E01/E01_SCENA07_audio_v6.flac (gotowy miks: mowa -20,5 LUFS, TP <= -1 dBTP, ECHO-199)
#           mowa     media/audio_scen/E01/E01_SCENA07_stem_mowa_v6.flac (pomiar LUFS na odcinkach mowy)
#           spec     media/E01_sc7/spec_sc7_flash480.json (lista klipow, dlugosci generacji, klatki START/KONIEC)
#           klipy    media/E01_sc7/wideo/<ID>.mp4  (ID z '/' -> '-', np. UJ8-05-06.mp4)
# Wynik:    media/E01_sc7/montaz/E01_SCENA07_v1_bez_napisu.mp4 i E01_SCENA07_v1.mp4 (napis czasu, narzedzia/napis_czasu.sh)
# Napis:    "WARSAW. 29 YEARS AGO", 0,5-4,5 s, lewy dolny rog (KARTY_UJEC_P2.md A0.1, ECHO-151/152).
#
# Mapowanie klipow lokalnych: media/E01_sc7/montaz/mapowanie_klipow_lokalnych.json (ID -> <ID>_lokalny_vN.mp4, poprawka 0 USD,
#            lokalne_poprawki_sc7.py). Plik mapowania jest opcjonalny; brak = oryginaly. Mapowany plik musi miec zgodny SHA-256
#            z .meta.json, inaczej blad. Oryginalow nie nadpisujemy.
#
# --dry-run: bez klipow sprawdza os (suma in-out = dlugosc osi = ffprobe audio, tolerancja 1 klatka), zgodnosc spec z osia,
#            okna mowy wewnatrz ujec, poziom mowy i TP miksu, odbiory klatek (BR.odbior: wiersz zamkniecia, plik, pelny SHA; brak odbioru = blad) i liste plikow klipow.
#            Brak klipow = OCZEKUJE (nie blad). Kod 0, gdy wszystkie kontrole osi/spec/audio przechodza.
# Tryb pelny: wymaga wszystkich klipow; tnie je wg osi (klatki), skleja 854x480 24 kl./s, podklada miks, dodaje napis,
#            sprawdza TP wyniku i rozmiar < 90 MB (ECHO-083). Zadnych wywolan API.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
TRYB=pelny
[ "${1:-}" = "--dry-run" ] && TRYB=dry
export TRYB SC=07 KAT=media/E01_sc7 SPEC=media/E01_sc7/spec_sc7_flash480.json \
  OS=media/audio_scen/E01/E01_SCENA07_os_v6.json MIX=media/audio_scen/E01/E01_SCENA07_audio_v6.flac \
  MOWA=media/audio_scen/E01/E01_SCENA07_stem_mowa_v6.flac STATUS=media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md \
  NAPIS="WARSAW. 29 YEARS AGO" NAPIS_OD=0.5 NAPIS_DO=4.5
python3 -I - <<'PY'
import json, os, re, subprocess, sys
E = os.environ
TRYB, KAT, FPS, LUFS_CEL, LUFS_TOL, TP_MAX, MB_MAX = E['TRYB'], E['KAT'], 24, -20.5, 0.5, -1.0, 90
FR = 1.0 / FPS
bledy, uwagi = [], []
import hashlib
MAP = {}
_mp = os.environ.get('MAPOWANIE') or os.path.join(KAT, 'montaz', 'mapowanie_klipow_lokalnych.json')  # MAPOWANIE=<plik> (np. ..._v3.json) zastepuje domyslne
if os.path.isfile(_mp):
    MAP = json.load(open(_mp, encoding='utf-8')).get('mapowanie', {})


def plik_klipu(cid):
    """Sciezka klipu: mapowanie lokalne (z weryfikacja SHA wg .meta.json) albo oryginal."""
    nazwa = cid.replace('/', '-')
    if cid in MAP:
        p = os.path.join(KAT, 'wideo', MAP[cid])
        if os.path.isfile(p):
            meta = json.load(open(p[:-4] + '.meta.json', encoding='utf-8'))
            if hashlib.sha256(open(p, 'rb').read()).hexdigest() != meta['wynik_sha256']:
                bledy.append(f'{cid}: SHA klipu lokalnego != meta')
            return p
        bledy.append(f'{cid}: mapowanie wskazuje brak pliku {MAP[cid]}')
    return os.path.join(KAT, 'wideo', nazwa + '.mp4')


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def ffdur(p):
    return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).stdout)


def ebur(p, af=''):
    r = run(['ffmpeg', '-nostats', '-i', p, '-af', (af + ',' if af else '') + 'ebur128=peak=true', '-f', 'null', '-']).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.inf]+) dBFS', r)[-1])


os_ = json.load(open(E['OS'], encoding='utf-8'))
spec = json.load(open(E['SPEC'], encoding='utf-8'))
uj = os_['ujecia']
# 1) os: suma in-out vs dlugosc osi vs ffprobe audio (niezaleznie od spec)
d_audio = ffdur(E['MIX'])
s_os = sum(u['out_s'] - u['in_s'] for u in uj)
k_os = sum(u['out_klatka'] - u['in_klatka'] for u in uj)
print(f"[os] ujec {len(uj)}; suma in-out {s_os:.4f} s ({k_os} kl.); dlugosc osi {os_['dlugosc_s']} s; audio ffprobe {d_audio:.4f} s")
if abs(s_os - d_audio) > FR or abs(os_['dlugosc_s'] - d_audio) > FR or abs(k_os - round(d_audio * FPS)) > 1:
    bledy.append('suma ujec osi != dlugosc audio (> 1 klatka)')
t = 0.0
for u in uj:
    if abs(u['start_s'] - t) > FR:
        bledy.append(f"{u['ujecie']}: start {u['start_s']} != koniec poprzedniego {t:.4f} (dziura/nakladka)")
    t = u['koniec_s']
# 2) spec vs os
ids_s, ids_o = [c['id'] for c in spec['clips']], [u['ujecie'] for u in uj]
print(f"[spec] klipow {len(ids_s)}; zgodnosc kolejnosci z osia: {ids_s == ids_o}")
if ids_s != ids_o:
    bledy.append('spec != os (zestaw/kolejnosc ujec)')
for c, u in zip(spec['clips'], uj):
    if c['duration_s'] != u['dlugosc_klipu_karta_s']:
        bledy.append(f"{c['id']}: duration spec {c['duration_s']} != os {u['dlugosc_klipu_karta_s']}")
    if u['out_s'] > c['duration_s'] + 1e-6 or u['in_s'] < 0:
        bledy.append(f"{c['id']}: in/out {u['in_s']}-{u['out_s']} poza klipem {c['duration_s']} s")
# 3) mowa wewnatrz swoich ujec
po_id = {u['ujecie']: u for u in uj}
for k in os_['kwestie']:
    u = po_id.get(k['ujecie'])
    if not u or k['mowa_od_s'] < u['start_s'] - 1e-3 or k['mowa_do_s'] > u['koniec_s'] + 1e-3:
        bledy.append(f"{k['id']}: mowa {k['mowa_od_s']}-{k['mowa_do_s']} poza ujeciem {k['ujecie']}")
print(f"[mowa] kwestii {len(os_['kwestie'])}; kazda w swoim ujeciu: {not any('mowa' in b for b in bledy)}")
# 4) poziomy (ECHO-199): LUFS mowy na odcinkach mowy (stem mono -> odpowiednik stereo +3,01 dB), TP miksu
okna = '+'.join(f"between(t,{k['mowa_od_s']},{k['mowa_do_s']})" for k in os_['kwestie'])
ch = int(run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=channels', '-of', 'csv=p=0',
              E['MOWA']]).stdout)
i_m, _ = ebur(E['MOWA'], f"aselect='{okna}',asetpts=N/SR/TB")
i_st = i_m + (3.01 if ch == 1 else 0.0)
i_mix, tp_mix = ebur(E['MIX'])
print(f"[poziomy] mowa {i_st:.2f} LUFS (cel {LUFS_CEL} +-{LUFS_TOL}); miks I {i_mix:.1f} LUFS, TP {tp_mix:.1f} dBTP (max {TP_MAX})")
if abs(i_st - LUFS_CEL) > LUFS_TOL:
    bledy.append(f'mowa {i_st:.2f} LUFS poza celem')
if tp_mix > TP_MAX:
    bledy.append(f'TP miksu {tp_mix} > {TP_MAX} dBTP')
# 5) klatki: zaden FAIL jako wejscie; lista plikow
st = open(E['STATUS'], encoding='utf-8').read()
fail = set(re.findall(r'^\| (UJ[89]-[0-9-]+) \| \d/5 FAIL', st, re.M))
# Decyduje biezacy odbior klatki (BR.odbior: wiersz SC7_ZAMKNIECIE A/PWN/PASS, plik, pelny SHA-256), jak w 5c52872.
# Stary wiersz FAIL w STATUS sek. D (zastapiona wersja) sam nie blokuje; blokuje brak waznego odbioru albo odbior
# oparty wylacznie o STATUS (bez SC7_ZAMKNIECIE) przy wierszu FAIL.
sys.path.insert(0, 'media/E01_wspolne')
import bramka_klatek as BR
print('[klatki] ID | START | KONIEC | klip')
brak = []
for c in spec['clips']:
    for cz in c['id'].split('/'):
        if cz in BR.BLOKADY_TWARDE:
            msg = f"{c['id']}: blokada twarda bramki ({BR.BLOKADY_TWARDE[cz]})"
            (uwagi if TRYB == 'dry' else bledy).append(msg)
    for rola in ('START', 'KONIEC'):
        k = c[rola]
        if k['plik']:
            ok, w = BR.odbior(c['id'], rola.lower())
            if not ok:
                bledy.append(f"{c['id']} {rola}: brak waznego odbioru ({w})" + (' + FAIL w STATUS' if c['id'] in fail else ''))
            else:
                if os.path.basename(w['plik']) != os.path.basename(k['plik']):
                    bledy.append(f"{c['id']} {rola}: plik spec != plik odbioru ({os.path.basename(w['plik'])})")
                if c['id'] in fail and not w.get('zamkniecie'):
                    bledy.append(f"{c['id']} {rola}: klatka z FAIL jako wejscie")
            if not os.path.isfile(os.path.join(KAT, k['plik'])):
                bledy.append(f"{c['id']} {rola}: brak pliku {k['plik']}")
    plik = plik_klipu(c['id'])
    jest = os.path.isfile(plik)
    if not jest:
        brak.append(plik)
    print(f"  {c['id']:10s}| {c['START']['status']:9s}| {c['KONIEC']['status']:11s}| {'JEST' if jest else 'OCZEKUJE'} {plik}")
for u in uwagi:
    print('[uwaga]', u)
if bledy:
    print('BLEDY:'); [print(' -', b) for b in bledy]
    sys.exit(1)
if TRYB == 'dry':
    print(f'DRY-RUN OK: os, spec i audio zgodne; klipow brak: {len(brak)} z {len(spec["clips"])} (OCZEKUJE)')
    sys.exit(0)
# ---- tryb pelny ----
if brak:
    sys.exit(f'brak {len(brak)} klipow - montaz niemozliwy (uzyj --dry-run)')
wej, filt = [], ''
for n, (c, u) in enumerate(zip(spec['clips'], uj)):
    wej += ['-i', plik_klipu(c['id'])]
    filt += (f"[{n}:v]fps={FPS},trim=start_frame={u['in_klatka']}:end_frame={u['out_klatka']},setpts=PTS-STARTPTS,"
             f"scale=854:480,setsar=1,format=yuv420p[v{n}];")
N = len(uj)
filt += ''.join(f'[v{n}]' for n in range(N)) + f'concat=n={N}:v=1:a=0[v]'
SC = E['SC']
bez = os.path.join(KAT, 'montaz', f'E01_SCENA{SC}_v1_bez_napisu.mp4')
fin = os.path.join(KAT, 'montaz', f'E01_SCENA{SC}_v1.mp4')
r = run(['ffmpeg', '-v', 'error', '-y', *wej, '-i', E['MIX'], '-filter_complex', filt, '-map', '[v]', '-map', f'{N}:a',
         '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
         '-t', f'{d_audio:.4f}', '-movflags', '+faststart', bez])
if r.returncode:
    sys.exit(r.stderr)
r = run(['bash', 'narzedzia/napis_czasu.sh', bez, fin, E['NAPIS'], E['NAPIS_OD'], E['NAPIS_DO']])
if r.returncode:
    sys.exit(r.stderr)
dv = float(run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=duration', '-of', 'csv=p=0',
                fin]).stdout)
_, tp = ebur(fin)
mb = os.path.getsize(fin) / 1024 / 1024
print(f'[wynik] {fin}: obraz {dv:.3f} s (audio {d_audio:.3f} s), TP {tp:.1f} dBTP, {mb:.1f} MB')
zle = []
if abs(dv - d_audio) > FR:
    zle.append('dlugosc obrazu != audio')
if tp > TP_MAX:
    zle.append(f'TP {tp} > {TP_MAX}')
if mb >= MB_MAX:
    zle.append(f'plik {mb:.1f} MB >= 90 MB - podziel: narzedzia/kontrola_rozmiaru.sh --podziel {fin}')
if zle:
    sys.exit('BLEDY: ' + '; '.join(zle))
print('OK')
PY
