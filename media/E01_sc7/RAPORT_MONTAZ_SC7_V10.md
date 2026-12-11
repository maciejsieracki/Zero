# Raport montażu sceny 7 v10

Operator, 0 USD, lokalnie. **Status: po operatorze, niezatwierdzone** (brak EVAL i FC, ECHO-314). Film `montaz/E01_SCENA07_v10_zastepcze_UJ8-09.mp4` (17,6 MB, 147,792 s, 3547 kl., SHA-256 5ac708ed…). v7-v9 nietknięte.

## Dźwięk
Strumień audio zdekodowany do PCM ma hash identyczny z v9 (20dcdf8f…). Całość −21,7 LUFS, szczyt −1,9 dBFS, jak v9; długość i liczba klatek bez zmian. Obraz różni się od v9 tylko w 34,9-44,8, 65-69, 99,9-104,8, 123,7-127,8 i 143,8-147,8 s.

## Poprawki (kolejność z diagnozy)
| ID | Ujęcie | Status | Co zrobiono |
|---|---|---|---|
| S7-01 | UJ8-07 | wykonane | powrót do lokalny_v1, bez biurka przy drzwiach |
| S7-06 | UJ8-14 | wykonane | tablica zmazana płytą z klatki 0, gładka maska |
| S7-11 | UJ8-26 | wykonane | mgiełka z ust usunięta z rozmytego tła |
| S7-09 | UJ8-21 | wykonane | przybliżenie ×1,5 na Marka w kadrach szerokich, synchron bez zmian |
| S7-13 | UJ8-30 | wykonane | jedno ujęcie: UJ8-26 kl. 0-29 zwolnione, najazd ×1,07, usta zamknięte |
| S7-03 | UJ8-08/09 | wykonane | prosty szkic zmazany, schemat z UJ8-07 przez homografię (przybliżoną) |
| S7-02 | UJ8-08 | wykonane | biurko i lampka usunięte; płyta ściany, drzwi i podłogi namalowana syntetycznie |
| S7-12 | UJ8-26 | wykonane | Aga z UJ8-25 (usta zamknięte) w prawym dolnym rogu, pętla |
| S7-05 | UJ8-12 | **niewykonane** | włosy Very w ruchu na tle drzwi i biurka, kolory zbliżone, brak wiarygodnej maski; bez frędzli nie da się lokalnie |
| S7-08 | UJ8-16 | niewykonane (płatne) | zostaje v9; wymaga zgody (ok. 0,52 USD) |
| S7-10 | UJ8-24 | bez zmian | wg diagnozy |

## Ograniczenia
- UJ8-12 i UJ8-16 zostają z biurkiem przy drzwiach (klipy `_biurko_v9`); uwaga właściciela o 0:56 i 1:05-1:32 nadal otwarta.
- S7-02: podłoga jest gładka, bez prawdziwej faktury; do oceny wzrokowej.
- S7-03: tylko UJ8-08/09; schematu w UJ8-12, 13, 16 nie nakładano.
- S7-13: znika plan ogólny Very z dawnego UJ8-30.
- UJ8-09 zastępcze powstało z klatki 89 poprawionego UJ8-08.

## Pliki
- Film: `media/E01_sc7/montaz/E01_SCENA07_v10_zastepcze_UJ8-09.mp4`, `zloz_sc7_v10.py`, `mapowanie_klipow_lokalnych_v10.json`.
- Skrypty: `montaz/retusz_S7-01_UJ8-07.py`, `S7-02`, `S7-03`, `S7-06`, `S7-09`, `S7-11`, `S7-12`, `S7-13` (`retusz_S7-*.py`), `retusz_v10_lib.py`.
- Klipy `wideo/*_v10*.mp4` z `.meta.json`: UJ8-08, 08_v10a, 09_zastepcze, 14, 21, 26 (v10 i v10b_aga), 30.
- Podglądy przed/po: `media/E01_sc7/podglad_v10/S7-*_przed_po.png`.

Testy: macierz zależności DIFF RAZEM=0 i skan zestawu (kod 0), patrz commit.
