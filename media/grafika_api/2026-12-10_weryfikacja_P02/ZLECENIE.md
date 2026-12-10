# GRAF-API-002-weryfikacja-P02 (sesja graficzna)

WYZWALACZ: polecenie właściciela 2026-12-10 w rozmowie z sesją graficzną: „zweryfikuj wszystkie 16 klatek”, „weryfikuj za pomocą subagentów na zasadzie autobot”, „odpal czterech subagentów do weryfikacji”. Paczka: commit de4b822 na claude/friendly-franklin-mn4e88.
GOAL: każda z 16 klatek START paczki 02 (sc. 7: 12, sc. 8: 4) ma niezależny werdykt statyczny (CLEAR / BLOCK) z dowodem na obrazie, a cała ocena przechodzi Final Control.
KONIEC: PRAWDA, gdy istnieją 4 pliki EVAL (węzły a–d, każdy z werdyktem dla każdej ze swoich 4 klatek, punkt po punkcie) oraz plik FC z werdyktem dla całości. Scenariusze: checklista docs/produkcja/CHECKLISTY_KONTROLI_E01.md §1, sekcja GEOGRAFIA MIEJSCA, §5a (z uzupełnieniem 2026-12-09) oraz brief docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md, blok danej klatki.

WĘZŁY (Evaluatorzy, równolegle):
- a: UJ8-02 (B2), UJ8-03 (B3), UJ8-05-06 (B5), UJ8-08 (B7)
- b: UJ8-09 (B8), UJ8-13 (B12), UJ8-14 (B13), UJ8-15 (B14)
- c: UJ8-16 (B15), UJ8-17 (B16), UJ8-18 (B17), UJ8-21 (B20)
- d: UJ9-01 (B30), UJ9-03 (B32), UJ9-15 (B43), UJ9-17 (B45)
Final Control: osobny agent, inny niż Evaluatorzy, po komplecie EVAL.

ALLOWLISTA: tylko media/grafika_api/2026-12-10_weryfikacja_P02/ (EVAL_P02_a..d.md, FC_P02.md, RAPORT.md). Kadry pomocnicze w scratchpadzie, nie w repo.
ZAKAZANE: zmiany klatek i ich raportów, autobot/DECYZJE.md, rejestry, sekrety, płatne API (weryfikacja jest bezkosztowa).
BAZA: de4b822 (claude/friendly-franklin-mn4e88).

REGUŁY PRZECIW SAMOOSZUKIWANIU (z błędów obserwowanych w E01):
- werdykt na obrazie i jego powiększeniach; raport wykonawcy (.md przy klatce) czytany dopiero PO własnym werdykcie;
- „PASS” wykonawcy ani statusy FC z raportu nie są dowodem;
- geografia miejsca (strona okien, drzwi, tablica, kierunek spojrzeń) sprawdzana z briefem i kartą, nie z pamięci;
- usta, dłonie (5 palców), liczba osób, napisy/tekst, duplikaty, ślady retuszu i szwy masek — każde na zbliżeniu;
- tożsamość postaci porównana z plikiem wzorca w media/referencje/postacie, nie z opisem;
- „nie da się stwierdzić” to WAIT z powodem, nie CLEAR.

PROCEDURA PRZY BLOCK: Evaluator wskazuje dokładnie, co jest złe (współrzędne / kadr), punkt checklisty i minimalną poprawkę dla tej klatki; klatek CLEAR nie rusza. Sesja graficzna nie poprawia klatek w tym temacie — wynik idzie do orkiestratora i właściciela.

RUNDA: 1 (weryfikacja; limit rund dla ewentualnych poprawek liczy wykonawca klatek).
DEPLOY/PUSH: NIE WYKONANO

## UZUPEŁNIENIE 1 (po starcie węzłów, polecenie właściciela 2026-12-10)
Ślad korekty: pierwotne zlecenie nie wymagało jawnie pełnego pokrycia każdego punktu. Uzupełnienie wysłano do wszystkich 4 węzłów w trakcie pracy:
- pełen zakres na każdą klatkę: cały §1, GEOGRAFIA MIEJSCA, cały §5a (z ECHO-215 i uzupełnieniem 2026-12-09), „10 najczęstszych błędów E01”, blok briefu + §2.4, karta ujęcia; „n/d” tylko z powodem;
- dodatkowe źródła: REJESTR_BLEDOW_E01.md, INSTRUKCJA_generowania_i_weryfikacji_klatek.md, INSTRUKCJA_unikanie_bledow_generowania_wideo.md, autobot/SESJA_GRAFICZNA.md;
- zasady Evaluatora AutoBot i zasady treści karty sesji podane wprost;
- sekcja „NOWE BŁĘDY” w każdym EVAL: opis, miejsce, przyczyna, reguła generowania (rób / nie rób), reguła weryfikacji. Na tej podstawie powstanie osobny temat aktualizujący rejestr błędów, checklisty i instrukcję (zmiana reguł ≠ allowlista tego tematu).
- limit pliku EVAL: ~1500 słów.
