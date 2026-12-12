# Raport: końcówka UJ9-13 (ECHO-384/385), STOP przed generacją

Status: klip NIE wygenerowany, montaż v9 NIE zrobiony. Koszt rzeczywisty: 0,00 USD (żadnych wywołań płatnych; v1-v8 nietknięte).

## Klatka z zatwierdzonego montażu (ECHO-385)
Wyciągnięte z `montaz/E01_SCENA08_v8_lokalny_z_dzwiekiem.mp4` (ffmpeg, bez przetwarzania), metadane: `klatki_koncowka/UJ9-13_klatki_kontrolne.meta.json`, podgląd do pokazania właścicielowi: `klatki_koncowka/PODGLAD_UJ9-13_klatki_1437_1438_UJ9-14START.png` (od lewej: 1437, 1438, koniec).

| Klatka | Plik (w `klatki_koncowka/`) | SHA-256 |
|---|---|---|
| Ostatnia przed 59,92 s (kl. 1437) | `UJ9-13_PIERWSZA_v8_kl1437.png` | 25cc55aa4b3e6245cfd24a330905f147c6193e63f962518af371aa9debbcfc0d |
| Pierwsza UJ9-13 w v8 (kl. 1438) | `UJ9-13_v8_kl1438_pierwsza_Marta.png` | c61c2af90f488e1e20a9d84f37da3eda88a954488b69ab3a751f445003abc33c |
| Końcowa = UJ9-14 START | `media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-14_START_5.5_r1_lokalny.png` | 8346eb207cfdb3456005c54d1f7619fd44dfddec2f65121990f3de752f476370 |

## Błędy klatek (nie podmieniam po cichu)
1. Kl. 1437 to Tomek (zbliżenie z UJ9-11/12), nie Marta. Cięcie 59,92 s to przeciwplan. Jako klatka startowa dałaby klip z Tomkiem; literalne zastosowanie ECHO-385 tu nie działa.
2. Kl. 1438 (Marta) ma wadę: przy biurku z telefonem na lewym końcu siedzi operator, a stanowisko ma być puste. Potwierdzone na powiększeniu. Klip z tej klatki powieliłby wadę.

## Propozycje (do decyzji właściciela/orkiestratora)
- A (zalecana): start = kl. 1438 (cięcie z Tomkiem zostaje jak w v8) po lokalnej korekcie: usunięcie operatora i krzesła przy lewym biurku (edycja Seedream ok. 0,067 USD/próbę lub retusz lokalny), potem EVAL i FC klatki i wpis odbioru w `bramka_klatek.py`. To wyjątek od „klatka zawsze z montażu”, wymaga zgody.
- B: nowy klip z klatką startową = 1438 bez korekcji: odradzam (wada operatora).
- Koniec klipu: UJ9-14 START (jak wyżej); w UJ9-14 Marta stoi przy lewym końcu blatu, więc klip UJ9-13 musi ją tam doprowadzić jednym ruchem w lewo/przez kadr (poprzednia wersja szła w prawo).

## Dlaczego stop
Klatka 1438 nie ma odbioru w bramce (generator odmówi), a korekta wymaga EVAL/FC niezależnych od operatora. Budżet po korekcie: klatka do 0,20 USD + klip 0,405 USD/runda, max 3 rundy, mieści się w 1,30 USD. Montaż v9 po klipie; audio S06-008 bez zmian.
