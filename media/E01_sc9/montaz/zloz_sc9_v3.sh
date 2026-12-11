#!/usr/bin/env bash
# zloz_sc9_v3.sh [--dry-run] (v3: UJ13-06_r2 ucieta po 2,4 s + stopklatka 0,6 s, dlugosc 3,0 s bez zmian)
# zloz_sc9.sh [--dry-run]  -  montaz SCENY 9 (Oslo, UJ13-01..12; wariant A: Flash 480p, klipy bez audio). Koszt 0 (lokalny ffmpeg).
# Status wyniku: NIEZATWIERDZONY (ECHO-314), wymaga Evaluatora i FC.
#
# MAPOWANIE (jak zloz_sc7.sh):  MAPOWANIE=<plik.json> bash zloz_sc9.sh   (domyslnie montaz/mapowanie_klipow_sc9_v1.json)
#   {"mapowanie": {"UJ13-06": "UJ13-06_r2.mp4"}}  -> ID -> plik w media/E01_sc9/wideo/. Brak pliku = blad.
#   Wersja v1 nie ma wpisow: UJ13-06 = ORYGINAL (FAIL: zdublowany telefon), zastepczo do czasu UJ13-06_r2.
#   Przebudowa po regeneracji (jedna komenda):
#     MAPOWANIE=media/E01_sc9/montaz/mapowanie_klipow_sc9_r2.json WYNIK=media/E01_sc9/montaz/E01_SCENA09_v2_z_dzwiekiem.mp4 \
#       bash media/E01_sc9/montaz/zloz_sc9.sh
#   (plik mapowania r2 utworz kopiujac v1 i dopisujac "UJ13-06": "UJ13-06_r2.mp4"; WYNIK = nowa nazwa, nigdy nie nadpisuje.)
# Wejscia:  spec  media/E01_sc9/spec_sc9_flash480.json (in/out, nakladki TE01-TE04), audio media/audio_scen/E01/E01_SCENA09_dialog_v1.flac
#           (57,000 s; CISZA CYFROWA, 0 kwestii: scenariusz sc. 9 nie ma mowy; tla, foley, muzyki BRAK - patrz raport).
# Poprawki lokalne (0 USD): UJ13-09 = stopklatka startu 0,25 s + obciecie ogona 0,25 s (ladowanie telefonu 4,25 -> 4,5 s wg karty;
#           dlugosc bez zmian 7,0 s); nakladki TE01-TE04 i napis "T-8" w montazu (litery nie sa w klipach).
# --dry-run: kontrola spec/audio/klipow/mapowania bez renderu. Kod 0 = OK.
set -euo pipefail
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
TRYB=pelny
[ "${1:-}" = "--dry-run" ] && TRYB=dry
export TRYB
python3 -I - <<'PY'
import json, os, re, subprocess, sys, hashlib
from PIL import Image, ImageDraw, ImageFont
E = os.environ
KAT = 'media/E01_sc9'; MON = KAT + '/montaz'; NAK = MON + '/naklad_sc9'
FPS, W, H, TP_MAX, MB_MAX = 24, 854, 480, -1.0, 90
SPEC = KAT + '/spec_sc9_flash480.json'
AUDIO = 'media/audio_scen/E01/E01_SCENA09_dialog_v1.flac'
MAPF = E.get('MAPOWANIE') or MON + '/mapowanie_klipow_sc9_v1.json'
WYNIK = E.get('WYNIK') or MON + '/E01_SCENA09_v3_z_dzwiekiem.mp4'
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FONTB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
bledy = []
run = lambda c: subprocess.run(c, capture_output=True, text=True)
def ffdur(p): return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).stdout)
def ebur(p):
    r = run(['ffmpeg', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.inf]+) dBFS', r)[-1])
spec = json.load(open(SPEC, encoding='utf-8'))
MAP = json.load(open(MAPF, encoding='utf-8')).get('mapowanie', {}) if os.path.isfile(MAPF) else {}
print(f'[mapowanie] {MAPF}: {MAP or "brak wpisow (oryginaly)"}')
# poprawki lokalne: stopklatka startu (klatki) i obciecie ogona (klatki) przy zachowaniu dlugosci
POPR = {'UJ13-09': {'hold_start': 6, 'cut_end': 6}, 'UJ13-06': {'hold_end': 14, 'cut_end': 14}}
# 1) os z karty: in/out w klatkach, start w scenie
t, ujecia = 0, []
for c in spec['clips']:
    mk = c['montaz_karta']; n = round((mk['out_s'] - mk['in_s']) * FPS)
    ujecia.append(dict(id=c['id'], in_k=round(mk['in_s'] * FPS), n=n, start_k=t, gen_s=c['duration_s'], nak=c['nakladki_montaz']))
    if abs(mk['start_w_scenie_s'] * FPS - t) > 0.5: bledy.append(f"{c['id']}: start w scenie != suma poprzednich")
    t += n
N_KL = t; D_OBR = N_KL / FPS
d_audio = ffdur(AUDIO)
print(f'[os] ujec {len(ujecia)}; obraz {N_KL} kl. = {D_OBR:.3f} s; audio {d_audio:.3f} s')
if abs(D_OBR - d_audio) > 1 / FPS: bledy.append('obraz != audio (> 1 klatka)')
# 2) pliki klipow (mapowanie, SHA wg .meta.json jesli jest) + dlugosc
pliki = []
for u in ujecia:
    p = os.path.join(KAT, 'wideo', MAP.get(u['id'], u['id'] + '.mp4'))
    if not os.path.isfile(p): bledy.append(f"{u['id']}: brak pliku {p}"); pliki.append(p); continue
    mp = p[:-4] + '.meta.json'
    if u['id'] in MAP and os.path.isfile(mp) and hashlib.sha256(open(p, 'rb').read()).hexdigest() != json.load(open(mp))['wynik_sha256']:
        bledy.append(f"{u['id']}: SHA {p} != meta")
    if os.path.isfile(p) and ffdur(p) * FPS < u['in_k'] + u['n'] - 0.5: bledy.append(f"{u['id']}: klip {p} krotszy niz in+dlugosc")
    pliki.append(p)
    print(f"  {u['id']:8s} {os.path.basename(p):22s} in {u['in_k']} kl., {u['n']} kl. ({u['n']/FPS:.2f} s), scena od {u['start_k']/FPS:.2f} s")
if bledy:
    print('BLEDY:'); [print(' -', b) for b in bledy]; sys.exit(1)
if E['TRYB'] == 'dry': print('DRY-RUN OK'); sys.exit(0)
# 3) nakladki: tekst na pustych polach (tylko w montazu; klipy nie maja liter)
os.makedirs(NAK, exist_ok=True)
TE01 = 'TAJEMNICZA CHOROBA MĘŻCZYZN --\nTRZECI PRZYPADEK W BERLINIE.'
open(NAK + '/TE01.txt', 'w', encoding='utf-8').write(TE01)
open(NAK + '/TE04.txt', 'w', encoding='utf-8').write('Aga')
open(NAK + '/T8.txt', 'w', encoding='utf-8').write('T\u22128')
def png(nazwa, tekst, rozmiar, srodek, kat, kolor, font=FONT):
    f = ImageFont.truetype(font, rozmiar)
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((W / 2 - d.textlength(tekst, font=f) / 2, H / 2 - rozmiar / 2), tekst, font=f, fill=kolor)
    L = L.rotate(-kat, center=(W / 2, H / 2), resample=Image.BICUBIC)
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.paste(L, (int(srodek[0] - W / 2), int(srodek[1] - H / 2)))
    p = f'{NAK}/{nazwa}.png'; out.save(p); return p
TE02 = png('TE02', 'prof. Marek Dąbrowski', 15, (505, 205), 17, (40, 40, 45, 235))
TE03 = png('TE03', 'V. Strand (dane własne, niepublikowane).', 12, (372, 378), 20, (40, 40, 45, 235))
sc = {u['id']: u['start_k'] / FPS for u in ujecia}
filt = ''
for n, u in enumerate(ujecia):
    ch = f"[{n}:v]fps={FPS},trim=start_frame={u['in_k']}:end_frame={u['in_k'] + u['n'] - POPR.get(u['id'], {}).get('cut_end', 0)},setpts=PTS-STARTPTS"
    if u['id'] in POPR and 'hold_start' in POPR[u['id']]: ch += f",tpad=start_mode=clone:start_duration={POPR[u['id']]['hold_start'] / FPS:.4f}"
    if u['id'] in POPR and 'hold_end' in POPR[u['id']]: ch += f",tpad=stop_mode=clone:stop_duration={POPR[u['id']]['hold_end'] / FPS:.4f}"
    filt += ch + f",scale={W}:{H},setsar=1,format=yuv420p[v{n}];"
NU = len(ujecia)
filt += ''.join(f'[v{n}]' for n in range(NU)) + f'concat=n={NU}:v=1:a=0[c];'
a1, b1 = sc['UJ13-02'], sc['UJ13-02'] + 4
a4, b4 = sc['UJ13-07'], sc['UJ13-07'] + 4
a2, a3, b3 = sc['UJ13-04'], sc['UJ13-04'] + 3, sc['UJ13-04'] + 6
def fade(a, b, k=0.3):
    return f"if(lt(t,{a}),0,if(lt(t,{a+k}),(t-{a})/{k},if(lt(t,{b-k}),1,if(lt(t,{b}),({b}-t)/{k},0))))"
# napis czasu T-8: 0,2-3,5 s, pogrubiony 46 px z obrysem (jak sc. 8 v2), dol-lewo
filt += (f"[c]drawtext=fontfile={FONTB}:textfile={NAK}/T8.txt:fontsize=46:fontcolor=0xF2F2F2:borderw=2:bordercolor=black@0.7:x=0.05*w:y=h-0.06*h-th:alpha='{fade(0.2, 3.5)}'[t0];")
# TE01: pas naglowka portalu (w UJ13-02) zakryty pasem w kolorze paska, tekst ciemny, 2 wiersze
filt += (f"[t0]drawbox=x=160:y=118:w=545:h=54:color=0xBDBBB2@1:t=fill:enable='between(t,{a1},{b1})',"
         f"drawtext=fontfile={FONTB}:textfile={NAK}/TE01.txt:fontsize=19:line_spacing=4:fontcolor=0x23252B:x=433-text_w/2:y=145-text_h/2:enable='between(t,{a1},{b1})'[t1];")
# TE04 'Aga' na pusty pasek pod zdjeciem kontaktu (UJ13-07)
filt += (f"[t1]drawtext=fontfile={FONTB}:textfile={NAK}/TE04.txt:fontsize=26:fontcolor=0xF2F2F2:x=431-text_w/2:y=252-text_h/2:enable='between(t,{a4},{b4})'[t2];")
filt += (f"[t2][{NU}:v]overlay=0:0:enable='between(t,{a2},{a3})'[t3];[t3][{NU+1}:v]overlay=0:0:enable='between(t,{a3},{b3})'[v]")
open(NAK + '/filtr_sc9.txt', 'w').write(filt)
wej = []
for p in pliki: wej += ['-i', p]
wej += ['-loop', '1', '-i', TE02, '-loop', '1', '-i', TE03, '-i', AUDIO]
os.makedirs(os.path.dirname(WYNIK), exist_ok=True)
if os.path.exists(WYNIK): sys.exit(f'{WYNIK} istnieje (nie nadpisuje); podaj inna nazwe w WYNIK=')
r = run(['ffmpeg', '-v', 'error', '-n', *wej, '-filter_complex_script', NAK + '/filtr_sc9.txt', '-map', '[v]', '-map', f'{NU+2}:a',
         '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
         '-t', f'{D_OBR:.4f}', '-movflags', '+faststart', WYNIK])
if r.returncode: sys.exit(r.stderr)
dv = float(run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=duration', '-of', 'csv=p=0', WYNIK]).stdout)
da = float(run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=duration', '-of', 'csv=p=0', WYNIK]).stdout)
mb = os.path.getsize(WYNIK) / 1048576
print(f'[wynik] {WYNIK}: obraz {dv:.3f} s, audio {da:.3f} s, {mb:.1f} MB')
if abs(dv - da) > 1 / FPS or mb >= MB_MAX: sys.exit('BLEDY: obraz != audio lub plik >= 90 MB')
print('OK')
PY
