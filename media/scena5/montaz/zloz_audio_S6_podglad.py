#!/usr/bin/env python3
"""PODGLAD audio SCENY 6 (dawniej scena 5; Centrum PSE, popoludnie, T-9; ujecia UJ7-01...UJ7-15).
Audio budowane PRZED wideo: wideo bedzie generowane pod te sciezke (usta Marty zaczynaja sie dokladnie na poczatku okna mowy).

Zrodla: scenariusz scenariusze/ZERO_mini_serial_E01_ADAM_rev.md (SCENA 6 [dawniej: SCENA 5]),
karty docs/produkcja/wideo/KARTY_UJEC_scena5.md (czasy w klipach), plan PLAN_scena5_szczegolowy.md sek. 7 (wycinki montazowe),
nagrania E01-S05-001...009 z media/elevenlabs_historia (wg E01_czasy_realne.md / E01_inwentarz_audio.md).
Biblioteka miksu: narzedzia/zloz_audio_scen.py (build: tlo + zdarzenia, adelay, amix).

Zasady (lekcje z bledow):
- tempo 1.0 dla kazdej kwestii (brak atempo); gdy kwestia dluzsza niz okno -> wydluzyc ujecie, nigdy nie przyspieszac glosu;
- plik kwestii wstawiany tak, ze POCZATEK MOWY (obwiednia RMS, pierwsza ramka 20 ms >= szczyt-20 dB) = poczatek okna z karty;
- glosnosc: Marta (w kadrze) -26 LUFS, Marcin (radio) i Karolina (telefon) -28 LUFS po filtrze pasmowym;
- efekty ciche (zawsze ponizej mowy), tlo ciagle, szczyt < -1 dBFS, krotkie fade na krawedziach kazdego pliku.
Efekty syntetyczne (szum radia, stukniecia kciukow) - lokalnie w ffmpeg, bez kosztu, TYMCZASOWE.
v2 (ECHO-158): dochodza 3 efekty wygenerowane w ElevenLabs Sound Effects (zgoda wlasciciela, ok. 0,10 USD):
skrzyp krzesla obrotowego (UJ7-06, UJ7-15) i szelest kurtki (UJ7-15); pliki w media/scena5/montaz/sfx/.

Uzycie (z katalogu repozytorium): python3 media/scena5/montaz/zloz_audio_S6_podglad.py [--v1]
Wynik: media/scena5/montaz/S6_audio_podglad_v2.mp3 + .json (os czasu); z --v1 odtwarza v1 (bez nowych efektow)
do S6_audio_podglad.mp3 - v1 jest zachowany w repozytorium, nie trzeba go przebudowywac."""
import json, os, re, subprocess, sys, tempfile
sys.path.insert(0, 'narzedzia')
import zloz_audio_scen as Z

H = 'media/elevenlabs_historia/'
V1 = '--v1' in sys.argv
OUT = 'media/scena5/montaz/S6_audio_podglad.mp3' if V1 else 'media/scena5/montaz/S6_audio_podglad_v2.mp3'
TMP = tempfile.mkdtemp(prefix='s6_audio_')

# --- Montaz: (ujecie, dlugosc klipu z karty [s], wejscie [s], wyjscie [s]) --------------------------------------------
# Wycinki = PLAN sek. 7, poprawione o dlugosci z KART (karty sa nowsze: UJ7-14 i -15 po 5 s, UJ7-09/10 od 1,0 s
# - "wejscie od 1,0 s (zapas wyciety)"), UJ7-11 do 6,3 s (kwestia Karoliny krotsza po wycieciu "Mhm", przerwa <= 1 s).
CLIPS = [('UJ7-01', 4, 0.0, 4.0), ('UJ7-02', 12, 0.0, 8.9), ('UJ7-03', 9, 1.0, 9.0), ('UJ7-04', 4, 0.0, 4.0),
         ('UJ7-05', 5, 0.5, 3.9), ('UJ7-06', 7, 1.1, 5.5), ('UJ7-07', 5, 1.1, 3.3), ('UJ7-08', 10, 1.1, 8.0),
         ('UJ7-09/10', 8, 1.0, 6.8), ('UJ7-11', 9, 1.1, 6.3), ('UJ7-12', 9, 1.1, 9.0), ('UJ7-13', 4, 1.0, 4.0),
         ('UJ7-14', 5, 0.0, 5.0), ('UJ7-15', 5, 0.0, 5.0)]
START = {}; t = 0.0
for u, L, a, b in CLIPS:
    START[u] = t; t += b - a
TOTAL = round(t, 3)
INN = {u: a for u, L, a, b in CLIPS}
def sc(u, tc):  # czas w klipie (wg karty) -> czas w scenie
    return round(START[u] + tc - INN[u], 3)

# --- Kwestie: (id, postac, rodzaj, plik, wyciecie poczatku pliku [s], poczatek mowy w pliku [s], ujecie,
#               okno z karty w klipie (od, do), tekst ze scenariusza) ----------------------------------------------------
# rodzaj: 'kadr' = Marta w kadrze (-26 LUFS), 'radio' = Marcin (-28 LUFS, pasmo radia), 'tel' = Karolina (-28 LUFS, pasmo telefonu)
KW = [
    ('E01-S05-001', 'MARCIN', 'radio', H + '085_1795800180_QBrx0BLJ7UoB64g0G1Pe.mp3', 0.0, 0.10, 'UJ7-02', (1.50, 8.45),
     'Izolacja wygląda na R-17 jak myśleliśmy. Mogę naprawić ale potrzebuję zgody na odłączenie czasowe.'),
    ('E01-S05-002', 'MARTA', 'kadr', H + '094_1795800219_LGAjeUktkHHq6PLfrjEH.mp3', 0.0, 0.06, 'UJ7-03', (1.50, 4.77),
     'Daj mi pół godziny. Sprawdzę obciążenie na odcinku.'),
    ('E01-S05-003', 'MARTA', 'kadr', H + '089_1795800187_ALav1qmrEMc9xwPdiETi.mp3', 0.0, 0.12, 'UJ7-05', (1.50, 3.36),
     'Hej. Co tam?'),
    ('E01-S05-004', 'KAROLINA', 'tel', H + '091_1795800193_B6YCwMNVFJy3ntNMuodw.mp3', 0.0, 0.10, 'UJ7-06', (1.50, 4.97),
     'Mamo, byliśmy z Michałem na tej wystawie o której mówiłam.'),
    ('E01-S05-005', 'MARTA', 'kadr', H + '079_1795800169_DUj0AFdoXlBRDl2S1HU8.mp3', 0.0, 0.06, 'UJ7-07', (1.50, 2.78),
     'Tej w Zachęcie?'),
    ('E01-S05-006', 'KAROLINA', 'tel', H + '081_1795800170_sxfHPfG3njPSF8gdpicQ.mp3', 0.0, 0.04, 'UJ7-08', (1.50, 7.52),
     'Tak. I jest jeden obraz, ten wielki z wodospadem, i Michał powiedział, że mu przypomina tatę.'),
    ('E01-S05-007', 'MARTA', 'kadr', H + '093_1795800199_lLXPIVe5mn6EXn8KDrwU.mp3', 0.0, 0.08, 'UJ7-09/10', (4.50, 6.30),
     'I co? Przypomina?'),
    # 008: plik zaczyna sie od dodatkowego "Mhm." (0,10-0,46 s; STT) - nie ma go w scenariuszu -> wyciete od 0,46 s
    ('E01-S05-008', 'KAROLINA', 'tel', H + '092_1795800193_u4glfqDuN9gkcoGVnWwf.mp3', 0.46, 0.04, 'UJ7-11', (1.50, 6.27),
     'Nie wiem. Może trochę. Mamo -- wszystko dobrze?'),
    ('E01-S05-009', 'MARTA', 'kadr', H + '084_1795800180_F4u3RAU12W9AuY4nTPpJ.mp3', 0.0, 0.08, 'UJ7-12', (1.50, 5.54),
     'Tak. Idź oglądać wystawę. Dobranoc kochanie.'),
]
CEL = {'kadr': -26.0, 'radio': -28.0, 'tel': -28.0}
MARTA_EQ = 'highpass=f=70,equalizer=f=400:t=q:w=1.2:g=-4,equalizer=f=3500:t=q:w=1:g=2'  # jak Marta w sc. 2 (miks_podglad_scena2.py)
RADIO = 'highpass=f=300,lowpass=f=3400,acompressor=threshold=-24dB:ratio=3:attack=5:release=80'  # zestaw sluchawkowy / radio terenowe
TEL = Z.PHONE  # 'highpass=f=350,lowpass=f=3200,volume=2dB' - ten sam filtr telefonu co w scenie 1
FILT = {'kadr': MARTA_EQ, 'radio': RADIO, 'tel': TEL}

BG = 'media/elevenlabs_nowe/efekty/S2_tlo_biuro_bez_buczenia.mp3'  # tlo sali jak w sc. 2 (bez buczenia; STT: tylko klawiatury)
BG_LUFS = -45.0
D = 'media/dzwieki_dodatkowe/'; F5 = 'media/elevenlabs_nowe/efekty_S5/'
# --- Efekty: (opis, zrodlo, wyciecie od, do [s] w pliku, ujecie, moment w klipie wg karty [s], cel LUFS albo None, cel szczytu dBFS)
EF = [
    ('szum radia - wejscie (squelch)', 'syn:squelch', 0, 0.35, 'UJ7-01', 3.55, None, -40),
    ('szum radia pod glosem Marcina', 'syn:radio', 0, 7.4, 'UJ7-02', 1.25, -50, None),
    ('szum radia - koniec (squelch)', 'syn:squelch', 0, 0.25, 'UJ7-02', 8.55, None, -42),
    ('Marta pisze na klawiaturze (notatka)', BG, 1.5, 4.0, 'UJ7-02', 3.0, -47, None),
    ('sluchawki odlozone na blat', F5 + 'S5_zeszyt_na_blat_v2.mp3', 0, 0.62, 'UJ7-03', 8.3, None, -34),
    ('wibracja telefonu (ekran sie rozswietla)', D + 'S1_telefon_wibracja.mp3', 0, 2.0, 'UJ7-04', 0.2, -36, None),
    ('sluzbowy telefon odlozony na blat', F5 + 'S5_zeszyt_na_blat_v2.mp3', 0, 0.62, 'UJ7-14', 0.8, None, -38),
    ('stukniecia kciukow (SMS do Agi)', 'syn:kciuki', 0, 2.0, 'UJ7-14', 2.2, None, -40),
    ('klawisze - powrot do pracy', BG, 9.0, 10.5, 'UJ7-15', 3.5, -47, None),
]
# --- v2 (ECHO-158): efekty ElevenLabs Sound Effects (wybrane wersje v1 z dwoch; analiza w S6_audio_os_czasu.md sek. 10)
SFX = 'media/scena5/montaz/sfx/'
EF_V2 = [
    # UJ7-06: obrot o ok. 30 st. (K 3,5-5,0 = S 30,7-32,2) pod koncem kwestii Karoliny (mowa do S 31,90):
    # wariant z narostem od S 31,35 nakladal sie na koncowke "mowilam" (mowa/efekt tylko 5,6 dB) -> wyciety narost:
    # plik 0,50-1,05 s od S 31,90 (koniec mowy), akcent skrzypu (0,60-0,85 s pliku) = S 32,00-32,25; bez nakladania na slowa.
    ('skrzyp krzesla obrotowego - obrot od monitorow (ElevenLabs)', SFX + 'S6_krzeslo_obrotowe_skrzyp_v1.mp3', 0.5, 1.05, 'UJ7-06', 4.70, -40, None),
    # UJ7-15: telefon do kieszeni kurtki K 1,0-2,0 (S 69,7-70,7), obrot do monitorow K 2,0-3,2 (S 70,7-71,9)
    ('szelest kurtki - telefon do kieszeni (ElevenLabs)', SFX + 'S6_kurtka_szelest_v1.mp3', 0, 1.15, 'UJ7-15', 0.85, -40, None),
    ('skrzyp krzesla obrotowego - powrot do monitorow (ElevenLabs)', SFX + 'S6_krzeslo_obrotowe_skrzyp_v1.mp3', 0, 1.2, 'UJ7-15', 2.0, -39, None),
]
if not V1: EF = EF + EF_V2

def run(c): subprocess.run(c, check=True)
def lufs(p):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
def peak(p): return Z.peak(p)
def render(src, out, a, b, filt, gain=0.0, fi=0.01, fo=0.02):
    d = b - a
    ch = [f'atrim={a}:{b}', 'asetpts=PTS-STARTPTS']
    if filt: ch.append(filt)
    if gain: ch.append(f'volume={gain:.2f}dB')
    ch += [f'afade=t=in:d={fi}', f'afade=t=out:st={max(0, d - fo):.3f}:d={fo}', 'aresample=48000',
           'pan=stereo|c0=c0|c1=c0']
    run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', ','.join(ch), '-c:a', 'pcm_s24le', out])
def envelope(p):
    import numpy as np
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-f', 'f32le', '-']), np.float32)
    n = 960; m = len(x) // n; db = 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9)
    return float(np.where(db >= db.max() - 20)[0][0] * 0.02), float((np.where(db >= db.max() - 25)[0][-1] + 1) * 0.02)
def synth():
    S = {'squelch': ("anoisesrc=d=0.35:c=pink:r=48000:a=0.5", 'highpass=f=500,lowpass=f=3000,afade=t=in:d=0.01,afade=t=out:st=0.1:d=0.25'),
         'radio': ("anoisesrc=d=7.4:c=pink:r=48000:a=0.3", 'highpass=f=400,lowpass=f=3000,tremolo=f=3:d=0.3,afade=t=in:d=0.3,afade=t=out:st=6.9:d=0.5'),
         'kciuki': ("aevalsrc='(random(0)-0.5)*(exp(-900*mod(t,1))*lt(mod(t,1),0.03))':s=48000:d=1", 'highpass=f=1500,lowpass=f=6000')}
    out = {}
    for k, (src, f) in S.items():
        p = os.path.join(TMP, f'syn_{k}.wav')
        if k == 'kciuki':  # 9 stukniec 2,2-4,2 s karty, pauza przed ostatnim (ok. 3,8 s karty)
            one = os.path.join(TMP, 'tap.wav')
            run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', src, '-af', f, '-t', '0.06', one])
            taps = [0.0, 0.21, 0.40, 0.66, 0.85, 1.10, 1.32, 1.55, 1.95]
            ins = sum([['-i', one] for _ in taps], [])
            fc = ';'.join(f'[{i}]adelay={int(x * 1000)}|{int(x * 1000)},apad=whole_dur=2[t{i}]' for i, x in enumerate(taps))
            fc += ';' + ''.join(f'[t{i}]' for i in range(len(taps))) + f'amix=inputs={len(taps)}:normalize=0[a]'
            run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', '[a]', '-t', '2.0', p])
        else:
            run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', src, '-af', f, p])
        out['syn:' + k] = p
    return out
def bed():
    """Tlo: 0-21 s pliku (ostatnia sekunda pliku to wyciszenie), petla z przenikaniem 1 s, -45 LUFS."""
    seg = os.path.join(TMP, 'bg_seg.wav'); render(BG, seg, 0, 21.0, 'highpass=f=120', fi=0.01, fo=0.01)
    n = int(TOTAL // 20) + 2
    ins = sum([['-i', seg] for _ in range(n)], [])
    fc = '[0]anull[x0];' + ';'.join(f'[x{i - 1}][{i}]acrossfade=d=1.0:c1=tri:c2=tri[x{i}]' for i in range(1, n))
    raw = os.path.join(TMP, 'bg_raw.wav')
    run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fc, '-map', f'[x{n - 1}]', '-t', str(TOTAL + 1), raw])
    g = BG_LUFS - lufs(raw)
    p = os.path.join(TMP, 'bg.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f'volume={g:.2f}dB', p])
    return p, round(lufs(p), 1)

def main():
    syn = synth(); bgp, bgl = bed()
    events = []; tl = []
    for k, who, rodz, src, cut, on, u, (w0, w1), txt in KW:
        dfile = Z.dur(src)
        fi = 0.03 if cut else 0.01  # po wycieciu "Mhm" (008) lagodniejsze wejscie
        raw = os.path.join(TMP, f'{k}_raw.wav'); render(src, raw, cut, dfile, FILT[rodz], fi=fi)
        g = CEL[rodz] - lufs(raw)
        p = os.path.join(TMP, f'{k}.wav'); render(src, p, cut, dfile, FILT[rodz], gain=g, fi=fi)
        # obwiednia RMS pliku (bez filtra, po wycieciu): poczatek mowy = pierwsza ramka 20 ms >= szczyt-20 dB,
        # koniec mowy = ostatnia ramka >= szczyt-25 dB
        nof = os.path.join(TMP, f'{k}_nof.wav'); render(src, nof, cut, dfile, None, fi=0.001, fo=0.001)
        on_m, off_m = envelope(nof)
        assert abs(on_m - on) <= 0.04, (k, 'poczatek mowy inny niz zapisany', on_m, on)
        mow0 = sc(u, w0)                 # poczatek mowy w scenie = poczatek okna z karty
        st = round(mow0 - on_m, 3)       # start pliku
        mow1 = round(st + off_m, 3)
        events.append(dict(path=p, start=st, gain=0, kind='dialog', who=who))
        tl.append(dict(rodzaj='kwestia', id=k, postac=who, sposob={'kadr': 'w kadrze', 'radio': 'przez radio', 'tel': 'przez telefon'}[rodz],
                       tekst_scenariusza=txt, plik=os.path.basename(src), wyciecie_poczatku_s=cut, tempo=1.0, ujecie=u,
                       start_pliku_s=st, mowa_od_s=mow0, mowa_do_s=mow1, mowa_netto_s=round(mow1 - mow0, 2),
                       poczatek_mowy_w_pliku_po_wycieciu_s=round(on_m, 2),
                       okno_karty_w_klipie=[w0, w1], okno_karty_w_scenie=[mow0, sc(u, w1)],
                       roznica_konca_s=round(mow1 - sc(u, w1), 2), lufs=round(lufs(p), 1), szczyt_dbfs=round(peak(p), 1)))
    for opis, src, a, b, u, tc, cl, cp in EF:
        s = syn.get(src, src)
        p = os.path.join(TMP, f'ef_{len(events)}.wav'); render(s, p, a, b, 'highpass=f=120' if not src.startswith('syn:') else None)
        if cl is not None: g = cl - lufs(p)
        else: g = cp - peak(p)
        p2 = os.path.join(TMP, f'ef_{len(events)}_g.wav'); render(p, p2, 0, b - a, None, gain=g, fi=0.005, fo=0.03)
        st = sc(u, tc)
        events.append(dict(path=p2, start=st, gain=0, kind='efekt', who=''))
        tl.append(dict(rodzaj='efekt', opis=opis, plik=os.path.basename(src) if not src.startswith('syn:') else src + ' (lokalnie, ffmpeg)',
                       ujecie=u, moment_w_klipie_s=tc, start_s=st, koniec_s=round(st + b - a, 3),
                       lufs=None if (b - a) < 0.5 else round(lufs(p2), 1), szczyt_dbfs=round(peak(p2), 1)))
    Z.build(OUT, TOTAL, bgp, 0, [], events)
    wav = os.path.join(TMP, 'mix.wav'); run(['ffmpeg', '-v', 'error', '-y', '-i', OUT, wav])
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', OUT, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1])
    info = dict(opis='PODGLAD audio sceny 6 (dawniej 5) pod KARTY_UJEC_scena5.md; wideo bedzie generowane pod to audio'
                + ('' if V1 else '; v2 (ECHO-158): + skrzyp krzesla (UJ7-06, UJ7-15) i szelest kurtki (UJ7-15) z ElevenLabs'),
                dlugosc_s=TOTAL, tlo=dict(plik=os.path.basename(BG), lufs=bgl, petla='0-21 s, przenikanie 1 s'),
                miks=dict(lufs_calosc=round(lufs(OUT), 1), true_peak_dbfs=tp, szczyt_dbfs=round(peak(OUT), 1)),
                ujecia=[dict(ujecie=u, dlugosc_klipu_karta_s=L, wejscie_w_klipie_s=a, wyjscie_w_klipie_s=b,
                             start_s=round(START[u], 3), koniec_s=round(START[u] + b - a, 3)) for u, L, a, b in CLIPS],
                zdarzenia=sorted(tl, key=lambda e: e.get('mowa_od_s', e.get('start_s'))))
    json.dump(info, open(OUT.replace('.mp3', '.json'), 'w'), ensure_ascii=False, indent=1)
    assert tp < -1.0, ('PRZESTER', tp)
    print('dlugosc', TOTAL, 's; miks', info['miks'])

if __name__ == '__main__':
    main()
