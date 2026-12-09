# E01 — Analiza gotowości: scena 12 (dawna 9, salon Marty, T−6, UJ16) i wstawka T−5 (UJ14)

Temat: PRZYGOTOWANIE-sc12-T5, 2026-12-09. Wyzwalacz (właściciel, 2026-12-09): „żeby nie marnować czasu, przygotuj zmiany do scenariusza kolejnych scen oraz wszystkie wytyczne co do wygenerowania zdjęć dla ujęć”. Dokument nic nie generuje i nic nie kosztuje. Klatki powstają poza repozytorium według briefu `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc12_T5.md` (instrukcja dla czatu: `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc12_T5.md`); od ECHO-220 generuje je i sprawdza Claude przez połączenie z GPT (termin gotowości sc. 11 i 12+T−5: 2026-12-10), wynik czatu to tylko kontrola wstępna (ECHO-219).

Obowiązujące karty: `docs/produkcja/wideo/KARTY_UJEC_scena9.md` (scena 12 w filmie) i `docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md` — w obu nadrzędna jest sekcja A0, w tym nowa A0.3 dopisana w tym temacie. Kopie kart sprzed zmian: `docs/produkcja/wideo/_kopie_przed_PRZYGOTOWANIE-sc12-T5/`. Fabuła, akcja i dialog bez zmian.

## 1. Dlaczego te dwie sekwencje

- Kolejność filmu (`docs/produkcja/NUMERACJA_SCEN_E01.md`): … sc. 9 (Oslo) → wstawka T−7 → sc. 10 (blok P3) → sc. 11 (dawna 7) → **sc. 12 (dawna 9, T−6)** → **wstawka T−5** → sc. 13 …
- Sc. 9 + T−7 i sc. 10 mają briefy; sc. 11 przygotowuje równolegle inny Operator (ECHO-220: termin sc. 11 i 12+T−5 — jutro). Wstawka bez numeru też jest „następną pozycją” (B-220).

## 2. Stan gotowości w skrócie

| Element | Sc. 12 (UJ16, 14 ujęć) | Wstawka T−5 (UJ14, 6 ujęć) |
|---|---|---|
| Karta ujęć | jest; A0.1–A0.2 z 2026-12-07; **A0.3 dopisana teraz** | jest; A0.1–A0.2; **A0.3 dopisana teraz** |
| Scenariusz | SCENA 12, L1663–L1709: 9 kwestii = 9 w karcie, ta sama kolejność; pasek TE01 po ECHO-111 7A | WSTAWKA T−5, L1712–L1733: kwestia Epidemiolog („…jest bardzo wysoka”), wiadomość 09:47 |
| Audio kwestii | 9/9 plików (`E01-S09-001…009`, w tym `_v2` dla 005 i 008 — Q25); okna zmierzone | **jest `E01-W05-001_v2.mp3`** z „bardzo wysoka” (runda 2; raport `docs/produkcja/audio/NAGRANIE_W05-001.md`); okna zmierzone; stary plik zostaje, nieużywany |
| Referencje postaci | `MARTA_38_*`, `KAROLINA_19_*` (zgodne z filmem sc. 6 i sc. 2) | `EPIDEMIOLOG_50_*`, `KAROLINA_19_*` |
| Referencje miejsc | `M15_SALON_MARTY_widok_E` (master); talerz, widelec, obraz TV — obraz bazowy B1 | `M08_*` (bez krzesła → BT1, BT2 z krzesłem z przyjętej klatki T−10), `M16_*` (drzwi na pierwszym planie we wszystkich widokach) |
| Klatki (brief) | 1 bazowa + 14 startowych, 0 końcowych | 2 bazowe + 6 startowych, 0 końcowych |
| Co można generować TERAZ | wszystko (B1 i 14 bloków, wszystkie z `_DOMYSLNY` — każdy dołącza wynik B1) | wszystko (BT1, BT2 i 3 bloki bez dopisku, 3 bloki z `_DOMYSLNY`) |
| Wideo | po akceptacji klatek; 9/9 okien gotowych | po akceptacji klatek; 2/2 okna gotowe z `_v2` (blokada „brak nagrania W05” zdjęta w rundzie 2) |

## 3. Zgodność kart ze scenariuszem i z decyzjami

- **ECHO-111 („film = prawda”, 7A):** pasek TE01 w sc. 12 = „WIRUS Y (HYV-1): WHO -- ŚMIERTELNOŚĆ U MĘŻCZYZN BARDZO WYSOKA.” (montaż); T−5: „…jest bardzo wysoka” — karta zaznacza, że opis ust UJ14-02 dotyczy starego nagrania. Wygląd postaci z filmu: Marta jak w sc. 6, Karolina i jej telefon jak w sc. 2 — rozbieżność z planem UJ16 („jasne włosy, bluza”, Q-09/RZ-08) zamknięta.
- **ECHO-138/142 (drzwi):** w żadnym kadrze drzwi nie są widoczne; salon i pokój — drzwi za kamerą, zamknięte; studio — bez drzwi. M16: wszystkie widoki mają drzwi/framugę na pierwszym planie — prompty ustawiają kamerę w pokoju, framuga tylko w negative.
- **ECHO-190 (bez ukłonów):** „bowing, head bow” w negative każdego z 23 bloków; w części pozytywnej słowa zakazane nie występują (skrypt: 0 kolizji).
- **ECHO-209/210:** „Nie wiem jeszcze.” (UJ16-07) to „Nie wiem”, który ECHO-209 wyłącza; innych „Wiem.” brak. **ECHO-212:** nie dotyczy (brak głosu małej Agi).
- **ECHO-219:** wynik czatu = kontrola wstępna; akceptacja tylko po Evaluator + Final Control wg `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md`.
- **Sprzeczność fabularna (do decyzji, bez zmiany treści):** SCENA 14 (T−5, popołudnie) — „Ostatnia wiadomość od Michała … wczoraj, wieczór”; wstawka T−5 — wiadomość z 09:47 tego samego dnia (RZ-06, Q-06). Klatek tego tematu nie zmienia; do rozstrzygnięcia przy scenie 14.

## 4. Zgodność z rejestrem błędów, checklistami i ocenami (co weszło do kart i briefu)

| Ustalenie | ID | Gdzie |
|---|---|---|
| Liczba osób na całym kadrze, każda raz; pierwszy plan wolny | B-006, B-008, K-03; ocena briefu sc. 7–8 r1 U3 | karty A0.3 pkt 4; każdy prompt |
| Bez wolnych siedzisk sugerujących brakującą osobę i bez drugiej kopii postaci | ocena klatek sc. 7–8 r1 F2 V-42, F2 V-15 | brief 2.4; prompty („The only seats are…”) |
| Barwa jak na referencji, jedna czysta wersja, nic spoza opisu, kadr wg karty, kadr inny niż w innych ujęciach | ocena klatek sc. 7–8 r1 | sekcja FIDELITY każdego promptu |
| Słowa zakazane tylko w negative | ocena sc. 10 r2 U1 | skrypt sprawdzający: 0 kolizji |
| Strój i telefon z obrazu/filmu, rękawy do połowy przedramienia | B-004, K-01; B-030, B-184, K-08, K-26 | karty A0.3 pkt 3; brief sek. 3 |
| Rekwizyty liczone wprost | ECHO-182; K-25 | karty A0.3 pkt 5 |
| Usta zamknięte na starcie | B-113, K-17 | karty A0.3 pkt 6 |
| Tekst tylko w montażu | B-060, B-062, K-13, K-35; ECHO-194 | karty A0.3 pkt 7 |
| Ścieżki do katalogu tymczasowego w nagłówkach kart | ocena sc. 9/T−7 r1 N4 | usunięte z obu kart |

## 5. Okna mowy i audio (pomiar; nic nie nagrywam)

Metoda: ffprobe + szczyt w ramkach 10 ms (mowa = co najmniej 3 ramki powyżej −35 dBFS; koniec mowy — późniejszy z progów −35 i −40 dBFS, N7 r3), jak `docs/produkcja/wideo/AUDYT_czasow_dialogow_E01.md`; kontrolnie `silencedetect −35 dB, d = 0,2 s`. Pliki: `media/elevenlabs_nowe/E01/`. `media/audio_scen/E01/` nie ma stemów sc. 12 ani T−5 — po montażu audio okna mierzy się ponownie (ECHO-213).

**Aktualizacja ECHO-213, data 2026-12-09:** okna „było → jest” wg zaakceptowanych ścieżek `media/audio_scen/E01/E01_SCENA12_dialog_os_v1.json` i `E01_T5_dialog_os_v2.json` (karty: `KARTY_UJEC_scena9.md` A0.4, `KARTY_UJEC_wstawka_T5.md` A0.4).

| Ujęcie | Plik | Mowa w pliku [s] | Okno po poprawce [s klipu] | Plik wchodzi w [s] |
|---|---|---|---|---|
| UJ16-02 | E01-S09-001 | 0,12–3,49 | 1,50–4,87 → **1,50–4,85** | 1,38 |
| UJ16-04 | E01-S09-002 | 0,11–0,70 | 1,50–2,09 → **1,50–2,21** | 1,39 |
| UJ16-05 | E01-S09-003 | 0,54–1,19 (przed mową cichy wdech ok. 0,14–0,24) | 1,50–2,15 → **1,50–2,23** | 0,96 |
| UJ16-06 | E01-S09-004 | 0,09–1,28 | 1,50–2,69 (bez zmian) | 1,41 |
| UJ16-07 | E01-S09-005_v2 | 0,21–1,31 | 1,50–2,60 → **1,50–2,61** | 1,29 |
| UJ16-08 | E01-S09-006 | 0,12–3,72 | 4,50–8,10 → **4,50–8,11** | 4,38 |
| UJ16-09 | E01-S09-007 | 0,09–0,75 | 1,50–2,16 → **1,50–2,15** | 1,41 |
| UJ16-10 | E01-S09-008_v2 | 0,08–0,97 (0,08–0,27 wdech) | 1,50–2,39 → **1,50–2,04** (początek pliku wycięty) | 1,42 |
| UJ16-11 | było E01-S09-009 → jest E01-S09-009_v2 | 0,16–0,88 (stary plik) | 1,50–2,22 → **1,50–2,13** | 1,34 (stary plik) |
| UJ14-02 | E01-W05-001_v2 | 0,05–5,50 | 1,50–6,95 → **1,50–7,21** (do cięcia; 6,95–7,21 pauza zdaniowa) | 1,45 |
| UJ14-03 | E01-W05-001_v2 | 5,80–11,18 (pauzy 8,32–8,65, 10,23–10,59) | 1,00–6,38 (bez zmian; in klipu 0,958) | plik 5,80 s w 1,00 s |

- **W05 (runda 2):** `E01-W05-001_v2.mp3` (11,39 s, „…jest bardzo wysoka.”, STT 20/20). Pomiar własny przy −35 i −40 dB, przyjęte późniejsze końce: mowa 0,05–11,18 s, koniec zdania 1 = 5,50 s, cięcie UJ14-02 → UJ14-03 w pauzie 5,50–5,80. Długości klipów (8 + 8 s) bez zmian, więc koszt bez zmian. Brakujących nagrań w obu sekwencjach: 0.
- **Do odsłuchu właściciela:** `E01-S09-005_v2` i `E01-S09-008_v2` (nowe pliki Q25, ocena `docs/produkcja/audio/OCENA_DOGRANIA_sc7_sc8_runda1.md`: PASS-WITH-NOTES); w 008_v2 wdech 0,08–0,27 s, „Co?” od ok. 0,37 s — jeśli wdech zostanie wycięty, okno UJ16-10 = 1,50–2,10 (plik wchodzi w 1,13 s).
- Tempo odpowiedzi ≤ 1,0 s w parach 04→05, 06→07, 09→10→11 (ECHO-172, ECHO-176) — do ustawienia w montażu.

## 6. Otwarte decyzje i macierz blok × decyzja

Macierz policzona skryptem z treści promptów briefu i z dołączanych wyników bloków (blok dołączający wynik B1 dziedziczy S12-D1 i S12-D2 — ocena r1 N4); to samo oznaczenie stoi w nagłówkach bloków, w briefie (nagłówek i sek. 6), w kartach (A0.3 pkt 10) i w kroku 5 instrukcji czatu. **BLOKADA: żaden blok. Czekać: żaden blok. Każda decyzja → wariant domyślny, plik `_DOMYSLNY`. TERAZ: wszystkie 23 obrazy.** **Dlaczego T5-D4 i S12-D1 nie są blokadą jak P3-D1 (ocena r1 N3):** P3-D1 blokuje gabinet Very, bo nie ma żadnej referencji tego miejsca i generator musiałby je wymyślić. Tu referencje istnieją: pokój Karoliny `M16_POKOJ_KAROLINY_*` (T5-D4), a ekran TV w salonie stoi w `M15_SALON_MARTY_widok_E` i jest celowo rozmyty, bez treści do wymyślenia (S12-D1); studio M08 jest w repo. Wariant domyślny da się więc narysować z istniejących obrazów, a ewentualna zmiana decyzji kosztuje tylko ponowne wygenerowanie bloków z macierzy.

| Nr | Decyzja | Wariant domyślny | Inne warianty | Bloki |
|---|---|---|---|---|
| S12-D1 | obraz na ekranie TV w salonie | A: rozmyty prezenter przy biurku + gładki ciemny pas (karta) | B: rozmyte studio M08 jak T−10/T−5; C: sama poświata | B1, 1–14 (bezpośrednio B1, 1, 3, 14; reszta przez wynik B1) |
| S12-D2 | potrawa na talerzu | A: „domowy obiad” bez nazwy, wygląd z B1 obowiązuje dalej | B: potrawa wskazana przez właściciela | B1, 1–14 (bezpośrednio B1, 1, 3, 12, 13, 14; reszta przez wynik B1) |
| D-T7-7 | telefon Karoliny (wspólna z T−7) | jak film sc. 2: jasnoniebieski tył, różowo-miedziana rama | inny — wtedy też T−7 i sc. 14 | 1, 2, 3, 8, 14, 19, 20 |
| T5-D3 | UJ14-03 z tej samej osi kamery 1 | A: ta sama oś, wyraźna zmiana planu (precedens T−10) | B: inny kąt | 17 |
| T5-D4 | miejsce Karoliny w T−5 | A: pokój M16, brzeg łóżka, dzień | B: neutralne nieostre tło (jak D-T7-5) | 19, 20 |
| T5-D5 | insert telefonu | A: generowany, czat z pustych kształtów | B: grafika montażowa (blok 19 zbędny, −8 s wideo) | 19 |

| Blok briefu | Ujęcie | Oznaczenie (nagłówek bloku) | Plik dziś |
|---|---|---|---|
| B1 | obraz bazowy | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_BAZA_salon_widok_E_DOMYSLNY.png` |
| 1 | UJ16-01 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-01_start_DOMYSLNY.png` |
| 2 | UJ16-02 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-02_start_DOMYSLNY.png` |
| 3 | UJ16-03 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-03_start_DOMYSLNY.png` |
| 4 | UJ16-04 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-04_start_DOMYSLNY.png` |
| 5 | UJ16-05 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-05_start_DOMYSLNY.png` |
| 6 | UJ16-06 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-06_start_DOMYSLNY.png` |
| 7 | UJ16-07 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-07_start_DOMYSLNY.png` |
| 8 | UJ16-08 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-08_start_DOMYSLNY.png` |
| 9 | UJ16-09 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-09_start_DOMYSLNY.png` |
| 10 | UJ16-10 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-10_start_DOMYSLNY.png` |
| 11 | UJ16-11 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-11_start_DOMYSLNY.png` |
| 12 | UJ16-12 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-12_start_DOMYSLNY.png` |
| 13 | UJ16-13 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-13_start_DOMYSLNY.png` |
| 14 | UJ16-14 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-14_start_DOMYSLNY.png` |
| BT1 | obraz bazowy | NIEZALEŻNE | `E01_T05_BAZA_studio_glowny_krzeslo.png` |
| BT2 | obraz bazowy | NIEZALEŻNE | `E01_T05_BAZA_studio_widok_N_krzeslo.png` |
| 15 | UJ14-01 | NIEZALEŻNE | `E01_T05_UJ14-01_start.png` |
| 16 | UJ14-02 | NIEZALEŻNE | `E01_T05_UJ14-02_start.png` |
| 17 | UJ14-03 | ZALEŻNE OD T5-D3 | `E01_T05_UJ14-03_start_DOMYSLNY.png` |
| 18 | UJ14-04 | NIEZALEŻNE | `E01_T05_UJ14-04_start.png` |
| 19 | UJ14-05 | ZALEŻNE OD T5-D4, T5-D5, D-T7-7 | `E01_T05_UJ14-05_start_DOMYSLNY.png` |
| 20 | UJ14-06/07 | ZALEŻNE OD T5-D4, D-T7-7 | `E01_T05_UJ14-06-07_start_DOMYSLNY.png` |
Decyzje bez wpływu na klatki: **S12-D3** (TE01 i „T−6” tylko w montażu), **T5-D1** (podział kwestii, zalecany B), **T5-D2** (jeden klip UJ14-06/07 — zalecany; przy dwóch klipach dodatkowa klatka UJ14-07), **T5-D6** (pasek/logo stacji w T−5 — tylko montaż; scenariusz nie podaje tekstu, nie wymyślamy), napis „T−5” — montaż. Otwarte z planu UJ14 bez zmian: Q-01, Q-02, Q-05…Q-12.

## 7. Ryzyka

| Ryzyko | Skutek | Co robimy |
|---|---|---|
| Sprzeczność chronologii wiadomości (sc. 14 „wczoraj wieczór” vs T−5 09:47; RZ-06) | niespójna fabuła | zgłoszone; treść bez zmian do decyzji właściciela |
| Nowe nagranie W05 (`_v2`) bez odsłuchu właściciela | intonacja UJ14-02/03 | STT 20/20; odsłuch przed wideo |
| Geometria UJ14-06/07 (ocena r1 F1) | telefon przy niewidocznym uchu | profil w lewo wg `KAROLINA_19_profil_lewo`, kamera z lewej, telefon w LEWEJ dłoni przy lewym uchu; ta sama ręka w UJ14-05 (karta T−5 A0.3 pkt 2) |
| Wolny fotel i krzesło obrotowe w M16 (V-42) | wrażenie brakującej osoby | wyposażenie jej pokoju, w pokoju jest sama; zapis w bloku i A0.3 pkt 2 (N2) |
| Pliki `_v2` sc. 12 bez odsłuchu właściciela | ryzyko złej intonacji UJ16-07, -10 | odsłuch przed wideo |
| Widoki M16 z drzwiami na pierwszym planie | generator wstawi framugę | kamera w pokoju, framuga i otwarte drzwi w negative; kontrola G-05 |
| Klatka T10-04 z prezenterką i 2 kartkami jako wzór krzesła | przeniesienie osoby/kartek do T−5 | „TYLKO wygląd krzesła”; BT1/BT2 bez osób, blat pusty |
| Oliwkowa kurtka Karoliny na oliwkowym fotelu | sylwetka zlewa się z tłem | prompt: kremowa koszulka i ciemne włosy oddzielają kurtkę od fotela |
| Ekran TV w salonie z czytelnym obrazem/tekstem | tekst wymyślony przez generator | S12-D1: obraz rozmyty, pas gładki; „readable TV picture” w negative |
| Bez połączenia z GPT do jutra (ECHO-220) | klatki nie powstaną dziś | brief i instrukcja gotowe; generowanie od odblokowania |

## 8. Koszt wideo (szacunek; nic nie generuję)

Seedance 2.5 Flash 480p, ok. 0,0675 USD/s, długości klipów wg kart (sek. 6):

| Sekwencja | Suma długości klipów | Koszt |
|---|---|---|
| Sc. 12 (14 klipów: 5+8+4+5+5+4+4+11+5+5+5+4+4+4) | 73 s (montaż 53,083 s — aktualizacja ECHO-213, data 2026-12-09) | ok. 4,93 USD |
| T−5 (6 klipów: 4+8+8+5+8+11) | 44 s (montaż 42,250 s — aktualizacja ECHO-213, data 2026-12-09) | ok. 2,97 USD |
| **Razem** | **117 s** | **ok. 7,90 USD** |
| Wariant T5-D5 = B (bez UJ14-05) | 109 s | ok. 7,36 USD |

- **ECHO-218:** test dźwięku natywnego Seedance — pierwsze klipy po weryfikacji klatek z `generate_audio=true`; koszt za sekundę bez zmian. Te sekwencje mogą być częścią testu tylko na polecenie właściciela.
- Generowanie wideo tylko na wyraźne polecenie z kwotą, po jednym ujęciu (§11).

## 9. Następny krok

1. Po odblokowaniu GPT (ECHO-220): wygenerować 23 klatki wg briefu (kolejność B1 → 1–14 → BT1, BT2 → 15–20), każda przez Evaluator i Final Control (ECHO-219).
2. Właściciel: decyzje S12-D1, S12-D2, D-T7-7, T5-D3, T5-D4, T5-D5 (domyślne już w briefie), RZ-06 przy sc. 14; odsłuch `_v2` (S09-005, S09-008, W05-001).
3. Po montażu audio — pomiar okien ze stemów (ECHO-213).
