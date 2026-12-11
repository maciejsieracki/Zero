# RAPORT FALA UJ8-18 START r3 (runda 3/3, ostatnia)

Powód: EVAL_UJ8-18_START_r2 (PASS-WITH-NOTES) i FC_PACZKA_B_r1 (ZWROT warunkowy): Marek patrzy w obiektyw, Vera ok. 1 m od osi drzwi, wnęka blatu jak zlew, ciągłość z UJ8-17 niesprawdzalna. Łańcuch UJ8-17 odblokowany (START r3 przyjęty z zastrzeżeniem ECHO-284, KONIEC r2 PASS-WITH-NOTES).

## Rozbieżność karty (opis)
Karta UJ8-18 mówi: kamera K2, drzwi w głębi na środku, Vera mała i daleko, okna w ścianie drzwi. Przyjęte klatki UJ8-17 (K1b) pokazują drzwi z lewej, blisko kamery, gładką ścianę za blatem bez okien, tablicę z prawej. Start UJ8-18 ma być końcem UJ8-17, więc wg zasady "obraz ma pierwszeństwo" klatka idzie w K1b; tekst karty do poprawy przez właściciela karty (nie edytowałem karty).

## Zmiany we wpisie UJ8-18_START
- Kamera K1b zamiast K2; baza K2 wyłączona z refów.
- Refy ciągłości (zal_pierwsze): 1 = UJ8-17 KONIEC r2, 2 = UJ8-17 START r3 (tablica, półka, krzesła), potem Vera i Marek. Dodałem do generatora promptów drobną opcję `zal_role` (własny opis roli wejścia zależnego); bramki, limity, licznik bez zmian.
- Marek tyłem do kamery, głowa przez lewe ramię ku Verze, oczy nie ku kamerze; Vera stoi przy zamkniętych drzwiach, twarz ku drzwiom.
- Kanon K1: okna za kamerą, jedne brązowe drzwi z ciemną ościeżnicą, jedna biała i jedna żółta kreda plus gąbka, na półce nic więcej; 4 frazy ECHO-263 obecne.
- Avoid: Marek do kamery, okna, zlew, pasy na spodniach, kawałki kredy.
- Prompt: 635 słów (limit 650).

## Przebieg
- `zlecenia_seedream_G.py --zapisz`; dry-run: błędy kompletności 0, zadania sieciowe 0.
- Płatna generacja wyłącznie: `--generuj --fix-z G --tylko UJ8-18_START` z dwoma `--przyjeta` (4 wejścia). Pełny test_zlecenia_G.sh nie uruchamiany.
- Plik: `wyniki/przejecie/UJ8-18_START_5.5_r3.png`, SHA-256 ce0e7dc10a6a8e19d98e88836eeab6300a011b2807244f6a8ba57b68e79861e9, zgodny z rejestrem.
- Koszt: 0,067 USD; rejestr 11,949 -> 12,016 USD.
- Licznik UJ8-18_START: 2 -> 3 (z 3), monotoniczny; limit wyczerpany, dalsza płatna generacja zablokowana.

## Kontrole
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: błąd 0.

Obrazu nie oceniam; ocena należy do Evaluatora.
