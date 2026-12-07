# E01 ADAM — pomiar poziomów scen 0–6 i wstawki T−10 (ZERO-E01-MIKS-011, runda 1)

| Pole | Wartość |
|---|---|
| Wyzwalacz | ECHO-196: jedno przejście kontrolne przez gotowe sceny 0–6 i T−10 (poziomy muzyki, tła, głośność całościowa) — **najpierw pomiar i propozycja, zmiany dopiero po pokazaniu właścicielowi** |
| Rola | Operator (AutoBot) |
| Numeracja | NOWA (kolejność filmu, `docs/produkcja/NUMERACJA_SCEN_E01.md`): 0, 1, 2, 3, **T−10**, 4, 5, 6 |
| Status | **PROPOZYCJA** — nic nie zostało zmienione ani wyrenderowane. Koszt 0 USD, 0 kredytów |
| Skrypty i surowe wyniki | `media/miks_kontrola/pomiar_poziomow_sc0-6.py` → `pomiar_poziomow_sc0-6.json`; `pomiar_montazu_muzyki_sc4.py` → `.json`; `kontrola_detektora_mowy_T10.py` → `.txt` |
| Wzorce | muzyka i mowa: scena 5 (v7 / podgląd z muzyką v8, ECHO-184); tło: scena 6 v4 (ECHO-185/188) |

Każda liczba w tym dokumencie pochodzi z pomiaru plików w tej rundzie (ffmpeg `ebur128` + numpy). Liczby z plików `.json`
obok scen **nie** były przepisywane; użyte z nich są tylko czasy (pierwsza/ostatnia kwestia, okna) i ścieżki plików.

---

## 1. Pliki zmierzone

| Poz. | Plik obowiązujący (zmierzony jako „całość”) | Wersja z muzyką | Wersja bez muzyki (do mowy, tła, regresji) | Plik muzyki |
|---|---|---|---|---|
| 0 | `E01_ADAM_sceny_finalne/E01_SCENA00_ADAM_Czolowka.mp4` | ten sam (muzyka wpleciona) | **brak** | brak osobnego (fortepian + pad w miksie) |
| 1 | `…/E01_SCENA01_ADAM_Oslo_BSL4.mp4` | `muzyka/E01/podglad/E01_SCENA01_z_muzyka_podglad_v1.mp4` | plik obowiązujący | `E01_M_scena01_TM03_BSL4_v1_CS04.mp3` |
| 2 | `…/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina.mp4` | `…/podglad/E01_SCENA02_z_muzyka_podglad_v3.mp4` | plik obowiązujący | `E01_M_scena02_TM01_terazniejszosc_v1.mp3` |
| 3 | `…/E01_SCENA03_ADAM_Centrum_PSE_Normalna_sroda.mp4` | `…/podglad/E01_SCENA03_z_muzyka_podglad_v2.mp4` | plik obowiązujący | `E01_M_scena03_TM01_poranek_PSE_v1.mp3` |
| T−10 | `…/E01_WSTAWKA_T10_ADAM_serwis_TV_v7.mp4` | ten sam | `media/wstawkaT10/montaz/T10_v7_bez_muzyki.mp4` | `E01_M_wstawkaT10_dzingiel_TV_v2a.mp3` |
| 4 | `…/E01_SCENA04_ADAM_Szpital_Aga.mp4` | `…/podglad/E01_SCENA04_z_muzyka_podglad_v2.mp4` | plik obowiązujący | `E01_M_scena04_montaz_korytarz_sala_v2.mp3` |
| 5 | `…/podglad/E01_SCENA05_z_muzyka_podglad_v8.mp4` (WZORZEC) | ten sam | `…/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4` | `E01_M_scena05_TM02w1_przeszlosc_v1_amoll.mp3` (+ doklejka 1,0 s → 95,75 s) |
| 6 | `…/E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v4.mp4` (WZORZEC TŁA) | ten sam | `media/scena5/montaz/SCENA6_v4_bez_muzyki.mp4` | `E01_M_scena06_TM01_popoludnie_telefon_v1_CS05.mp3` |

## 2. Metody (jedna reguła dla wszystkich pozycji)

- **Całość:** `ffmpeg ebur128=peak=true` na pliku obowiązującym → zintegrowana głośność (LUFS) i true peak (dBTP).
- **Mowa:** bloki 400 ms co 100 ms (głośność chwilowa M z `ebur128`) w pliku **bez muzyki**, w oknie dialogu
  [pierwsza kwestia − 0,3 s; ostatnia + 0,3 s]. Blok = mowa, gdy M ≥ max(P10 okna + 10 LU; P95 okna − 20 LU).
  Poziom mowy = całka BS.1770 (bramki −70 LUFS i −10 LU) po blokach mowy. Detektor energii łapie też głośne efekty
  w oknie dialogu (śmiech, wibracja) — to ograniczenie metody, jednakowe dla wszystkich scen.
- **Tło:** RMS (dBFS, mono) bloków 400 ms pliku bez muzyki w oknie dialogu, które nie są mową i leżą ≥ 0,5 s od każdego
  bloku mowy (cisza między frazami); mediana (+ P10/P90) oraz mediana M w LUFS (do porównania z mową).
- **Muzyka:** regresja jak `media/scena5/montaz/pomiar_muzyki_wzorzec_S5.py`: (z muzyką − bez muzyki) względem pliku muzyki,
  okna przed / pod dialogiem / po (po fade-in 2 s, ±0,2–0,6 s od kwestii). Dodatkowo R² dopasowania i głośność samej
  składowej muzyki (LUFS reszty z − bez) — do porównania „na ucho”.
- **Testy metody:** całka z bloków M = wynik `ebur128` (scena 5 v7: −21,0 vs −21,1; scena 6 v4 bez muzyki: −28,3 vs −28,3;
  scena 2: −28,1 vs −28,1). Detektor mowy vs frazy z osi montażu T−10 (`T10_os_v7.json`, 5 fraz): −23,5 vs **−23,6 LUFS**.
  Scena 4: plik montażowy muzyki względem źródeł zmierzony regresją (R² = 1,0): korytarz **−13,6 dB**, sala **−14,6 dB**.

## 3. Wyniki pomiarów

### 3.1 Głośność całościowa, mowa, tło

| Poz. | Całość: I [LUFS] / TP [dBTP] (plik obowiązujący) | Wersja z muzyką I / TP | Mowa [LUFS] (bloków) | Tło RMS mediana [dBFS] (P10…P90; bloków) | Tło M mediana [LUFS] | Mowa − tło [LU] |
|---|---|---|---|---|---|---|
| 0 | −31,0 / −12,2 | (to samo) | **brak pomiaru** — scena bez mowy (czołówka bez Lektora) | **brak pomiaru** — brak wersji bez muzyki; tło, fortepian i pad w jednym miksie (informacyjnie: mediana RMS całego pliku z muzyką −40,6 dBFS, P10 −160,3 = fragmenty cyfrowej ciszy) | — | — |
| 1 | −23,4 / −9,4 | −25,5 / −9,4 (podgląd v1) | −23,1 (14; jedyna kwestia = szept 1,16 s) | **cyfrowa cisza**: w oknie dialogu 0 bloków ciszy (cała kwestia to 1,2 s); poza oknem 296 bloków, wszystkie próbki = 0 (RMS −240 dBFS, M −163,5) | −163,5 | — (brak tła, decyzja właściciela) |
| 2 | −28,1 / −7,7 | −28,2 / −7,8 (podgląd v3) | −26,4 (349) | −44,6 (−46,2…−37,5; 68) | −42,8 | 16,4 |
| 3 | −28,4 / −9,5 | −31,0 / −9,6 (podgląd v2) | −27,5 (231) | −58,9 (−67,7…−51,4; 85) | −54,4 | 26,9 |
| T−10 | −23,9 / −7,4 | (to samo; bez muzyki −23,6 / −7,4) | −23,5 (148) | −41,9 (−43,4…−39,7; 18) | −41,2 | 17,7 |
| 4 | −24,1 / −3,6 | −24,5 / −3,5 (podgląd v2) | −23,6 (312) | −51,8 (−62,5…−47,1; 192) | −49,7 | 26,1 |
| **5 (wzorzec)** | −22,0 / −2,8 (podgląd v8) | (to samo; v7 bez muzyki −21,1 / −2,6) | **−20,6** (487) | −48,5 (−56,1…−42,7; 261) | −47,9 | 27,3 |
| **6 v4 (wzorzec tła)** | −29,3 / −8,2 | (to samo; bez muzyki −28,3 / −8,3) | −28,0 (347) | **−64,7** (−73,5…−53,3; 93) | **−61,8** | **33,8** |

Mowa zmierzona w wersji z muzyką różni się od powyższej o ≤ 0,3 dB (sc 2: −26,1; sc 3: −27,8; sc 6: −27,7; reszta bez zmian) — muzyka pod dialogiem nie zmienia odczytu mowy.

### 3.2 Muzyka względem pliku muzyki (regresja) i głośność samej muzyki

Format: wzmocnienie dB względem pliku (R²) · głośność składowej muzyki LUFS.

| Poz. | Przed pierwszą kwestią | Pod dialogiem | Po ostatniej kwestii |
|---|---|---|---|
| 0 | **brak pomiaru** — muzyka wpleciona w zaakceptowany miks, brak wersji bez muzyki → regresja niemożliwa | j.w. | j.w. |
| 1 | −35,51 (0,9997) · −54,9 | −40,09 (0,72; okno 0,76 s) · −55,9 | −35,51 (0,9999) · −54,0 |
| 2 | −18,72 (0,998) · −35,4 | −23,23 (0,994) · −37,9 | −18,72 (0,999) · −35,9 |
| 3 | −20,81 (0,999) · −37,9 | −25,33 (0,996) · −40,3 | −20,81 (0,9998) · −32,7 |
| T−10 | dżingiel 0,05–2,75 s: −18,90 (0,996) · −29,3 | nie dotyczy (poza dżinglem bez muzyki, ECHO-166 Q11 B) | nie dotyczy |
| 4 (wzgl. pliku montażowego) | −6,01 (0,9998) · −39,7 | −10,53 (0,984) · −44,5 (korytarz −10,52 · −41,8; sala −10,55 · −48,4) | −6,02 (0,991) · −43,5 |
| 4 (wzgl. źródeł: + −13,6 korytarz / −14,6 sala) | **−19,61** (korytarz) | **−24,12** korytarz, **−25,15** sala | **−20,62** (sala) |
| **5 (wzorzec)** | **−18,84** (0,998) · −38,0 | **−23,19** (0,958) · −40,4 | **−18,73** (0,9998; doklejka −18,73) · −34,6 |
| 6 v4 | −18,85 (0,9998) · −37,8 | −23,21 (0,996) · −39,4 | −18,74 (0,997) · −32,7 |

## 4. Rozjazd głośności całościowej scena 5 (−21,1 / −22,0 LUFS) vs scena 6 (−29,3 LUFS) — wyjaśnienie

- Mowa: scena 5 **−20,6 LUFS**, scena 6 **−28,0 LUFS** → różnica **7,4 dB**, czyli cały rozjazd całości
  (7,2 dB bez muzyki: −21,1 vs −28,3; 7,3 dB z muzyką: −22,0 vs −29,3).
- Muzyka pod dialogiem: −40,4 vs −39,4 LUFS (różnica 1 dB), względem pliku −23,19 vs −23,21 dB — identycznie.
- **Wniosek:** to nie jest różnica ilości mowy/muzyki, tylko **poziom mowy w scenie 6 jest o ok. 7,4 dB niższy**.
  Skutek uboczny: w scenie 6 muzyka jest tylko 11,4 LU pod mową (sc 5: 19,8 LU), więc przy tej samej regule
  „względem pliku” muzyka w scenie 6 słyszalnie bardziej wychodzi na przód.
- Rozrzut mowy w scenach 1–6 i T−10: od −20,6 (sc 5) do −28,0 (sc 6) = **7,4 dB**.

## 5. Propozycje korekty (dB; nic nie zastosowano)

Reguły wyliczenia:
- **mowa:** Δ = −20,6 − mowa (wzorzec sc 5); ograniczenie: true peak po korekcie ≤ −1,0 dBTP (ECHO-165), liczone
  liniowo z obecnego TP pliku obowiązującego (szacunek górny; dokładny TP tylko po renderze). Efekty idą razem z mową.
- **muzyka:** Δ = wzorzec sc 5 (−18,84 / −23,19 / −18,73 dB wzgl. pliku) − pomiar; bez limitera i normalizacji (ECHO-184).
- **tło:** docelowo mowa − tło = **33,8 LU** jak w sc 6 v4, czyli tło_M docelowe = (mowa po korekcie) − 33,8;
  Δ = tło_M docelowe − tło_M obecne (zmiana bezwzględna ścieżki tła).

| Poz. | Δ mowa | Δ muzyka (przed / pod / po) | Δ tło | Uzasadnienie / uwagi |
|---|---|---|---|---|
| 0 | **0** (brak mowy) | **0** (brak pomiaru) | **0** (brak pomiaru) | Czołówka zaakceptowana, bez mowy; muzyki i tła nie da się zmierzyć osobno. Do decyzji: czy całość −31,0 LUFS zostaje obok sceny 1 (−23,4) |
| 1 | **0** (różnica −2,5) | **0 / 0 / 0** (różnica −16,7 / −16,9 / −16,8) | **0** | Szept: −23,1 LUFS przy docelowej mowie −20,6 jest naturalnie 2,5 dB ciszej. Muzyka celowo „na granicy słyszalności” (pełna −29,5 dB, MUZYKA_E01_opis_scen.md sc 1, ECHO-174) — wyjątek od wzorca do potwierdzenia przez właściciela. Laboratorium bez tła (decyzja właściciela) |
| 2 | **+5,8** (TP → ok. −1,9) | **0 / 0 / 0** (różnica −0,12 / +0,04 / −0,01) | **−11,6** (wariant łagodny −6,0) | Mowa 5,8 dB pod wzorcem. Tło ulicy tylko 16,4 LU pod mową (wzorzec 33,8) — najgłośniejsze tło po T−10; ulica/tramwaj są częścią sceny, więc do decyzji wariant pełny lub łagodny |
| 3 | **+6,9** (TP → ok. −2,6) | **+2,0 / +2,1 / +2,1** | **0,0** | Mowa 6,9 dB pod wzorcem. Muzyka 2 dB pod wzorcem (pełna sceny −14,8 zamiast −12,7). Tło po podniesieniu mowy wypada dokładnie na 33,8 LU — tło podnosić się nie powinno razem z mową |
| T−10 | **+2,9** (TP → ok. −4,5) | dżingiel **0** (+0,06) | **−13,2** (wariant łagodny −6,0) | Tło studia 17,7 LU pod mową — nie jest „cichym szumem” w sensie wzorca sc 6. Wstawka świeżo zaakceptowana (ECHO-196) — do decyzji |
| 4 | **+2,5** (pełne +3,0 dałoby TP ok. −0,6) | **+0,9** na cały plik montażowy (korytarz → −18,7 / −23,2; sala → −24,2 / −19,7) | **−5,2** | Mowa 3,0 dB pod wzorcem, ograniczona szczytem do +2,5. Muzyka korytarza 0,8–0,9 dB pod wzorcem; sala celowo 6 dB S-LUFS ciszej (ECHO-178) — ścisła reguła „wzgl. pliku” wymagałaby sali +2,0 / +1,9 (sprzeczne z ECHO-178, do decyzji) |
| **5** | **0** (wzorzec) | **0 / 0 / 0** (wzorzec) | **−6,5** (opcjonalnie) | Tło 27,3 LU pod mową (wzorzec tła 33,8). Scena zaakceptowana („wyszło super”) — tylko jeśli właściciel chce jednolitego tła w całym odcinku |
| **6 v4** | **+7,1** (pełne +7,4 dałoby TP ok. −0,8) | **0 / 0 / 0** | **+7,1** (razem z mową) | Mowa 7,4 dB pod wzorcem — przyczyna rozjazdu z sekcji 4. Tło podnoszone razem z mową, żeby zachować zaakceptowany stosunek 33,8 LU. Muzyka bez zmian wzgl. pliku → po korekcie ok. 18,5 LU pod mową (sc 5: 19,8) |

Głośność całościowa po korektach: **brak pomiaru** — wymaga renderu, którego ta runda zakazuje.

Wariant alternatywny do decyzji (jedno zdanie): zamiast podnosić wszystko do mowy sceny 5 (−20,6), wspólny cel mowy
**−23 LUFS** (sc 5 −2,4 dB z całym miksem) — wtedy żadna scena nie dochodzi do −1 dBTP; korekty mowy: sc 1 +0,1,
sc 2 +3,4, sc 3 +4,5, T−10 +0,5, sc 4 +0,6, sc 5 −2,4, sc 6 +5,0 (tło tą samą regułą względem nowej mowy; obniżenie sceny 5 z całym miksem przesuwa też wzorzec muzyki ECHO-184 o −2,4 dB — dlatego to tylko wariant).

## 6. Sceny bez muzyki i brakujące materiały

**Muzyka w plikach `media/E01_ADAM_sceny_finalne/`:**
- muzyka w pliku obowiązującym: **0** (wpleciona), **6 v4**, **T−10 v7**;
- muzyka tylko w podglądach (`media/muzyka/E01/podglad/`), plik w `sceny_finalne` bez muzyki: **1, 2, 3, 4, 5**
  (dla 5 obowiązuje podgląd v8). Żadna z 8 pozycji nie jest całkiem bez muzyki.

**Korekty wymagające materiałów źródłowych:**
- **Scena 0 — brak stemów do korekty rozdzielnej.** Plik 35 s jest cięciem gotowego miksu 62 s
  (`media/scena0/montaz/skroc_scene0_35s.sh`); składniki istnieją (`SCENA0_audio_FINAL.json`, `media/scena0/tlo/`),
  ale skryptu składającego miks 62 s nie odnaleziono. Korekta całości (jeden gain) — możliwa bez stemów.
- Sceny 1–6 i T−10: osobna korekta mowy / tła wymaga ponownego złożenia audio skryptem montażu (nie gainu na gotowym
  pliku). Skrypty i pliki tła istnieją: sc 2 `narzedzia/zloz_audio_scena1_pod_wideo_v10.py`, sc 3
  `media/scena2/miks_podglad_scena2.py`, sc 4 `media/scena4/montaz/naloz_glos.py`, sc 5 `media/blokP1/montaz/zloz_S5_v7.py`,
  sc 6 `media/scena5/montaz/zloz_S6_v4.py`, T−10 `media/wstawkaT10/montaz/zloz_T10_v7.py`, sc 1 `media/scena3/montaz/zloz_scene3.sh`.
  Sprawdzono istnienie skryptów i plików tła; kompletności wszystkich klipów kwestii nie sprawdzano.
- Scena 6: tło i klawiatura są w jednej pętli (`zloz_S6_v4.py`) — tła nie da się zmienić bez klawiatury (ECHO-188).

## 7. Kryterium binarne

Dla każdej z 8 pozycji raport zawiera całość (LUFS + szczyt), mowę, muzykę, tło — pomiar albo „brak pomiaru + powód” —
oraz propozycję korekty: **PRAWDA**.
