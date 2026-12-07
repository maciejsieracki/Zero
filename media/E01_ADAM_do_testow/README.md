# E01 ADAM — pliki do oglądania i testów (chronologicznie)

| Plik | Zawartość | Długość | Źródło |
|---|---|---|---|
| `E01_SCENA00_ADAM_Czolowka.mp4` | Scena 00 — czołówka (ZERO na początku, ADAM na końcu) | 0:35 | `media/scena0/SCENA0_FINAL_35s.mp4` (skrót zaakceptowanej wersji, `media/scena0/montaz/skroc_scene0_35s.sh`; wariant 30 s obok) |
| `E01_SCENA01_ADAM_Nowy_Swiat_Michal_i_Karolina.mp4` | Scena 01 — Nowy Świat, Michał i Karolina | 1:16,5 | `media/scena1/SCENA1_wideo_audio_v19.mp4` (zaakceptowana — v19, właściciel 1B, ECHO-110; wcześniej v17) |
| `E01_SCENA00-01_ADAM_Czolowka_i_Nowy_Swiat.mp4` | Sceny 00 i 01 złączone | 1:51,5 | złożenie dwóch powyższych |
| `E01_SCENA02_ADAM_Centrum_PSE_Normalna_sroda.mp4` | Scena 02 — Centrum PSE, „Normalna środa” (ujęcia A–L); kwestia Marty „Słuchaj, Aga Bryk dzwoniła ostatnio?” (ECHO-121) | 1:02,2 | `media/scena2/montaz/S2_podglad_A-L.mp4` (skrypt `media/scena2/miks_podglad_scena2.py`) |
| `E01_SCENA02-03_ADAM_PSE_i_Oslo.mp4` | Sceny 02 i 03 złączone | 1:54,8 | złożenie |
| `E01_SCENA03_ADAM_Oslo_BSL4.mp4` | Scena 03 — Oslo, BSL-4, napis „T−14” na początku (0,3–3,3 s); bez zbliżenia dłoni z zakrętką (UJ3-09 wycięte, ECHO-111) | 0:44,5 | `media/scena3/montaz/zloz_scene3.sh` |
| `E01_SCENA04_ADAM_Szpital_Aga.mp4` | Scena 04 — szpital, Aga, napis „T−9”; pocałunek w czoło z czułym objęciem barku (UJ5-04 v2, ECHO-119) | 1:12,5 | `media/scena4/SCENA4_FINAL_wideo_audio.mp4` |
| `E01_SCENA00-04_ADAM_calosc.mp4` | Sceny 00–04 po kolei (blok P1 między 02 a 03 jeszcze niewygenerowany) | 4:58,8 | złożenie pięciu scen |

Napisy czasu akcji: format „T−N” (bez słowa MINUS i bez „dni”), decyzja właściciela 2026-12-06.

**Scena 3 (ECHO-109, 2026-12-06):** szept Very po norwesku („Nå er alt over.”), bez polskiego napisu — `E01_SCENA03_ADAM_Oslo_BSL4.mp4` i złożenie w nowej kolejności są już w tej wersji. Starsze złożenia (`…calosc.mp4`, `…calosc_v19.mp4`, `…SCENA02-03…`) mają jeszcze polski szept i starą kolejność.

**Nowa kolejność (ECHO-108, 2026-12-06):** `E01_SCENA00-04_ADAM_calosc_kolejnosc_0-3-1-2-4.mp4` (4:53,8) — czołówka → scena 3 (laboratorium, od 0:35) → scena 1 (od 1:19,5) → scena 2 (od 2:36) → scena 4 (od 3:41,3). Scena 1 = v19, scena 3 bez UJ3-09 (ECHO-111). Wg scenariusza (ECHO-111) między sceną 2 a 4 wejdzie wstawka T−10, a po scenie 4 blok P1.

**Scena 1 = v19 (ECHO-110, 2026-12-06):** właściciel zaakceptował v19. Plik sceny 01, złożenie 00–01 i złożenie w nowej kolejności `…kolejnosc_0-3-1-2-4.mp4` zawierają już v19 (kontrola co 5 s: przesunięcia 0,000). Starsze `…calosc.mp4` ma jeszcze v17.

**Wariant do obejrzenia:** `E01_SCENA00-04_ADAM_calosc_v19.mp4` (4:58,8) — to samo co `E01_SCENA00-04_ADAM_calosc.mp4`, ale scena 1 w wersji v19 (`media/scena1/SCENA1_wideo_audio_v19.mp4`: kwestie przesunięte pod zmierzony ruch ust, audio v8). (Historyczne — v19 zaakceptowana w ECHO-110.)

Złożenia robi `narzedzia/zlacz_sceny.sh` (obraz i dźwięk każdej sceny przycięte do długości obrazu — bez sumowania przesunięć).

Wzór nazw: instrukcja `docs/produkcja/wideo/INSTRUKCJA_unikanie_bledow_generowania_wideo.md`, §13.

**Scena 4 = UJ5-04 v2 (ECHO-119, 2026-12-06):** pocałunek w czoło z objęciem barku. Plik sceny 04 i złożenie `…kolejnosc_0-3-1-2-4.mp4` mają już v2 (kontrola co 5 s: przesunięcia 0,000). Starsze złożenia mają v1.

**Scena 2 z nową kwestią Marty (ECHO-121, 2026-12-06):** „Słuchaj, Aga Bryk dzwoniła ostatnio?” w ujęciu I (skrócone i zwolnione, bez generowania). Złożenie 0-3-1-2-4: 4:50,7 — scena 2 od 2:36, scena 4 od 3:38,2; kontrola co 5 s: 0,000.

**Scena 5 — podgląd (ECHO-135, 2026-12-06):** `E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_podglad.mp4` (2:10,5) — dawny blok P1, 19 ujęć z `media/blokP1/wideo/` + audio (kwestie, efekty, tło). Robią go `media/blokP1/montaz/zloz_audio_S5_podglad.py` i `zloz_wideo_S5_podglad.sh`. Wersja robocza: UJ3-06/07 (drzwi przesuwne, przycięte do 8,25 s) i UJ3-09 (przycięte do 5,3 s) czekają na poprawki v2.

**Całość 00–05 (ECHO-144, 2026-12-07):** `E01_SCENA00-05_ADAM_calosc_kolejnosc_0-3-1-2-4-5.mp4` (7:04,7) — czołówka → scena 3 (od 0:35) → scena 1 (od 1:19,5) → scena 2 (od 2:36) → scena 4 (od 3:38,2) → scena 5 / dawny P1 (od 4:50,7, zamknięta po ECHO-143). Złożone `narzedzia/zlacz_sceny.sh` z plików pojedynczych scen. Kontrola dźwięku co 5 s względem plików scen: przesunięcia 0,000 s, w scenie 2 najwyżej 0,037 s (mniej niż jedna klatka). Wstawki T−10 jeszcze nie ma.

**Scena 1 = v21 z audio v10 (ECHO-149, 2026-12-07):** przytulenie (K02_v2), zbliżenie z głaskaniem swetra palcami (K03_v2), rozmowa w objęciu w naturalnym tempie (K04_v2), dźwięk v10 (każda kwestia startuje w klatce otwarcia ust, wibracja razem z rozświetleniem ekranu, poziomy kwestii wyrównane w całej scenie — decyzja 4A). Plik sceny 01 (1:21,0), złożenie 00–01 (1:56,0) i całość `…kolejnosc_0-3-1-2-4-5.mp4` (7:09,3; scena 2 od 2:40,5, scena 4 od 3:42,8, scena 5 od 4:55,3) przebudowane. Kontrola dźwięku co 5 s: przesunięcia 0,000 s, w scenie 4 najwyżej 0,023 s (mniej niż klatka).

**Napis w scenie 5 (ECHO-151, 2026-12-07):** właściciel: napisy „ile lat wcześniej” zostają, a scena 5 dostaje napis po angielsku **„WARSAW. 40 YEARS AGO”** (żeby było wiadomo, że to retrospekcja). Dodany bezkosztowo w montażu (`narzedzia/napis_czasu.sh`: lewy dolny róg, #F2F2F2 z cieniem, 22 px, 0,5–4,5 s z przenikaniem 0,4 s). Plik sceny 05 i całość 00–05 przebudowane; wersja bez napisu: `media/blokP1/montaz/SCENA5_podglad_wideo_audio.mp4`.
