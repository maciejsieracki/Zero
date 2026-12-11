# Raport: drzwi w montażu roboczym v2 sceny 7 (uwaga właściciela, ok. 0:30)

Status: niezatwierdzone do czasu Evaluatora i FC (ECHO-314). Koszt: 0 USD.

## A. Który klip
- Na osi v2 w okolicy 0:30 jest UJ8-05/06 (28,9–34,9 s): drzwi zamknięte, nic się nie rusza. Jedyne otwarcie i zamknięcie drzwi to UJ8-18, oś 86,9–91,9 s (ok. 1:27–1:32); zakładam, że właściciel miał na myśli ten fragment (do potwierdzenia). Zgodne z PWN w `EVAL_KLIPY_SC7_2.md`.

## Co jest nie tak (UJ8-18, czasy w klipie)
- Zamknięte: klamka po PRAWEJ, zawiasy po LEWEJ (jak w karcie). Vera chwyta klamkę prawą dłonią (ok. 1,0–1,7 s).
- Otwarcie (1,75–3,0 s): skrzydło nie obraca się wokół lewych zawiasów. Szczelina rośnie po lewej, skrzydło odjeżdża na prawą stronę otworu i wisi przy prawej framudze, klamka na wolnej lewej krawędzi. Zawiasy są po stronie klamki, na odwrót. Kierunek (do wnętrza sali) poprawny.
- Zamknięcie (ok. 3,4–4,3 s): ta sama błędna droga, na końcu skrzydło "przeskakuje" do lewej framugi, klamka zmienia wygląd; brak widocznej lewej ręki Very (karta wymagała). Zamknięte stabilnie od ok. 4,4 s.
- Dźwięk zamknięcia na osi (89,5 s) rozmija się z obrazem (ok. 90,9 s) o ok. 1,3 s.

## B. Poprawka
Lokalna, zbudowana: `media/E01_sc7/wideo/UJ8-18_lokalny_v1.mp4` (+ `.meta.json`, skrypt `media/E01_sc7/montaz/lokalne_poprawki_sc7_drzwi.py`). 120 klatek, bez dźwięku, ta długość co w montażu. Klatki 0–41 (ręka na klamce, skrzydło nieruchome), twarde cięcie, klatki 105–120 (drzwi zamknięte, Vera poza kadrem), przytrzymanie ostatniej klatki ok. 2,5 s. Dźwięki drzwi zostają na osi. Ryzyko: widoczny skok i zamrożony Marek; do oceny Evaluatora. Nie włączono do montażu (wymaga mapowania v4).

Regeneracja (NIE uruchomiona): UJ8-18, 5 s, ta sama klatka START. Klamka po prawej, zawiasy po lewej, skrzydło do wnętrza sali, krawędź z klamką odchyla się ku Verze; prawą ręką naciska i ciągnie, z korytarza lewą zamyka, skrzydło obraca się wokół lewych zawiasów. Koszt 5 s x 0,0675 = ok. 0,34 USD za rundę (Flash 480p), limit 3 rund. Pewniejszy wariant: ciasny kadr Marka, drzwi poza kadrem.

## Propozycje zdań do kart (nie edytowano)
- UJ8-17: "Drzwi: klamka po prawej, zawiasy po lewej; zamknięte."
- UJ8-18: "Skrzydło obraca się wokół lewych zawiasów do wnętrza sali, krawędź z klamką idzie ku Verze; prawa ręka otwiera, lewa zamyka z korytarza."

## C. Reguła "opis drzwi"
Dodana do skilla `zero-budowanie-scenariuszy` (§12) i do `WYTYCZNE_AGENTOW_GRAFIKA.md`.
