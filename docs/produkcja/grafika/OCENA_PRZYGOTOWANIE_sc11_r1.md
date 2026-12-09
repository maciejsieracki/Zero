# Ocena PRZYGOTOWANIE-sc11 — runda 1 (c945598)

**Werdykt: PASS-WITH-NOTES**

## Zgodne
- Diff: 5 plików z allowlisty. Kopia = stan c945598~1. W karcie zmieniono tylko A0.3, dopiski [NIEAKTUALNE], wiersz drzwi i `/tmp`. Akcja i 5 kwestii = scenariusz.
- Pliki `S07-002_v2` i `-005_v2` mają PASS w ocenie dograń. Mój pomiar (ffprobe, silencedetect) zgadza się z A0.3.
- 12 ujęć = 12 bloków. 79 s × 0,0675 = 5,33.
- Wiek postaci (34/38/28/~45) się zgadza, referencje istnieją, złe wersje są wykluczone.
- Moja macierz z promptów = nagłówki 15 bloków, sek. 6, A0.3, analiza i instrukcja.
- Przeczenia w częściach pozytywnych: 0.
- Lekcje z OCENA_KLATEK sc7–8 są wdrożone.
- Instrukcja: ECHO-219, „brief wins”, folder `E01_sc11/`. 39/39 URL zwraca 200.
- Brak sekretów, ID modeli, `/tmp` i `/home`.
- S11-D2 ≠ P3-D1. Tu chodzi o rozmyte tło kamerki opisane w karcie sek. 1, a nie o nieopisany plan akcji, więc brak BLOKADY jest uzasadniony. Wariant domyślny S11-D3 wynika z mapy.

## Uwagi (nie blokują)
- **U1:** bloki 3 i 11 dołączają `widok_E` i patrzą na E, a 6 i 8 bazują na bloku 3. Żaden z nich nie wyklucza drzwi przy szybie; negative ma to tylko w bloku 9. Trzeba dopisać negative albo dodać S11-D3 do nagłówków.
- **U2:** `widok_E` ma też stół W–E (`glowny`: N–S) i drzwi tam, gdzie powinny być ekrany. Nie zapisano tego w A0.3 ani w briefie 4.1. Blok 9 mówi „as in the east-view image”, a potem ustawia stół w poprzek kadru.
- **U3:** koniec mowy S07-001 i -003: A0.3 podaje 6,76 i 12,28, silencedetect −35 dB daje 6,97 i 12,40. Różnica przekracza próg 40 ms. Trzeba przyjąć późniejszy koniec albo uzasadnić.

## Drobne
- **N1:** w analizie brakuje uzasadnienia S11-D2 ≠ P3-D1.
- **N2:** „…and the door are solid” stoi w blokach 2, 4, 7 i 11, w których nie ma drzwi. Lepiej usunąć.
