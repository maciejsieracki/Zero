# KLATKI-sc7-sc8-SEEDREAM-PRZYG: zlecenia Seedream dla wadliwych klatek sc7–sc8 (bez kosztów)

## Wyzwalacz
ECHO-253 (polecenie właściciela 2026-12-10): wadliwe klatki trafiają do Seedream 5.5 jako referencja, razem z listą poprawek. Ten temat przygotowuje zlecenia i dry-run. Płatne generowanie to osobny krok, który wymaga zgody Q96.

## GOAL
Dla każdej klatki sc7–sc8, która ma obraz na Git i nie jest PRZYJĘTA, istnieje gotowe zlecenie Seedream 5.5. Zlecenie zawiera wadliwy obraz, zaakceptowane referencje pokoju i postaci, prompt z poprawkami wziętymi wyłącznie z FIX sesji weryfikacyjnej oraz negatyw. Dry-run pokazuje, że każde zlecenie jest kompletne i nie wysyła nic do sieci.

## Allowlista
- `media/grafika_seedream/E01_sc7_sc8/` (nowy katalog): skrypt budujący zlecenia, plik zleceń JSON, README z liczbą zleceń i kosztem, raport `RAPORT_r*.md`.

## Źródła (tylko do odczytu)
- `media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md`
- `media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md` oraz FC i FIX, które ten STATUS wskazuje
- karty `docs/produkcja/wideo/KARTY_UJEC_P2.md` (sc7) i `KARTY_UJEC_scena6.md` (sc8)
- `media/grafika_brief/` (paczki poprawek)
- istniejące skrypty Seedream jako wzór wywołania API (np. `media/scena5/klatki/gen_obrazy_S6_r6c.py`) i dokumentacja w repo (ZERO-INTEG-002)

## Kryterium końca (PRAWDA/FAŁSZ)
1. Liczba zleceń równa się liczbie klatek z obrazem i bez PRZYJĘTEJ, według inwentarza i najnowszego STATUS. Lista jest w README.
2. Każde zlecenie podaje:
   - ścieżkę i SHA wadliwego obrazu;
   - referencje (każda z SHA, tylko pliki przyjęte);
   - każdy punkt FIX z jego źródłem (plik i linia);
   - rozdzielczość 16:9;
   - liczbę referencji nie większą niż limit Seedream według dokumentacji, ze źródłem.
3. Dry-run bez flagi `--generuj` wykonuje 0 żądań sieciowych, potwierdzone testem pod `unshare -rn`. Wypisuje kompletność i koszt: liczba zleceń × cena za obraz ze źródłem.
4. Z flagą `--generuj` skrypt wymaga jawnego limitu `--limit-usd` i listy klatek `--tylko`. Bez nich kończy się kodem 2, zanim cokolwiek zaimportuje z sieci. Klucz: `Bearer proxy-injected`.
5. Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0.

## Reguła przeciw samooszukiwaniu
- Nie dopisywać poprawek z własnej oceny obrazu. Tylko FIX z STATUS/FC, każdy z przypisem.
- Nie używać jako referencji plików bez odbioru.
- Nie wykonywać żadnego płatnego wywołania, także „testowego jednego obrazu”.
- Nie podawać wieku dziecka liczbą (ECHO-223).

## Procedura naprawcza
Poprawka tylko miejsc wskazanych przez Evaluatora, pod tym samym ID, z ciągłym licznikiem rund.

## Zasady wykonawcze
- `git pull --no-edit --no-rebase` przed pracą.
- Commit tylko przez `git add <własne ścieżki>`. Zakaz `-a`, `-A` i `--amend`.
- Zakaz publikacji przez Artifact i jakiejkolwiek publikacji zewnętrznej.
- Raport ma najwyżej 400 słów.
