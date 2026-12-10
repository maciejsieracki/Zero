# ZERO-RESEARCH-010-klatki-alternatywy: tańsze lub lokalne modele do klatek startowych

## Wyzwalacz
- Polecenie właściciela z 2026-12-10, po ECHO-252: „Ewentualnie możesz poszukać tańszych alternatyw albo nawet czegoś, co możemy odpalić na karcie graficznej.”
- Kontekst: czat GPT po całym dniu dał 6 z 54 przyjętych klatek sc7–sc8. Główne przyczyny FAIL:
  - geometria pokoju K1 (ściany, krzesła, tablica, liczba okien) zmienia się między klatkami;
  - proporcje postaci;
  - ślady masek po poprawkach.
- Punkt odniesienia: Seedream 5.5 przez BytePlus, ok. 0,04 USD za obraz (wartość z repo, do potwierdzenia u źródła).

## GOAL
Jedno zestawienie dla właściciela, które porównuje Seedream 5.5 z tańszymi usługami API i z modelami do uruchomienia lokalnie na karcie graficznej. Kryteria to te, które dziś decydują o odrzuceniu klatki. Zestawienie kończy rekomendacja i plan próby bez kosztów.

## Allowlista
- `docs/research/ZERO-RESEARCH-010-klatki-alternatywy/zestawienie.md`
- `docs/research/ZERO-RESEARCH-010-klatki-alternatywy/RAPORT_r*.md`

## Zakres porównania
Dla każdej opcji podaj:
1. Cenę za obraz albo koszt sprzętu i prądu. Źródło musi być rzędu 1–2 (cennik albo dokumentacja producenta) z datą odczytu.
2. Obsługę kilku obrazów wzorcowych naraz (postacie i pokój).
3. Edycję: wstawianie postaci w stałe tło, inpainting bez śladów.
4. Styl anime.
5. Rozdzielczość natywną, docelowo 1920×1080 albo 16:9.
6. Licencję na użytek komercyjny, w tym serial publikowany.
7. Wymagania lokalne: VRAM, system, czas na obraz, trudność instalacji.
8. Dostęp z naszego środowiska przez API, z kluczem przez `request_credential`.
- Ułóż warianty lokalne według progów VRAM: 8, 12, 16, 24 GB i więcej. Nie znamy karty właściciela.
- Uwzględnij tylko najnowsze wersje modeli (zasada z RESEARCH-005–007).

## Kryterium końca (PRAWDA/FAŁSZ)
1. Każda cena i każda licencja ma źródło z adresem i datą. Fakty rzędu 4–5 są oznaczone jako niepotwierdzone.
2. Są co najmniej 3 usługi API i co najmniej 3 opcje lokalne, a każda ma ocenę we wszystkich 8 punktach albo jawne „brak danych”.
3. Jest wyliczony koszt paczki: 54 klatki × średnio 3 podejścia, osobno dla każdej opcji.
4. Rekomendacja ma 2 argumenty za i 2 przeciw. Pokazuje też, co później łatwo zmienić, a co trudno.
5. Wykonano zero płatnych wywołań.
6. Część dla właściciela jest napisana zwykłym językiem, nazwy techniczne są w przypisach. Raport ma najwyżej 400 słów.

## Reguła przeciw samooszukiwaniu
- Nie przepisywać cen z artykułów i porównywarek jako potwierdzonych.
- Nie oceniać „spójności postaci” na podstawie marketingu. Ocena ma się opierać na mechanizmie z dokumentacji (np. liczba obrazów referencyjnych, tryb edycji) albo jest oznaczona jako niepotwierdzona.
- Nie pomijać licencji modeli lokalnych. Część z nich zabrania użytku komercyjnego.

## Procedura naprawcza
Poprawka tylko punktów wskazanych przez Evaluatora, pod tym samym ID, z ciągłym licznikiem rund.

## Zasady wykonawcze
- `git pull --no-edit --no-rebase` przed pracą.
- Commit tylko przez `git add <własne ścieżki>`. Zakaz `-a`, `-A` i `--amend`.
- Zakaz publikacji przez Artifact i jakiejkolwiek publikacji zewnętrznej. Zakaz płatnych wywołań i zakładania kont.
