#!/usr/bin/env python3
"""Montaz sceny 8 v5 jako JEDEN film z dzwiekiem (0 USD, lokalny ffmpeg, bez API, bez nowych generacji): jak v3 (klipy Seedance, UJ9-05 klip lokalny v2,
UJ9-07_r2, UJ9-10_r3, napis "T-9"), ale wg osi v7 (E01_SCENA08_os_v7.json) + miks v7 (zloz_dzwiek_sc8_v7.py), oraz:
(1) UJ9-10 (linia 006): fragmenty, w ktorych usta Marty nie pasuja do mowy, zaslaniaja wstawki reakcji Tomka z NIEUZYTEGO ogona klipu UJ9-11-12
    (klatki 126-167; usta zamkniete, ten sam klip co w kadrze 007); wstawki: tabela WSTAWKI nizej (numery klatek wzgledem poczatku ujecia UJ9-10);
(2) rytm: skrocenia w UJ9-05/UJ9-06 w osi v7. Nie nadpisuje v3: wyjscie _v5_z_dzwiekiem (+ _podglad). Zapisuje mape klatek (zrodlo kazdej klatki).
v5 (jedyna zmiana wzgledem v4, wg EVAL v4): w UJ9-06 (zbliżenie Marty, seria 05-06-07) wstawka planu ogolnego sali z UJ9-03 (klatki 138-168, Marta stoi
przy telefonie na pustym stanowisku; to samo miejsce, swiatlo i obsada co UJ9-06; wstawka ZASTEPUJE klatki zrodla UJ9-06 138-168, wiec dlugosc ujecia, os i audio v7 bez zmian;
kwestia 003 konczy sie w 28,16 s, wstawka 29,25-30,5 s - bez kwestii). Audio = miks v7 jak w v4.
Uzycie: python3 -I media/E01_sc8/montaz/zloz_sc8_v4_dzwiek.py [--dry-run]"""
import hashlib, json, os, subprocess, sys
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
os.chdir(ROOT)
KAT = 'media/E01_sc8'
OS = 'media/audio_scen/E01/E01_SCENA08_os_v7.json'
MIX = 'media/audio_scen/E01/E01_SCENA08_audio_v7.flac'
MAP = {'UJ9-05': 'UJ9-05_lokalny_v2.mp4', 'UJ9-07': 'UJ9-07_r2.mp4', 'UJ9-10': 'UJ9-10_r3.mp4'}
SHA_R3 = '32b477abe2781a83'   # UJ9-10_r3 (RAPORT_PACZKA_PLATNA_R3, SHA-256, poczatek)
SHA_R2 = '440dd1cc543db8fa'   # EVAL_UJ9-07_R2 (SHA-256, poczatek)
FPS = 24
W6 = (138, 168)       # klatki zrodla UJ9-06 zastapione wstawka (film 29,25-30,5 s)
W6_SRC = (138, 168)   # klatki zrodla UJ9-03 (plan ogolny sali)
DRY = '--dry-run' in sys.argv
FIN = f'{KAT}/montaz/E01_SCENA08_v5_z_dzwiekiem.mp4'
PODGLAD = f'{KAT}/montaz/E01_SCENA08_v5_z_dzwiekiem_podglad.mp4'
PODGLAD_ADAM = 'media/E01_ADAM_do_testow/E01_SCENA08_ADAM_podglad_v5.mp4'
MAPA = f'{KAT}/montaz/mapa_klatek_sc8_v5.json'
CUT_SRC = 'UJ9-11-12'
# UJ9-10: [od, do) w klatkach wzgledem poczatku ujecia (klatka 0 = klatka 17 klipu r3 = 49,0 s w v3); M = Marta, inaczej wstawka reakcji Tomka:
# lista kawalkow (klatki zrodla klipu UJ9-11-12: [a, b) w przod, albo ('r', a, b) = ten zakres od tylu). Razem musi dac dlugosc wstawki.
WSTAWKI = {(16, 38): [(126, 148)],                    # 22 kl. (mowa od 0,69 s, usta Marty otwieraja sie w 1,75 s)
           (76, 102): [(148, 168), ('r', 161, 167)],  # 26 kl. (20 w przod + 6 od tylu)
           (119, 130): [('r', 128, 139)]}             # 11 kl. (koniec "kontaktu", usta zamkniete od 4,95 s)
run = lambda c: subprocess.run(c, capture_output=True, text=True)
dur = lambda p: float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).stdout)
os_ = json.load(open(OS, encoding='utf-8')); uj = os_['ujecia']
bl = []
def klip(cid):
    if cid in MAP:
        p = f'{KAT}/wideo/{MAP[cid]}'
        h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        if cid == 'UJ9-07':
            if not h.startswith(SHA_R2): bl.append('UJ9-07_r2: SHA != EVAL')
        elif cid == 'UJ9-10':
            if not h.startswith(SHA_R3): bl.append('UJ9-10_r3: SHA != raport')
        elif h != json.load(open(p[:-4] + '.meta.json', encoding='utf-8'))['wynik_sha256']:
            bl.append(f'{cid}: SHA klipu lokalnego != meta')
        return p
    return f"{KAT}/wideo/{cid.replace('/', '-')}.mp4"
# kawalki: (plik, a, b, odwrotnie, rodzaj, opis)
kaw = []
for u in uj:
    p = klip(u['ujecie'])
    if not os.path.isfile(p):
        bl.append(f'brak {p}'); continue
    nk = round(dur(p) * FPS)
    if u['out_klatka'] > nk + 1:
        bl.append(f"{u['ujecie']}: out {u['out_klatka']} > klatek klipu {nk}")
    if u['ujecie'] == 'UJ9-06':
        pw = f'{KAT}/wideo/UJ9-03.mp4'
        if u['in_klatka'] > W6[0] or u['out_klatka'] < W6[1] or round(dur(pw) * FPS) < W6_SRC[1]: bl.append('UJ9-06: wstawka poza zakresem')
        kaw.append((p, u['in_klatka'], W6[0], False, 'ujecie', 'UJ9-06'))
        kaw.append((pw, W6_SRC[0], W6_SRC[1], False, 'wstawka_ogolny', f'sala UJ9-03 {W6_SRC[0]}-{W6_SRC[1]}'))
        kaw.append((p, W6[1], u['out_klatka'], False, 'ujecie', 'UJ9-06'))
        if W6[1] - W6[0] != W6_SRC[1] - W6_SRC[0]: bl.append('UJ9-06: dlugosc wstawki != zastepowanemu zakresowi')
        continue
    if u['ujecie'] != 'UJ9-10':
        kaw.append((p, u['in_klatka'], u['out_klatka'], False, 'ujecie', u['ujecie'])); continue
    n10 = u['out_klatka'] - u['in_klatka']; r0 = 0; seq = sorted(WSTAWKI)
    pc = f'{KAT}/wideo/{CUT_SRC}.mp4'; ncs = round(dur(pc) * FPS)
    for (w0, w1) in seq + [(n10, n10)]:
        if w0 > r0: kaw.append((p, u['in_klatka'] + r0, u['in_klatka'] + w0, False, 'Marta', 'UJ9-10'))
        if w1 > w0:
            tot = 0
            for kz in WSTAWKI[(w0, w1)]:
                rev = kz[0] == 'r'; a, b = (kz[1], kz[2]) if rev else kz
                if b > ncs: bl.append(f'wstawka {a}-{b} poza klipem {CUT_SRC} ({ncs} kl.)')
                kaw.append((pc, a, b, rev, 'wstawka', f'Tomek {CUT_SRC} {a}-{b}' + (' od tylu' if rev else ''))); tot += b - a
            if tot != w1 - w0: bl.append(f'wstawka {w0}-{w1}: {tot} kl. zrodla != {w1 - w0}')
        r0 = w1
wej, filt, N = [], '', len(kaw)
for n, (p, a, b, rev, rodz, opis) in enumerate(kaw):
    wej += ['-i', p]
    filt += (f"[{n}:v]fps={FPS},trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,{'reverse,setpts=PTS-STARTPTS,' if rev else ''}"
             f"scale=854:480,setsar=1,format=yuv420p[v{n}];")
filt += ''.join(f'[v{n}]' for n in range(N)) + f'concat=n={N}:v=1:a=0[v]'
k = sum(b - a for (_, a, b, *_r) in kaw); d_obraz = k / FPS; d_audio = dur(MIX)
print(f'[os] kawalkow {N}, klatek {k} = {d_obraz:.4f} s; audio {d_audio:.4f} s')
if abs(d_obraz - d_audio) > 1 / FPS: bl.append('obraz != audio (> 1 klatka)')
if sum(u['out_klatka'] - u['in_klatka'] for u in uj) != k: bl.append('suma klatek kawalkow != suma osi')
if bl: sys.exit('BLEDY: ' + '; '.join(bl))
t = 0; mapa = []
for (p, a, b, rev, rodz, opis) in kaw:
    mapa.append(dict(od_kl=t, do_kl=t + b - a, od_s=round(t / FPS, 4), do_s=round((t + b - a) / FPS, 4), rodzaj=rodz, opis=opis, plik=os.path.basename(p),
                     klatki_zrodla=[a, b], odwrotnie=rev)); t += b - a
json.dump(dict(opis='mapa zrodel klatek filmu v5 (24 kl./s)', kawalki=mapa), open(MAPA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if DRY:
    print('DRY-RUN OK'); sys.exit(0)
for p in (FIN, PODGLAD, PODGLAD_ADAM):
    if os.path.exists(p): sys.exit(f'{p} istnieje - nie nadpisuje (nowy numer _vN)')
bez = FIN.replace('.mp4', '_tmp.mp4')
r = run(['ffmpeg', '-v', 'error', '-y', *wej, '-i', MIX, '-filter_complex', filt, '-map', '[v]', '-map', f'{N}:a',
         '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
         '-t', f'{d_audio:.4f}', '-movflags', '+faststart', bez])
if r.returncode: sys.exit(r.stderr)
A_, B_ = 0.2, 3.5   # napis w obrebie UJ9-01 (0-3,708 s), nie przecina ciecia
al = f"if(lt(t,{A_}),0,if(lt(t,{A_}+0.4),(t-{A_})/0.4,if(lt(t,{B_}-0.4),1,if(lt(t,{B_}),({B_}-t)/0.4,0))))"
r = run(['ffmpeg', '-v', 'error', '-y', '-i', bez, '-vf',
         "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='T−9':fontsize=46:fontcolor=0xFFFFFF:"
         "borderw=3:bordercolor=black@0.75:shadowcolor=black@0.6:shadowx=2:shadowy=2:x=0.05*w:y=h-0.06*h-th:alpha='" + al + "'",
         '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', FIN])
if r.returncode: sys.exit(r.stderr)
os.remove(bez)
r = run(['ffmpeg', '-v', 'error', '-y', '-i', FIN, '-c:v', 'libx264', '-crf', '24', '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k',
         '-movflags', '+faststart', PODGLAD])
if r.returncode: sys.exit(r.stderr)
import shutil; shutil.copyfile(PODGLAD, PODGLAD_ADAM)
for p in (FIN, PODGLAD, PODGLAD_ADAM):
    print('OK', p, f'{os.path.getsize(p)/1048576:.1f} MB', f'{dur(p):.3f} s')
