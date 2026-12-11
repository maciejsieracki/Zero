# RAPORT KLATKI UJ9-04 i UJ9-07, wariant B (Operator płatny; po operatorze, niezatwierdzone)

**Wynik: ZATRZYMANE przed płatnym wywołaniem. Nic nie wygenerowano, koszt 0 USD, rejestr wydatków i licznik rund bez zmian (UJ9-04 i UJ9-07: 2/3). Brak podglądów, bo brak klatek.**

## Blokada (nie obchodzona)
`zlecenia_seedream_G.py` (dry-run i `--generuj --fix-z G --tylko UJ9-04_START`) odmawia kodem 2 jeszcze przed siecią: „docs/produkcja/wideo/KARTY_UJEC_P2.md:166: fragment źródła nie stoi w linii: blatu zachodniego ok. 1,5 m”. Odmowa występuje też na czystym HEAD (bez moich zmian). Przyczyna: karta sc. 7 została przepisana po polsku (053c6c9, ECHO-318), a cytat w generatorze (wiersz 434, dotyczy UJ8, nie sc. 8) nie pasuje. Nie edytowałem karty, cytatu ani kontroli. Do decyzji orkiestratora: uzgodnić cytat w wierszu 434 z kartą (poza moim zakresem; sc. 7 ma innego agenta), potem uruchomić `--zapisz` i wywołania z `--przyjeta UJ9-03_KONIEC`, `UJ9-04_START` albo `UJ9-07_START` (r2 lokalny).

## Przygotowane (0 USD)
Nowe prompty obu klatek w `prompty_P0_sc7_sc8.py` i JSON: UJ9-04 631 słów, UJ9-07 627 (limit 650). `ZLECENIA_P0` nieodświeżony (wymaga `--zapisz` po odblokowaniu). Macierz DIFF RAZEM = 0, skan exit 0.

## Opis zlecenia dla generatora (ECHO-306/307)
Kontekst: Marta odbiera telefon, rozmowa trwa kilka ujęć; w planie ogólnym stoi przy jednym biurku, telefon przy jego lewym końcu. Zbliżenia mają mieć to samo biurko i to samo tło (telebim, szafa, okna po prawej, to samo światło).
- Obraz 1: klatka końcowa planu ogólnego UJ9-03 (r2, przyjęta): wzorzec biurka, telefonu, pokoju i światła.
- Obraz 2: obecna klatka zbliżenia: Marta, poza, kadr, ręka nad słuchawką (04) albo słuchawka przy prawym uchu (07). Biurko z niej NIE.
- Obrazy 3-4: dotychczasowe referencje Marty.
- Zmiana: telefon na lewym końcu tego samego biurka, blat ciągły z klawiaturą i dwoma monitorami; bez osobnego stolika, bez drugiego telefonu. Kadr i wyraz jak w r2; okna mowy dotyczą wideo.
- Karta nie wymaga klatek końcowych (tryb klatek tylko UJ9-03, 08, 14).
- Model 5.5, runda 3/3 (ostatnia), 4 obrazy, szacunek 0,067 USD na klatkę, razem ok. 0,134 USD (limit 0,30).

## Ryzyka
Jedna próba na klatkę, bez pewności wiernego biurka. Zmiana bazy UJ9-04 dotyka zależnych (05, 06, 10): ocena ciągłości po generacji.
