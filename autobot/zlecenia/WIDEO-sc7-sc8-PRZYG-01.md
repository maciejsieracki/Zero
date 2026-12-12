# WIDEO-sc7-sc8-PRZYG-01: pliki techniczne wideo sc7–8 poza klatkami

## Wyzwalacz
Właściciel, 2026-12-10: „Sprawdź czy masz wszystko do sceny siódmej i ósmej, co potrzebujesz poza zdjęciami.”
Inwentarz orkiestratora pokazał braki: nie ma specyfikacji promptów wideo (spec JSON) ani skryptu, który ją buduje, dla 45 klipów (UJ8-01…30 i UJ9-01…17). Nie ma też skryptu składania scen. Decyzje techniczne podejmuje orkiestrator (ECHO-245).

## GOAL
Dla sc7 (UJ8) i sc8 (UJ9) mają istnieć:
- skrypty `zbuduj_spec`,
- wygenerowane przez te skrypty spec JSON, które pokrywają każdy klip z kart,
- skrypty montażu, które składają klipy z osią audio v6/v3,
- wszystko bez żadnego płatnego wywołania API.

## Allowlista
- `media/E01_sc7/` (nowy katalog): `zbuduj_spec_sc7.py`, `spec_sc7_flash480.json`, `montaz/zloz_sc7.sh`, `README.md`.
- `media/E01_sc8/` (nowy katalog): odpowiedniki dla sc8.
- `docs/produkcja/wideo/RAPORT_WIDEO_sc7_sc8_PRZYG_01*.md`.
- UWAGA: NIE używać nazw `media/scena7` ani `media/scena8`. To stare numery, które dziś odpowiadają scenom 11 i 9.

## Źródła
- Karty ujęć:
  - `docs/produkcja/wideo/KARTY_UJEC_P2.md` (sc7),
  - `docs/produkcja/wideo/KARTY_UJEC_scena6.md` (sc8, z A0.5).
- Numeracja: `docs/produkcja/NUMERACJA_SCEN_E01.md`.
- Osie audio:
  - `media/audio_scen/E01/E01_SCENA07_os_v6.json`,
  - `media/audio_scen/E01/E01_SCENA08_os_v3.json`.
- Okna ust: `docs/produkcja/audio/OKNA_UST_sc7_sc8.md`.
- Wzorce:
  - `media/scena5/zbuduj_spec_scena5.py` i `spec_scena5_flash480.json`,
  - `media/scena5/montaz/`,
  - `narzedzia/zlacz_sceny.sh`, `narzedzia/napis_czasu.sh`, `narzedzia/kontrola_rozmiaru.sh`.

## Wymagania
1. Model i parametry jak w scenach 0–6:
   - Seedance 2.5 Flash, 480p, 16:9, 24 kl./s;
   - `generate_audio=false`. Test ECHO-218 wymaga osobnej zgody właściciela, więc tylko jako przełącznik w skrypcie, domyślnie wyłączony.
2. Długości klipów z kart i z osi audio. Suma klipów sceny jest równa długości osi.
3. Każdy klip ma:
   - pole START i KONIEC z nazwą klatki;
   - status klatki według `media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md`: PRZYJĘTA albo OCZEKUJE.
   - Nazwa pliku to placeholder do uzupełnienia po przyjęciu. Nie wpisywać nazw klatek z wynikiem FAIL.
4. Prompt ruchu EN z karty: ruch kamery, akcja, okno ust. Bez liczbowego wieku dziecka (ECHO-223).
5. Skrypt montażu:
   - klipy plus audio miksu v6/v3;
   - napis czasu tam, gdzie wymaga go karta;
   - −20,5 LUFS na mowie, ≤ −1 dBTP (ECHO-199);
   - kontrola rozmiaru < 90 MB;
   - tryb `--dry-run`, który bez klipów sprawdza oś i listę plików.
6. Koszt: w README wyliczony koszt generacji obu scen według cennika użytego wcześniej (stawka i źródło w repo).

## Kryterium końca (PRAWDA/FAŁSZ)
1. Liczba klipów w spec jest równa liczbie ujęć w kartach (sc7 i sc8 osobno).
2. Suma długości jest równa osi audio, z dokładnością do 1 klatki.
3. Żaden plik klatki z FAIL nie jest wskazany jako wejście.
4. `--dry-run` obu skryptów montażu kończy się kodem 0.
5. Macierz DIFF 0, skan 0.
6. Brak sekretów: klucz tylko jako `Bearer proxy-injected`.
7. Zero płatnych wywołań. Skrypt nie wysyła żądań, jeśli nie dostanie jawnej flagi `--generuj`.

## Reguła przeciw samooszukiwaniu
- Nie liczyć zgodności długości z własnego JSON. Liczyć z osi audio i z kart niezależnie.
- Nie uznawać klatki za przyjętą na podstawie nazwy pliku w katalogu wyników. Źródłem jest tylko STATUS i FC.

## Procedura naprawcza
- Evaluator wskazuje rozbieżne ujęcia.
- Operator poprawia tylko je, z tym samym ID.
- Licznik rund widoczny. Przed rundą 4 nota orkiestratora.

## REGUŁA KONTYNUACJI (wklej w każdy prompt operatora klipów)

REGUŁA KONTYNUACJI (ECHO-385, 387, 388; obowiązek, nadrzędna): gdy scena i widok się nie zmieniają, nowy klip zaczyna się OSTATNIĄ DOBRĄ klatką poprzedniego ujęcia z zatwierdzonego montażu jako PIERWSZĄ klatką generacji (wyciągnięta bez przetwarzania, z SHA-256). Referencje pokoju i postaci tylko uzupełniają. Generowanie z samych referencji/opisu wyłącznie przy zmianie sceny lub widoku, z uzasadnieniem w raporcie. Wada ostatniej klatki idzie do raportu i do pokazania właścicielowi, bez cichej podmiany. Evaluator/FC: SHA pierwszej klatki różne od SHA ostatniej klatki poprzedniego ujęcia = automatyczny FAIL (chyba że opisany wyjątek zmiany sceny/widoku). Bez tego nie generuj. Kod: `media/E01_wspolne/bramka_kontynuacji.py` odmawia generacji bez wpisu w `media/E01_wspolne/KONTYNUACJE.json` albo bez jawnego `--zmiana-sceny-widoku "uzasadnienie"`.
