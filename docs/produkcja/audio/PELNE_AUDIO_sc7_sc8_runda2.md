# E01 — pełne audio scen 7 i 8, runda 2 (ZERO-E01-AUDIO-016, poprawki po audycie FAIL)

Data: 2026-12-07. Rola: Operator. Podstawa: `AUDYT_PELNE_AUDIO_sc7_sc8_runda1.md` (09d801f) i decyzje orkiestratora do
punktów 1–11. Wynik jako `_v2`, nic z v1 nie nadpisano. Kart, analiz, DECYZJE ani rejestru nie zmieniano.

## Pliki (wszystkie w `media/audio_scen/E01/`, chyba że podano inaczej)

| Plik | Co |
|---|---|
| `E01_SCENA07_audio_v2.flac` / `.mp3` | sc. 7, **wariant A** muzyki (kuchnia: nowy plik TM-02 w.2) |
| `E01_SCENA07_audio_v2_wariantB.flac` / `.mp3` + `stem_muzyka_v2_wariantB.flac` | sc. 7, **wariant B** (kuchnia bez muzyki, same dźwięki kuchni) |
| `E01_SCENA08_audio_v2.flac` / `.mp3` | sc. 8 |
| `E01_SCENA0{7,8}_stem_{mowa,tlo,efekty,muzyka}_v2.flac`, `_os_v2.json`, `_pomiar_v2.json` | stemy, oś montażu, pomiar |
| `zloz_audio_sc7_sc8_v2.py`, `pomiar_audio_sc7_sc8_v2.py`, `gen_audio016_r2.py` | skład, pomiar, płatne generacje |
| `nagrania/E01-P2-001_v3.mp3`, `nagrania/E01-S06-006_v3.mp3` (+ wszystkie próby, też `E01-P2-008_v4_proba1-3`) | nowe nagrania |
| `odsluch_WY03/*.mp3` (+ `.json`) | fragmenty do odsłuchu WY-03: stare i nowe „XY/XX” oraz „ESA” |
| `media/muzyka/E01/E01_M_scena07_TM02w2_kuchnia_v1.mp3` (+ `.json`) | muzyka kuchni sc. 7 (nowa, TYMCZASOWA) |
| `AUDIO016_r2_koszt_log.json`; `AUDIO016_koszt_log.json` (dopisany końcowy odczyt rundy 1) | kredyty |

Największy plik: 11,6 MB (limit 90 MB).

## Punkt audytu → co zrobiono → pomiar

Pomiar zrobiono na gotowych plikach stereo, funkcją z `pomiar_audio_sc7_sc8_v2.py`. W tym samym przebiegu tą samą funkcją
zmierzono wzorce: **sc. 5 v7 mowa = −20,56 LUFS** (mono −23,57); **tło sc. 6 v4/v5 bez muzyki = −61,8 LUFS** (mediana M,
stereo; mono −64,8).

| Punkt | Co zrobiono | Pomiar (v2) |
|---|---|---|
| P1/P9 mowa na stereo | Kwestia mono ustawiana na −23,5 LUFS, co po rozłożeniu na dwa kanały daje −20,5 LUFS. Pomiar na stereo; mono podane tylko pomocniczo (`pomiar_v2.json`). | Mowa w gotowym pliku sc. 7: A −20,79, B −20,73 (bez muzyki −20,52). Sc. 8: −20,75 (bez muzyki −20,63). Mono pomocniczo −23,8 / −23,74. Kontrola sc. 5: −20,56. |
| P2 wyrównanie kwestii | Wzmocnienie liczone na samym odcinku mowy, bez ciszy. „Cicho” = −22,0 (P2-008, S06-003, S06-008). Szczyt kwestii ≤ −1,2 dBTP, bez limitera. | Każda kwestia w stemie (stereo) trafia w cel z dokładnością 0,0 LU, rozrzut 0,0 LU. Obniżenie przez szczyt: 0 dB we wszystkich kwestiach (najwyższy TP: P2-012 −1,3 dBTP). Wszystkie kwestie się zmieściły. |
| P3 tło i efekty | Tło ustawione na wzorzec sc. 6 mierzony na stereo (−61,8). Efekty i tło „zabawa dziecka” obniżone o −3,01 dB. Muzyka bez zmian. | Tło bez muzyki: sc. 7 −60,9, sc. 8 −61,4 (różnica od wzorca ≤ 0,9 dB). Mowa − tło: 40,4 / 40,8 LU. TP całości: sc. 7 −1,3 (MP3 −1,5/−1,6), sc. 8 −2,5 (MP3 −2,8). |
| P4 UJ8-16 | Ujęcie 1:1 (out 7,0 s), czynność „stuka stosem i bierze go” zachowana. Dodano szelest kartek przy 5,6 s. Karta bez zmian. | Przerwa 010→011 = 2,89 s, oznaczona w osi jako wyjątek z akcją (ECHO-176). Pozostałe pary ≤ 0,93 s (sc. 8: 0,82 / 0,72). |
| P5 łyżka | Łyżka (UJ8-20/22/23) wyciszana maską mowy: ramki > −35 dBFS, margines ±60 ms, rampy 20 ms. Gra tylko w pauzach. | Łyżka w ramkach mowy: maks. **−60,6 dBFS** (próg −45). Wszystkie efekty: jedna ramka −33 dBFS przy 129,9 s („wydruk położony na stole”, karta UJ8-27, pod TYMCZASOWĄ P2-017). |
| P6 muzyka sc. 7 | Muzyka oznaczona jako **TYMCZASOWA** (decyzja 9). Laboratorium: TM-02 w.2 v2, czyli przebieg 1, potem frazy 2–9 jeszcze raz (6,22–48,07 s pliku), potem zakończenie. Ostatnia nuta wybrzmiewa do cięcia, zanik 0,5 s. Od cięcia 95,917 s: **A** nowy plik kuchni (ECHO-202, 52 s, a-moll, motyw 2×), **B** bez muzyki. | Każdy fragment źródła użyty najwyżej 2×. Zmiana muzyki dokładnie na cięciu. Muzyka względem pliku: przed −18,80, pod (lab) −23,30, pod (kuchnia, A) −23,30, po (A) −18,80 dB; R² ≥ 0,999. |
| P7 tło lab/kuchnia | Filtr górnoprzepustowy rzędu 6: 250 Hz (lab), 300 Hz (kuchnia), 250 Hz + 3 kHz („zabawa dziecka”). | Pasmo > 200 Hz ponad pasmem < 200 Hz: lab 21,6 dB, kuchnia 21,3 dB, zabawa 23,0 dB, PSE 30,2 dB (próg 15). |
| P8 licznik | Do logu rundy 1 dopisano końcowy odczyt 51 452 (1061 = nagłówki). | Runda 2: 51 452 → 52 666 = **1214** kredytów (limit 1500). Rundy 1 + 2 = 2275 (limit 3000). |
| P10 WY | Nowe nagrania z zapisem fonetycznym: P2-001 („iks igrek”, „iks iks”), 3 próby, wybrana 1. S06-006 („Esa”, „Ares cztery”), 2 próby, wybrana 2. Dodatkowo jeden wariant „E-es-a” do decyzji WY-02. | STT: P2-001 „…na XY, …część XX…” 3/3 (STT zapisuje skrót, więc wymowy nie rozstrzyga). S06-006: „ESA”, „czterdziestu ośmiu”. Obwiednia HF w „XX”: dwa szczyty [ks] z samogłoską pomiędzy, czyli „iks iks”. **WY-03: odsłuch `odsluch_WY03/` przez właściciela.** |
| P11 drobne | P2-008: 3 nowe próby. Krzesło obrotowe: filtr dolnoprzepustowy 6 kHz i szczyt ≤ −30 dBFS (przed −3 dB). Łyżka UJ8-20/22/23: szczyt ≤ −27 / −30 dBFS. P2-016: zanik ostatnich 80 ms (bez dogrywki, czeka na wariant norweski). | P2-008: udział ramek F0 < 130 Hz wyniósł 19,1 / 19,4 / 35,9 % (v3 15,1 % w moim YIN; audytor podał 19 %). **Żadna próba nie zeszła do 10 %, więc zostaje `_v3`.** Wynik zgłaszam do odsłuchu. Szczyty: krzesła −33 (było −14,9), łyżka UJ8-20 −30 (było −14,4). P2-016 kończy się na −50 dB, potem cisza. |

## Zmiany osi sc. 7

Sc. 7 trwa teraz 147,79 s. UJ8-16 jest dłuższe o 2,0 s. UJ8-03 kończy się na 12,125 s, bo nowa P2-001 jest o 0,46 s
krótsza; cisza po kwestii jest jak w v1, a przerwa 001→002 nadal wynosi 3,22 s. Cięcie laboratorium → kuchnia: 95,917 s.

## Otwarte (do decyzji właściciela)

- Decyzja 9: wybór wariantu A albo B muzyki sc. 7.
- WY-03: wymowa „XY/XX” i „ESA” (oraz „Esa” albo „E-es-a”).
- P2-008: odsłuch resztkowej chrypy.
- Nadal TYMCZASOWE: kwestie Dąbrowskiego (decyzja 8), Aga i P2-016 (decyzja 7), S06-005 (decyzja 4), efekty Agi.
