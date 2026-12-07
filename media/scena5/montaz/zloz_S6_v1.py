#!/usr/bin/env python3
"""ETAP 2 (ZERO-E01-S6-WIDEO-007): montaz sceny 6 v1 z 14 klipow media/scena5/wideo/UJ7-xx_v1.mp4.
Os sceny jak w S6_audio_podglad_v2 (73,7 s, wycinki i starty ujec bez zmian). Dzwiek = ten sam miks co podglad v2 (tlo, kwestie,
efekty; funkcje z zloz_audio_S6_podglad.py) z poprawkami synchronizacji wg POMIARU ust w obrazie (pomiar_ust_S6.py):
 1) przesuniecie wycinka obrazu w klipie o D (dzwiek kwestii stoi; czas sceny bez zmian) - UJ7-03, -05, -07, -09/10;
 2) przesuniecie czesci kwestii po pauzie wewnatrz kwestii (tylko w ciszy, w obrebie tego samego ujecia; inne kwestie stoja);
 3) efekty przypiete do zdarzen widocznych w wygenerowanych klipach (rozswietlenie ekranu UJ7-04 zmierzone jasnoscia,
    sluchawki na blat UJ7-03, telefon na blat UJ7-14 - z klatek 8 kl/s); pozostale efekty jak w podgladzie v2.
Wynik: media/scena5/montaz/SCENA6_v1_bez_muzyki.mp4, S6_os_v1.json. Muzyka: miks_muzyka_pod_scene.py (50/30/50).
Uruchamiac z katalogu repozytorium: python3 media/scena5/montaz/zloz_S6_v1.py"""
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, 'media/scena5/montaz'); sys.path.insert(0, 'narzedzia')
import zloz_audio_S6_podglad as A
FPS = 24
WD = 'media/scena5/wideo/'
OUTV = 'media/scena5/montaz/SCENA6_v1_bez_muzyki.mp4'
OUTJ = 'media/scena5/montaz/S6_os_v1.json'
TMP = A.TMP
# przesuniecie wycinka obrazu D [s] (dodatnie = bierzemy obraz pozniejszy w klipie; usta w klipie sa pozniej niz dzwiek)
D = {'UJ7-03': -8 / FPS, 'UJ7-05': 23 / FPS, 'UJ7-07': 20 / FPS, 'UJ7-09/10': 9 / FPS}
# ciecie UJ7-08 -> UJ7-09/10 wczesniej o 0,8 s (S 41,0 zamiast 41,8): w UJ7-08 od K 7,21 generator dal otwarte usta i
# wytrzeszcz (westchnienie) - usta poza oknem i gest przesadny; obraz UJ7-09/10 zaczyna sie 0,8 s wczesniej w klipie
# (nieruchoma twarz, usta zamkniete). Dzwiek bez zmian (koncowka "tate" 41,0-41,18 pod duzym zblizeniem, usta zamkniete).
CIECIE = {'UJ7-09/10': -0.8}
PLIK = {u: WD + u.replace('/', '-') + '_v1.mp4' for u, *_ in A.CLIPS}
# czesci kwestii: id -> [(od czasu pliku [s, po wycieciu], przesuniecie [s])]; pierwsza czesc od 0
CZESCI = {'E01-S05-002': [(0.0, 0.0), (1.28, -0.347)],
          'E01-S05-003': [(0.0, 0.0), (1.06, 0.35)],
          'E01-S05-007': [(0.0, 0.0), (0.78, 0.40)],
          'E01-S05-009': [(0.0, 0.0), (0.80, 0.167), (2.63, 0.375)]}
# efekty: opis -> (nowy moment w czasie DZWIEKU klipu [s] = moment w obrazie - D, nowa dlugosc albo None, powod)
EFP = {'sluchawki odlozone na blat': (7.875 + 8 / FPS, None, 'kontakt z blatem w klipie 7,875 s (8 kl/s)'),
       'wibracja telefonu (ekran sie rozswietla)': (1.04, 1.46, 'ekran rozswietla sie w klipie 1,04 s (jasnosc), dlon chwyta ok. 2,5 s'),
       'sluzbowy telefon odlozony na blat': (0.45, None, 'telefon dotyka blatu w klipie ok. 0,45 s (8 kl/s)')}

def run(c): subprocess.run(c, check=True)

def wideo():
    parts = []; bounds = [round((A.START[u] + CIECIE.get(u, 0.0)) * FPS) for u, *_ in A.CLIPS] + [round(A.TOTAL * FPS)]
    rows = []
    for i, (u, L, a, b) in enumerate(A.CLIPS):
        n = bounds[i + 1] - bounds[i]; f0 = round((a + D.get(u, 0.0) + CIECIE.get(u, 0.0)) * FPS)
        p = os.path.join(TMP, f'v{i:02d}.mp4')
        run(['ffmpeg', '-v', 'error', '-y', '-i', PLIK[u], '-vf', f'select=between(n\\,{f0}\\,{f0 + n - 1}),setpts=N/{FPS}/TB,scale=854:480,setsar=1,fps={FPS}',
             '-an', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', p])
        parts.append(p)
        rows.append(dict(ujecie=u, plik=os.path.basename(PLIK[u]), klatka_od=f0, klatek=n, wycinek_obrazu_K=[round(f0 / FPS, 3), round((f0 + n) / FPS, 3)],
                         przesuniecie_obrazu_s=round(D.get(u, 0.0), 3), scena_od_s=round(bounds[i] / FPS, 3), scena_do_s=round(bounds[i + 1] / FPS, 3)))
    lst = os.path.join(TMP, 'lista.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    v = os.path.join(TMP, 'obraz.mp4'); run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', v])
    return v, rows

def dzwiek():
    syn = A.synth(); bgp, bgl = A.bed(); events = []; tl = []
    for k, who, rodz, src, cut, on, u, (w0, w1), txt in A.KW:
        d = A.Z.dur(src); fi = 0.03 if cut else 0.01
        raw = os.path.join(TMP, f'{k}_raw.wav'); A.render(src, raw, cut, d, A.FILT[rodz], fi=fi)
        g = A.CEL[rodz] - A.lufs(raw)
        p = os.path.join(TMP, f'{k}.wav'); A.render(src, p, cut, d, A.FILT[rodz], gain=g, fi=fi)
        nof = os.path.join(TMP, f'{k}_nof.wav'); A.render(src, nof, cut, d, None, fi=0.001, fo=0.001)
        on_m, off_m = A.envelope(nof); st = round(A.sc(u, w0) - on_m, 3)   # start pliku jak w podgladzie v2
        cz = CZESCI.get(k, [(0.0, 0.0)]); dl = d - cut
        for j, (t0, dt) in enumerate(cz):
            t1 = cz[j + 1][0] if j + 1 < len(cz) else dl
            q = os.path.join(TMP, f'{k}_c{j}.wav')
            run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af', f'atrim={t0}:{t1},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, t1 - t0 - 0.01):.3f}:d=0.01', q])
            events.append(dict(path=q, start=round(st + t0 + dt, 3), gain=0, kind='dialog', who=who))
            tl.append(dict(rodzaj='kwestia', id=k, czesc=j, postac=who, ujecie=u, tekst=txt if j == 0 else '', plik=os.path.basename(src),
                           czas_pliku_od_s=round(cut + t0, 3), czas_pliku_do_s=round(cut + t1, 3), start_s=round(st + t0 + dt, 3),
                           przesuniecie_s=dt, start_pliku_podglad_v2_s=st))
    for opis, src, a, b, u, tc, cl, cp in A.EF + A.EF_V2:
        why = ''
        if opis in EFP:
            tc, nb, why = EFP[opis]
            if nb: b = a + nb
        s = syn.get(src, src)
        p = os.path.join(TMP, f'ef_{len(events)}.wav'); A.render(s, p, a, b, 'highpass=f=120' if not src.startswith('syn:') else None)
        g = cl - A.lufs(p) if cl is not None else cp - A.peak(p)
        p2 = os.path.join(TMP, f'ef_{len(events)}_g.wav'); A.render(p, p2, 0, b - a, None, gain=g, fi=0.005, fo=0.03)
        st = A.sc(u, tc); events.append(dict(path=p2, start=st, gain=0, kind='efekt', who=''))
        tl.append(dict(rodzaj='efekt', opis=opis, ujecie=u, moment_w_klipie_dzwieku_s=round(tc, 3), start_s=round(st, 3),
                       koniec_s=round(st + b - a, 3), korekta=why))
    out = os.path.join(TMP, 'S6_v1.mp3')  # biblioteka zapisuje MP3 (jak podglad v2)
    A.Z.build(out, A.TOTAL, bgp, 0, [], events)
    return out, tl

def main():
    v, rows = wideo(); a, tl = dzwiek()
    run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
         '-ar', '48000', '-t', str(A.TOTAL), '-movflags', '+faststart', OUTV])
    json.dump(dict(opis='Scena 6 v1: os montazu (obraz + dzwiek), ZERO-E01-S6-WIDEO-007', dlugosc_s=A.TOTAL, fps=FPS,
                   przesuniecia_obrazu_s={k: round(x, 3) for k, x in D.items()}, przesuniete_ciecia_s=CIECIE, ujecia=rows,
                   zdarzenia=sorted(tl, key=lambda e: e['start_s'])), open(OUTJ, 'w'), ensure_ascii=False, indent=1)
    print('OK', OUTV)

if __name__ == '__main__':
    main()
