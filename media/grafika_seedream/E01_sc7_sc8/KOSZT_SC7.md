# KOSZT SC7 (klatki UJ8-*), stan rejestru 2026-12-11

Źródło: REJESTR_WYDATKOW_SEEDREAM.json (wpisy UJ8-*), kwoty w USD.

**Suma sceny 7: 3,779 USD, 63 wywołania płatne (stan do 2026-12-11 r1). Stan po ECHO-301: 4,060 USD, 70 wywołań, zob. sekcja na końcu pliku.**

klatka|rundy|koszt
---|---|---
01S|r1-r3|0,137
02S|pilot+r2-r3|0,227
03S|r1-r2|0,126
04S|r1-r3|0,177
05-06S|r1-r3|0,201
07S|r1-r2|0,134
07K|r1-r2|0,118
08S|r1-r3|0,201
09S|r1-r3|0,153
11S|r1-r2|0,118
13S|r1-r2|0,102
15S|r1|0,059
15K|r1|0,059
16S|pilot+r2|0,152
17S|r1-r3|0,201
17K|r1-r2|0,118
18S|r1-r3|0,185
19S|r1-r2|0,102
21S|r1-r3|0,177
23S|r1-r2|0,134
23K|r1-r2|0,102
24S|r1|0,059
24K|r1|0,059
27S|r1|0,067
27K|r1-r2|0,118
28S|r1-r6|0,418
29S|r1|0,075

Wg rund: r1 1,491 (25 wywołań); r2 1,247 (21); r3 0,614 (10); r4 0,075; r5 0,083; r6 0,083 (r4-r6 tylko 28S, wyjątek); pilot 0,186 (4 wywołania, w tym 2 tańsze Flash).

Przyjęte kandydatki (baza finalnej klatki, także pod retusz lokalny): 1,665 (27 wywołań). Odrzucone: 1,928 (32). Pilot: 0,186. Podział to moja interpretacja statusów z EVAL i PRZEGLAD_SC7_STAN; dla 09S, 18S i 28S zakładam przyjęcie ostatniej rundy (bez FC).

Retusze lokalne (m.in. 01S, 04S, 07S, 09S, 12S, 13S, 18S, 19S, 28S): 0 USD, bez wpisów. 12S: 0 USD.

**Błędy URLError:** w rejestrze 0 wpisów ze statusem błąd; kod zapisuje je z 0 USD. Test zapisał takie wpisy, ale przywrócono plik z gita. Nie obciążają sumy; czy dostawca coś naliczył, nie da się sprawdzić.

**Weryfikacja:** suma po klatkach = suma wpisów UJ8-* = 3,779. Rozbieżności: brak (PRZEGLAD_SC7_STAN odświeżony 2026-12-11, uwzględnia 09S r3 i 18S r3). Licznik rund vs rejestr: zob. PORZADKI_SC7_SC8_r1.md.

**Suma rejestru sc7_sc8 (UJ8+UJ9): 5,489 USD.**
**UJ9-* (sc. 8): 1,710 USD (29 wywołań płatnych, 17 klatek; szczegóły w KOSZT_SC8.md).**

Nie obejmuje: starszego potoku (grafika_wyniki, brak kosztów), referencji i wycinków lokalnych, ewentualnych sesji spoza rejestru, log_wywolan sc9_sc10 (brak UJ8), kosztów wpisów UJ10/UJ11/UJ13 oraz innych w rejestrze (6,755 USD poza zakresem; rejestr razem 12,244 USD, 217 wpisów). Limit 7 USD wyłączony (ECHO-280).

**Korekta 2026-12-11 (r1):** było UJ9-* 1,533 USD (26 wywołań), suma sc7_sc8 5,312 i rejestr 12,067; jest UJ9-* 1,710 (29), sc7_sc8 5,489 i rejestr 12,244 (różnica 0,177 = 3 późniejsze wywołania sc. 8); wszystkie liczby przeliczone skryptem z REJESTR_WYDATKOW_SEEDREAM.json, wartości sc. 7 (3,779; 63) bez zmian.

## Dopisek po audycie (ECHO-301, 2026-12-11)

Przeliczone skryptem z REJESTR_WYDATKOW_SEEDREAM.json (231 wpisów); nowe wpisy UJ8-* względem stanu z korekty r1 (217 wpisów):

pozycja|wywołania|USD
---|---|---
płatne rundy: 08S r4 (0,075), 24K r2 (0,059), 29S r2 (0,075)|3|0,209
testy Flash (pilot, nie liczą się do rund): 17K, 08S, 11S, 23S, po 0,018|4|0,072
retusze lokalne (03S, 07S, 07K, 09S, 12S, 17S, 17K, 21S, 23K, 27S, 28S v4 i in.)|0|0,000
razem po audycie|7|0,281

**Scena 7 razem: 3,779 + 0,281 = 4,060 USD, 70 wywołań** (płatne rundy 3,802 USD / 62; pilot i testy Flash 0,258 USD / 8). Zgodne z ECHO-301 (0,209 + 0,072).

**Suma rejestru (faktyczna, przeliczona): 12,882 USD, 231 wpisów.** Podział: sc. 7 (UJ8-*) 4,060; sc. 8 (UJ9-*) 1,710; sc. 7 + 8 razem 5,770; pozostałe 7,112 (w tym BV1-BV4, 7 wywołań, 0,357 USD, oraz testy Flash poza sc. 7). Kontrola: 12,244 + 0,357 + 0,281 = 12,882.

Wersje zastąpione po audycie (08S r4, 24K r2, 29S r2) zostały odrzucone, stare r3/r1/r1 obowiązują (zob. SC7_ZAMKNIECIE.md).
