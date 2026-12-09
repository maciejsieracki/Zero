# Ocena PRZYGOTOWANIE-sc11 — runda 1 (commit c945598)

**Werdykt: PASS-WITH-NOTES**

## Sprawdzone, zgodne
- Diff: 5 plików, wszystkie z allowlisty. Kopia jest identyczna ze stanem c945598~1 (`diff -q`). W karcie zmieniono tylko A0.3, dopiski [NIEAKTUALNE], wiersz drzwi w sek. 3 i usunięto `/tmp`. Akcja i dialog bez zmian. 5 kwestii zgadza się ze scenariuszem (L1622–1660).
- Pliki `S07-002_v2` i `S07-005_v2` mają PASS w `OCENA_DOGRANIA_sc7_sc8_runda1`. Mój pomiar (ffprobe 1,65 / 5,72; silencedetect −35/−40 dB) zgadza się z A0.3 (0,19–1,24; 0,11–5,52).
- 12 ujęć = 12 bloków, ID zgodne. Długości dają 79 s; 79 × 0,0675 = 5,33.
- Wiek postaci (Aga 34, Paweł 38, rezydentka 28, lekarz ok. 45) zgadza się ze scenariuszem. Wszystkie referencje istnieją, a `_v1_bez_fartucha` i `AGA_P3_19` są wykluczone. ECHO-212 nie dotyczy tej sceny (głos Agi to Kinga).
- Moja macierz z treści promptów pokrywa się z nagłówkami 15 bloków, sek. 6, A0.3 pkt 9, analizą sek. 7 i instrukcją krok 5.
- Przeczenia w pozytywnych częściach promptów: 0 (17 promptów).
- Wymagania z OCENA_KLATEK sc7–8 są w briefie sek. 2.5, w regułach 8–9 i w negative.
- Instrukcja: ECHO-219, „brief wins”, folder `E01_sc11/`. Sprawdziłem 39/39 URL i wszystkie zwracają 200 (prefiks bazowy w w. 7 zwraca 404 i jest to oczekiwane).
- W 4 plikach nie ma sekretów, ID modeli, `/tmp` ani `/home`.
- S11-D2 nie jest tym samym co P3-D1. P3-D1 dotyczyło planu akcji bez opisu: 19 bloków, rekwizyty, światło nieopisane. Tutaj chodzi o rozmyte tło kamerki opisane w karcie sek. 1 („ściana, lampa biurkowa”). Brak BLOKADY jest więc uzasadniony.
- S11-D3: wariant domyślny wynika z mapy sek. 1 i z zasady „mapa wygrywa z obrazem”, więc to nie wymysł.

## Uwagi do naprawy (nie blokują)
- **U1 — ukryta zależność od S11-D3.** Bloki 3 i 11 dołączają `widok_E` i patrzą na wschód. Bloki 6 i 8 bazują na wyniku bloku 3. Żaden z tych promptów nie mówi, co ma być w miejscu drzwi z `widok_E`. Negative „door on the east wall, door next to the glass” ma tylko blok 9. Trzeba dopisać to do 3/6/8/11 albo dodać S11-D3 do nagłówków.
- **U2 — `widok_E` ma więcej sprzeczności niż opisano.** Stół biegnie tam W–E, prostopadle do szyby (`glowny`: N–S). Drzwi stoją na ścianie, na której według mapy wiszą ekrany. W A0.3 i w briefie sek. 4.1 tego nie zapisano. Blok 9 mówi „as in the attached east-view image”, a potem każe ustawić stół w poprzek kadru, czyli sygnały są sprzeczne.
- **U3 — okna mowy S07-001 i -003.** A0.3 podaje koniec mowy 6,76 i 12,28. U mnie silencedetect −35 dB daje 6,97 i 12,40, a −40 dB daje 6,98. To różnica 0,12–0,21 s, więcej niż próg 40 ms z karty. Trzeba przyjąć późniejszy koniec (okna ok. 1,50–8,41 i 1,50–13,80) albo uzasadnić wybór.

## Drobne
- **N1:** w analizie brakuje zdania, dlaczego S11-D2 ≠ P3-D1.
- **N2:** zdanie „Furniture, glass and the door are solid” stoi w blokach 2, 4, 7 i 11, w których nie ma drzwi. Może podsuwać drzwi, lepiej je usunąć.
