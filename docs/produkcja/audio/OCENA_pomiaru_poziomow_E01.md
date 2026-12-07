# OCENA — pomiar poziomów scen 0–6 i T−10 (ZERO-E01-MIKS-011, runda 1)

| Pole | Wartość |
|---|---|
| Rola | Evaluator (adwokat diabła), niezależny |
| Oceniany materiał | `docs/produkcja/audio/POMIAR_poziomow_E01_sc0-6.md` (commit e521137), skrypty w `media/miks_kontrola/` |
| Werdykt | **PASS-WITH-NOTES** |
| Narzędzia | własne: ffmpeg `ebur128=peak=true` + numpy (bez scipy); skryptów Operatora nie uruchamiano |
| Koszt oceny | 0 USD, 0 kredytów; materiał nie był zmieniany |

Każda liczba poniżej pochodzi z mojego pomiaru. Kolumna „Operator” służy tylko do porównania.

## 1. Które pliki zmierzył Operator i czy są właściwe

- Zgodne z ECHO-196: scena 5 podgląd v8 (wzorzec), scena 6 v4, T−10 v7. Sceny 1–4: najnowsze podglądy (sc1 v1, sc2 v3,
  sc3 v2, sc4 v2) — sprawdziłem, że w `media/muzyka/E01/podglad/` nie ma nowszych.
- **Uwaga 1:** dla scen 1–4 raport nazywa „plikiem obowiązującym” plik bez muzyki z `sceny_finalne`, a podgląd z muzyką
  podaje jako dodatkową kolumnę. Według ECHO-197 (Q33 = A) obowiązuje podgląd z muzyką. Liczby dla obu wersji są w raporcie,
  więc niczego nie brakuje. Do poprawy jest etykieta i to, od którego pliku liczy się true peak (tabela 3).
- Dla scen 1 i 3 głośność całości z muzyką jest **niższa** niż bez niej (sc1 −25,5 wobec −23,4; sc3 −31,0 wobec −28,4).
  Porównałem RMS w 2-sekundowych oknach: w odcinkach z mową oba pliki różnią się o ≤ 1 dB. Spadek wynika z bramki
  względnej BS.1770: muzyka podnosi ciche odcinki ponad bramkę. Mowy nikt nie przyciszył. Dla scen 1–4 trzeba więc
  podawać LUFS całości z podglądu.

## 2. Głośność całości i true peak (tolerancja 0,3 LU)

| Poz. | Plik | Ja: I [LUFS] / TP [dBTP] | Operator | Zgodność |
|---|---|---|---|---|
| 0 | SCENA00 Czołówka | −31,0 / −12,2 | −31,0 / −12,2 | tak |
| 1 | podgląd v1 (fin. bez muz.) | −25,5 / −9,4 (−23,4 / −9,4) | −25,5 / −9,4 (−23,4 / −9,4) | tak |
| 2 | podgląd v3 (fin.) | −28,2 / −7,8 (−28,1 / −7,7) | −28,2 / −7,8 (−28,1 / −7,7) | tak |
| 3 | podgląd v2 (fin.) | −31,0 / −9,6 (−28,4 / −9,5) | −31,0 / −9,6 (−28,4 / −9,5) | tak |
| T−10 | v7 (bez muzyki) | −23,9 / −7,4 (−23,6 / −7,4) | −23,9 / −7,4 (−23,6 / −7,4) | tak |
| 4 | podgląd v2 (fin.) | −24,5 / −3,5 (−24,1 / −3,6) | −24,5 / −3,5 (−24,1 / −3,6) | tak |
| 5 | podgląd v8 (v7 bez muz.) | −22,0 / −2,8 (−21,1 / −2,6) | −22,0 / −2,8 (−21,1 / −2,6) | tak |
| 6 | v4 (bez muzyki) | −29,3 / −8,2 (−28,3 / −8,3) | −29,3 / −8,2 (−28,3 / −8,3) | tak |

## 3. Poziom mowy (LUFS zintegrowany na odcinkach mowy, plik bez muzyki)

Metoda A: odcinki mowy z osi montażu (`S6_os_v4.json`, `S5_os_v7.json` + długości klipów, `T10_os_v7.json`,
`SCENA1_audio_pod_wideo_v10.json`), sklejone i zmierzone `ebur128`.
Metoda B: mój detektor oparty na energii w paśmie 300–3400 Hz w ramkach 50 ms (FFT). Ma 2 progi: P15 + 15 dB i P90 − 15 dB.
Jest inny niż detektor Operatora, który opiera się na M z `ebur128`.

| Poz. | A: oś | B: P15+15 / P90−15 | Operator | Ocena |
|---|---|---|---|---|
| 1 | — | −22,8 / — | −23,1 | zgodne (szept, 2,8 s) |
| 2 | −26,7 | −26,1 / (−27,7*) | −26,4 | zgodne w 0,3 |
| 3 | — | −28,0 / −26,6 | −27,5 | mieści się w rozrzucie metod (±0,7) |
| T−10 | −23,5 | −23,2 / −23,4 | −23,5 | zgodne |
| 4 | — | −23,6 / −23,3 | −23,6 | zgodne |
| **5** | **−20,5** | −20,5 / −20,0 | −20,6 | zgodne |
| **6 v4** | **−27,7** | −28,3 / −27,4 | −28,0 | zgodne w 0,3 |

\* W scenie 2 głośna ulica przechodzi próg P90 − 15 dB (wyszło 56 s „mowy”), więc ten odczyt pomijam.
Na plikach z muzyką i tych samych odcinkach z osi mowa zmienia się o ≤ 0,2 dB (sc2 −26,5; sc5 −20,5; sc6 −27,6; T−10 −23,5).

**Główne twierdzenie potwierdzone.** Według osi montażu mowa w scenie 5 jest o **7,2 dB** głośniejsza niż w scenie 6
(Operator: 7,4). Rozjazd całości bez muzyki wynosi 7,2 LU, a z muzyką 7,3 LU. Przyczyną jest poziom mowy, a nie ilość muzyki.

## 4. True peak po proponowanych podniesieniach mowy

Symulacja: (plik bez muzyki × wzmocnienie) + składowa muzyki (różnica: z muzyką − bez muzyki, próbka do próbki, ta sama
długość). True peak liczyłem `ebur128` na wyniku w float. Tło podnosiłem razem z mową, czyli w wariancie najgorszym
(propozycja tło raczej obniża).

| Poz. | Δ mowy | TP po korekcie (z muzyką) | Limit −1 dBTP |
|---|---|---|---|
| 2 | +5,8 | −1,9 | OK |
| 3 | +6,9 | −2,7 | OK |
| T−10 | +2,9 | −4,5 | OK |
| 4 | +2,5 | **−1,1** (pełne +3,0 → −0,6) | OK, zapas 0,1 dB |
| 6 | +7,1 | **−1,2** (pełne +7,4 → −0,9) | OK, zapas 0,2 dB |

**Uwaga 2:** w scenach 4 i 6 zapas wynosi tylko 0,1–0,2 dB. Ponowne kodowanie AAC może dodać przesterowania między
próbkami. Zalecam zmierzyć TP po renderze, a jeśli przekroczy limit, odjąć 0,3–0,5 dB.

## 5. Blokady

- **Scena 0 — twierdzenie „brak stemów / nie odnaleziono skryptu miksu 62 s” jest NIEPRAWDZIWE (Uwaga 3, najważniejsza).**
  - Miks 62 s składa `narzedzia/zloz_audio_scen.py` (gałąź `'0'`): tło `media/scena0/tlo/tlo_scena0_A_C_62s.mp3`
    + `S0_pianino_A4/Bb4` + `S0_pad_Amoll` (oba w `media/dzwieki_dodatkowe/`). Wynikiem jest `SCENA0_audio_pelne_v2.mp3`.
  - Mój pomiar korelacji: ścieżka `SCENA0_FINAL_wideo_audio.mp4` = `SCENA0_audio_FINAL.mp3` = `pelne_v2`
    (korelacja 0,9999, przesunięcie 0 próbek).
  - Z tego pliku `skroc_scene0_35s.sh` tnie czołówkę 35 s.
  - Wniosek: muzykę i tło da się korygować osobno (ponowne złożenie i cięcie, koszt 0).
  - Obserwacja poboczna: `zloz_audio_scena0_v3.py` (nuty pod faktyczne cięcia) **nie** trafił do pliku finalnego
    (korelacja 0,65). Do wyjaśnienia przez Orkiestratora, poza tym tematem.
- **Scena 6 — prawda.** `zloz_S6_v4.py`: „tło sali (S2_tlo_biuro_bez_buczenia: same klawiatury, nie da się ich oddzielić)”;
  `S6_os_v4.json`: „klawiatura wpleciona w pętlę tła”.

## 6. Allowlista i koszty

`git show --name-status e521137` pokazuje 7 plików, wszystkie dodane (A), wyłącznie w `docs/produkcja/audio/`
i `media/miks_kontrola/`. Żaden plik scen, podglądów ani w `media/E01_ADAM_odcinki/` nie został zmieniony.
W skryptach nie ma wywołań API. Koszt 0 potwierdzony.

## 7. Do poprawy (runda 2 lub notatka przy pokazaniu właścicielowi)

1. Sekcja 6 raportu: usunąć blokadę sceny 0 i wskazać `narzedzia/zloz_audio_scen.py` jako źródło miksu.
2. Dla scen 1–4 jako plik obowiązujący wskazać podgląd z muzyką (ECHO-197) i od niego liczyć TP.
3. Przy scenach 4 i 6 dopisać, że zapas TP jest mały i trzeba go sprawdzić po renderze.

---

# Runda 2 (ECHO-199, Q34 = A) — ocena wykonania, commit 3ac3d08

**Werdykt ogólny: PASS-WITH-NOTES.** Wszystkie liczby z mojego pomiaru: ffmpeg `ebur128`, `md5`, `showspectrumpic` + numpy.
Skryptów Operatora nie uruchamiałem.

Wersje porównywane: „stara” = sc 1–4 podglądy z muzyką (v1/v3/v2/v2), T−10 v7, sc 6 v4; „nowa” = `_v2` / v8 / v5.

## R2.1 Wyniki per scena

| Poz. | Mowa nowa [LUFS] (stara) | Wzmocnienie mowy na kwestię, pasmo 300–3400 Hz [dB] | Muzyka w przerwach [dB] | Tło [dB] | I / TP [LUFS / dBTP] | MD5 obrazu = źródło | Audio = obraz [s] | Ocena |
|---|---|---|---|---|---|---|---|---|
| 1 | −20,5 (−22,8), detektor | +2,0 (1 kwestia) | 0,00 | cyfrowa cisza | −22,3 / −7,1 | tak | 44,500 = 44,500 | **PASS** |
| 2 | −20,6 (−26,5), oś v10 | +4,1…+6,3 (13 kwestii) | −0,03 / −0,03 / −0,04 | przed 1. kwestią **−5,9**; przerwy −1,3, po ostatniej −3,0 ¹ | −22,6 / −1,9 | tak | 81,041 ≈ 81,042 | **PASS-WITH-NOTES** |
| 3 | −19,9 (−26,4), detektor ścisły ² | +6,4…+6,8 (14 kwestii) | −0,02 | −0,14 | −23,1 / −3,0 | tak | 62,210 = 62,210 (przycięte) | **PASS** |
| T−10 | −20,6 (−23,5), oś v7 | +2,9…+3,0 (5 fraz) | dżingiel −0,12 | przed **−5,9**, po −5,6 | −21,1 / −4,7 | tak (= v7) | 23,500 = 23,500 | **PASS** |
| 4 | −20,5 (−23,5), detektor | +2,6…+3,1 (15 kwestii) | 0,00 / −0,01 | −0,01 | −21,2 / −3,2 | tak | 72,500 = 72,500 | **PASS** |
| 5 (wzorzec) | −20,5, oś v7 | — | — | — | −22,0 / −2,8 | — | — | odniesienie |
| 6 | −20,6 (−27,6), oś v4 | +6,1…+7,1 (14 kwestii) | −0,01 / −0,01 / −0,01 | −0,06 / −0,01 / −0,10 | −22,0 / **−1,1** | tak (= v4) | 73,041 ≈ 73,042 | **PASS-WITH-NOTES** |

Muzyka i tło liczone regresją nowego pliku na [składowa muzyki = stara z muzyką − stara bez muzyki; stara bez muzyki]
w oknach bez mowy (≥ 0,5 s od kwestii), R² ≥ 0,95. W oknach z mową regresja muzyki jest zaburzona przez mowę, więc jej nie oceniam.
Mowa we wszystkich scenach mieści się w −20,5 ±1,0 LUFS i odpowiada scenie 5 (−20,5).

¹ Sc 2: przed pierwszą kwestią czyste tło spadło o −5,9 dB, R² 0,996. W przerwach i po ostatniej kwestii są też efekty
  (śmiech, kroki), których nie ściszano, dlatego spadek jest mniejszy. Na ucho trzeba sprawdzić, czy efekty nie wybijają się teraz ponad tło.
² Sc 3: luźny detektor (P15 + 15 dB) wziął 16 odcinków bez mowy (korelacja dodatku ≈ 0) i dał −21,9, bo bramka objęła muzykę.
  Na samych odcinkach mowy jest −19,9. Stara mowa z rundy 1 (−27,5 ±0,7) plus zmierzone +6,4…+6,8 dB daje −20,7…−21,1.
  Wynik mieści się w tolerancji każdą metodą opartą tylko na mowie.

## R2.2 True peak i przester (pkt 4)

Szczyt w próbkach i mój szczyt po nadpróbkowaniu ×8 (FFT) zgadzają się z TP z `ebur128` co do 0,01 dB. Żadna scena nie ma
próbek |x| ≥ 0,999. **Scena 6: −1,09 dBTP**, bez klipów i bez przesteru między próbkami. Zapas wynosi jednak tylko 0,09 dB, a każde
ponowne kodowanie AAC (np. składanie części, ECHO-200) może go przekroczyć. Po złożeniu części trzeba zmierzyć TP sceny 6 jeszcze raz.

## R2.3 Dublowanie / fazowanie mowy (pkt 7)

Dla każdej kwestii zrobiłem 3 testy:
- **Opóźnienie:** liczyłem korelację wzajemną D = nowy − stary ze starym miksem. Maksimum zawsze wypada na 0 próbek, korelacja 0,87–0,99
  (sc 2 kwestie 52,9 s i 69,3 s: 0,77 / 0,66, bo w starym miksie jest tam głośna ulica i muzyka). Nie ma echa ani przesunięcia.
- **Grzebień:** liczyłem cepstrum stosunku widm nowy/stary w paśmie 200–8000 Hz. Indeks grzebienia (pik / mediana) w kwestiach wynosi
  2,7–58,6. Syntetyczne dublowanie tej samej kwestii (kopia opóźniona o 0,7 ms, to samo G) daje 200–8350, czyli 1–2 rzędy
  wielkości więcej. Nie ma struktury grzebieniowej.
- **Spektrogram:** porównałem stary i nowy fragment (sc 2 69,0–71,2 s, najsłabsze dopasowanie; sc 6 47,2–52,2 s, najwyższy indeks).
  Struktura formantów i harmonicznych jest ta sama, tylko jaśniejsza. Nie widać rozmycia, podwójnych przejść ani wycięć.
- Ograniczenie: nie słuchałem nagrań uchem. Rozrzut wzmocnienia kwestii w sc 2 (+4,1…+6,3) zgadza się z niskim dopasowaniem
  części kwestii (Marta przez telefon, 017). Te kwestie są ok. 1–2 dB poniżej reszty, ale mowa całej sceny osiąga cel.

## R2.4 T−10 v8 (pkt 8)

- Obraz: MD5 strumienia wideo jest równy v7.
- Dżingiel: przed pierwszą frazą muzyka wynosi −0,12 dB względem v7, a tło −5,9 dB.
- Fraza „wu-ha-o” (15,4–21,0 s): dodatek D jest skorelowany ze starą frazą w 0,965 przy opóźnieniu 0, wzmocnienie +3,0 dB,
  indeks grzebienia 23 (syntetyczne dublowanie: 6335). To to samo nagranie, tylko głośniej.

## R2.5 Allowlista (pkt 5–6)

Commit 3ac3d08 dodaje nowe wersje obok starych, niczego nie nadpisuje. Zmienia tylko raport, a skrypty i JSON dodaje
w `media/miks_kontrola/`. `media/E01_ADAM_odcinki/` nie jest ruszany. Scena 0 jest bez zmian. Pomiarów sceny 0 z rundy 2
nie weryfikowałem, to decyzja orkiestratora.
