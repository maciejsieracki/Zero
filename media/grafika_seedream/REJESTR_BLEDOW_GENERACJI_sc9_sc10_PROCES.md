# Rejestr błędów generacji sc. 9–10 i błędów procesu (BG-500…)

Stan 2026-12-11 (ECHO-293, -313). Źródła: `E01_sc9_sc10/` (EVAL, FC, RAPORT), `autobot/DECYZJE.md`. Sc. 7–8: osobny rejestr. [S] = obserwacja sesji bez pliku źródłowego.

## A. Obraz

| ID | Objaw (klatki) | Przyczyna; co pomogło | Rada dla piszącego kartę/prompt |
|---|---|---|---|
| BG-500 | Obce nogi, buty, sylwetka za krzesłem (UJ13-03 v1, UJ13-08 v1, UJ11-09 r1) | Rozmyte tło czytane jako osoba. Retusz lokalny usunął nogi (UJ13-03). | „Pod biurkiem pusta wykładzina”, dokładnie jedna osoba; negatyw: nogi, buty, sylwetka. |
| BG-501 | Dryf mebli bazy: stolik z rośliną, za długie biurko, zniknął stos książek (B1 r1, B2 v1–v2) | Model dorysowuje z referencji. Pomogła baza jako referencja. | Wypisz stałe elementy lewo→prawo; dodaj, czego MA NIE być. |
| BG-502 | Pas podłogi 1 m vs 0,8 m; Vera przy nodze biurka, skala 1/2 zamiast 1/3 (UJ13-10) | Karta sprzeczna z bazą, zmieniona po cichu. | Zmierz pas w bazie przed kartą; skala jako ułamek wysokości kadru. |
| BG-503 | Plan szerszy niż karta, tło ostre mimo „rozmyte” (UJ13-01, -06; UJ11-09, -11, -22) | Kadr w środku promptu ignorowany. | Kadr w pierwszym zdaniu: „cięcie w pasie, twarz 40% wysokości, tło silnie nieostre”. |
| BG-504 | Elementy innej kuchni: krzesełko, kamera KA zamiast KC, jasna lampa (FALA0 K1–K3) | Referencja z błędem przeniosła błąd (K1 v1 jako wejście K2). | Nie używaj odrzuconej klatki jako referencji; kamerę nazwij na początku. |
| BG-505 | Lewo/prawo: kuchenka po prawej, zawiasy lodówki, okno, dwudrzwiowa lodówka (UJ11-06, UJ11-11 r2, UJ11-08a v2) | Odbicie lustrzane nie naprawia osi. | Osie zdaniem: „zlew pod oknem po PRAWEJ jak w obrazie 1”; liczba drzwi lodówki. |
| BG-506 | Dubel rekwizytów: dwie łyżki, dwie kartki, spinacz zamiast zszywki (UJ11-05, -11, -02 r3; UJ13-05 v2–v3, 3/3) | Model dubluje drobiazg. | „Dokładnie jedna X”; drobiazg bez akcji pomiń lub nazwij tolerowanym. |
| BG-507 | Pseudo-napisy, ikony: pasek przeglądarki, „kody” na naklejkach (UJ13-02 r1, UJ10-06, BV) | Negatyw ignorowany; retusz pasa pomógł. | Opisz ekran pozytywnie: „pusty szary pas, bloki, prostokąt”. |
| BG-508 | Nowy szklany element: odbicie ekranu na szybie (UJ13-11), szklane drzwi (UJ9-10) | Wzmianka o szkle/odbiciu przywołuje je. | Nie wspominaj szkła, jeśli karta go nie wymaga; „czyste okno z widokiem”. |
| BG-509 | Retusz „mglisty prostokąt”: UJ13-11 v2_lokalny, UJ13-04 (rozmycie jednorodne), owalny cień po bucie (UJ13-03) | Gładkie wypełnienie bez ziarna. Pomógł v2_lokalny_v2 (ziarno z otoczenia). | Oceniaj retusz przy jasności ×3; usuwaj, nie rozmywaj. |
| BG-510 | Anatomia: półprzezroczyste palce, palec spod telefonu (UJ10-07 r1); retusz kciuka = „walec bez stawu” (UJ13-07 FAIL); dłonie zamienione (UJ13-01 v1) | Retusz anatomii pogarsza. Pomogła nowa runda z opisem ułożenia. | Telefon ekranem odwróconym lub w dół; rola lewej/prawej dłoni. |
| BG-511 | Tryb próbny (tani): abażur stożkowy zamiast kopułki, kciuk bokiem (UJ13-07, -09); FA: dziewczynki starsze, bliźniaczki, Aga nie kuca | tryb próbny (tani) gubi detal tła; abażur naprawił retusz. | Dla trybu próbnego (taniego): baza pokoju jako referencja, nazwij kształty; dzieci: „małe, głowa wyraźnie mniejsza od dorosłej, różne fryzury”. |
| BG-512 | Spójność z B2: UJ13-03 ma dwa krzesła; klatki z B2 v2 po zmianie na v3 | Baza zmieniona po klatkach. | Po zmianie bazy oceń zależne klatki (krzesło, klamka, włącznik, stos książek). |
| BG-513 | Tłum: oliwkowa kurtka (kolor zarezerwowany), twarze do kamery, telefony nie u tych osób, 11 z 13 (UJ10-04 r1) | | Numeruj osoby z rolą; „wszyscy profilem/tyłem”; paleta dozwolona. |
| BG-514 | Wzrok ku oknu (UJ13-06); flashback zbyt ciepły (UJ11-02 r3) | | „Oczy na ekran”; „wyblakły” w 1. zdaniu. |

## B. Proces agentów

| ID | Objaw | Przyczyna / skutek | Wytyczna |
|---|---|---|---|
| BG-520 | Evaluator czyta raport operatora przed obrazem (UJ13-09, UJ8-27, UJ13-01; UJ8-18 realny wpływ) | Ocena kotwiczona cudzą opinią. | Kolejność: karta, obraz, hash, dopiero raport; zapisz „Kolejność” w EVAL. |
| BG-521 [S] | Evaluator nadpisał raport operatora | | Evaluator pisze tylko `EVAL_*`; cudzych raportów i obrazów nie rusza; nowe pliki `_vN`. |
| BG-522 | Raport ponad limit słów (EVAL UJ13-09, commit „skrót do limitu”) | Brak kontroli przed commitem. | `wc -w` przed commitem; werdykt i wady najpierw. |
| BG-523 [S] | Operator generuje mimo „ON HOLD” lub na własną rękę | | Start tylko po ECHO „odblokowane”; gdy retusz anatomii zawodzi (ECHO-308), zgłoś wybór. |
| BG-524 | Pełny test bramki G zapisał błędy do rejestru wydatków i licznika (RAPORT_WYJATEK_RUND_ECHO285); [S] obejście bramki | Test uderza w realne klatki. | Płatne wywołania wyłącznie przez skrypt z bramką (limit słów, komplet referencji); nie omijaj. |
| BG-525 | Agent ocenia własny wynik; PWN spłaszcza wymóg karty (UJ13-10 koniec, UJ13-06 wzrok; FC_SC9_r1) | EVAL zbyt łagodny. | Ocenia niezależny Evaluator; wymogi karty (kadr, wzrok, skala) osobno od kosmetyki; FC sprawdza EVAL. |
| BG-526 | Płatna runda bez referencji obrazem (UJ9-04…07 bez Marty; K2 z wadliwą K1) | | Komplet przyjętych referencji przed płatnym wywołaniem (ECHO-259). |
| BG-527 | Karta zmieniona po cichu przed generacją (pas 1 m→0,8 m); limit 3 rund i licznik (B2, UJ13-05 3/3; ECHO-294) | Tryb próbny (tani) myli licznik. | Zmiana karty tylko z decyzją; po 3/3 STOP i zgłoszenie; licznika nie zerować. |
| BG-528 | Zdjęcie dla właściciela bez kontekstu i zlecenia; „Okej, super” bez litery (ECHO-306/307, 312) | | Kontekst + polskie streszczenie zlecenia + runda; odczyt orkiestratora zapisz jawnie. |
