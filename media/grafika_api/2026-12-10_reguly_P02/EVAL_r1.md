# EVAL r1 — GRAF-API-003-reguly-P02 (Evaluator, adwokat diabła)

Oceniany commit: 29998be (baza d366f65). Ocenę zrobiłem przed lekturą RAPORT_OPERATOR_r1.md.

## WERDYKT: **FAIL** (dwie poprawki formalne, minimalne; merytoryka do przyjęcia z uwagami)

## Punkty

**1. Allowlista i tylko dopisy: TRUE.** `git diff d366f65 29998be --name-status`: 3 pliki z allowlisty (M) i RAPORT_OPERATOR_r1.md (A). `git diff d366f65 29998be | grep -c '^-[^-]'` = 0. Docs: +71/−0 (18+19+34). Brief, karty i DECYZJE bez zmian.

**2. Pokrycie 4 błędów: TRUE (formalnie), z wadą renderowania (pkt 5).**
- Numery B-239…B-242 są wolne: w bazie 238 wierszy, ostatni B-238, brak trafień `B-239|B-24[0-9]`.
- Duplikaty sprawdziłem w rejestrze słowami: tablic/schemat, przeskal/zbliżen/powiększ/natywn, CLEAR, kotwic/ustawieni. Trafienia: B-026/B-040 (tablica korkowa), B-228 (tablica na złej ścianie), B-235 („nigdy nie przeskalowuj zamrożonej bazy”, chodzi o maskowanie) i **B-230** (START→END: „przesuwają się … stałe kotwice i krzesła”, w tym UJ9-03). Żadne z nich nie opisuje tych błędów. B-230 dotyczy ciągłości START/END, a B-240 statycznego miejsca względem karty. Nowe numery są zasadne.
- Uwaga: B-230 powinien być wpisany jako pokrewny przy B-240. Operator go pominął i nie wymienia go w raporcie.
- Każdy błąd ma: wiersz w rejestrze, punkt w §5a (K-47…K-50), wiersz w tabeli pokrycia (l. 559–562) oraz w instrukcji §11 wpisy „rób / nie rób / sprawdź”. Dla B-242 są to „OCENA rób / nie rób”, co jest adekwatne, bo to błąd procesu oceny.

**3. Wierność decyzji f1a8ded: TRUE z uwagami.**
- Paczka (K-52, rejestr, §11): 5 elementów i BLOCK przy braku. Zgodne.
- Próg ust (K-51): ≥ ok. 40 px; mowa → BLOCK; bez mowy tylko „zamknięte i nieruchome”. Zgodne.
- K4: zapisane jako wskazówka weryfikacji w K-48/B-240, bez zmian w briefie i kartach. Zgodne.
- Uwaga A (dodana treść): decyzja zakazuje eksportu z cyfrowego zbliżenia **małego wycinka**. K-49/B-241 robią z tego „skala > 1 bez zapisu w karcie = BLOCK”, czyli zakaz każdego powiększenia, także dużego wycinka. To zaostrzenie bez podstawy w decyzji. ECHO-215 dopuszcza udokumentowany wycinek, a FC pkt 4: „samo przeskalowanie nie jest FAIL”. Do świadomej akceptacji przez FC albo do zawężenia.
- Uwaga B (dodana treść): w B-242 jest zdanie „CLEAR z uwagami dopuszczalny tylko z uwagami bez numeru rejestru…”, którego nie ma w FC p. 7. Jest zgodne z duchem NOWY-4, ale to nowa reguła.

**4. Sprawdzalność na obrazie: TRUE z uwagami.**
- K-47: wycinek ×3 obok wzorca i liczenie elementów.
- K-48: tabela kotwic, pomiar x głowy, próg ½ szerokości monitora/krzesła.
- K-49: rozmiar natywny vs eksport, skala, test ×1,5.
- K-50: wyszukanie „B-/K-” w raporcie i obejrzenie wycinka.
- K-51: pomiar px wycinka ×3.
- K-52: lista plików i `sha256sum -c`.
- Ogólnikowe lub ryzykowne:
  - (a) K-48 „akcja z karty niewykonalna z tego miejsca” bez progu. Ratuje ją przykład „mebel między postacią a obiektem akcji”.
  - (b) K-49: test „zmniejsz ×1,5 i wróć” nie podaje metody interpolacji. Próg 0,5 i zakresy 0,74–2,05 / 0,29–0,39 zależą od filtra, więc trzeba dopisać metodę, którą mierzył FC/EVAL d.
  - (c) K-47/B-239/§11 podają jako wzorzec stanu B „przyjętą klatkę, np. UJ8-05/06”. UJ8-05-06 dostała w FC P02 **BLOCK** (geometria K1), więc w paczce 02 nie ma przyjętej klatki stanu B. Przykład wskazuje klatkę nieprzyjętą.
  - (d) K-47 „(od UJ8-03 stan B)” rozjeżdża się z briefem („tablica stan A tylko w UJ8-01; od UJ8-02 stan B”, l. 125). FC mówi „od UJ8-03 dołączaj wzorzec”, czyli o wejściu do generowania, a nie o wymaganym stanie. Weryfikator może przepuścić stan A w UJ8-02 END.

**5. Numeracja, tabele, odnośniki: FALSE.**
- K-47…K-52: brak kolizji w checklistach (baza bez trafień). Poza nowymi wpisami występują tylko w §11 instrukcji.
- Tabele są uszkodzone w 2 wierszach. Wzór `|eksport − (…)|` zawiera **nieeskejpowane `|`**:
  - CHECKLISTY l. 230 (K-49): 8 kresek zamiast 6, czyli 7 komórek przy nagłówku 5-kolumnowym. GFM ucina kolumny „Rejestr” (B-241) i „OK/FAIL”, więc wiązanie K-49→B-241 znika w renderze.
  - REJESTR l. 422 (B-241): 13 kresek zamiast 11. Przesunięte są Źródło/Stan/Punkt, a „K-49, K-52” zostaje ucięte.
  - Rejestr ma już konwencję `\|` (B-215, l. 313).
- Tabela pokrycia: wiersz „B-112 (dopis 2026-12-10)” dubluje klucz B-112 (l. 431). Jest czytelny, ale niestandardowy, do zaakceptowania.
- Odnośniki: FC_P02.md, EVAL_P02_a/c/d i f566db1 istnieją. f1a8ded jest poprawny.

**6. Liczniki: FALSE (sprzeczność).** Wiersz kategorii „UZUPEŁNIENIE GRAF-API-003 … | 4” wstawiono **nad** „Razem 238”. Suma wierszy kategorii wynosi teraz 242 (policzone), a „Razem” nadal pokazuje 238. Pod spodem jest „Razem po dopisie … 242”, ale tabela jest wewnętrznie sprzeczna.

**7. Sekrety, wiek dzieci, brief/karty/DECYZJE: TRUE.** grep diffu: brak `lat|years|key|token`. W diffie nie ma `autobot/` ani `docs/produkcja/grafika/`.

**8. GOAL raportu a zlecenie: TRUE.** Treść GOAL jest zgodna, a uzupełnienie 1 jest wskazane. Drobne: raport mówi „bez commita”, choć zmiany są w commicie 29998be. Bilans +71/−0 się zgadza.

## Poprawki wymagane (minimalne; zmieniają tylko własne dopisy Operatora)

1. `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`, wiersz K-49: `średnia |eksport − (eksport zmniejszony ×1,5 i powiększony z powrotem)|` → `średnia \|eksport − (eksport zmniejszony ×1,5 i powiększony z powrotem)\|`.
2. `docs/produkcja/REJESTR_BLEDOW_E01.md`, wiersz B-241, kolumna „Test / dowód”: ta sama zamiana `|` → `\|` (dwa wystąpienia). W instrukcji §11 tekst nie jest w tabeli, więc może zostać.
3. `docs/produkcja/REJESTR_BLEDOW_E01.md`, „Liczba pozycji wg kategorii”: przenieść wiersz `| UZUPEŁNIENIE GRAF-API-003: paczka 02 (2026-12-10) | 4 |` pod `| **Razem** | **238** |`, bezpośrednio nad „Razem po dopisie … 242”. Wiersza 238 nie ruszać.

## Zalecane (nie blokują; do decyzji FC)

- K-47 / B-239 / §11: zamiast „np. UJ8-05/06” wpisać „przyjęta klatka stanu B (w paczce 02 brak przyjętej — wzorzec = zatwierdzony insert tablicy stanu B)”. „(od UJ8-03 stan B)” zastąpić „(stan B od UJ8-02 wg briefu l. 125; wzorzec jako wejście od UJ8-03)”.
- K-49 / B-241: dopisać filtr interpolacji testu ×1,5. Rozważyć zawężenie zakazu do brzmienia decyzji („małego wycinka”) albo jawnie oznaczyć „skala > 1” jako odczyt Operatora.
- B-240: dopisać B-230 jako pokrewny.

DEPLOY/PUSH: NIE WYKONANO
