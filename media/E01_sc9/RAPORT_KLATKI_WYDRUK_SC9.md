# Raport operatora: klatki wydruku sc. 9 (ECHO-340/351)

Status: po operatorze, niezatwierdzone. Koszt: 0,000 USD (nic nie wyslano). Wygenerowanych klatek: 0, podgladow: brak.

## Zatrzymanie przed platna generacja
Zlecenie wymaga generacji wylacznie przez `zlecenia_seedream_G.py --generuj --fix-z G --tylko <ID>`. Ten skrypt zna tylko 45 klatek sc. 7-8 (UJ8-*, UJ9-*) z `PROMPTY_P0_sc7_sc8.json`; dry-run z `--tylko UJ13-04_START` konczy sie bledem "nieznane ID". Klatki sc. 9 powstawaly dotad osobnymi skryptami (`fala*.py`, `ekran_UJ13-02_gen.py`), ktore dopisuja do tego samego rejestru wydatkow. Uzycie takiego skryptu albo dopisanie nowych ID do danych skryptu G to inna sciezka niz wskazana, wiec nie robie tego bez decyzji. Bramek, ODBIORY, scenariusza i kart nie ruszalem.

## Jak sc. 9 jest dzis zlecana (a)
- Rejestr: `media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json` (wspolny), log: `E01_sc9_sc10/log_wywolan.jsonl`; skrypty sc. 9 maja wlasny limit zlecenia i `Bearer proxy-injected`.
- Bramka klatek wideo: `media/E01_sc9/bramka_sc9.py` (ODBIORY9, SC9_STAN.md); dotyczy klatek wejsciowych klipow, nie generacji obrazow.
- Licznik rund P0 (`LICZNIK_RUND_P0.json`) obejmuje tylko sc. 7-8; dla UJ13-04 w sc. 9 klatka v1 (lokalny retusz) ma werdykt PWN, brak rund platnych zapisanych w liczniku. Nowe klatki to r1 (limit 3).
- Bramka 4 fraz ECHO-263 dotyczy paczek lab A/B sc. 7-8; prompty Oslo jej nie dotycza, nie osłabiałem niczego.

## Przygotowane prompty (b), plik `PROMPTY_KLATKI_WYDRUK_SC9.md`
Oba po ok. 450 slow (limit 650), bez tekstu w obrazie, bez ludzi (karta UJ13-04: Vera poza kadrem; dlon pominieta, by uniknac ryzyka anatomii).
- Ujecie 1 (plan ogolny): referencje obrazem: baza pokoju z naroznika v2 (uklad pokoju) i UJ13-04 v1 lokalny (papier, swiatlo). Oczekiwanie: biurko pod oknem, lampa, laptop, stos A z zszytym wydrukiem na wierzchu jako srodek kadru, krzeslo puste.
- Ujecie 2 (zblizenie): referencja: UJ13-04 v1 lokalny. Oczekiwanie: jedna strona A4 z gory, jednolity dokument, pusty pas na nazwisko, kolumny jako rozmyte kreski, stopka rozmyta. Nazwisko "prof. Marek Dąbrowski" dochodzi lokalnie (ECHO-339).
Szacunek: 0,051 i 0,043 USD za probe; maks. 2 proby na klatke = 0,188 USD (limit 0,30).

## Ocena wlasna
Brak obrazow do oceny. Przy wyslaniu zostaje ryzyko: generator moze dorysowac pseudo-litery mimo zakazu (wtedy retusz lokalny, 0 USD).

## Do decyzji
A) zgoda na dopisanie sc. 9 do danych skryptu G (nowe ID UJ13-04A/B), albo B) zgoda na osobny maly skrypt wg wzoru `ekran_UJ13-02_gen.py`, z kosztem do 0,188 USD.
