# Okna ust sc. 10 v4 (ECHO-231)

Operator (AutoBot), 2026-12-09, temat AUDIO-sc10-v4-ECHO231, runda 1, poprawka w rundzie 2 (OCENA_AUDIO_sc10_v4_r1.md: koniec P3-013). Wyzwalacz: ECHO-231 (Q46 A): rozmowa w gabinecie
Very po polsku; dograne P3-015 i P3-022. Plik zawiera pomiar. Kart nie zmieniałem (aktualizacja kart — osobny temat).

## 1. Wersja i zmiana względem v3

- Ścieżka: `media/audio_scen/E01/E01_SCENA10_dialog_v4.flac` (+ `.mp3`), oś `E01_SCENA10_dialog_os_v4.json`, pomiar
  `E01_SCENA10_dialog_pomiar_v4.json`, skrypt `zloz_dialog_sc10_v4.py` (podkomendy `zloz`, `pomiar`, `okna`).
- Długość: **201,167 s** (v3: 201,625 s), czyli **−0,458 s**. Powód: okna zarezerwowane w v3 (0,60 i 0,72 s) były dłuższe
  niż nowe nagrania. Reguła par ≤ 1 s z v3 bez zmian (0,4 s po mowie, 0,3 s przed oknem, wyrównanie do klatki), więc
  krótsza mowa skraca koniec klipów: UJ11-30 out 2,000 → **1,875** (−0,125 s), UJ11-38 out 2,125 → **1,792** (−0,333 s).
  Cisza nie wydłużona nigdzie.
- Kontrola próbek: v4 = v3 bit w bit do 137,065 s; 138,0–168,7 s v4 = v3 przesunięta o 0,125 s; od 169,8 s do końca
  v4 = v3 przesunięta o 0,4583 s (różnica 0,0). Zmienione są tylko odcinki z nowymi kwestiami.

## 2. Nowe nagrania

| ID | Postać | Plik (wybrany) | Tekst do generatora | STT | Mowa w osi v4 (sygnał) |
|---|---|---|---|---|---|
| P3-015 | Vera (Luiza) | `E01-P3-015_v2.mp3` = próba 4 | `[flat, guarded, brief] Tak.` | „Tak.” | 137,120–137,671 |
| P3-022 | Aga 19 (Kinga) | `E01-P3-022_v2.mp3` = próba 2 | `[short, challenging] Co?` | „Co?” | 168,970–169,393 |

- Głos, model i ustawienia jak reszta sc. 10 (seria ECHO-104, `spec_tts_E01_brakujace.json`): stability 0,5, similarity
  0,75, `language_code=pl`, mp3_44100_128, bez kontekstu prev/next (jak dogrania r1).
- P3-015 próby 1–2 (`[brief, level, packing]` z pliku kwestii) i 3 (`[flat, level, brief]`): STT „Tak, tak, tak.” /
  „Tak, tak.” — odrzucone. Próba 4 ze znacznikami przyjętego P3-004_v2 („Tak.” Very w kuchni): poprawna.
- Oba pliki miały skok w ostatniej ramce 10 ms (−40 / −47 dBFS po ciszy −60…−80): wycięte w ciszy (0,78 s / 0,75 s),
  zanik 30 ms (jak P3-010/P3-012). Mowa nie ucięta.

## 3. Metoda (tylko sygnał)

- Sygnał: kanał L pliku v4 (L = R). Odcinki mowy = ≥ 3 ramki 10 ms powyżej progu (−35 i −40 dBFS).
- **Koniec:** `ffmpeg silencedetect` −35 i −40 dB, d = 0,2 s — początek ciszy po ostatnim odcinku kwestii; obowiązuje
  **późniejszy** z dwóch. Bez górnej granicy czasu (r2): bierzemy pierwszy silence_start po ostatnim odcinku kwestii, ale przed
  pierwszym odcinkiem następnej kwestii. Dopiero gdy silencedetect nie widzi tam ciszy (jest krótsza niż 0,2 s), koniec = koniec ostatniej
  ramki powyżej progu. **Start:** początek pierwszego odcinka przy −40 dB (podany też −35).
- Oddech: przed startem nowych kwestii brak odcinka > −40 dBFS (ramki przed mową −57…−84 dBFS). P3-022 zaczyna się
  afrykatą „C” (−36…−31 dBFS, ciągłe narastanie do samogłoski) — spółgłoska tekstu, usta się otwierają; to nie wdech.
- Pozycje z JSON służą wyłącznie do przypisania odcinka sygnału do kwestii (granica = połowa odstępu do sąsiedniej).
- Czas klipu = czas sceny − `start_s` ujęcia + `in_s` (oś `os_v4.json`).

## 4. Tabela (25 kwestii, oś sceny v4)

| Ujęcie | Kwestia | Start −40 / −35 [s] | Koniec −35 / −40 [s] | **Okno [s sceny v4]** | Ujęcie: start_s; in–out | **Okno [s klipu]** | Okno v3 [s sceny v3] | Przesunięcie vs v3 [s] |
|---|---|---|---|---|---|---|---|---|
| UJ11-06 | E01-P3-001 | 26,000 / 26,000 | 29,709 / 29,727 | **26,000–29,727** | 25,000; 0,000–5,125 | **1,000–4,727** | 26,000–29,727 | 0 |
| UJ11-07 | E01-P3-002 | 30,420 / 30,420 | 32,397 / 32,410 | **30,420–32,410** | 30,125; 0,708–7,000 | **1,003–2,993** | 30,420–32,410 | 0 |
| UJ11-09 | E01-P3-003 | 50,380 / 50,410 | 51,347 / 51,377 | **50,380–51,377** | 49,417; 0,000–2,333 | **0,963–1,960** | 50,380–51,377 | 0 |
| UJ11-10 | E01-P3-004 | 52,020 / 52,040 | 52,564 / 52,622 | **52,020–52,622** | 51,750; 0,708–1,833 | **0,978–1,580** | 52,020–52,622 | 0 |
| UJ11-11 | E01-P3-005 | 54,880 / 54,880 | 58,010 / 58,011 | **54,880–58,011** | 52,875; 0,000–7,000 | **2,005–5,136** | 54,880–58,011 | 0 |
| UJ11-12 | E01-P3-006 | 61,380 / 61,380 | 62,857 / 62,937 | **61,380–62,937** | 59,875; 0,000–3,375 | **1,505–3,062** | 61,380–62,937 | 0 |
| UJ11-13 | E01-P3-007 | 63,470 / 63,520 | 64,029 / 64,036 | **63,470–64,036** | 63,250; 0,708–1,875 | **0,928–1,494** | 63,470–64,036 | 0 |
| UJ11-14 | E01-P3-008 | 64,680 / 64,710 | 66,425 / 66,427 | **64,680–66,427** | 64,417; 0,708–5,000 | **0,972–2,719** | 64,680–66,427 | 0 |
| UJ11-17 | E01-P3-009 | 79,700 / 79,710 | 80,662 / 80,678 | **79,700–80,678** | 78,708; 0,000–2,375 | **0,992–1,970** | 79,700–80,678 | 0 |
| UJ11-18 | E01-P3-010 | 83,080 / 83,090 | 83,825 / 83,875 | **83,080–83,875** | 81,083; 1,000–3,917 | **2,997–3,792** | 83,080–83,875 | 0 |
| UJ11-19 | E01-P3-011 | 84,080 / 84,080 | 87,587 / 87,593 | **84,080–87,593** | 84,000; 0,917–8,000 | **0,997–4,510** | 84,080–87,593 | 0 |
| UJ11-21 | E01-P3-012 | 97,450 / 97,520 | 98,309 / 98,382 | **97,450–98,382** | 95,083; 0,000–7,000 | **2,367–3,299** | 97,450–98,382 | 0 |
| UJ11-23 | E01-P3-013 | 107,080 / 107,080 | 107,751 / 107,905 | **107,080–107,905** | 106,083; 0,000–7,000 | **0,997–1,822** | 107,080–107,905 | 0 |
| UJ11-29 | E01-P3-014 | 135,070 / 135,070 | 136,468 / 136,528 | **135,070–136,528** | 134,083; 0,000–2,750 | **0,987–2,445** | 135,070–136,528 | 0 |
| UJ11-30 | **E01-P3-015** | 137,120 / 137,130 | 137,633 / 137,671 | **137,120–137,671** | 136,833; 0,708–1,875 | **0,995–1,546** | — | — (nowa) |
| UJ11-31 | E01-P3-016 | 138,280 / 138,290 | 139,180 / 139,251 | **138,280–139,251** | 138,000; 0,708–2,292 | **0,988–1,959** | 138,410–139,376 | −0,125 |
| UJ11-32 | E01-P3-017 | 139,870 / 139,870 | 142,776 / 142,795 | **139,870–142,795** | 139,583; 0,708–7,000 | **0,995–3,920** | 140,000–142,920 | −0,125 |
| UJ11-33 | E01-P3-018 | 147,370 / 147,370 | 148,285 / 148,320 | **147,370–148,320** | 145,875; 0,000–5,000 | **1,495–2,445** | 147,500–148,445 | −0,125 |
| UJ11-34 | E01-P3-019 | 152,620 / 152,630 | 153,831 / 153,884 | **152,620–153,884** | 150,875; 0,000–5,000 | **1,745–3,009** | 152,750–154,009 | −0,125 |
| UJ11-36 | E01-P3-020 | 162,870 / 162,870 | 167,084 / 167,096 | **162,870–167,096** | 161,875; 0,000–5,625 | **0,995–5,221** | 163,000–167,221 | −0,125 |
| UJ11-37 | E01-P3-021 | 167,790 / 167,790 | 168,295 / 168,296 | **167,790–168,296** | 167,500; 0,708–1,917 | **0,998–1,504** | 167,920–168,421 | −0,125 |
| UJ11-38 | **E01-P3-022** | 168,970 / 169,000 | 169,385 / 169,393 | **168,970–169,393** | 168,708; 0,708–1,792 | **0,970–1,393** | — | — (nowa) |
| UJ11-39 | E01-P3-023 | 170,060 / 170,080 | 177,568 / 177,583 | **170,060–177,583** | 169,792; 0,708–10,000 | **0,977–8,500** | 170,520–178,041 | −0,458 |
| UJ11-41 | E01-P3-024 | 184,080 / 184,080 | 184,846 / 184,904 | **184,080–184,904** | 183,083; 0,000–2,083 | **0,997–1,821** | 184,540–185,363 | −0,458 |
| UJ11-42 | E01-P3-025 | 187,170 / 187,170 | 188,784 / 188,795 | **187,170–188,795** | 185,167; 1,000–7,000 | **3,003–4,628** | 187,630–189,253 | −0,458 |

## 5. Przesunięcia względem v3

- P3-001 … P3-014 (UJ11-01 … UJ11-29): **0**.
- P3-016 … P3-021 (UJ11-31 … UJ11-37, także UJ11-38): **−0,125 s** (3 klatki).
- P3-023 … P3-025 (UJ11-39 … UJ11-44): **−0,458 s** (11 klatek; dokładnie −0,4583).
- W pomiarze na ramkach 10 ms starty wychodzą −0,13 / −0,46 (kwantyzacja ramek), końce −0,125 / −0,458.
- Okna w sekundach klipu dla przesuniętych kwestii się nie zmieniają (zmienia się tylko `start_s` ujęć; różnice ≤ 0,01 s
  z kwantyzacji ramek). Zmieniają się tylko `out_s` UJ11-30 i UJ11-38 (sek. 1).

## 6. Normy (pomiar na plikach końcowych, ffmpeg ebur128)

| Plik | I całego pliku | I odcinków mowy | TP | Skok próbki na stykach (maks.) |
|---|---|---|---|---|
| v4.flac | **−20,5 LUFS** | −20,1 LUFS | **−3,8 dBTP** | 0,0057 (nowe kwestie ≤ 0,00035) |
| v4.mp3 | −20,8 LUFS | −20,4 LUFS | −4,1 dBTP | 0,0055 |

- Bez limitera i bez normalizacji miksu; każda kwestia −23,5 LUFS mono na odcinku mowy, TP kwestii ≤ −1,2 dBTP
  (P3-015: +4,4 dB, szczyt −3,8 dBFS; P3-022: −1,8 dB, szczyt −8,0 dBFS). L = R.
- Przerwy pytanie → odpowiedź (sygnał, −35 / −40): 014→015 0,66 / 0,59; 015→016 0,66 / 0,61; 021→022 0,71 / 0,67;
  022→023 0,70 / 0,67 s. Pozostałe pary ≤ 0,71 s, przerwanie 010→011 0,26 s. Pauzy ze scenariusza bez zmian
  (009→010 2,43 s, 024→025 2,32 s).
- Styki: przy wejściu i wyjściu każdej wklejonej kwestii próbka = 0,0 (cisza cyfrowa), skok ≤ 0,0057 (FLAC) —
  brak kliknięć. Maksymalny skok w całym pliku (0,37) leży wewnątrz mowy.

## 7. Poprawka rundy 2

- W r1 skrypt szukał silence_start tylko w przedziale e−0,02…e+0,05 s od końca ostatniego odcinka (ramki). W r2 ta granica
  jest usunięta, a wszystkie 25 okien przeliczyłem skryptem (`zloz_dialog_sc10_v4.py okna`). Pliku audio nie zmieniałem.
- Zmiana > 0,04 s tylko w jednym oknie: **P3-013 (UJ11-23)**. Koniec przy −40 dB: 107,810 → **107,905**. Okno w scenie:
  **107,080–107,905**, w klipie: **0,997–1,822**. Pozostałe 24 okna są identyczne jak w r1.
- Kontrola (3 kwestie losowane, seed 231: P3-001, P3-005, P3-013), surowy silence_start z ffmpeg (d = 0,2) na v4.flac:
  - −35 dB: 29,709 / 58,0095 / 107,751;
  - −40 dB: 29,7271 / 58,0109 / 107,905.
  Wartości zgadzają się z tabelą.
