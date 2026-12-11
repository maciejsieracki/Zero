#!/usr/bin/env bash
# zloz_sc9_v5b.sh [--dry-run]  -  montaz OBRAZU sceny 9, wersja v5b (0 USD, lokalny ffmpeg; v3 nietkniete). Status wyniku: NIEZATWIERDZONY (ECHO-314).
# v5b = v4 + (a) UJ13-07: zdjecie z wnuczkami (klip lokalny, 97 kl.), (b) UJ13-04B po retuszu spinki i miekkie krawedzie tekstu wydruku (wydruk_sc9_konfig_v5.json), UJ13-05 bez zmian (P19 platne, niewykonane).
# Zmiany wobec v3 (odziedziczone z v4): (1) UJ13-02 = ekran laptopa wariant A v2 (naglowek TE01 jest warstwa w klipie; stary pas drawbox/drawtext usuniety);
#   (2) nakladki "Aga" i T-8 wlaczane na pol-otwartym przedziale klatek (v3: klatka 31,000 s miala jeszcze "Aga" na twarzy; TE01 bila tez w klatce 8,000 s);
#   (3) UJ13-04 (6 s, napisy TE02/TE03 nalozone) zastapione trzema ujeciami wydruku z config. wydruk_sc9_konfig_v5.json: W1 plan ogolny, W2 nazwisko, W3 przypis
#       (warstwa tekstu PL/EN z wydruk_sc9_warstwy.py, ECHO-339); kazde 2,5 s, ciecia, bez ruchu kamery => scena 58,5 s (+1,5 s).
# Uzycie: [JEZYK=pl|en] [WYNIK=...] bash media/E01_sc9/montaz/zloz_sc9_v5b.sh [--dry-run]
#   JEZYK=en wymaga klipu media/E01_sc9/wideo/UJ13-02_ekran_A_lokalny_v2_en.mp4 (ekran_UJ13-02_zloz.py --wariant A --jezyk en --jasnosc 1.30) i wydruk_v5/*_en.mp4 (wydruk_sc9_warstwy.py --jezyk en).
# Wynik: obraz bez dzwieku (tmp); dzwiek i finalny plik: python3 -I media/E01_sc9/montaz/zloz_dzwiek_sc9_v5b.py
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
TRYB=pelny
[ "${1:-}" = "--dry-run" ] && TRYB=dry
export TRYB
python3 -I - <<'PY'
import json, os, sys, hashlib, subprocess
E = os.environ
KAT = 'media/E01_sc9'; MON = KAT + '/montaz'; NAK = MON + '/naklad_sc9'; WYD = MON + '/wydruk_v5'
FPS, W, H, MB_MAX = 24, 854, 480, 90
J = E.get('JEZYK', 'pl')
WYNIK = E.get('WYNIK') or MON + '/E01_SCENA09_v5b_bez_dzwieku_tmp.mp4'
FONTB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
bledy = []
run = lambda c: subprocess.run(c, capture_output=True, text=True)
def ffdur(p): return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).stdout)
spec = json.load(open(KAT + '/spec_sc9_flash480.json', encoding='utf-8'))
MAP = json.load(open(MON + '/mapowanie_klipow_sc9_v5b.json', encoding='utf-8'))['mapowanie']
if J != 'pl': MAP['UJ13-02'] = f'UJ13-02_ekran_A_lokalny_v2_{J}.mp4'
cfg = json.load(open(MON + '/wydruk_sc9_konfig_v5.json', encoding='utf-8'))
POPR = {'UJ13-09': {'hold_start': 6, 'cut_end': 6}, 'UJ13-06': {'hold_end': 14, 'cut_end': 14}}   # jak v3
# 1) os: UJ13-04 -> W1..W3 (dlugosci z konfiguracji; kazde >= 2,5 s)
uj = []
for c in spec['clips']:
    if c['id'] == 'UJ13-04':
        for w in cfg['ujecia']:
            if w['dlugosc_s'] < 2.5: bledy.append(f"{w['id']}: dlugosc {w['dlugosc_s']} s < 2,5 s")
            uj.append(dict(id=w['id'], plik=f"{WYD}/{w['id']}_{J}.mp4", in_k=0, n=round(w['dlugosc_s'] * FPS)))
        continue
    mk = c['montaz_karta']
    p = os.path.join(KAT, 'wideo', MAP.get(c['id'], c['id'] + '.mp4'))
    uj.append(dict(id=c['id'], plik=p, in_k=round(mk['in_s'] * FPS), n=round((mk['out_s'] - mk['in_s']) * FPS)))
t = 0
for u in uj: u['start_k'] = t; t += u['n']
N_KL = t; D = N_KL / FPS
print(f'[os v5b] ujec {len(uj)}; obraz {N_KL} kl. = {D:.3f} s (v3: 57,000 s)')
for u in uj:
    p = u['plik']
    if not os.path.isfile(p): bledy.append(f"{u['id']}: brak pliku {p}"); continue
    mp = p[:-4] + '.meta.json'
    if os.path.isfile(mp) and os.path.basename(p) in MAP.values():
        m = json.load(open(mp)); h = m.get('wynik_sha256') or m.get('klip_wyjscie_sha256')
        if h and hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: bledy.append(f"{u['id']}: SHA {p} != meta")
    if ffdur(p) * FPS < u['in_k'] + u['n'] - 0.5: bledy.append(f"{u['id']}: klip {p} krotszy niz in+dlugosc")
    print(f"  {u['id']:15s} {os.path.basename(p):38s} {u['n']} kl. ({u['n']/FPS:.2f} s), od {u['start_k']/FPS:.3f} s")
if bledy:
    print('BLEDY:'); [print(' -', b) for b in bledy]; sys.exit(1)
if E['TRYB'] == 'dry': print('DRY-RUN OK'); sys.exit(0)
# 2) nakladki: tylko T-8 i "Aga" (TE01/TE02/TE03 sa warstwami w klipach)
open(NAK + '/T8.txt', 'w', encoding='utf-8').write('T−8')
open(NAK + '/TE04.txt', 'w', encoding='utf-8').write('Aga')
sc = {u['id']: u['start_k'] / FPS for u in uj}
filt = ''
for n, u in enumerate(uj):
    ch = f"[{n}:v]fps={FPS},trim=start_frame={u['in_k']}:end_frame={u['in_k'] + u['n'] - POPR.get(u['id'], {}).get('cut_end', 0)},setpts=PTS-STARTPTS"
    if u['id'] in POPR and 'hold_start' in POPR[u['id']]: ch += f",tpad=start_mode=clone:start_duration={POPR[u['id']]['hold_start'] / FPS:.4f}"
    if u['id'] in POPR and 'hold_end' in POPR[u['id']]: ch += f",tpad=stop_mode=clone:stop_duration={POPR[u['id']]['hold_end'] / FPS:.4f}"
    filt += ch + f",scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p[v{n}];"
NU = len(uj)
filt += ''.join(f'[v{n}]' for n in range(NU)) + f'concat=n={NU}:v=1:a=0[c];'
def fade(a, b, k=0.3):
    return f"if(lt(t,{a}),0,if(lt(t,{a+k}),(t-{a})/{k},if(lt(t,{b-k}),1,if(lt(t,{b}),({b}-t)/{k},0))))"
filt += (f"[c]drawtext=fontfile={FONTB}:textfile={NAK}/T8.txt:fontsize=46:fontcolor=0xF2F2F2:borderw=2:bordercolor=black@0.7:x=0.05*w:y=h-0.06*h-th:alpha='{fade(0.2, 3.5)}'[t0];")
a4 = sc['UJ13-07']; b4 = a4 + 4
# pol-otwarty przedzial klatek: od klatki a4 do klatki b4-1 wlacznie (klatka o t=b4 nalezy juz do UJ13-08)
filt += (f"[t0]drawtext=fontfile={FONTB}:textfile={NAK}/TE04.txt:fontsize=26:fontcolor=0xF2F2F2:x=431-text_w/2:y=252-text_h/2:enable='between(t,{a4-0.01:.3f},{b4-0.03:.3f})'[v]")
open(NAK + '/filtr_sc9_v5b.txt', 'w').write(filt)
wej = []
for u in uj: wej += ['-i', u['plik']]
if os.path.exists(WYNIK): sys.exit(f'{WYNIK} istnieje (nie nadpisuje); podaj inna nazwe w WYNIK=')
r = run(['ffmpeg', '-v', 'error', '-n', *wej, '-filter_complex_script', NAK + '/filtr_sc9_v5b.txt', '-map', '[v]', '-an',
         '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-t', f'{D:.4f}', '-movflags', '+faststart', WYNIK])
if r.returncode: sys.exit(r.stderr)
dv = float(run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=duration', '-of', 'csv=p=0', WYNIK]).stdout)
print(f'[wynik] {WYNIK}: obraz {dv:.3f} s ({round(dv*FPS)} kl.), {os.path.getsize(WYNIK)/1048576:.1f} MB'); print('OK')
PY
