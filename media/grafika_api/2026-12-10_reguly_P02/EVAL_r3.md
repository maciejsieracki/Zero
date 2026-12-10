# EVAL r3 — GRAF-API-003-reguly-P02 (Evaluator, adwokat diabła)

Oceniany commit: b68653a (baza d366f65, r2 = 4418fda). Pliki docs w drzewie roboczym = b68653a. Ocenę zrobiłem przed lekturą RAPORT_OPERATOR_r3.md.

## WERDYKT: **PASS-WITH-NOTES** (uwagi kosmetyczne, bez poprawek wymaganych)

## Punkty

**1. Poprawka EVAL_r2 / próg wg 581464d: TRUE.** `git diff 4418fda b68653a -- docs/` daje +3/−3, tylko w K-49 (checklisty), B-241 (rejestr) i §11 B-241 (instrukcja). W każdym z tych miejsc jest to samo brzmienie z odnośnikiem „wariant A (autobot/DECYZJE.md, commit 581464d)”:
- skala > ×1,5 przy zbliżeniu lub wycinku, którego karta nie przewiduje = BLOCK;
- od ×1 do ×1,5 dozwolone przy zapisanej skali i pliku natywnym w paczce;
- skala = bok eksportu / bok użytego wycinka natywnego;
- uzasadnienie 1536×1024 ≈ ×1,25.
Wszystko zgadza się z 581464d. W dopisach nie ma już „odczytu roboczego”, „wpisu ryzyka” ani „FC_P02 p. 4” jako źródła przedziału.

**2. „Brak zapisanej skali/pliku natywnego → BLOCK dowodu (K-52)”: TRUE (z uwagą).**
- Plik natywny jest wprost na liście paczki w f1a8ded.
- „Zapisana skala” mieści się w „parametrach” i w §5 „Dowód” pkt 1 „Dwa tory” (l. 199: proporcjonalna skala przy różnicy natywny/eksport).
- Skutek „brak elementu = BLOCK dowodu” zapisano w ZLECENIE, uzupełnienie 1, jako streszczenie f1a8ded.
- Uwaga: sam tekst noty f1a8ded wymienia zawartość paczki („TAK, każda paczka zawiera…”), ale nie podaje słowa BLOCK. Ten skutek pochodzi z uzupełnienia zlecenia, które jest w zakresie tematu. Zdanie jest też logicznie zgodne z 581464d: bez skali i pliku natywnego warunek dopuszczenia nie jest spełniony.

**3. Brak regresji: TRUE.**
- `\|` w K-49 i B-241 jest zachowane.
- Licznik: „Razem 238”, pod nim wiersz GRAF-API-003 (4), potem „Razem po dopisie 242”. W rejestrze są 242 wiersze `| B-`, bez duplikatów.
- B-230 nadal stoi jako pokrewne przy B-240.
- Stan A/B tablicy (UJ8-01 i start UJ8-02 → B od końca UJ8-02) jest zachowany.
- Opis metody Lanczos z wynikami P02 jest bez zmian.
- W r3 zmieniono tylko 3 wiersze opisane w pkt 1.

**4. Tylko dopisy i allowlista: TRUE.**
- `git diff d366f65 b68653a -- docs/ | grep '^-[^-]'` jest puste.
- `--stat`: 3 pliki docs z allowlisty i media/2026-12-10_reguly_P02.
- Pliki w 2026-12-10_weryfikacja_P02 (FC_P02_r2_UJ8-14, EVAL_P02_b_r2_UJ8-14) pochodzą z tematu GRAF-API-002, nie od tego Operatora.
- `autobot/`, brief i karty są bez zmian.

**5. Kolumny tabel: TRUE.** Skrypt dzielił wiersze po `|` z pominięciem `\|` i porównywał każdy dodany wiersz z nagłówkiem swojej tabeli:
- rejestr: 7 wierszy danych, 0 rozbieżności (10 kolumn);
- checklisty: 12 wierszy (§5a: 5 kolumn, tabela pokrycia: 3 kolumny), 0 rozbieżności.
Jedyne „trafienia” skryptu to dodane wiersze nagłówków (l. 418 i 226), które nie mają nad sobą nagłówka.

**6. Sprawdzalność: TRUE.**
- K-47: wycinek ×3 porównany z opisem stanu B.
- K-48: pomiar x głowy, próg ½ szerokości.
- K-49: skala z rekordu oraz test Lanczos z progiem 0,5.
- K-50: wyszukanie „B-/K-” i obejrzenie wycinka.
- K-51: pomiar ust w px.
- K-52: lista plików i `sha256sum -c`.
- Uwaga: test Lanczos wykrywa każde przeskalowanie, także dozwolone ×1,25, więc nie rozróżnia ×1,25 od ×1,6. Rozstrzyga skala z rekordu („wynik potwierdź skalą z rekordu”), a przy braku rekordu obowiązuje BLOCK (K-52). Reguła jest spójna, choć wymaga dwóch kroków.

**7. Numery, sekrety, wiek: TRUE.**
- B-239…B-242 i K-47…K-52 występują bez duplikatów.
- grep dodanych wierszy (`lat|years|token|api key|secret|hasł|sk-`) daje 0 trafień.

**8. GOAL raportu: TRUE.** W r3 GOAL jest podany dosłownie i zgadza się ze zleceniem.
- Raport sam zgłasza różnicę opisaną w pkt 2. Moja ocena jest zgodna: zdanie ma źródło.
- Kosmetyka: raport znowu podaje „bez commita”, choć zmiany są w dc5743c, 68350b4 i b68653a.
- Raport liczy 6 i 11 wierszy, ja 7 i 12. Różnica wynika z innego zakresu liczenia: ja wliczam dopis B-112 i wiersz licznika. W obu liczeniach nie ma błędów.

## Uwagi (nie blokują)
- Przy K-52 lub B-241 można dopisać, że skutek BLOCK przy braku elementu pochodzi ze zlecenia (uzupełnienie 1, streszczenie f1a8ded).
- W raporcie zamiast „bez commita” podać numery commitów.

DEPLOY/PUSH: NIE WYKONANO
