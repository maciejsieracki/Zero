# Scena 5 (Vera, UW, Dąbrowski) — plan skrócenia pauz w dialogu (ECHO-172)

Temat: ZERO-E01-MONTAZ-005-pauzy-scena5. Zasada (ECHO-172, B-133/B-134, checklista A-09): w wymianie dialogowej
odpowiedź zaczyna się ≤ 1,0 s po końcu poprzedniej kwestii; dłuższa przerwa tylko tam, gdzie scenariusz zapisuje
czynność lub ciszę (cytat w tabeli). Wykonanie wyłącznie ponownym montażem istniejących klipów (koszt 0).

## 1. Pomiar stanu obecnego (film `media/E01_ADAM_sceny_finalne/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski.mp4`, 134,0 s)

Metoda (jak w `media/muzyka/E01/podglad/miks_muzyka_pod_scene.py`): każdy plik kwestii odnaleziony korelacją w ścieżce
gotowego filmu (r = 0,81–0,96; wszystkie +5 ms względem `media/blokP1/montaz/S5_audio_podglad.json` — stałe opóźnienie
kodera AAC); początek/koniec mowy = obwiednia RMS 10 ms, próg −35 dB względem maksimum pliku kwestii.

| # | Kwestia | Kto | Mowa od–do [s sceny] | Ujęcie (klip) | Mowa w klipie [s] |
|---|---|---|---|---|---|
| 001 | „Przepraszam… gabinet profesora Dąbrowskiego? Numer…” | Vera | 6,005–10,095 | UJ3-02 (UJ3-02_v3) | 2,005–6,095 |
| 002 | „Drugie piętro, w lewo, ostatnie drzwi.” | Studentka | 15,005–17,615 | UJ3-03 | 2,005–4,615 |
| 003 | „Dziękuję bardzo.” | Vera | 20,745–21,805 | UJ3-04 (_v2) | 1,745–2,805 |
| 004 | „Vera Strand?” | Dąbrowski | 36,745–37,715 | UJ3-06/07 (_v3) | 5,745–6,715 |
| 005 | „Tak. Przyjechałam na — stypendium…” | Vera | 43,505–52,155 | UJ3-08 (_v2) | 2,505–11,155 |
| 006 | „Doktorem. Jeszcze nie profesorem. Wejdź.” | Dąbrowski | 54,975–58,435 | UJ3-09 (_v2) | 1,975–5,435 |
| 007 | „Czytałem propozycję. Ciekawe podejście.” | Dąbrowski | 69,005–71,775 | UJ3-11 | 3,005–5,775 |
| 008 | „Dziękuję.” | Vera | 75,925–77,015 | UJ3-12 | 1,925–3,015 |
| 009 | „Mówię »ciekawe«… każdy krok.” | Dąbrowski | 80,505–89,875 | UJ3-13 (_v2) | 1,505–10,875 |
| 010 | „Rozumiem.” | Vera | 93,905–95,025 | UJ3-14 | 2,905–4,025 |
| 011 | „Po polsku mówisz dobrze…” | Dąbrowski | 99,195–101,975 | UJ3-15 (_v2) | 2,195–4,975 |
| 012 | „Uczyłam się przed wyjazdem… z Polski.” | Vera | 105,495–109,815 | UJ3-16 (_v3) | 1,495–5,815 |
| 013 | „W takim razie — zaczynamy.” | Dąbrowski | 118,475–120,225 | UJ3-18 (_v2) | 1,475–3,225 |

Przyczyna pauz: każdy klip ma zapas przed oknem ust (1,5–2,9 s) i po nim (1–3 s), a montaż (`zloz_wideo_S5_podglad.sh`)
bierze klipy od klatki 0 do pełnej długości karty. Skrócenie = przesunięcie punktu wejścia (in) i wyjścia (out) klipów.

## 2. Luki i plan

Ruch ust sprawdzony klatka po klatce (24 kl/s, wycinki twarzy) przy każdym planowanym cięciu; punkt cięcia = pełna
klatka. „Ogon” = out − koniec mowy w klipie, „głowa” = początek mowy − in.

| Luka | Kto → kto | Teraz [s] | Uzasadnienie w scenariuszu (cytat) | Cięcie (klip: in → out) | Plan [s] |
|---|---|---|---|---|---|
| L1 001→002 | Vera → Studentka | 4,91 | „Przepraszam… gabinet profesora Dąbrowskiego? Numer…” — urwane zdanie; SCENOPIS WG FILMU: „przy "Numer" wskazuje palcem miejsce na mapie; studentka pochyla się i zerka na mapę (ECHO-136)” | UJ3-02 out 7,125 (usta Very w klipie ruszają się do 7,09 s mimo końca dźwięku 6,10 s — cięcie wcześniej ucięłoby ruch ust); UJ3-03 in 1,792 (usta studentki od 1,92) | ≈ 1,24 |
| L2 002→003 | Studentka → Vera | 3,13 | brak — dyskusja | UJ3-03 out 4,958 (usta zamknięte od 4,4); UJ3-04 in 1,292 (usta od 1,91) | ≈ 0,80 |
| L3 003→004 | Vera → Dąbrowski | 14,94 | „Idzie. Zatrzymuje się przed drzwiami. Puka.” / „Otwiera MAREK DĄBROWSKI […] Przez sekundę wygląda, jakby zapomniał, że ktoś miał przyjść.” | UJ3-04 do końca (składanie mapy — SCENOPIS: „składa mapę na pół”), UJ3-05 bez zmian, UJ3-06/07 in 0,5 (0–1 s: zamknięte drzwi, „nic się nie dzieje”) | ≈ 14,44 |
| L4 004→005 | Dąbrowski → Vera | 5,79 | brak — pytanie i odpowiedź | UJ3-06/07 out 7,042 (usta zamknięte od 6,67); UJ3-08 in 2,0 (usta Very w obrazie od 2,07) | ≈ 0,83 |
| L5 005→006 | Vera → Dąbrowski | 2,82 | „(patrzy na nią przez chwilę)” — mimo to ≤ 1 s | UJ3-08 out 11,5 (usta zamknięte od 10,9); UJ3-09 in 1,417 (usta od 1,99) | ≈ 0,90 |
| L6 006→007 | Dąbrowski → Dąbrowski | 10,57 | „Wchodzi. Gabinet: książki wszędzie […]” / „DĄBROWSKI (zagarniając ze stołu miejsce)”; SCENOPIS: „Vera wchodzi, PRAWĄ ręką zamyka drzwi (62,4) […] Dąbrowski obchodzi biurko, stawia kubek (63,3)”, „zsuwa papiery na bok” | UJ3-09 out 6,417 (krok w tył zrobiony do 6,2); UJ3-10 out 5,0 (kubek odstawiony do 4,25); UJ3-11 in 0 (papiery 0,3–2,3) | ≈ 8,99 |
| L7 007→008 | Dąbrowski → Vera | 4,15 | brak | UJ3-11 out 6,083 (usta zamknięte od 5,54); UJ3-12 in 1,458 (usta od 2,09) | ≈ 0,78 |
| L8 008→009 | Vera → Dąbrowski | 3,49 | brak | UJ3-12 out 3,333 (usta zamknięte od 2,84); UJ3-13 in 1,042 (usta od 1,52) | ≈ 0,78 |
| L9 009→010 | Dąbrowski → Vera | 4,03 | brak | UJ3-13 out 11,208 (usta zamknięte od 11,06); UJ3-14 in 2,458 (usta od 2,93) | ≈ 0,78 |
| L10 010→011 | Vera → Dąbrowski | 4,17 | „(patrzy na nią)” — mimo to ≤ 1 s | UJ3-14 out 4,333 (usta zamknięte od 3,84); UJ3-15 in 1,667 (usta od 2,21) | ≈ 0,84 |
| L11 011→012 | Dąbrowski → Vera | 3,52 | brak | UJ3-15 out 5,292 (usta zamknięte od 4,7); UJ3-16 in 1,042 (usta od 1,44) | ≈ 0,77 |
| L12 012→013 | Vera → Dąbrowski | 8,66 | „Dąbrowski kiwa głową. Coś w jego twarzy -- nie ocena. Bardziej: zainteresowanie.” | UJ3-16 out 6,542 (usta Very w obrazie do ok. 6,43); UJ3-17 1,167 → 3,5 (kiwnięcie ok. 1,8–2,9); UJ3-18 in 1,208 | ≈ 3,33 |

Po cięciu w dialogu (L2, L4, L5, L7–L11) luki 0,77–0,90 s. Dłuższe zostają tylko z cytatem: L1 ≈ 1,24 (urwane „Numer…”
i zerknięcie na mapę; ograniczenie: ruch ust w klipie), L3 (chodzenie, pukanie, drzwi), L6 (wejście do gabinetu),
L12 (kiwnięcie głową). Bez zmian: UJ3-01, UJ3-05, UJ3-19, UJ3-20; początek UJ3-02 (przed pierwszą kwestią).

Długość sceny: 134,0 s → ok. 98,3 s (19 tych samych klipów, inne punkty in/out).

## 3. Lip sync i dźwięk

- Każda kwestia i każdy efekt jest przypięty do swojego klipu: nowy czas = nowy start klipu + (czas w klipie − in).
  Przesunięcie dźwięku względem obrazu klipu zostaje dokładnie takie, jak w filmie przyjętym przez właściciela
  (ECHO-144) — zmienia się tylko położenie klipu na osi. Cięcia na pełnych klatkach (1/24 s).
- Kontrola po montażu (na pliku v2): (a) każdy plik kwestii odnaleziony korelacją w nowym audio, porównany z czasem
  oczekiwanym; (b) obraz: klatka v2 w środku każdej kwestii porównana z klatkami v1 w oknie ±3 klatek — najlepsze
  dopasowanie musi wypaść w przesunięciu 0; łączny błąd > 40 ms = FAIL; (c) początek i koniec każdej kwestii zmierzone
  w audio v2 (próg −35 dB) — długość mowy jak w v1 (żadna sylaba nie ucięta).
- Tło: ten sam pogłos/atmosfera sceny (`S3_tlo_korytarz_uczelni…` do początku UJ3-10, potem `S3_tlo_gabinet…`)
  rozłożony ciągle na nowej osi — bez dziur w miejscach cięć. Efekty wypadające poza nowy zakres klipu: brak
  (wszystkie zostają w przyciętych klipach; zamknięcie drzwi 2,4 s i kubek 3,3 s w UJ3-10 mieszczą się w 0–5,0 s).
- Napis „WARSAW. 40 YEARS AGO” 0,5–4,5 s bez zmian (`narzedzia/napis_czasu.sh`).
- Muzyka: ponowny miks do nowych czasów pierwszej i ostatniej kwestii, doklejka frazy tak jak w v2 (0,275 s po końcu
  ostatniej kwestii). Poziomy wg ECHO-173 (zmiana w trakcie tematu, zastępuje 100/50/100 z ECHO-165): 50% / 30% / 50%
  dotychczasowej pełnej głośności (−18,72 / −23,16 / −18,72 dB wzgl. pliku muzyki); nakładka
  `media/blokP1/montaz/miks_muzyka_S5_v3.py` na `miks_muzyka_pod_scene.py` (pomiar i kontrola bez zmian).

## 4. Wyniki (wersje nowe; stare pliki bez zmian)

- Wideo: `media/E01_ADAM_sceny_finalne/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v2.mp4`, oś: `media/blokP1/montaz/S5_os_v2.json`,
  skrypt: `media/blokP1/montaz/zloz_S5_v2.py`.
- Podgląd z muzyką: `media/muzyka/E01/podglad/E01_SCENA05_z_muzyka_podglad_v3.mp4` (+ `.json`).

## 5. Miejsca do decyzji (bez kosztów nic nie generuję)

- **L1 (≈ 1,24 s, cytat jest).** Jeśli ma być ≤ 1,0 s: wariant B — cięcie UJ3-02 na 6,45 s, gdy usta Very jeszcze się
  ruszają bez dźwięku (dziś ruszają się tak przez ok. 1 s po końcu kwestii) — koszt 0, ryzyko „uciętego w pół słowa”
  obrazu; wariant C — nowy klip UJ3-02 (9 s × ok. 0,0675 USD/s ≈ 0,61 USD) z oknem ust kończącym się z dźwiękiem.
  Domyślnie wykonuję wariant A (cięcie po zamknięciu ust). DECISION_REQUIRED tylko, jeśli właściciel chce ≤ 1 s także tu.
- **L3, wnętrze UJ3-06/07.** Po otwarciu drzwi Dąbrowski stoi ok. 3,3 s w milczeniu (scenariusz: „Przez sekundę”).
  Skrócenie wymagałoby cięcia w środku statycznego ujęcia (przeskok obrazu) albo nowego klipu (10 s ≈ 0,68 USD).
  Nie jest to luka między pytaniem a odpowiedzią — zostawiam; do decyzji właściciela.

## 6. Wykonanie i pomiar na gotowym pliku v2 (2026-12-07)

Pomiar w audio pliku `E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v2.mp4` (98,29 s), szczegóły: `media/blokP1/montaz/S5_v2_kontrola.json`.

| Luka | v1 [s] | v2 [s] | Wynik |
|---|---|---|---|
| L1 Vera → Studentka | 4,91 | 1,243 | > 1 s, cytat (sek. 2) |
| L2 Studentka → Vera | 3,13 | 0,797 | OK |
| L3 Vera → Dąbrowski (drzwi) | 14,94 | 14,440 | cytat |
| L4 Dąbrowski → Vera | 5,79 | 0,832 | OK |
| L5 Vera → Dąbrowski | 2,82 | 0,903 | OK |
| L6 wejście do gabinetu | 10,57 | 8,987 | cytat |
| L7 Dąbrowski → Vera | 4,15 | 0,775 | OK |
| L8 Vera → Dąbrowski | 3,49 | 0,781 | OK |
| L9 Dąbrowski → Vera | 4,03 | 0,780 | OK |
| L10 Vera → Dąbrowski | 4,17 | 0,837 | OK |
| L11 Dąbrowski → Vera | 3,52 | 0,770 | OK |
| L12 Vera → Dąbrowski (kiwnięcie) | 8,66 | 3,327 | cytat |

- Kwestie: długość mowy każdej z 13 kwestii w v2 = v1 (co do 10 ms) — żadna nie ucięta.
- Synchronizacja: sekwencja klatek każdej kwestii v2 vs v1 — najlepsze dopasowanie 0 klatek dla 13/13; położenie
  dźwięku względem v1 ±0,4 ms; łączny błąd maks. 0,73 ms (próg 40 ms) — PASS.
- Tło: v1 miał dziurę na granicy korytarz/gabinet (−90 dBFS w 60,0 s, dwa wyciszenia stykały się); w v2 przenikanie
  1 s — minimum RMS (50 ms) w całej scenie −58,8 dBFS.
- Muzyka v3 (50/30/50): odczytane z pliku wzmocnienia −18,85 / −23,19 / −18,73 dB; różnica 50→30: 4,4 dB (LUFS
  krótkoterminowe), 4,34 / 4,46 dB (regresja) — oczekiwane 4,4 ± 0,2; dialog względem pliku sceny przesunięcie 0 próbek.

## Runda 2 (ECHO-176) — v3: skrócona wyłącznie cisza między kwestią a odpowiedzią

Właściciel odrzucił v2: „nie miałeś skracać scen, których nie ma dialogów, na przykład przejście. One mają być tej samej
długości.” W v2 skrócone były L3 (początek UJ3-06/07), L6 (koniec UJ3-09, koniec UJ3-10), L12 (koniec UJ3-16, UJ3-17,
początek UJ3-18) i koniec UJ3-02 (studentka zerka na mapę). Koniec UJ3-04 (składanie mapy) był w v2 pełny jak w v1
(klatki do 168) — skrócony był tylko początek UJ3-04 i koniec UJ3-03 (cisza w wymianie L2), co zostaje.

Zasada v3: cięcia tylko w ujęciach rozmowy, na ciszy między końcem kwestii a początkiem odpowiedzi; wszystkie ujęcia
i fragmenty bez dialogu 1:1 jak w v1. Skrypt `media/blokP1/montaz/zloz_S5_v3.py`, oś `S5_os_v3.json`, kontrola
`S5_v3_kontrola.json`; film `media/E01_ADAM_sceny_finalne/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v3.mp4` (107,58 s);
muzyka 50/30/50: `media/muzyka/E01/podglad/E01_SCENA05_z_muzyka_podglad_v4.mp4` (+ `.json`). v2 bez zmian.

Luki (zmierzone w audio v3):

| Luka | Kto → kto | v1 [s] | v3 [s] | Rodzaj |
|---|---|---|---|---|
| L1 | VERA -> STUDENTKA | 4,910 | 3,118 | akcja (koniec UJ3-02, 1:1) + skrocona cisza na poczatku UJ3-03 |
| L2 | STUDENTKA -> VERA | 3,130 | 0,797 | wymiana zdan - skrocona cisza |
| L3 | VERA -> DABROWSKI | 14,940 | 14,940 | akcja - 1:1 jak v1 |
| L4 | DABROWSKI -> VERA | 5,790 | 0,832 | wymiana zdan - skrocona cisza |
| L5 | VERA -> DABROWSKI | 2,820 | 0,903 | wymiana zdan - skrocona cisza |
| L6 | DABROWSKI -> DABROWSKI | 10,570 | 10,570 | akcja - 1:1 jak v1 |
| L7 | DABROWSKI -> VERA | 4,150 | 0,775 | wymiana zdan - skrocona cisza |
| L8 | VERA -> DABROWSKI | 3,490 | 0,782 | wymiana zdan - skrocona cisza |
| L9 | DABROWSKI -> VERA | 4,030 | 0,780 | wymiana zdan - skrocona cisza |
| L10 | VERA -> DABROWSKI | 4,170 | 0,836 | wymiana zdan - skrocona cisza |
| L11 | DABROWSKI -> VERA | 3,520 | 0,770 | wymiana zdan - skrocona cisza |
| L12 | VERA -> DABROWSKI | 8,660 | 8,660 | akcja - 1:1 jak v1 |

Fragmenty bez dialogu — długość v1 vs v3 (zmierzone: granice = koniec/początek mowy w audio i cięcia ujęć; obraz
porównany klatka po klatce z v1, maks. MSE na klatkę; przesunięcie o 1 klatkę daje MSE rzędu 5–160):

| Fragment | v1 [s] | v3 [s] | Różnica [ms] | Obraz (maks. MSE) | Równe ±1 klatka |
|---|---|---|---|---|---|
| poczatek sceny do 001 (UJ3-01, poczatek UJ3-02) | 6,005 | 6,005 | 0,0 | 0,0 | tak |
| L1 czesc akcji: po 001 do konca UJ3-02 (studentka zerka na mape) | 2,905 | 2,905 | 0,0 | 0,56 | tak |
| L3: po 003 do 004 (skladanie mapy, przejscie, pukanie, drzwi) | 14,940 | 14,940 | 0,0 | 1,01 | tak |
| w tym: po 003 do konca UJ3-04 (skladanie mapy) | 4,195 | 4,195 | 0,0 | 1,01 | tak |
| w tym: UJ3-05 (przejscie, pukanie) | 5,000 | 5,000 | 0,0 | 0,0 | tak |
| w tym: UJ3-06/07 do 004 (drzwi, sekunda zaskoczenia) | 5,745 | 5,745 | 0,0 | 0,28 | tak |
| koniec UJ3-09 po 006 (krok w tyl) | 1,565 | 1,565 | 0,0 | 0,74 | tak |
| UJ3-10 (wejscie, drzwi, kubek) | 6,000 | 6,000 | 0,0 | 0,0 | tak |
| L6 calosc: po 006 do 007 (z zagarnianiem papierow) | 10,570 | 10,570 | 0,0 | 0,74 | tak |
| L12: po 012 do 013 (UJ3-16 po kwestii, kiwniecie UJ3-17) | 8,660 | 8,660 | 0,0 | 0,52 | tak |
| po 013 do konca sceny (fotel, siadanie, zeszyt, pioro) | 13,775 | 13,775 | 0,3 | 0,0 | tak |

- L1 = 3,118 s: część akcji (koniec UJ3-02, 2,905 s) 1:1; skrócona tylko cisza na początku UJ3-03 (studentka stoi,
  usta zamknięte) z 2,005 do 0,213 s. Cytat: SCENOPIS „studentka pochyla się i zerka na mapę (ECHO-136)”.
- Kwestie nieucięte (długość mowy v3 = v1): tak. Synchronizacja vs v1: maks. 0,73 ms (0 klatek, 13/13) — PASS.
- Tło: przenikanie korytarz/gabinet 1 s jak w v2 (w v1 dziura −90 dBFS); min. RMS 50 ms w scenie −59,1 dBFS.
- Muzyka v4: wzmocnienia odczytane z pliku −18,85 / −23,19 / −18,73 dB, różnica 50→30 4,5 dB (LUFS), 4,34/4,46 dB
  (regresja); dialog względem pliku sceny przesunięty o 0 próbek.

## Runda 3 (ECHO-177, ocena v3: FAIL) — v4

Poprawki: (1) Q21 A — L1 w całości jak v1: UJ3-03 od klatki 0 (przywrócone v1 13,00–14,79 s: studentka stoi i milczy
przed odpowiedzią); (2) dwie luki graniczne z oceny (v3 ok. 62,4 s = L8 po „Dziękuję.”, ok. 74,5 s = L10 po „Rozumiem.”)
skrócone tak, by przy pomiarze do końca wybrzmienia (−45 dB) były wyraźnie < 0,9 s: L8 — UJ3-12 out 3,333 → 3,167 s
(usta zamknięte od 2,84; wybrzmienie do 3,085), UJ3-13 in 1,042 → 1,167 s (usta od 1,52); L10 — UJ3-15 in 1,667 → 1,917 s
(usta od 2,21). Wybrzmienie nie jest ucinane (dźwięk kwestii biegnie niezależnie od cięcia obrazu; luka −45 dB > 0).
(3) Pozostałe cięcia jak v3; milczenie po otwarciu drzwi jak v1. Skrypt `media/blokP1/montaz/zloz_S5_v4.py`, oś
`S5_os_v4.json`, kontrola `S5_v4_kontrola.json`; film `E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v4.mp4` (108,83 s);
muzyka 50/30/50 `media/muzyka/E01/podglad/E01_SCENA05_z_muzyka_podglad_v5.mp4` (+ `.json`). v2 i v3 bez zmian.

| Luka | Kto → kto | v1 [s] | v4 [s] (−35 dB) | v4 [s] do końca wybrzmienia (−45 dB) | Wynik |
|---|---|---|---|---|---|
| L1 | VERA -> STUDENTKA | 4,910 | 4,910 | 4,880 | OK =v1 |
| L2 | STUDENTKA -> VERA | 3,130 | 0,797 | 0,707 | OK <=0,9 s (-45 dB) |
| L3 | VERA -> DABROWSKI | 14,940 | 14,940 | 14,830 | OK =v1 |
| L4 | DABROWSKI -> VERA | 5,790 | 0,831 | 0,771 | OK <=0,9 s (-45 dB) |
| L5 | VERA -> DABROWSKI | 2,820 | 0,904 | 0,784 | OK <=0,9 s (-45 dB) |
| L6 | DABROWSKI -> DABROWSKI | 10,570 | 10,570 | 10,480 | OK =v1 |
| L7 | DABROWSKI -> VERA | 4,150 | 0,775 | 0,725 | OK <=0,9 s (-45 dB) |
| L8 | VERA -> DABROWSKI | 3,490 | 0,490 | 0,410 | OK <=0,9 s (-45 dB) |
| L9 | DABROWSKI -> VERA | 4,030 | 0,780 | 0,670 | OK <=0,9 s (-45 dB) |
| L10 | VERA -> DABROWSKI | 4,170 | 0,586 | 0,346 | OK <=0,9 s (-45 dB) |
| L11 | DABROWSKI -> VERA | 3,520 | 0,770 | 0,620 | OK <=0,9 s (-45 dB) |
| L12 | VERA -> DABROWSKI | 8,660 | 8,660 | 8,570 | OK =v1 |

| Fragment bez dialogu | v1 [s] | v4 [s] | Różnica [ms] | Obraz (maks. MSE) | Równe ±1 klatka |
|---|---|---|---|---|---|
| poczatek sceny do 001 (UJ3-01, poczatek UJ3-02) | 6,005 | 6,005 | 0,0 | 0,0 | tak |
| L1 calosc: po 001 do 002 (zerkanie na mape, studentka milczy przed odpowiedzia) | 4,910 | 4,910 | 0,0 | 0,02 | tak |
| L1 czesc akcji: po 001 do konca UJ3-02 (studentka zerka na mape) | 2,905 | 2,905 | 0,0 | 0,0 | tak |
| L3: po 003 do 004 (skladanie mapy, przejscie, pukanie, drzwi) | 14,940 | 14,940 | 0,0 | 1,01 | tak |
| w tym: po 003 do konca UJ3-04 (skladanie mapy) | 4,195 | 4,195 | -0,3 | 1,01 | tak |
| w tym: UJ3-05 (przejscie, pukanie) | 5,000 | 5,000 | 0,0 | 0,0 | tak |
| w tym: UJ3-06/07 do 004 (drzwi, sekunda zaskoczenia) | 5,745 | 5,745 | 0,3 | 0,28 | tak |
| koniec UJ3-09 po 006 (krok w tyl) | 1,565 | 1,565 | -0,3 | 0,74 | tak |
| UJ3-10 (wejscie, drzwi, kubek) | 6,000 | 6,000 | 0,0 | 0,0 | tak |
| L6 calosc: po 006 do 007 (z zagarnianiem papierow) | 10,570 | 10,570 | 0,0 | 0,74 | tak |
| L12: po 012 do 013 (UJ3-16 po kwestii, kiwniecie UJ3-17) | 8,660 | 8,660 | 0,0 | 0,52 | tak |
| po 013 do konca sceny (fotel, siadanie, zeszyt, pioro) | 13,775 | 13,775 | 0,3 | 0,0 | tak |

- Kwestie nieucięte: tak. Synchronizacja vs v1: 0 klatek dla 13/13, maks. 0,73 ms — PASS.
- Tło: min. RMS 50 ms w scenie −58,7 dBFS (bez dziur).
- Muzyka v5: ustawione −18,72 / −23,16 / −18,72 dB wzgl. pliku (różnica 4,44 dB); odczyt z pliku regresją −18,85 / −23,19 /
  −18,73 dB (4,34 / 4,46 dB), krótkoterminowe LUFS 4,4 dB; dialog przesunięty o 0 próbek.

## Runda 4 — synchronizacja kwestii z ruchem ust (v5)

Uwaga właściciela: „na początku sceny piątej trzeba by jeszcze pomierzyć dokładnie, kiedy otwiera usta Vera […] trochę to,
co mówi, nie pokrywa się z tym, co widać”. Punkt odniesienia: ruch ust w obrazie (nie v1). Metoda w
`media/blokP1/montaz/S5_v5_kontrola.json` (ROI ust, otwarcie = ciemne wnętrze ust; mowa zlokalizowana w audio pliku).

**Przyczyna (001, UJ3-02):** usta Very: „Przepraszam…” 1,92–2,83 s klipu, potem usta zamknięte 2,9–3,95 s, dalej mowa
4,0–7,08 s. W audio v4 „gabinet profesora Dąbrowskiego? Numer…” szło od razu po „Przepraszam…” (2,93–6,04 s) — ok. 1,07 s
przed ruchem ust, a usta ruszały się bez dźwięku do 7,08 s. Poprawka: podział kwestii na pauzie oddechowej po
„Przepraszam…” (1,00 s pliku, cisza), druga fraza +1,083 s (26 klatek) → 4,01–7,18 s; tempo i kolejność słów bez zmian.

| Kwestia | Ujęcie | Start mowy − start ust v4 → v5 [s] | Korelacja usta↔mowa v4 → v5 | Najlepsze przesunięcie dźwięku v4 → v5 [s] | Zmiana | Uwaga |
|---|---|---|---|---|---|---|
| 001 | UJ3-02 | +0,047 → +0,047 | 0,02 → 0,58 | -0,292 → +0,000 | fraza 2: +1,083 s |  |
| 002 | UJ3-03 | +0,130 → +0,047 | 0,25 → 0,34 | +0,125 → +0,042 | −0,083 s |  |
| 003 | UJ3-04 | -0,172 → -0,088 | 0,58 → 0,72 | -0,042 → +0,042 | +0,083 s |  |
| 004 | UJ3-06/07 | -0,047 → -0,047 | 0,74 → 0,74 | +0,083 → +0,083 | — |  |
| 005 | UJ3-08 | +0,422 → +0,422 | -0,18 → -0,18 | +0,417 → +0,417 | — | profil, usta ok. 18 px - pomiar ust niewiarygodny |
| 006 | UJ3-09 | -0,025 → -0,025 | 0,39 → 0,39 | +0,208 → +0,208 | — |  |
| 007 | UJ3-11 | +1,005 → +1,005 | -0,12 → -0,12 | +0,833 → +0,833 | — | glowa w ruchu nad biurkiem - ROI czesciowo, korelacja niewiarygodna; poczatek/koniec fraz sprawdzone na klatkach |
| 008 | UJ3-12 | -0,158 → -0,075 | 0,73 → 0,81 | -0,042 → +0,042 | +0,083 s |  |
| 009 | UJ3-13 | -0,078 → -0,078 | 0,11 → 0,11 | -0,167 → -0,167 | — |  |
| 010 | UJ3-14 | -0,012 → -0,012 | 0,69 → 0,69 | +0,167 → +0,167 | — |  |
| 011 | UJ3-15 | -0,013 → -0,013 | 0,28 → 0,28 | -0,083 → -0,083 | — |  |
| 012 | UJ3-16 | -0,005 → -0,005 | 0,41 → 0,41 | -0,083 → -0,083 | — | plan ogolny, twarz ok. 14 px - wynik orientacyjny |
| 013 | UJ3-18 | -2,317 → -2,317 | 0,03 → 0,03 | +0,125 → +0,125 | — | plan ogolny, usta ok. 15 px - pomiar ust niewiarygodny |

- 001: koniec mowy 7,18 s vs zamknięcie ust 7,08 s (klatki) — w v4 usta ruszały się 1,0 s bez dźwięku.
- 006, 010, 011: start zgodny (≤ 0,03 s); usta zamykają się 0,3–1,2 s przed końcem dźwięku (cecha klipu, nie przesunięcie) — bez zmian.
- 005, 007, 013: ruchu ust nie da się wiarygodnie zmierzyć (profil 18 px, ruch głowy nad biurkiem, plan ogólny 15 px). 012: twarz 14 px — wynik orientacyjny.

Luki w v5 (zmierzone; −35 dB / −45 dB do końca wybrzmienia):

| Luka | −35 dB [s] | −45 dB [s] |
|---|---|---|
| L1 | 3,744 | 3,714 |
| L2 (dialog) | 0,963 | 0,873 |
| L3 | 14,857 | 14,747 |
| L4 (dialog) | 0,831 | 0,771 |
| L5 (dialog) | 0,904 | 0,784 |
| L6 | 10,570 | 10,480 |
| L7 (dialog) | 0,858 | 0,808 |
| L8 (dialog) | 0,407 | 0,327 |
| L9 (dialog) | 0,780 | 0,670 |
| L10 (dialog) | 0,586 | 0,346 |
| L11 (dialog) | 0,770 | 0,620 |
| L12 | 8,660 | 8,570 |

- Obraz v5 = v4 (md5 klatek identyczne) — akcja bez dialogu nadal 1:1 jak v1. L1 i L3 krótsze w audio, bo kwestie 001/003
  dopasowano do ust; długość obrazu bez zmian. Luki dialogowe ≤ 1,0 s (−35 dB) i ≤ 0,9 s (−45 dB).
- Pliki: `E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v5.mp4` (108,83 s), `media/blokP1/montaz/zloz_S5_v5.py`, `S5_os_v5.json`,
  `S5_v5_kontrola.json`, `S5_v5_usta_porownanie.mp4` (przed/po: 001, 003, 008); muzyka 50/30/50
  `media/muzyka/E01/podglad/E01_SCENA05_z_muzyka_podglad_v6.mp4` (różnica 50→30: 4,4 dB LUFS; 4,34/4,45 dB regresja; dialog 0 próbek).

## Runda 5 — usta klatka po klatce (v6)

Uwaga Ewaluatora (FAIL v5, R5): korelacja nie wystarcza — wymagany odczyt klatka po klatce (24 kl/s, co 0,0417 s)
i najdłuższa rozbieżność usta↔mowa < 0,4 s, start |Δ| ≤ 0,15 s. Obraz v6 = v5 = v4 (md5 klatek
`0554df8bc69281d5d635425c9def5915`). Mowa: oś z `S5_os_v6.json` (kawałki pliku), próg −35 dB, położenie potwierdzone
korelacją w ścieżce v6. Usta 001 i 013: odczyt każdej klatki z arkuszy powiększenia ×3–×4; 005 (profil): liczba ciemnych
pikseli w ustach, próg sprawdzony na arkuszach ×4. Pełne tabele: `media/blokP1/montaz/S5_v6_kontrola.json`.

| Kwestia | Zmiana v6 (cięcia tylko w ciszy pliku) | Start mowy / ust [s] | Najdłuższa rozbieżność v5 → v6 [s] |
|---|---|---|---|
| 001 | „gabinet” −2 kl.; „profesora Dąbrowskiego?” +5 kl. (cięcie 1,78 s pliku, cisza < −48 dB); „Numer…” bez zmian (cięcie 3,36 s, cisza) | 7,92 / 7,96; 8,93 / 8,96 | 0,250 → 0,125 |
| 005 | cała kwestia −10 kl. (−0,417 s); ostatnia fraza (od 7,00 s pliku) na miejscu z v5, żeby L5 ≤ 1,0 s | 35,79 / 35,79 | przy zmianie (35,6–37,3): 0,333 → 0,333; cała kwestia: 1,25 → 1,25 |
| 013 | +10 kl. (+0,417 s) | 93,75 / 93,78 | 0,542 → 0,250 |

- 001: usta zamknięte 8,44–8,90 s; „…net” kończy się 8,58 s (rozbieżność 0,125 s), „profesora” od 8,93 s.
- 013: pozostała rozbieżność 94,58–94,83 s to pauza między „W takim razie” a „zaczynamy” przy otwartych ustach (0,25 s).
- 005 — **nie spełnia kryterium w całej kwestii** (przy zmianie spełnia): 0,333 s = oddech po „Tak.” przy zamkniętych
  ustach; dalej 40,38–40,88 s (0,50 s, „Departament wirusologii” przy zamkniętych ustach — tak samo w v5), 42,67–43,17 s
  (0,50 s usta bez mowy; v5 0,25 s) i ostatnia fraza 43,25–44,88 s przy ustach zamkniętych do cięcia (tak samo w v5/v1).
  Ruch ust UJ3-08 (3,9 s + przerwa 0,4 s + 2,3 s, potem zamknięte 2,1 s) nie pasuje do fraz pliku (2,7/1,4/0,7/1,6 s).
  Przeszukanie przesunięć kawałków (cisze 0,81/2,39/3,82/5,67/7,00 s pliku) nie daje < 0,4 s bez pauz > 1 s w środku
  kwestii; ostatniej frazy nie da się dać wcześniej (L5 > 1,0 s) ani zmienić obrazu. Do decyzji: inne ujęcie/klip UJ3-08
  albo inna wersja nagrania 005.

Luki v6 (ten sam pomiar co v5): bez zmian poza L4 (004→005) 0,831 → 0,414 s i L12 (akcja, obraz 1:1) +0,417 s
w audio. Pozostałe luki dialogowe ≤ 1,0 s (−35 dB) i ≤ 0,9 s (−45 dB) jak w v5.

Tabele klatek przy zmianach:

001 (8.29–9.05 s; o = usta otwarte / mowa, · = zamknięte / cisza, ! = rozbieżność w v6):

| t [s] | usta | v5 | v6 | t [s] | usta | v5 | v6 |
|---|---|---|---|---|---|---|---|
| 8.292 | o | o | o | 8.708 | · | o | · |
| 8.333 | o | o | o | 8.750 | · | o | · |
| 8.375 | o | o | o | 8.792 | · | o | · |
| 8.417 | o | o | o | 8.833 | · | o | · |
| 8.458 | · | o | o ! | 8.875 | · | o | · |
| 8.500 | · | o | o ! | 8.917 | · | o | o ! |
| 8.542 | · | o | o ! | 8.958 | o | o | o |
| 8.583 | · | o | · | 9.000 | o | o | o |
| 8.625 | · | o | · | 9.042 | o | o | o |
| 8.667 | · | · | · |  |  |  |  |

005 (35.66–36.71 s; o = usta otwarte / mowa, · = zamknięte / cisza, ! = rozbieżność w v6):

| t [s] | usta | v5 | v6 | t [s] | usta | v5 | v6 |
|---|---|---|---|---|---|---|---|
| 35.667 | · | · | · | 36.208 | · | o | o ! |
| 35.708 | · | · | · | 36.250 | · | o | o ! |
| 35.750 | · | · | · | 36.292 | · | o | o ! |
| 35.792 | o | · | o | 36.333 | · | o | o ! |
| 35.833 | o | · | o | 36.375 | · | o | o ! |
| 35.875 | o | · | o | 36.417 | · | · | o ! |
| 35.917 | o | · | o | 36.458 | · | · | · |
| 35.958 | o | · | o | 36.500 | o | o | · ! |
| 36.000 | o | · | · ! | 36.542 | o | o | · ! |
| 36.042 | o | · | · ! | 36.583 | o | o | o |
| 36.083 | o | · | o | 36.625 | o | o | o |
| 36.125 | · | · | o ! | 36.667 | o | o | o |
| 36.167 | · | o | o ! | 36.708 | o | o | o |

013 (93.24–93.86 s; o = usta otwarte / mowa, · = zamknięte / cisza, ! = rozbieżność w v6):

| t [s] | usta | v5 | v6 | t [s] | usta | v5 | v6 |
|---|---|---|---|---|---|---|---|
| 93.250 | · | · | · | 93.583 | · | o | · |
| 93.292 | · | o | · | 93.625 | · | o | · |
| 93.333 | · | o | · | 93.667 | · | o | · |
| 93.375 | · | o | · | 93.708 | · | o | · |
| 93.417 | · | o | · | 93.750 | · | o | o ! |
| 93.458 | · | o | · | 93.792 | o | o | o |
| 93.500 | · | o | · | 93.833 | o | o | o |
| 93.542 | · | o | · |  |  |  |  |

- Pliki: `E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v6.mp4` (108,83 s), `media/blokP1/montaz/zloz_S5_v6.py`, `S5_os_v6.json`,
  `S5_v6_kontrola.json`, `S5_v6_usta_porownanie.mp4` (001, 005, 013: v5, potem v6; wstawka ust w powiększeniu);
  muzyka 50/30/50 `media/muzyka/E01/podglad/E01_SCENA05_z_muzyka_podglad_v7.mp4` (rampa w górę od końca 013: 95,475 s;
  doklejka od 95,75 s; różnica 50→30: 4,4 dB LUFS, 4,34/4,46 dB odczyt; dialog 0 próbek przesunięcia).

## Runda 6 — 005 rozłożona względem ruchu ust (v7, ECHO-183)

Zmieniona tylko kwestia 005. Obraz i pozostałe kwestie są jak w v6. Ruch ust Very w UJ3-08: 35,79–36,13 / 36,50–40,38 /
40,87–43,13 s. Cięcia pliku są tylko w ciszy (0,83 / 5,67 / 7,00 s), bez time-stretchu.

| Fraza | Odcinek ust | Mowa [s] | Δ startu [s] | Δ końca [s] |
|---|---|---|---|---|
| Tak. | 35,79–36,13 | 35,50–35,72 | −0,29 | −0,40 |
| Przyjechałam na — stypendium doktoranckie. | 36,50–40,38 | 36,29–39,01 | −0,21 | — |
| Departament wirusologii. | 36,50–40,38 | 39,44–40,87 | — | +0,49 |
| fraza 4 | 40,87–43,13 | 41,64–42,37 | +0,77 | — |
| fraza 5 | 40,87–43,13 | 43,28–44,85 | — | +1,72 |
| **całość** | 35,79–43,13 | 35,50–44,85 | **−0,29** | **+1,72** |

- Równego podziału (−0,6 / +0,6 s) nie da się zrobić:
  - Początek: 004 kończy się 35,38 s (−45 dB), więc 005 nie może zacząć się wcześniej niż 35,49 s (0,11 s ciszy).
  - Koniec: ostatnia fraza została tam, gdzie w v5/v6. Wcześniejszy koniec wydłużyłby L5 ponad 1,0 s (R1).
- 005 kończy się przed cięciem UJ3-08 (45,21 s), więc głos Very nie przechodzi na następne ujęcie.
- Luki: L4 0,18 s (−35 dB) / 0,12 s (−45 dB); L5 bez zmian względem v6.
- Pliki: `E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4`, `zloz_S5_v7.py`, `S5_os_v7.json`, `S5_v7_kontrola.json`.
- Muzyka 50/30/50: `E01_SCENA05_z_muzyka_podglad_v8.mp4`. Różnica wynosi 4,34 i 4,46 dB, dialog bez przesunięcia.
