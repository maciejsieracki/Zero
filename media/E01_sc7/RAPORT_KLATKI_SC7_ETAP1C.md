# RAPORT: klatki sc. 7, etap 1C (poprawki lokalne po FC ZWROT), obrona

**Status: po obronie, niezatwierdzone** (czeka na EVAL, FC, ECHO-314). Koszt 0 USD, bez wywołań płatnych i bez wideo (ECHO-362). Limit kuchni bez zmian (zostaje 0,020 USD). Podstawa: ECHO-379.

## Pliki (nowe, bez nadpisywania; maska i `.meta.json` obok)
- `KUCHNIA_W4_gen_r1_lokalny_v3.png` (z lokalny_v2): maska na całe drzwi piekarnika razem z pasem pod rączką, jednolity front ciepło-ciemnoszary, szew zniknął. Rączka i szyba bez zmian. To trzeci retusz tej klatki, wyjątek od BG-016 wg ECHO-379.
- `KUCHNIA_UJ8-24_START_gen_r2_lokalny_v1.png`: ciemny front piekarnika (BG-006) i zamalowane szare płytki za kuchenką i blatem (BG-007). Vera, lodówka i reszta kadru bez zmian, więc stosunek wzrostu Very do lodówki jest taki sam jak w r2.
- `KUCHNIA_W1_gen_r2_lokalny_v1.png`: ta sama korekta frontu i płytek co W4.

## Weryfikacja
Skrypt `klatki_kuchnia_lokalny_etap1c.py` porównuje piksele: zmian poza maską jest 0 w każdej z trzech klatek. SHA wejścia, wyniku i maski są w plikach `.meta.json`. Podglądy: `pokoje/podglad/` (nazwy jak pliki wynikowe).

## Uwagi dla Evaluatora
- UJ8-24: za garnkiem i pod pokrywką zostały drobne resztki niebieskawych płytek tuż przy krawędziach garnka; szwy płytek zniknęły.
- W1: przedłużona ściana jest w cieniu lodówki, jak w klatce wyjściowej.
- Lodówka i szary bok lodówki (W1) nie były maskowane.

## Dalej
EVAL wszystkich trzech klatek, potem FC i pokazanie właścicielowi (ECHO-362).
