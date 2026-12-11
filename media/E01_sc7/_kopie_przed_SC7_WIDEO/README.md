# E01 — scena 7 (dawny blok P2, ujęcia UJ8): pliki techniczne wideo

Numeracja: scena 7 w filmie = dawny blok P2, karty `docs/produkcja/wideo/KARTY_UJEC_P2.md`, ujęcia `UJ8-…`
(`docs/produkcja/NUMERACJA_SCEN_E01.md`). `KARTY_UJEC_scena7.md` i `media/scena7` to INNA scena (11) — nie dotyczy.
Zlecenie: WIDEO-sc7-sc8-PRZYG-01 (ECHO-251, BG-08).

## Pliki

| Plik | Co robi |
|---|---|
| `zbuduj_spec_sc7.py` | buduje `spec_sc7_flash480.json` z karty (A0.4, sek. 4) i sprawdza ją niezależnie: tabelę A0.4 i nagłówki sek. 4 czyta z pliku karty, in/out i długości z osi audio, statusy FAIL z `STATUS_WERYFIKACJI_2026-12-10.md`. Przy rozbieżności > 1 klatki kończy się błędem i nie zapisuje spec. |
| `spec_sc7_flash480.json` | 29 klipów (UJ8-05/06 to jeden klip): model, 480p, `ratio` `adaptive` (tryb klatek; klatki 1920×1080 = 16:9), 24 kl./s, `generate_audio=false`, długość generacji, montaż in–out z karty, okna ust, START/KONIEC ze statusem klatki, prompt EN. |
| `montaz/zloz_sc7.sh` | montaż: klipy z `wideo/<ID>.mp4` cięte wg osi `E01_SCENA07_os_v6.json` (klatki), sklejone 854×480 / 24 kl./s, miks `E01_SCENA07_audio_v6.flac`, napis „WARSAW. 29 YEARS AGO” 0,5–4,5 s (`narzedzia/napis_czasu.sh`), kontrola TP ≤ −1 dBTP i rozmiaru < 90 MB. `--dry-run`: bez klipów sprawdza oś, spec, poziom mowy (−20,5 LUFS ±0,5) i listę plików. |

```
python3 -I media/E01_sc7/zbuduj_spec_sc7.py          # spec + kontrole, bez sieci
bash media/E01_sc7/montaz/zloz_sc7.sh --dry-run       # kontrola osi i listy plików, kod 0
bash media/E01_sc7/montaz/zloz_sc7.sh                 # montaż (wymaga 29 klipów)
```

## Generowanie (PŁATNE — tylko na wyraźne polecenie właściciela z kwotą)

`python3 -I media/E01_sc7/zbuduj_spec_sc7.py --generuj UJ8-22 [ID …] --limit-usd KWOTA`
Bez flagi `--generuj` skrypt nie importuje modułów sieciowych i nie wysyła żądań. Z flagą najpierw liczy od nowa
bramkę (`media/E01_wspolne/bramka_klatek.py`) i kończy się kodem 2 z podanym powodem, zanim zaimportuje moduły
sieciowe, gdy: (a) klatka START (lub KONIEC w trybie klatek) nie ma odbioru w STATUS sek. A i w EVAL/FC sesji
weryfikacyjnej (MANIFEST dostawcy się nie liczy); (b) SHA-256 pliku różni się od SHA zapisanego w odbiorze;
(c) ujęcie ma blokadę w karcie (czytaną z sekcji A0.2 pliku karty, z numerem wiersza) — także z `--audio-echo218`.
Odmawia też, gdy koszt przekracza `--limit-usd`. Pole `gotowy_do_generacji` w specu = brak powodów
(`bramka_powody`). Klucz: nagłówek
`Authorization: Bearer proxy-injected` (wstawia go proxy; klucza nie ma w żadnym pliku). Przełącznik
`--audio-echo218` (test dźwięku z generatora, ECHO-218) domyślnie wyłączony — tylko po osobnej zgodzie właściciela.

## Koszt generacji (do zgody właściciela)

Stawka: Seedance 2.5 Flash 480p **0,0675 USD/s** (`KARTY_UJEC_P2.md` sek. 6; `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` w. 65).

| Pozycja | Sekundy | USD |
|---|---|---|
| 29 klipów, długości „Generować” z karty | 172 s | **11,61** |
| w tym laboratorium UJ8-01…19 (18 klipów) | 113 s | 7,63 |
| w tym kuchnia UJ8-20…30 (11 klipów) | 59 s | 3,98 |
| z zapasem na powtórki 20–30 % | — | 13,93–15,09 |

Sceny 7 i 8 razem: 270 s × 0,0675 = **18,23 USD** (z zapasem 20–30 %: 21,87–23,69 USD). Szczegóły sc. 8: `media/E01_sc8/README.md`.

## Stan klatek (2026-12-10, wg STATUS i FC)

Odbiór (STATUS + EVAL/FC, SHA zgodne), START: UJ8-22, UJ8-25 v2, UJ8-26, UJ8-30. Gotowe do generacji: UJ8-22, UJ8-30.
Zablokowane w karcie: UJ8-25…27 (decyzja właściciela, KARTY_UJEC_P2.md w. 41), UJ8-09 (Q25, w. 39). UJ8-10: bez odbioru
(eksport v2 BLOCK w STATUS — plik ucięty). Reszta: OCZEKUJE z placeholderem
`E01_SC07_<ID>_<start|koniec>_<wersja po przyjęciu>.png`. Po przyjęciu klatki: dopisać ją w `ODBIORY` w
`media/E01_wspolne/bramka_klatek.py` (ścieżka, SHA jak w EVAL/FC, plik źródłowy) i zbudować spec ponownie. Klatek z FAIL nie wpisywać.
