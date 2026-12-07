#!/usr/bin/env python3
"""Scena 6 v2 (ZERO-E01-S6-WIDEO-007 runda 2; OCENA_wideo_scena6_v1.md + ECHO-184). Koszt 0, te same klipy _v1.
Na bazie zloz_S6_v1.py (przesuniecia obrazu D, czesci kwestii, efekty przypiete do obrazu, ciecie UJ7-08 -> 09/10). Zmiany:
 1) pauza Marcin 001 -> Marta 002: UJ7-02 konczy sie na S 12,30 (bylo 12,92; usuwa 0,55 s rozchylonych ust bez dzwieku),
    UJ7-03 zaczyna sie na S 12,30 wczesniejszym miejscem klipu (K 0,27; usta zamkniete), UJ7-03 i dalej -0,20 s
    (obraz, kwestie i efekty razem); efekty radia (UJ7-01/02) bez zmian;
 2) pauza Karolina 004 -> Marta 005: UJ7-06 konczy sie o 0,35 s wczesniej, UJ7-07 i dalej lacznie -0,55 s;
    pauza Marta 005 -> Karolina 006 (zmierzona 1,04 s): UJ7-07 krotszy o 0,10 s w ciszy po kwestii, UJ7-08 i dalej -0,65 s;
    akcja bez dialogu (wycinki UJ7-01, -04, -08 ... -15) ma te same dlugosci (ECHO-176); scena 73,05 s;
 3) napis "Karolina" na ekranie telefonu UJ7-04 od rozswietlenia ekranu (K 1,04) do wejscia kciuka na ekran (K 2,58),
    ciemny tekst (ekran jest bialy), nachylenie jak gorna krawedz ekranu (-9 st.), telefon nieruchomy (sledzenie +-1 px).
Wynik: media/scena5/montaz/SCENA6_v2_bez_muzyki.mp4, S6_os_v2.json. Muzyka: miks_muzyka_pod_scene.py z poziomami sceny 5.
Uruchamiac z katalogu repozytorium: python3 media/scena5/montaz/zloz_S6_v2.py"""
import json, os, subprocess, sys
sys.path.insert(0, 'media/scena5/montaz'); sys.path.insert(0, 'narzedzia')
import zloz_S6_v1 as V1
from PIL import Image, ImageDraw, ImageFont
A = V1.A; FPS = V1.FPS; TMP = A.TMP; D = V1.D
OUTV = 'media/scena5/montaz/SCENA6_v2_bez_muzyki.mp4'
OUTJ = 'media/scena5/montaz/S6_os_v2.json'
KOL = [u for u, *_ in A.CLIPS]
def SH(u):  # przesuniecie w scenie [s] dla wszystkiego, co nalezy do ujecia u
    i = KOL.index(u)
    if i < KOL.index('UJ7-03'): return 0.0
    if i < KOL.index('UJ7-07'): return -0.20
    return -0.55 if i < KOL.index('UJ7-08') else -0.65
TOTAL = round(A.TOTAL - 0.65, 3)
# poczatek ujecia w nowej scenie
START = {u: round(A.START[u] + V1.CIECIE.get(u, 0.0) + SH(u), 3) for u in KOL}
START['UJ7-03'] = 12.30   # UJ7-02 konczy sie na 12,30; UJ7-03 dluzszy o 0,40 s na poczatku (cisza przed mowa)
NAPIS = dict(tekst='Karolina', od_K=1.04, do_K=2.58, srodek=(503, 165), kat=9.1, rozmiar=13, kolor=(40, 40, 46, 255))

def napis_png():
    s = 4; f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', NAPIS['rozmiar'] * s)
    w, h = 120 * s, 40 * s; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bb = d.textbbox((0, 0), NAPIS['tekst'], font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text(((w - tw) / 2 - bb[0], (h - th) / 2 - bb[1]), NAPIS['tekst'], font=f, fill=NAPIS['kolor'])
    im = im.rotate(NAPIS['kat'], resample=Image.BICUBIC, expand=True)
    im = im.resize((im.width // s, im.height // s), Image.LANCZOS)
    p = os.path.join(TMP, 'karolina.png'); im.save(p)
    return p, (NAPIS['srodek'][0] - im.width // 2, NAPIS['srodek'][1] - im.height // 2)

def wideo():
    parts = []; rows = []
    starts = [START[u] for u in KOL] + [TOTAL]; bounds = [round(s * FPS) for s in starts]
    png, (ox, oy) = napis_png()
    for i, (u, L, a, b) in enumerate(A.CLIPS):
        n = bounds[i + 1] - bounds[i]
        vk = START[u] - SH(u) - (A.START[u]) + a + D.get(u, 0.0)   # K klipu w chwili startu ujecia
        f0 = round(vk * FPS); p = os.path.join(TMP, f'w{i:02d}.mp4')
        base = f'select=between(n\\,{f0}\\,{f0 + n - 1}),setpts=N/{FPS}/TB,scale=854:480,setsar=1,fps={FPS}'
        if u == 'UJ7-04':
            t0 = NAPIS['od_K'] - f0 / FPS; t1 = NAPIS['do_K'] - f0 / FPS
            fc = (f'[0:v]{base}[v];[1:v]format=rgba,fade=t=out:st={t1 - 0.08:.3f}:d=0.08:alpha=1[t];'
                  f"[v][t]overlay={ox}:{oy}:enable='between(t,{t0 - 0.001:.3f},{t1:.3f})'[o]")
            V1.run(['ffmpeg', '-v', 'error', '-y', '-i', V1.PLIK[u], '-loop', '1', '-framerate', str(FPS), '-i', png, '-filter_complex', fc,
                    '-map', '[o]', '-an', '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', p])
        else:
            V1.run(['ffmpeg', '-v', 'error', '-y', '-i', V1.PLIK[u], '-vf', base, '-an', '-frames:v', str(n), '-c:v', 'libx264',
                    '-crf', '16', '-pix_fmt', 'yuv420p', p])
        parts.append(p)
        rows.append(dict(ujecie=u, plik=os.path.basename(V1.PLIK[u]), klatka_od=f0, klatek=n,
                         wycinek_obrazu_K=[round(f0 / FPS, 3), round((f0 + n) / FPS, 3)], przesuniecie_w_scenie_s=SH(u),
                         scena_od_s=round(bounds[i] / FPS, 3), scena_do_s=round(bounds[i + 1] / FPS, 3)))
    lst = os.path.join(TMP, 'lista2.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    v = os.path.join(TMP, 'obraz2.mp4'); V1.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', v])
    return v, rows

def dzwiek():
    # zdarzenia jak w v1, przesuniete o SH(ujecie); tlo na nowa dlugosc
    syn = A.synth(); bgp, bgl = A.bed(); events = []; tl = []   # tlo 74,7 s, przyciete w build do TOTAL
    for k, who, rodz, src, cut, on, u, (w0, w1), txt in A.KW:
        d = A.Z.dur(src); fi = 0.03 if cut else 0.01
        raw = os.path.join(TMP, f'{k}_raw2.wav'); A.render(src, raw, cut, d, A.FILT[rodz], fi=fi)
        g = A.CEL[rodz] - A.lufs(raw)
        p = os.path.join(TMP, f'{k}_2.wav'); A.render(src, p, cut, d, A.FILT[rodz], gain=g, fi=fi)
        nof = os.path.join(TMP, f'{k}_nof2.wav'); A.render(src, nof, cut, d, None, fi=0.001, fo=0.001)
        on_m, off_m = A.envelope(nof); st = round(A.sc(u, w0) - on_m, 3)
        cz = V1.CZESCI.get(k, [(0.0, 0.0)]); dl = d - cut
        for j, (t0, dt) in enumerate(cz):
            t1 = cz[j + 1][0] if j + 1 < len(cz) else dl
            q = os.path.join(TMP, f'{k}_c{j}_2.wav')
            V1.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af', f'atrim={t0}:{t1},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, t1 - t0 - 0.01):.3f}:d=0.01', q])
            s0 = round(st + t0 + dt + SH(u), 3)
            events.append(dict(path=q, start=s0, gain=0, kind='dialog', who=who))
            tl.append(dict(rodzaj='kwestia', id=k, czesc=j, postac=who, ujecie=u, tekst=txt if j == 0 else '', plik=os.path.basename(src),
                           czas_pliku_od_s=round(cut + t0, 3), czas_pliku_do_s=round(cut + t1, 3), start_s=s0,
                           przesuniecie_czesci_s=dt, przesuniecie_sceny_s=SH(u), start_pliku_podglad_v2_s=st))
    for opis, src, a, b, u, tc, cl, cp in A.EF + A.EF_V2:
        why = ''
        if opis in V1.EFP:
            tc, nb, why = V1.EFP[opis]
            if nb: b = a + nb
        s = syn.get(src, src)
        p = os.path.join(TMP, f'ef2_{len(events)}.wav'); A.render(s, p, a, b, 'highpass=f=120' if not src.startswith('syn:') else None)
        g = cl - A.lufs(p) if cl is not None else cp - A.peak(p)
        p2 = os.path.join(TMP, f'ef2_{len(events)}_g.wav'); A.render(p, p2, 0, b - a, None, gain=g, fi=0.005, fo=0.03)
        st = round(A.sc(u, tc) + SH(u), 3); events.append(dict(path=p2, start=st, gain=0, kind='efekt', who=''))
        tl.append(dict(rodzaj='efekt', opis=opis, ujecie=u, start_s=st, koniec_s=round(st + b - a, 3), korekta=why, przesuniecie_sceny_s=SH(u)))
    out = os.path.join(TMP, 'S6_v2.mp3'); A.Z.build(out, TOTAL, bgp, 0, [], events)
    return out, tl

def main():
    v, rows = wideo(); a, tl = dzwiek()
    V1.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
            '-ar', '48000', '-t', str(TOTAL), '-movflags', '+faststart', OUTV])
    json.dump(dict(opis='Scena 6 v2: os montazu (obraz + dzwiek), ZERO-E01-S6-WIDEO-007 runda 2', dlugosc_s=TOTAL, fps=FPS,
                   przesuniecia_obrazu_w_klipie_s={k: round(x, 3) for k, x in D.items()}, napis=NAPIS, ujecia=rows,
                   zdarzenia=sorted(tl, key=lambda e: e['start_s'])), open(OUTJ, 'w'), ensure_ascii=False, indent=1)
    print('OK', OUTV, TOTAL)

if __name__ == '__main__':
    main()
