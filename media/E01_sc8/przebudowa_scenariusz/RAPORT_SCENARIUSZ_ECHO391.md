# Raport ECHO-391: scenariusz sceny 8 po przebudowie (2026-12-12)

Koszt 0 USD, nic nie generowano. Kopie przed zmianą: `*/_kopie_przed_ECHO391/` w scenariusze, docs/produkcja/ujecia, wideo, audio. Planu `PLAN_PRZEBUDOWY_SC8_v*.md` brak; spójność z ECHO-390 (zostają 0–3, 44–59, 70–78 s).

## Zmienione pliki
- `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` + `MANIFEST.sha256` (SCENA 8 i obsada)
- `docs/produkcja/wideo/KARTY_UJEC_scena6.md` (nowa sek. A0.6, nadrzędna; noty przy UJ9-02/03/04/08/14)
- `docs/produkcja/ujecia/UJ09_scena6.md` (nota), `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (nota)
- `docs/produkcja/audio/E01_inwentarz_audio.md/.json` (E01-S06-001 nieużywana; plik nagrania zostaje)

## Przed/po
- Było: „Nagle: zadzwoniła dyżurna z drugiego końca sali.” + kwestia DYŻURNEJ + „Marta idzie do telefonu.”
- Jest: „Nagle: zadzwonił telefon na jej biurku.”; Marta „(odbiera, siedząc)”.
- Było: „Stoi przez chwilę.” / „Wraca do swoich monitorów.”
- Jest: „Odkłada słuchawkę na to samo miejsce na biurku. Siedzi przez chwilę.” / „Odwraca się do swoich monitorów.”
- Obsada: usunięty wiersz „Dyżurna PSE (scena 8)”; Marta „siedzi przy swoim biurku”.
- Karta: UJ9-02 wypada; UJ9-03 bez wstawania i kroków; UJ9-04…14 Marta siedzi; biurka w równoległych rzędach.
- Kontrole: macierz DIFF RAZEM=0, skan_zestawu exit 0, zbuduj_spec OK.

## Do odświeżenia (nie regenerowano)
Czytanki PDF E01, audiobook (`docs/audiobook/.../e01_audiobook.md`, `slad_dodatkow.md`), `media/E01_sc8/spec_sc8_flash480.json` i prompty sek. 4 karty (stary stan), `E01_elevenlabs_kwestie.txt`/instrukcja (S06-001), `OKNA_UST_sc7_sc8.md`, pakiet A01/A03/A04, oś `E01_SCENA08_os_v3.json`, `R01` referencje DYZURNA.

## Pytania do właściciela
1. Marta „rozmawia z Tomkiem przy mapie”, a siedzi: zostawić, czy Tomek stoi przy jej biurku?
2. Dzwonek telefonu: efekt z biblioteki OK? (w audio v3 go nie było)
3. Muzyka sceny (start od S06-001) ma startować od pierwszej kwestii Marty — potwierdzić.
4. Przerwa przed „Kowalska, słucham.” po wyjęciu kwestii dyspozytorki: ile trwa dzwonek?
Luki w dialogu: brak (żadna kwestia nie odnosi się do słów dyżurnej).
