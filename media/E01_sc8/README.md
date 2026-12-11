# E01 — scena 8 (dawna scena 6, ujęcia UJ9, Centrum PSE, T−9): pliki techniczne wideo

Numeracja: scena 8 w filmie = dawna scena 6, karty `docs/produkcja/wideo/KARTY_UJEC_scena6.md` (z A0.5 — telefon
biurkowy na pustym stanowisku), ujęcia `UJ9-…` (`docs/produkcja/NUMERACJA_SCEN_E01.md`). `KARTY_UJEC_scena8.md`
i `media/scena8` to INNA scena (9) — nie dotyczy. Zlecenie: WIDEO-sc7-sc8-PRZYG-01 (ECHO-251, BG-08).

## Pliki

| Plik | Co robi |
|---|---|
| `zbuduj_spec_sc8.py` | buduje `spec_sc8_flash480.json` z karty (A0.4, A0.5, sek. 4) i sprawdza ją niezależnie: tabelę A0.4 i nagłówki sek. 4 czyta z pliku karty, in/out i długości z osi audio, statusy FAIL z `STATUS_WERYFIKACJI_2026-12-10.md`. Przy rozbieżności > 1 klatki kończy się błędem i nie zapisuje spec. |
| `spec_sc8_flash480.json` | 16 klipów (UJ9-11/12 to jeden klip): model, 480p, `ratio` `adaptive` (tryb klatek; klatki 1920×1080 = 16:9), 24 kl./s, `generate_audio=false`, długość generacji, montaż in–out z karty, okna ust, START/KONIEC ze statusem klatki, prompt EN. |
| `montaz/zloz_sc8.sh` | montaż: klipy z `wideo/<ID>.mp4` cięte wg osi `E01_SCENA08_os_v3.json` (klatki; insert szafy UJ9-16 = 1,5–2,5 s klipu), sklejone 854×480 / 24 kl./s, miks `E01_SCENA08_audio_v3.flac`, napis „T−9” 0,5–4,5 s (`narzedzia/napis_czasu.sh`), kontrola TP ≤ −1 dBTP i rozmiaru < 90 MB. `--dry-run`: bez klipów sprawdza oś, spec, poziom mowy (−20,5 LUFS ±0,5) i listę plików. |

```
python3 -I media/E01_sc8/zbuduj_spec_sc8.py          # spec + kontrole, bez sieci
bash media/E01_sc8/montaz/zloz_sc8.sh --dry-run       # kontrola osi i listy plików, kod 0
bash media/E01_sc8/montaz/zloz_sc8.sh                 # montaż (wymaga 16 klipów)
```

Napis „T−9”: karta wymaga go na początku sceny, w montażu (A0.1, A0.2), bez położenia i czasu. Skrypt używa
`narzedzia/napis_czasu.sh` (lewy dolny róg, 0,5–4,5 s, jak napis sc. 7); inny wariant = zmiana `NAPIS_OD/NAPIS_DO`
w skrypcie.

## Generowanie (PŁATNE — tylko na wyraźne polecenie właściciela z kwotą)

`python3 -I media/E01_sc8/zbuduj_spec_sc8.py --generuj UJ9-15 [ID …] --limit-usd KWOTA`
Bez flagi `--generuj` skrypt nie importuje modułów sieciowych i nie wysyła żądań. Z flagą najpierw liczy od nowa
bramkę (`media/E01_wspolne/bramka_klatek.py`) i kończy się kodem 2 z podanym powodem, zanim zaimportuje moduły
sieciowe, gdy: (a) klatka START (lub KONIEC w trybie klatek) nie ma odbioru w STATUS sek. A i w EVAL/FC sesji
weryfikacyjnej (MANIFEST dostawcy się nie liczy); (b) SHA-256 pliku różni się od SHA zapisanego w odbiorze;
(c) ujęcie ma blokadę w karcie (czytaną z sekcji A0.2 pliku karty, z numerem wiersza) — także z `--audio-echo218`.
Odmawia też, gdy koszt przekracza `--limit-usd`. Pole `gotowy_do_generacji` w specu = brak powodów
(`bramka_powody`). Klucz: nagłówek
`Authorization: Bearer proxy-injected` (wstawia go proxy). Przełącznik `--audio-echo218` domyślnie wyłączony.

## Koszt generacji (do zgody właściciela)

Stawka: Seedance 2.5 Flash 480p **0,0675 USD/s** (`KARTY_UJEC_scena6.md` sek. 6; `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` w. 65).

| Pozycja | Sekundy | USD |
|---|---|---|
| 16 klipów, długości „Generować” z karty | 98 s | **6,62** (6,615) |
| z zapasem na powtórki 20–30 % | — | 7,94–8,60 |

Sceny 7 i 8 razem: 270 s × 0,0675 = **18,23 USD** (z zapasem 20–30 %: 21,87–23,69 USD).

## Stan klatek (2026-12-11, po ECHO-303)

Wszystkie 19 klatek sc. 8 ma odbiór w `media/E01_wspolne/bramka_klatek.py`: 17 z `SC8_ZAMKNIECIE.md` (wiersz klatka|plik|werdykt
PASS/PWN/CLEAR, nazwa pliku i rola zgodne, pełny SHA-256 przypięty w `ODBIORY`, równy SHA pliku i obecny w źródle) oraz UJ9-15 i UJ9-17
ze STATUS sek. A. Spec: 16 z 16 klipów gotowych do generacji (bramka), prompty UJ9-03 i 04 skrócone do limitu 650 słów.
Testy bez sieci: `python3 -I media/E01_sc8/test_sc8.py` (25). Plan, kosztorys i pytania: `docs/produkcja/wideo/SC8_*.md`.
