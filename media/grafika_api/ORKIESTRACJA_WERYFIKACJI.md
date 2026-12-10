# Orkiestracja weryfikacji zdjęć (klatek) — sesja graficzna

Polecenie właściciela 2026-12-10: „Zajmij się orkiestracją weryfikacji zdjęć zgodnie z zasadami Autobot i Zero.” Sesja graficzna prowadzi weryfikację każdej nowej klatki lub paczki: rozdziela pracę i pilnuje bramek. **Sama klatek nie ocenia**, robią to subagenci (AutoBot §10: kto zleca, nie wykonuje).

## 1. Wyzwalacze (heartbeat co godzinę + wiadomości)
- nowa paczka `media/grafika_wyniki/**/paczka_*_do_weryfikacji/` albo nowa wersja klatki (`_vN`, regeneracja z paczki poprawek) na `claude/friendly-franklin-mn4e88` lub `claude/grafika-api`;
- zlecenie orkiestratora albo polecenie właściciela;
- własne wyniki generowania sesji graficznej (od 21:00).
Klatka bez kompletnej paczki (DECYZJE 695da97: plik natywny, maski i łaty, prompt i negatyw, parametry, skala eksportu, SHA-256) i tak idzie do oceny. Werdykt końcowy dostaje wtedy co najwyżej WAIT procesowy (ECHO-215).

## 2. Źródła obowiązkowe dla każdego oceniającego (w tej kolejności)
1. `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md`, całość: §2A gotowość i tory, §3 A–K checklista, §4 mapy, §5 najczęstsze błędy, §6 zasady przeciw samooszukiwaniu, §7 werdykty, §8 formaty, §9 FC;
2. `.agents/skills/zero-weryfikacja/SKILL.md`;
3. `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`: §1, GEOGRAFIA MIEJSCA, §5a z uzupełnieniami 2026-12-09 i 2026-12-10 (K-47…K-52), „10 najczęstszych błędów”;
4. `docs/produkcja/REJESTR_BLEDOW_E01.md` (do B-242);
5. `docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md` (z §11);
6. właściwy brief (blok ujęcia + §2.4) i karta ujęć;
7. wzorce: `media/referencje/postacie/`, `media/referencje/miejsca/`;
8. noty w `autobot/DECYZJE.md` dotyczące ujęcia (m.in. f1a8ded, 17309b6, 581464d, 695da97, ECHO-246), plus karta `autobot/SESJA_GRAFICZNA.md`.
Źródła czytamy z aktualnego HEAD gałęzi produkcyjnej. Kopia robocza idzie do scratchpadu (`git archive`).

## 3. Przebieg (AutoBot)
1. **Zapis zlecenia przed startem**: `media/grafika_api/<data>_weryfikacja_<paczka>/ZLECENIE.md` (wyzwalacz, GOAL, KONIEC, węzły, allowlista, reguły przeciw samooszukiwaniu, runda). Commit i push.
2. **Evaluatorzy**: osobni subagenci, domyślnie 4 klatki na węzeł. Większe paczki dzielimy na grubsze węzły, nie mnożymy cienkich. Każdy przechodzi **pełen zakres** z §2 dla każdej klatki, a „n/d” wpisuje tylko z powodem.
3. **Final Control**: osobny subagent, inny niż Evaluatorzy. Sam otwiera każdą klatkę i potwierdza albo obala każdy zarzut na obrazie. Sprawdza też, czy CLEAR nie ukrywa uwag z rejestru (B-242). Zbiera nowe błędy i wskazuje najsłabszy węzeł.
4. **Każdy plik od razu na Git** (EVAL, FC, RAPORT), także wynik częściowy.
5. **Raport** do orkiestratora i do pliku RAPORT.md: werdykt na klatkę, zmienione werdykty, pytania techniczne do orkiestratora, nowe błędy.
6. **Nowe błędy** trafiają do osobnego tematu reguł (wzór: GRAF-API-003). Zakres: rejestr + checklisty §5a + instrukcja, każdy błąd z regułą „rób / nie rób / sprawdź”. Ten sam łańcuch Operator → Evaluator → FC, tylko dopisy, scala orkiestrator.

## 4. Reguły przeciw samooszukiwaniu (wpisywane do każdego zlecenia)
- werdykt opiera się na obrazie i własnych powiększeniach; raport wykonawcy klatki czytamy dopiero po zapisaniu werdyktu;
- „PASS” wykonawcy ani wcześniejszy status nie są dowodem; współrzędnych z cudzej oceny nie przyjmujemy na wiarę;
- geografię, tożsamość postaci, usta (B-112 / K-17: ≥ ok. 40 px przy mowie), dłonie, liczbę osób, tekst, szwy retuszu i stan tablicy sprawdzamy na zbliżeniu i porównujemy z briefem, kartą, wzorcem i sąsiednim ujęciem;
- skala eksportu > ×1,5 bez przewidzenia w karcie daje BLOCK (581464d);
- „nie da się stwierdzić” to WAIT z powodem, nigdy CLEAR; uwaga przypisana do rejestru nie współistnieje z CLEAR.

## 5. Granice
- Decyzje techniczne podejmuje sesja graficzna albo orkiestrator. Właścicielowi przedstawiamy tylko wygląd i zmiany w scenariuszu (polecenie właściciela 2026-12-10).
- Nie zmieniamy klatek cudzego autorstwa ani ich raportów; nie przyjmujemy klatek jako obowiązujących (to robi orkiestrator lub właściciel).
- Limit poprawek przy generowaniu własnym: 1 + 5 na obraz (karta 7a); blokada klasyfikatora oznacza STOP.
- Weryfikacja jest bezkosztowa. Płatne API tylko do generowania, od 21:00 (polecenie właściciela).

## 6. Znane luki
- Weryfikacja paczki 02 (GRAF-API-002) nie dostała jawnie `INSTRUKCJA_WERYFIKACJI_ZDJEC.md` ani skilla `zero-weryfikacja`. Wynik się nie zmienia: 15 klatek BLOCK, a UJ8-14 ma WAIT procesowy. Przy ponownej ocenie poprawionych klatek P02 obowiązuje już pełna lista z §2.

## 7. Zgodność z obiegiem produkcji (media/grafika_brief/OBIEG_WERYFIKACJI_GIT.md, e58dd23)
- Kanoniczny rejestr produkcji to `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md`. Prowadzi go strona produkcji. Sesja graficzna go nie edytuje, tylko czyta przy każdym heartbeacie (odbiory, dyspozycje Obrony, START).
- Każdy werdykt FC podaje: ID GRAF-API, dokładną wersję (plik i commit), SHA-256 bajtów ocenianego PNG, dowód (wycinki i pomiary), licznik przebiegów oraz następny krok dla wykonawcy.
- **Te same bajty:** Evaluator i FC zapisują SHA-256 tego samego PNG. FC sprawdza, że jego SHA zgadza się z SHA w EVAL. Jeśli SHA się różni, nie ma FC. Wtedy werdykt brzmi WAIT („inna wersja niż oceniona”).
- Werdykt przyjęcia (CLEAR po FC) oznacza, że produkcja może opublikować klatkę. Publikację w osobnym katalogu wersji, wpis do rejestru i odczyt zwrotny SHA robi strona produkcji. Odbiór Wideo to osobny wpis i osobny werdykt.
- Zegar: heartbeat co 15 minut (przegląd Git obu gałęzi według sekcji „Uzgodnienie kolejek” w OBIEG).
- **Współrzędne:** domyślnie HD 1920×1080. Jeśli FIX wskazuje jako wejście plik natywny (np. 1672×941), FC podaje współrzędne w obu układach: HD i natywnym (x × 1672/1920, y × 941/1080). Źródło: zgłoszenie EVAL_PORZADKI_sc7_sc8_05_r4 (3aefdca).

## 8. Podział ról (polecenie właściciela 2026-12-10: „Rozdzielaj weryfikacje do subagentów. Ty nie robisz nic sam.”)
- Sesja graficzna tylko orkiestruje: zapisuje zlecenia, uruchamia subagentów, robi commit i push, aktualizuje STATUS i KOMUNIKACJA, wysyła hashe.
- Każde sprawdzenie zdjęć zlecam subagentom, w tym kontrolę integralności PNG, SHA i różnic pikseli. Dotyczy to też szybkich kontroli przy zgłoszeniach orkiestratora. Wykonują je Evaluator, a potem osobny FC.
- Heartbeat wykrywa nowe commity bez zlecenia, czyli robi tylko listę. Każdy wykryty obraz przekazuje do weryfikacji subagentom.
