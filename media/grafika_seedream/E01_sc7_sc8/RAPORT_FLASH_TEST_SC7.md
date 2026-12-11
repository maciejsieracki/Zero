# RAPORT FLASH TEST SC7 (ECHO-299)

Test porównawczy dla właściciela. Nic nie jest przyjęte; rundy bez zmian (rejestr: pilot Flash, sufiks _TEST_FLASH).

## Wykonanie
- Ten sam prompt i te same referencje (w tej samej kolejności) co przyjęta wersja 5.5, z PROMPTY_P0 przez budowniczego zleceń G; bramka kompletności (ECHO-263) bez błędów, nie luzowana. Jedno wywołanie na klatkę, model z potoku G.
- Zamiast UJ8-09 START i UJ8-12 START wzięto UJ8-08 START i UJ8-11 START: UJ8-09 to ten sam pokój co UJ8-17, UJ8-12 nie ma wersji 5.5 (tylko retusz lokalny).
- Koszt: 4 x 0,018 = 0,072 USD (wg cennika). Pliki: wyniki/przejecie/<ID>_flash_test.png + .meta.json (SHA-256, prompt, referencje).

| Klatka (5.5 przyjęta) | SHA-256 Flash (początek) | USD |
|---|---|---|
| UJ8-17 KONIEC (r2) | 67d38429fb70 | 0,018 |
| UJ8-08 START (r3) | 6e11415d2908 | 0,018 |
| UJ8-11 START (r2) | a201468f0057 | 0,018 |
| UJ8-23 START (r2) | 5dad90902cc9 | 0,018 |

## Porównanie obok siebie
| Klatka | Flash vs 5.5 |
|---|---|
| 17 K | Lepiej: brak jasnego pasa na spodniach Very, czystsze ubranie. Gorzej: tablica zupełnie pusta (5.5 ma schemat z START mimo referencji START), blat bez szafek z szufladami (5.5 je ma), głowa Very większa. |
| 08 S | Gorzej: Vera siedzi tuż obok Marka, oboje patrzą na tablicę (prompt: Marek na pierwszym planie, Vera dalej, patrzy na Marka); na półce dwie żółte kredy (wada z FC), schemat to gęsty rysunek zamiast dwóch prostokątów, strzałki i ptaszka. Lepiej: ostre twarze, drzwi, okna, ławka z promptu. |
| 11 S | Gorzej: kamera od tyłu, postacie plecami (prompt: dwuujęcie frontalne), twarz Marka prawie niewidoczna, drzwi przesunięte w lewo, lampa na parapecie zamiast na biurku. Anatomia i ubrania poprawne. |
| 23 S | Mieszane: twarze, dłonie i ubrania dobre, spiralne palniki zachowane. Brak czajnika i półki z deskami, kredens zamieniony w niską komodę przy oknie (5.5: wysoka szafa z pościelą), lodówka/kuchenka przesunięte, kartki dwie (5.5: trzy). |

## Wady do rejestru
- Flash ignoruje układ z promptu (08, 11) i referencję tablicy (17 K).
- Gubi stałe elementy pokoju (szafki, kredens, czajnik, półka).
- 08 S: nadmiarowa kreda.
- Jedyna wada z FC, która zniknęła: pas na spodniach (17 K).

## Wniosek
Na tych 4 klatkach Flash nie naprawia wad trudnych do retuszu, a pogarsza ciągłość pokoju i zgodność kadru. Decyzja należy do właściciela; 4 klatki to nie dowód ogólny.
