# RAPORT KLATKI-sc7-sc8-SEEDREAM-PRZYG r2

**STATUS:** READY_FOR_REVIEW
**DOMAIN:** grafika / przygotowanie zleceń Seedream
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-PRZYG (ECHO-253), runda 2 z 3, po EVAL_r1 (FAIL) i decyzjach orkiestratora

**GOAL (dosłownie):** Dla każdej klatki sc7–sc8, która ma obraz na Git i nie jest PRZYJĘTA, istnieje gotowe zlecenie Seedream 5.5. Zlecenie zawiera wadliwy obraz, zaakceptowane referencje pokoju i postaci, prompt z poprawkami wziętymi wyłącznie z FIX sesji weryfikacyjnej oraz negatyw. Dry-run pokazuje, że każde zlecenie jest kompletne i nie wysyła nic do sieci.

## ZMIANY (tylko `media/grafika_seedream/E01_sc7_sc8/`)
1. **Klucz:** stały nagłówek `Authorization: Bearer proxy-injected`. W skrypcie nie ma `os.environ`.
2. **Współrzędne:** wstęp promptu podaje układ według rozdzielczości obrazu. W 9 klatkach 1672×941 to „native 1672x941”.
3. **Referencje:** dodane M09, UJ7-01_start_v5, VERA_P2_35_glowny, DABROWSKI_P2_41_glowny, każda z SHA i odbiorem. Marty i M10_mirrored nie dołączam. Aga B+A przy UJ8-27/-29. W zleceniu najwyżej 9 obrazów.
4. **Poza Seedream:** UJ8-14, UJ8-20, UJ8-12, UJ9-17 (DECYZJE w. 1646–1647), z powodem w README i JSON.
5. **Prompty po angielsku:** `tekst_en` to przekład punktu, `tekst_zrodla` to tekst dosłowny. Instrukcje procesu wypadły z promptu i negatywu.
6. **Rejestr:** `REJESTR_WYDATKOW_SEEDREAM.json`, wspólny dla obu modeli. Odmowa z kodem 2, gdy suma przekroczy 7 USD.
7. **Cena:** źródło EVAL RESEARCH-010 r1 w. 11.
8. **Dodatek:** `--model {5.5,5.0-flash}`, domyślnie 5.5 do wyniku porównania (ECHO-257, README). Identyfikator Flash pochodzi z zestawienia w. 127 i jest NIEPOTWIERDZONY, więc `--generuj` dla Flash odmawia z kodem 2. W README jest plan porównania 3 klatek.

**Zleceń: 28** (32 − 4). Obrazów wejściowych: 147.
**Koszt 5.5:** 1 podejście 2,156 USD, 3 podejścia 6,468 USD. **5.0 Flash:** 0,504 / 1,512 USD. **Porównanie 3 klatek:** 5.5 0,217 USD, Flash 0,054 USD.

## TESTY (pod `unshare -rn`)
- Dry-run 5.5 i 5.0-flash: Błędy kompletności 0, Żądania sieciowe 0.
- `--generuj` bez limitu i `--tylko`: kod 2. `--model 5.0-flash --generuj`: kod 2. W żadnym przypadku nie ładuje modułów sieci.
- Odmowa limitu 7 USD: test z atrapą rejestru (6,99 + 0,075) daje kod 2, urllib nie jest załadowany.
- Kontrole w skrypcie: prompt po angielsku, układ natywny, limit 10, wiek nie liczbą.
- DIFF RAZEM = 0. polecenie (błąd) 0.

## BLOKADY
1. Sekcja F w STATUS i jej FC (GRAF-API-016) jeszcze nie istnieją. `--generuj` bez `--fix-z F` odmawia.
2. Identyfikator i endpoint 5.0 Flash nie są potwierdzone.
3. Przekłady EN napisał Operator. Do sprawdzenia wobec `tekst_zrodla`.

## NASTĘPNY KROK
Evaluator r2. Potem sekcja F i jej FC, a następnie zgoda Q96.

## DEPLOY
Brak.

PUSH: NIE WYKONANO
