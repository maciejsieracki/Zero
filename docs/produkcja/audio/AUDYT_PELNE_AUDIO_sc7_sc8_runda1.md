# E01 — audyt pełnego audio scen 7 i 8, runda 1 (ZERO-E01-AUDIO-016)

Data: 2026-12-07. Rola: Evaluator (niezależny, adwokat diabła). Przedmiot: commit `0289727`, raport
`docs/produkcja/audio/PELNE_AUDIO_sc7_sc8_runda1.md`, pliki `media/audio_scen/E01/` (miks FLAC/MP3, stemy, `os_v1.json`,
`pomiar_v1.json`, log kredytów). Podstawy: ECHO-172/173/176/184/185/188/189/199/202–205, `CHECKLISTY_KONTROLI_E01.md`
(A-*, T-*, WY-*), `REJESTR_BLEDOW_E01.md`, `KARTY_UJEC_P2.md`, `KARTY_UJEC_scena6.md`, `ANALIZA_gotowosci_scena7_P2.md`,
scenariusz E01 (L1250–1350, L1354–1418).

Metoda: własne narzędzie (numpy/scipy + ffmpeg tylko do dekodowania; filtr K i bramkowanie BS.1770 napisane od nowa,
sprawdzone: I całości sc. 7 = −18,83 LUFS jak `ebur128`). Skryptów Operatora nie uruchamiano. Zero płatnych wywołań.
Skrypty audytu leżą poza repozytorium (katalog roboczy sesji).

## WERDYKT: **FAIL** (do poprawek; nie do odsłuchu właściciela)

Jedna przyczyna główna i kilka mniejszych. **Przyczyna główna: mowa i tło są o ok. 2,4 LU za głośne względem wzorca
sceny 5**, bo Operator mierzył i ustawiał poziomy na sygnale mono (kwestia mono → −20,5 LUFS, a w miksie leży na obu
kanałach = +3 dB; pomiar gotowego pliku `mixs.mean(1)` = downmix mono). Wzorzec −20,5 LUFS (sc. 5 v7, sc. 6 v5) jest
mierzony `ebur128` na pliku stereo (`pomiar_poziomow_sc0-6.py`, funkcja `ebur`). Ta sama metoda bloków M na plikach stereo:

| Plik (ta sama metoda, stereo) | Mowa [LUFS] | Całość I [LUFS] |
|---|---|---|
| sc. 5 v7 (wzorzec, ECHO-184) | **−20,56** | — |
| sc. 5 podgląd v8 (z muzyką) | −20,58 | −22,0 |
| sc. 6 v5 | −20,62 | — |
| **sc. 7 v1** | **−18,15** (735 bloków) | −18,8 |
| **sc. 8 v1** | **−18,18** (202 bloki) | −21,8 |

Ten sam pomiar na downmixie mono daje −21,16 / −21,19 — dokładnie liczby z raportu Operatora; dla sc. 5 downmix mono daje
−23,57. Czyli sc. 7/8 są o ok. +2,4 LU głośniejsze od sc. 5 w każdej metodzie. A-22 (−20,5 ±1,0) = **FAIL**.

## Wyniki po punktach zlecenia

### 1. Kompletność i tekst — OK (z uwagami)

- Scena 7: 18 kwestii (P2-001…018), scena 8: 8 kwestii (S06-001…008); każda dokładnie raz, w kolejności scenariusza,
  przypisana do właściwej postaci (oś `os_v1.json` vs scenariusz L1260–1347, L1364–1402).
- **P2-008 — OK.** Scenariusz L1295–1296: „VERA (cicho) Pracowałam nad tym od wielu lat.” — mówi Vera (kobieta), poprawna
  forma żeńska **„Pracowałam”**. Tekst wysłany do generatora we wszystkich 8 próbach: „Pracowałam…” (log). „Pracowałem”
  to błąd odczytu STT prób 1–2 (głos w chrypie ok. 100 Hz), a nie zapis scenariusza; próba 7 (STT „Pracowałam”) jest
  zgodna ze scenariuszem i z B-122 (wzorzec błędu „Uczyłem” zamiast „Uczyłam”). Głos: ten sam ID co pozostałe kwestie Very
  (Luiza `C8ZVS…`). F0 (własny pomiar YIN): `_v3` mediana 193 Hz, 19 % ramek < 130 Hz; pierwotny `E01-P2-008` 195 Hz / 16 %;
  `_v2` 102 Hz / 65 % (odrzucony słusznie); inne kwestie Very 174–258 Hz (P2-011 203, P2-013 213, P2-001 241). `_v3` =
  barwa pierwszego nagrania, w dolnej części zakresu postaci; resztkowa chrypa w ok. 1/5 ramek — do odsłuchu (pkt 11).
- Tymczasowe (13 kwestii + 4 efekty) oznaczone w osi i raporcie — zgodnie z ECHO-205.

### 2. Poziomy — FAIL

- **Mowa całościowo:** patrz tabela wyżej (+2,4 LU). TP: sc. 7 FLAC −1,32 / MP3 −1,59 dBTP; sc. 8 −1,42 / −1,69 — OK;
  0 próbek ≥ 0,999; suma stemów = miks (reszta < −128 dBFS) — OK. Brak limitera/normalizacji/atempo w skrypcie — OK (A-26, A-08).
- **Kwestie (stereo, BS.1770 bramkowane na odcinku mowy z osi; mediana kwestii sc. 7 ≈ −17,3):** poza ±1 LU od mediany:
  P2-012 **−20,2** (−2,9; oś 99,68–102,90 s), P2-007 **−19,6** (−2,3; 45,71–50,94 s), P2-002 −18,8 (−1,5; 22,58–28,99 s),
  P2-006 **−14,7** (+2,6; 44,51–44,88 s), P2-018 −16,5 (+0,8); sc. 8 (mediana ≈ −17,3): **S06-008 −22,55** (−5,2 przy
  zamierzonych −1,5; 69,33–71,24 s), S06-002 −19,1 (−1,8; 20,50–21,71 s), S06-005 −15,7 (+1,6; 56,50–57,00 s),
  S06-003 −16,6 (+0,7 mimo zamierzonego „cicho” −1,5; 34,50–34,91 s). Rozrzut 7,8 LU (A-16: ≤ 2 LU) — FAIL.
  Przyczyna drugorzędna: wzmocnienie liczone z BS.1770 całego pliku kwestii (z ciszą na brzegach) — krótkie pliki
  („Co?”, „Kiedy?”, „Co?” Tomka) dostają za dużo, a kwestie z wysokim szczytem są obcinane regułą −1,5 dBTP. Po obniżeniu
  całości o ok. 2,4 dB zapas szczytu wystarcza na wyrównanie wszystkich kwestii (tabela w pkt 1 poprawek).
- **Muzyka względem pliku:** sc. 7 −18,8 / −23,3 / −18,8 dB, sc. 8 −18,8 / −23,3 / −18,82 (własna regresja oknami 0,5 s,
  korelacja ≥ 0,95) — OK (A-19, ±0,5). Po obniżeniu mowy relacja muzyka:mowa zrówna się ze sceną 5 (dziś muzyka jest
  względnie o 2,4 dB cichsza niż w sc. 5).
- **Tło:** stem tła sc. 8 w stereo: mediana M bloków ciszy −58,7 LUFS (bez muzyki), sc. 6 v4 bez muzyki tą samą metodą
  −61,1; RMS mono −64,3 vs −67,0 — tło ok. +2,5 dB nad wzorcem (ta sama przyczyna mono/stereo). Mowa − tło ≈ 40 LU — OK
  (A-21 ≥ 27).
- **A-14 (charakter tła) — FAIL pomiarowy:** laboratorium: pasmo < 200 Hz tylko 2,8 dB pod pasmem > 200 Hz (próg ≥ 15 dB);
  widmo szerokie 120–300 Hz (szum wentylacji), bez tonu sieciowego. Karta `KARTY_UJEC_P2.md` sek. 0 i UJ8-01: „cicha sala
  — BEZ szumu wentylacji i bez buczenia (kontrola pasma < 200 Hz)”, a użyty plik ma w opisie „faint ventilation”. Kuchnia:
  2,8→4,1 dB, garb 180–260 Hz ok. 12 dB nad otoczeniem widma (karta UJ8-20: „bez buczenia lodówki”). PSE: 28,7 dB — OK.

### 3. Timing — OK z jedną poprawką montażową

- Przerwy (obwiednia stemu mowy, szczyt w ramkach 10 ms > −35 dBFS, ≥ 3 ramki): P2-002→003 0,87; 005→006 0,76; 006→007
  0,72; 008→009 0,79; 010→011 0,88; 012→013 0,89; 013→014 0,93; 015→016 0,79; S06-005→006 0,73; S06-007→008 0,70 s —
  wszystkie ≤ 1,0 (T-01 OK; żadna w strefie 0,95–1,0). Dłuższe mają akcję w scenariuszu: 001→002 3,22 („milczy przez
  chwilę”), 016→017 2,94 (Marek wraca), 017→018 3,37 (podnosi Agę), S06-006→007 2,59 („Tomek patrzy na nią”) — OK.
- Okna ust w klipach (z obwiedni, nie z osi): wszystkie mieszczą się w [in, out] klipu; S06-006 1,49–7,41 s w klipie
  UJ9-10 (1,08–8,0) — OK. Ujęcia bez cięć = długości z kart; UJ9-16 = 1 s wg karty — OK. Tempo 1,0 (długości mowy w
  miksie = długości w plikach) — OK.
- **UJ8-03** (out 12,58 z 14): wycięte „opuszcza rękę… czeka” — to cisza między kwestią a odpowiedzią, dozwolone (ECHO-176);
  zapisane „milczy” zostaje w UJ8-04 0–2,0 s. OK. **UJ8-04** (out 8,79 z 10): wydech po kwestii przed odpowiedzią — OK.
- **UJ8-16** (out 5,0 z 7): wycięte 2,0 s **czynności** z karty („4,7–7,0 stuka stosem o blat i bierze go w obie ręce”;
  koniec ujęcia: „stos w obu rękach” — warunek ciągłości do UJ8-18). ECHO-176 zakazuje skracania czynności; T-01 wymaga
  ≤ 1 s między „Jest późno…” a „Wiem. Idę.”. Konflikt jest w karcie, nie w scenariuszu — wymaga zapisanej zmiany karty
  (pkt 4 poprawek), inaczej T-02 = FAIL przy montażu wideo.

### 4. Muzyka

- **Sc. 7 — szwy OK, powtarzalność NIE.** Mapa stemu na plik źródłowy (korelacja okien 0,5 s): 0–47,75 s = źródło
  0–47,75; **47,75–89,50 = źródło 5,9–47,75 (drugi przebieg); 89,50–131,75 = źródło 5,8–48,0 (trzeci przebieg)**;
  131,75–135,5 = fraza 8 jeszcze raz; potem zakończenie 48–60. Ten sam 42-sekundowy odcinek (frazy 2–9) słychać **3 razy
  dosłownie**, frazę 8 — 4 razy (dwa razy w odstępie 4 s: ok. 127,9 i 131,75 s). Rzeczywiste szwy są tylko 4 (47,75; 89,50;
  131,75; 135,50 s), wszystkie w dolinach ok. −68…−72 dBFS stemu, bez trzasku (maks. |Δpróbki| przy szwach −56…−66 dB
  < globalny P99,99 −51 dB; brak skoku HF ponad naturalne ataki) — **szwy niesłyszalne**. Ale: (a) decyzja 9 z
  `ANALIZA_gotowosci_scena7_P2.md` (wydłużenie / pętla / kuchnia bez muzyki) **nie ma odpowiedzi w DECYZJE** — wybrano
  pętlę bez oznaczenia „TYMCZASOWA”; (b) muzyka przechodzi przez cięcie laboratorium → kuchnia („Cięcie. Mieszkanie.
  Inny dzień.”, 94,375 s) bez zmiany, a szew 89,50 s nie leży na cięciu — wzorzec błędu B-205 / A-24.
- **Sc. 8 — OK.** Przenikanie 3 s ok. 46,9–49,9 s: obwiednia stemu (okna 200 ms) leży między poziomami obu źródeł,
  najgłębiej ok. 2 dB pod cichszym (47,5 s) — brak dziury; wejście i zejście 2 s — OK.

### 5. Efekty

- Momenty względem kart (z uwzględnieniem ciszy na początku plików): kreda 0,3/1,85 s, kreda na półkę 0,2, krzesła
  1,3/2,4/0,9/3,5, kartki 3,46, stuk stosu 4,58 (karta 4,7), klamka 0,80, zamknięcie 2,70, kartka 2,38, bieg 0,22/0,31,
  wydruk 2,05, śmiech 4,25; sc. 8: długopis 3,01, krzesło 3,79/2,99, słuchawka 0,46/4,80, klawisze 2,5 — wszystkie ≤ 0,12 s
  od karty — OK (A-11). Rodzaj efektu pasuje do miejsca (lab: kreda/drewniane krzesła/drzwi; kuchnia: łyżka, kartki,
  bieg; PSE: ten sam plik tła i pętla co sc. 6) — OK. Trzasków cyfrowych brak (maks. |Δpróbki| stemu −19/−18 dBFS na
  naturalnych atakach).
- **Łyżka pod mową — FAIL wobec karty.** UJ8-22: „łyżka o garnek (cicho, **nie na słowach**)”; w osi „łyżka w garnku (pod
  kwestią)” 103,26–107,16 s; w 33 z 124 ramek mowy P2-013 (103,79–106,57 s) uderzenia łyżki > −40 dBFS, szczyt −20,7 dBFS
  (ok. 8 dB pod medianą szczytów mowy). Też P2-014 (108,88–109,57 s): szczyt −30 dBFS na słowach.
- Śmiech Agi: Mmax −26 LUFS (mono), poniżej kwestii — OK (A-06); TYMCZASOWY (dec. 7). Efekty TYMCZASOWE oznaczone — OK.
- Do odsłuchu: krzesło obrotowe sc. 8 (szczyt −14,9 dBFS przy celu −42 LUFS, współczynnik szczytu 27 dB — ostry pisk);
  łyżka UJ8-20 szczyt −14,4 dBFS (metaliczne stuknięcia).

### 6. Wymowa — OK z odsłuchem WY-03

- P2-001 „XY/XX”: tekst do generatora był literami („XY”, „XX”), nie fonetycznie — formalnie niezgodne z WY-02 (zapis
  fonetyczny w polu). Struktura głosek (pasmo 3,5–9 kHz vs 0,1–1 kHz, ramki 20 ms) w pliku: XY = samogłoska–zwarcie–[s]–
  samogłoska–zwarcie–samogłoska–zwarcie z wybuchem na końcu = „iks-i-g-rek” (wersja angielska „eks-łaj” nie ma zwarć po
  [s]); XX = [ks]…samogłoska…[ks] = „iks-iks”. Wymowa najpewniej poprawna — **WY-03: odsłuch fragmentu 5,7–8,6 s pliku
  (15,1–18,0 s sceny 7) przez właściciela** przed zamknięciem.
- rs1799945: tekst słownie „er-es jeden siedem dziewięć…” — OK. „Ares IV” → STT „Ares cztery” — OK. „ESA” → „Esa”
  (0,24 s, dwie sylaby) zgodnie z polem „Wymowa” karty sc. 8; WY-02 nadal opisuje ją jako „do decyzji” — do potwierdzenia
  odsłuchem. P2-012: „Wera” = polska wymowa „Vera” — OK.

### 7. Czystość — OK z drobną rozbieżnością

- Commit `0289727`: 60 plików, wyłącznie dodania (A), nic nie nadpisano; największy 11,6 MB (< 90 MB). Brak sekretów
  (`gen_audio016.py`: `KEY = 'proxy-injected'`).
- Kredyty: suma nagłówków w logu = **1061** ≤ 1500 (zgodnie z raportem). Licznik konta w logu: 50 391 → **51 445** (pole
  `razem_z_licznika` = 1054); raport podaje 51 452 / 1061 — końcowego odczytu 51 452 nie ma w logu. Drobne; do sprostowania.
- Płatne generacje tylko audio (ECHO-202/204/205), w limicie 3000/sesję — OK.

## Lista poprawek (ponumerowana)

1. **Poziom mowy na pliku stereo (A-22, główna).** Co: ustawiać i mierzyć mowę na pliku stereo jak wzorzec
   (`ebur128` bez `-ac 1` / bez `mean(1)`), cel −20,5 LUFS; równoważnie: kwestia mono −23,5 LUFS przed rozłożeniem na
   dwa kanały. Gdzie: cała mowa obu scen (sc. 7 9,5–135,4 s; sc. 8 5,5–71,3 s); dziś −18,15 / −18,18. Jak sprawdzić:
   bloki M (400/100 ms) na gotowym FLAC stereo w oknie dialogu, detektor jak `POMIAR_poziomow` sek. 2 → −20,5 ±1,0;
   kontrola krzyżowa: sc. 5 v7 tą samą funkcją = −20,56.
2. **Wyrównanie kwestii (A-16/A-22).** Co: wzmocnienie każdej kwestii liczone na odcinku mowy (nie na całym pliku z ciszą),
   cel −20,5 stereo (zamierzone „cicho”: −22,0). Potrzebne zmiany względem v1 [dB]: P2-001 −3,2; -002 −1,7; -003 −3,5;
   -004 −3,2; -005 −2,6; **-006 −5,8**; **-007 −0,9**; -008 −3,3; -009 −3,3; -010 −3,2; -011 −2,9; **-012 −0,3**; -013 −3,5;
   -014 −2,2; -015 −3,1; -016 −3,4; -017 −3,3; -018 −4,0; S06-001 −3,2; -002 −1,4; **-003 −5,4**; -004 −3,3; **-005 −4,8**;
   -006 −2,3; -007 −2,9; **S06-008 +0,6 (cel −22,0; szczyt wyjdzie −1,0 dBTP — przy regule −1,5 ustawić −22,5)**. Szczyty
   po zmianie ≤ −1,8 dBTP (poza S06-008). Jak sprawdzić: tabela kwestii (stereo, bramkowane) — każda w ±1 LU od celu,
   rozrzut ≤ 2 LU; S06-008 i P2-012 osobno w odsłuchu.
3. **Tło i efekty o tę samą wartość co mowa (A-21/ECHO-199).** Co: stem tła i efektów obniżyć o tę samą globalną poprawkę
   co mowę (ok. −2,4 dB), żeby relacje zostały, a tło wróciło do wzorca sc. 6 (stereo mediana M ok. −61 LUFS w blokach
   ciszy). Muzyka bez zmian (−18,8/−23,2 względem pliku). Jak sprawdzić: mediana M bloków ciszy pliku bez muzyki tą samą
   funkcją dla sc. 6 v4/v5 i sc. 7/8 (różnica ≤ 1 dB); mowa − tło ≥ 33,8 LU.
4. **UJ8-16 — czynność ucięta (ECHO-176/T-02).** Co: albo zapisać w karcie `KARTY_UJEC_P2.md` zmianę „stuka stosem
   (4,6 s) — cięcie 5,0 s; ‘bierze stos w obie ręce’ przeniesione do tła UJ8-17 0–1,5 s (Marek przy blacie)” i dopisać to
   w osi/raporcie jako zmianę karty do akceptacji; albo przywrócić UJ8-16 1:1 (out 7,0; przerwa 010→011 wzrośnie do ok.
   2,9 s — wtedy wymaga zgody właściciela jako wyjątek od T-01). Gdzie: sc. 7 74,46–79,46 s. Jak sprawdzić: karta =
   oś; przerwa 010→011 ≤ 1 s albo zapisany wyjątek; stan „stos w rękach” przed UJ8-18.
5. **Łyżka nie na słowach (karta UJ8-22, A-12).** Co: wyciąć/wyciszyć uderzenia łyżki w odcinkach mowy P2-013 i P2-014
   (mieszanie tylko w pauzach i po kwestii). Gdzie: 103,26–107,16 s i 108,88–109,57 s sceny 7. Jak sprawdzić: w ramkach
   20 ms, gdzie stem mowy > −35 dBFS, stem efektów ≤ −45 dBFS (dziś do −20,7).
6. **Muzyka sc. 7 — powtórzenia i cięcie lab→kuchnia (decyzja 9, B-205/A-24).** Co: nie wysyłać pętli 3× jako wersji
   do odsłuchu bez decyzji 9; przygotować wariant zgodny z propozycją analizy: TM-02 w laboratorium do cięcia 94,375 s
   (maks. 1 powtórzenie, zakończenie frazy na cięciu), a kuchnia (94,375–146,25 s) — albo osobny, dłuższy wariant TM-02
   generowany (ECHO-202/204: muzyka dozwolona), albo same dźwięki kuchni. Oznaczyć muzykę sc. 7 jako TYMCZASOWĄ do
   decyzji 9. Jak sprawdzić: mapa stem→źródło (korelacja okien 0,5 s): żaden odcinek źródła > 6 s nie występuje więcej niż
   2 razy; zmiana muzyki ±0,1 s od 94,375 s; kształt 50/30/50 zachowany.
7. **Tło laboratorium i kuchni (A-14, karta sek. 0 / UJ8-20).** Co: tło lab bez szumu wentylacji — filtr górnoprzepustowy
   ok. 200 Hz albo inny plik ciszy sali; kuchnia — zbić garb 180–260 Hz (półka/HPF) albo inny plik. Gdzie: sc. 7 0–94,4 s
   i 94,4–146,25 s. Jak sprawdzić: RMS pasma < 200 Hz ≥ 15 dB pod pasmem > 200 Hz w stemie tła; odsłuch: brak „buczenia”.
8. **Raport — sprostowanie kredytów.** Co: licznik w logu kończy się na 51 445 (1054 z licznika; 1061 z nagłówków);
   dopisać końcowy odczyt 51 452 do logu albo poprawić raport. Jak sprawdzić: `AUDIO016_koszt_log.json` = raport sek. 7.
9. **Pomiar w raporcie i JSON.** Co: w `pomiar_v2.json` podawać obie wartości (stereo = wzorzec, mono = pomocniczo) i
   porównanie ze sc. 5 v7 tą samą funkcją w tym samym przebiegu. Jak sprawdzić: pole porównania sc. 5 = −20,5 ±0,1.
10. **WY-03 P2-001 i S06-006.** Co: wyciąć fragmenty „XY… XX” (sc. 7 15,1–18,0 s) oraz „ESA” (sc. 8 ok. 61,4–61,9 s)
    jako osobne pliki do odsłuchu właściciela razem z wersją poprawioną. Jak sprawdzić: odpowiedź właściciela w DECYZJE.
11. **Odsłuchy kontrolne przed wysyłką:** P2-008 `_v3` (resztkowa chrypa ok. 19 % ramek, sc. 7 57,7–60,2 s); krzesło
    obrotowe sc. 8 (15,8 s i 76,8 s); łyżka UJ8-20 (94,3–98,5 s); P2-016 kończy się mową w ostatniej ramce (124,81 s,
    brak wybrzmienia — TYMCZASOWA, ale A-04 dopisać do listy decyzji 7).

Po poprawkach 1–7: nowy miks `_v2`, ponowny pomiar własnym narzędziem Evaluatora (te same funkcje co tutaj), dopiero potem
odsłuch właściciela (ECHO-205).

---

# Runda 2 — audyt plików `_v2` (commit `060def2`, raport `PELNE_AUDIO_sc7_sc8_runda2.md`)

Data: 2026-12-07. To samo własne narzędzie co w rundzie 1. Skryptów Operatora nie uruchamiano, płatnych wywołań brak.
Sprawdzone pliki: sc. 7 wariant A (`E01_SCENA07_audio_v2`), wariant B (`_v2_wariantB`) i sc. 8 (`E01_SCENA08_audio_v2`).

## WERDYKT RUNDY 2: **PASS-WITH-NOTES** — gotowe do odsłuchu właściciela

Pliki do odsłuchu:
- `E01_SCENA07_audio_v2.mp3` (wariant A) i `E01_SCENA07_audio_v2_wariantB.mp3` (wariant B) — dwa warianty do decyzji 9;
- `E01_SCENA08_audio_v2.mp3`;
- `odsluch_WY03/`.

Do pakietu dołączyć otwarte punkty z listy uwag niżej (U1–U5).

## Wyniki punktów 1–11 z rundy 1

| Pkt | Wynik v2 (mój pomiar) | Ocena |
|---|---|---|
| 1 mowa stereo | W tym samym przebiegu: **sc. 5 v7 = −20,57 LUFS**. Gotowy miks: sc. 7 A **−20,82**, B **−20,74**, sc. 8 **−20,78**. Bez muzyki: −20,53 / −20,64. | OK (±1) |
| 2 kwestie na GOTOWYM MIKSIE | Mierzone stereo, BS.1770, okno mowy z osi. Sc. 7: kwestie ≥ 1 s od −19,42 do −20,62 (**rozrzut 1,2 LU**); P2-008 („cicho”) −21,65. Sc. 8: kwestie ≥ 1 s od −19,66 do −21,01 (**rozrzut 1,35 LU**). Wartość na miksie = wartość na stemie ±0,2 LU. Wyjątki: patrz U1. | OK |
| 3 tło i efekty | Mediana M bloków ciszy bez muzyki: sc. 7 −60,8, sc. 8 −61,2; **sc. 6 v4 tą samą funkcją −61,1**. Szczyt całości (TP): sc. 7 −1,26 (MP3 −1,52), wariant B −1,29 (MP3 −1,55), sc. 8 −2,48 (MP3 −2,75). Próbki obcięte: 0. Suma stemów = miks (reszta < −129 dB). | OK |
| 4 UJ8-16 | Ujęcie 1:1 (nie ma go na liście przyciętych). Czynność „stuka stosem” (78,58 s) i „bierze w obie ręce” (79,48 s) jest w osi. Przerwa 010→011 = **2,89 s** — patrz U2. Pozostałe pary dialogowe ≤ 0,93 s; sc. 8: 0,82 / 0,72 s. Okna ust mieszczą się w klipach. | OK z uwagą |
| 5 łyżka | Efekty > −45 dBFS w ramkach mowy: sc. 7 tylko 2 ramki przy 129,9 s (−33 dBFS, „wydruk położony na stole” pod P2-017 — zdarzenie z karty UJ8-27, to nie łyżka); sc. 8: 0. Szczyt stemu efektów −18 / −31 dBFS, bez trzasków. | OK |
| 6 muzyka sc. 7 | Szczegóły pod tabelą. | OK |
| 7 tło < 200 Hz | Podział FFT pasm: laboratorium 22,0 dB, kuchnia 21,6 dB, PSE 28,7 dB (próg ≥ 15). Filtr Butterwortha 4. rzędu daje 14,7 / 8,3 dB, bo przepuszcza zbocze 120–250 Hz — to ograniczenie metody, nie tła. W kuchni zostaje garb ok. 200–250 Hz (powyżej progu). | OK z uwagą (odsłuch) |
| 8 kredyty | Runda 1: 1061 (log uzupełniony o odczyt 51 452). Runda 2: nagłówki 499 + muzyka 715 z licznika = **1214** (51 452 → 52 666). Razem **2275 ≤ 3000**. | OK |
| 9 pomiar | `pomiar_v2.json` podaje stereo i mono oraz kontrolę sc. 5 w tym samym przebiegu. | OK |
| 10 WY | Tekst wysłany do generatora: P2-001 „iks igrek”, „iks iks” (Luiza `C8ZVS…`, ten sam głos co dotąd; F0 246 Hz, wcześniej 241). S06-006: „Ares cztery”, „Esa”, „czterdziestu ośmiu” — pełna kwestia z „Z Piotrem też.” (STT); Alicja `ldzFb…`, F0 182 Hz, wcześniej 175. Na końcu plików cisza 0,14 / 0,20 s. Fragmenty do odsłuchu w `odsluch_WY03/`; wariant „E-es-a” tylko do decyzji, nie ma go w miksie. | OK — WY-03 do właściciela |
| 11 drobne | P2-008: zostaje `_v3` (F0 193 Hz, 19 % ramek < 130 Hz; nowe próby v4 nie lepsze, np. 21 %). P2-016: zanik 80 ms do −54 dB, potem cisza. Krzesło obrotowe i łyżka mają szczyty ≤ −30 dBFS. | OK — chrypa P2-008 do odsłuchu |

Muzyka sc. 7 (pkt 6), mapa stemu na plik źródłowy (korelacja okien 0,5 s):
- Laboratorium: 0–48,07 s = źródło 0–48,07; 48,07–89,92 s = frazy 2–9 drugi raz; potem zakończenie. Każdy odcinek źródła
  pojawia się **najwyżej 2×**.
- Zanik do −115 dBFS dokładnie przed cięciem **95,917 s**. Od cięcia: wariant A = plik kuchni (korelacja 0,999), wariant B =
  cisza.
- Poziomy względem pliku: przed −18,80, pod dialogiem w laboratorium −23,30, pod dialogiem w kuchni −23,32, po −18,82 dB.
- Szwy przy 48,07 i 89,92 s wypadają w dolinach ok. −70 dBFS; maks. |Δpróbki| −60,5 / −55,1 dB, poniżej P99,99 = −51,4 dB.
  Brak trzasków.
- Muzyka kuchni `E01_M_scena07_TM02w2_kuchnia_v1.mp3`: 52,06 s, solo fortepian. Dominujące klasy wysokości E-B-C-A, czyli
  a-moll (TM-02 v2: E-C-A). Środek ciężkości widma 269 Hz (TM-02 v2: 297 Hz) — ta sama barwa i rejestr. I −15,1 LUFS,
  TP −1,3, 0 próbek obciętych. Na końcu gładkie wybrzmienie do −93 dB, bez skoków (maks. |Δ| −31,6 dB, TM-02: −29,6).
  Stylem pasuje do TM-02. Artefaktów pomiarem nie widać; zgodność motywu z TM-02 trzeba potwierdzić uchem.

Czystość: commit `060def2` ma 43 pliki dodane i 1 zmieniony — `AUDIO016_koszt_log.json`, dopisany odczyt licznika zgodnie
z pkt 8, co jest zamierzone. Pliki rundy 1 zostały bez zmian. Największy plik 11,6 MB. Brak sekretów (`KEY = 'proxy-injected'`).

## Uwagi (nie blokują odsłuchu; do pakietu dla właściciela)

- **U1. Najkrótsze słowa w pomiarze na miksie** (okno < 0,5 s). P2-006 „Co?” −17,74 (+2,8 LU), S06-005 „Co?” −18,07
  (+2,4), S06-003 „Kiedy?” −19,49 (cel „cicho” −22,0), S06-008 −23,48 (cel −22,0; pauza w środku). Maksimum głośności
  chwilowej M (blok 400 ms) dla tych słów mieści się w zakresie pozostałych kwestii (−16,5…−19,5), więc odchyłka wynika
  głównie z metody, nie z miksu. Odsłuch: sc. 7 44,5 s; sc. 8 34,5 s, 56,5 s, 69,3 s.
- **U2. UJ8-16 1:1.** Przerwa „Jest późno…” → „Wiem. Idę.” wynosi 2,89 s, czyli powyżej T-01 (1 s). Usprawiedliwia ją
  czynność z karty, której nie ma w scenariuszu. Właściciel powinien wiedzieć o tym wyjątku przy odsłuchu (sc. 7 ok. 80,9–83,8 s).
- **U3.** Decyzja 9 (wariant A albo B), WY-03 („XY/XX”, „ESA”, „Esa” albo „E-es-a”) i chrypa P2-008 (sc. 7 57,7–60,2 s)
  zostają otwarte — rozstrzyga je odsłuch właściciela.
- **U4.** W tle kuchni zostaje garb ok. 200–250 Hz (garnek). Pomiarowo mieści się w progu, ale przy odsłuchu sprawdzić, czy
  nie brzmi jak buczenie.
- **U5.** Kwestie i efekty TYMCZASOWE (decyzje 4, 7, 8) — bez zmian względem rundy 1, oznaczone w osi.
