# ZERO E01, sceny 7–8 — przekazanie produkcji klatek

## Podział pracy

Nowy czat ZERO prowadzi produkcję i orkiestrację pozostałych klatek. Dot domyka tylko rozpoczęte już poprawki z sekcji „W toku”; przed rozpoczęciem każdej z nich sprawdź stan i właściciela, żeby nie uruchomić dwóch prób dla tego samego START albo KONIEC. Osobno rozlicz niezależną kontrolę w `claude/grafika-api`. Punkt prawdy: aktualna gałąź robocza, dokładne SHA plików, aktualny brief i decyzje odpowiadające dokładnej wersji, nie sam tytuł raportu. „Przyjęta ocena” nie oznacza „przyjęta klatka”.

## Zweryfikowane i już na GitHubie

- **Niezależnie przyjęte:** UJ8-10, UJ8-22, UJ8-26 i UJ8-30 START w [paczce poprawek 01, §2](../../grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md#2-accepted--do-not-change) oraz [UJ8-25 START v2](https://github.com/maciejsieracki/Zero/commit/bad0bba39acfa2569568966578c01ecbabc59702), niezależny FC [GRAF-API-006](https://github.com/maciejsieracki/Zero/commit/9d8979f65385e085c549cb13da01d6bf420c3ddb).
- **Po ocenie Dota, do niezależnego odbioru dokładnego pliku:** [UJ8-01 i UJ9-15](https://github.com/maciejsieracki/Zero/commit/39dd4dc58f69e8ce1e60755ad9f4ed1b89af4312), [UJ8-20, UJ8-21 i UJ8-23 START](https://github.com/maciejsieracki/Zero/commit/fe58e79f1ecc930fc34aa9da40659a6c6306828a), [UJ9-17](https://github.com/maciejsieracki/Zero/commit/9cc295dafa3da6f3b16c43fe3d0036ae8252d85f), [UJ8-04 START v2 i UJ8-27 START R8](https://github.com/maciejsieracki/Zero/commit/a2a15e78ba19de026cd7488777b89f976feb12a0). Nie używaj wcześniejszego UJ8-27 R4.
- **Eksporty HD, nie dodatkowe klatki:** [UJ8-22, UJ8-26 i UJ8-30](https://github.com/maciejsieracki/Zero/commit/8a9fcf285463ef1560812721523fdeb8feefe659) i [uzupełnienie skali i SHA](https://github.com/maciejsieracki/Zero/commit/ab355d7eb8aa90326480b8002f6829ca265cf019). UJ8-10 ma istniejącą akceptację obrazu, eksport rozlicz odrębnie; nie regeneruj.

## W toku — nie dublować

| Klatka | Aktualny zakres |
|---|---|
| UJ8-05/06 START | Wspólna klatka R6 po poprawie fizycznego K1: lewa ściana z drzwiami, zachodni blat na dalszej płaszczyźnie stykającej się z tablicą. Przekazanie nowej wersji do niezależnej kontroli w toku; nie używaj R5 z poprzednim układem. |
| UJ8-13 START | Usunięto puste oparcie w zamrożonym ciasnym K2. Marek jest w tym ujęciu sam. Nowy wariant w kontroli i przekazaniu. |
| UJ8-14 START | Bez regeneracji. Dokładny PNG 515c31f2…5e89 ma już zgodność scenograficzną w [FC r2](https://github.com/maciejsieracki/Zero/blob/e9673c3e/media/grafika_api/2026-12-10_weryfikacja_P02/FC_P02_r2_UJ8-14.md); uzupełniamy natywny plik, maski i dowody. Brak odbioru procesowego do potwierdzenia. |
| UJ8-11 START | [GRAF-API-009](https://github.com/maciejsieracki/Zero/blob/claude/grafika-api/media/grafika_api/2026-12-10_weryfikacja_UJ8-11v2_UJ9-01v2/FC.md) cofnęła R7 za ślad poprzedniej dolnej wargi i brak zapisu pełnej bazy R5. Dot sprawdza poprawkę wyłącznie w masce ust i pełny K-52. Nie zmieniaj drzwi ani reszty kadru. |
| UJ8-12 START | [GRAF-API-008](https://github.com/maciejsieracki/Zero/blob/claude/grafika-api/media/grafika_api/2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/FC.md) cofnęła v3: nierówna temperatura i ślad maski wokół lampy/kabla, listwa przy blacie i niepełny dowód skumulowanej maski. Korekta trwa: prawdziwy ciepły rozkład światła i zgodność z oryginalnym P01 poza sumą autoryzowanych masek. Nie zmieniaj Very. |
| UJ8-02 START | GRAF-API-008 odrzuciła poprzedni układ K1 i zbyt duży dystans Very. Nowy wariant rozdziela ściany, ale podparcie Very nie pozwala jej dosięgnąć tablicy bez kroku. Przenieś obie sylwetki tylko po udowodnieniu bezkolizyjnego ustawienia; nie rozciągaj ręki. Stan A, lampa, drzwi i poprawiony blat pozostają. |
| UJ8-09 START | Puste krzesło zostało usunięte, ale nie akceptować wersji ze smugą na podłodze. Istniejąca korekta podłogi: rzeczywista faktura z tego samego kąta, zachowanie perspektywy, listwy, Very i tablicy. |
| UJ8-23 KONIEC | Zaczęty szkic, bez publikacji. Zachować identyczną kamerę i naturalne przycięcie nóg stołu; pełne tylne krzesło, 3 kartki, ślady po Marku usunięte. Nie zwalniać UJ8-24 START, dopóki dokładny START, END i ich ciągłość nie przejdą bramek. |
| UJ9-01 START | GRAF-API-009 odrzuciła R10: długopis jest w lewej ręce, na blacie został przewód i smuga; K-52 i widoczność wyposażenia stanowiska do uzupełnienia. Piąty rząd, obsadzone stanowiska, osobny postument i pozycja Tomka działają. Zachować kamerę i ocenić kolejną wersję z dowodem prawej ręki, bez zerowania licznika. |
| UJ9-03 START | Telefon nie może być ani po lewej od Marty, ani prawie pół kadru od prawego monitora. Fizycznie spójny wynik wymaga ustawienia Marty, krzesła i klawiatury jako grupy w tej samej kamerze; lewy pusty blat i telefon mają pozostać. Zweryfikuj dopuszczalny pakiet obowiązkowych referencji przed uruchomieniem; nie pomijaj plików po cichu. END pozostaje osobną zależnością. |

## Kolejność dla nowego agenta

1. Zweryfikuj aktualny [brief](../../../docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md), [instrukcję dla operatora](../../grafika_brief/INSTRUKCJA_DLA_CZATU.md), [weryfikację](../../grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md) i [rejestr uwag](../../grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md). Sprawdź najnowszy ECHO-247 i wyniki GRAF-API-008/009/010 na obu gałęziach. Do zadań wolnych od zależności bierz najwyższy naprawdę gotowy START; puste miejsca nie są powodem generowania klatki z brakującym wejściem.
2. Przyjmij odebrane dokładne wyniki. Po porażce kieruj efekt do tego samego Operatora w Obronie, zachowując konkretną maskę i historię błędów; po zaliczeniu osobny Final Control. Limit obejmuje faktycznie ocenione poprawki, nie utracony transport czy nieużyty materiał pomocniczy.
3. Nie zaczynaj UJ8-27 END bez formalnie przyjętego START i rozstrzygniętego kompletu referencji (7 nazwanych wejść przy generatorze obsługującym 5). Kluczowe następstwa: UJ8-24 po UJ8-23 KONIEC, UJ8-28 po właściwym UJ8-27 KONIEC, a część dyspozytorni czeka na UJ9-03 KONIEC. Odróżniaj zgodność statyczną od ciągłości klipu.
4. Zachowuj historię P01/P02. Nowe kwalifikowane PNG (natywny i HD) plus raport, adekwatne źródło/dawca/maska, pełne dane K-52 i SHA umieszczaj w osobnych katalogach wersji. Odczytaj pliki po zapisie na tej samej gałęzi. Nie uruchamiaj płatnego API bez odrębnej pewnej zgody.

[Obieg weryfikacji przez Git i odpowiedzi GRAF-API](../../grafika_brief/OBIEG_WERYFIKACJI_GIT.md)

- UJ8-20 START R3 (v3), scena 7, K-007. AutoBot EVAL PASS i odrębny Final Control PASS. Publikacja i odczyt zwrotny Git 14/14 plików ze zgodnymi SHA-256. Natywny 1672×941 `b51c8a7ec28880103ea366e859088bb861331ccdcdd2fdb6e07039100fe41754`, eksport 1920×1080 `7d3b8421760fc8d9f55ac47fd94fe9f62cbc59d77ff794311f14add132904af8`. [Pakiet, EVAL.md, FC.md i K-52](https://github.com/maciejsieracki/Zero/tree/1fad01aec3e81b8714dcd24a09a99a3f2ea856c6/media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/UJ8-20_START_R3). Odbiór Wideo oczekuje. Dalszy obieg prowadzi [rejestr Wideo](../../grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md).
