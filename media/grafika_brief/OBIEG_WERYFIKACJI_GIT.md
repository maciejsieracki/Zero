# ZERO E01 • obieg weryfikacji klatek scen 7–8

Produkcja prowadzi [rejestr uwag Wideo](REJESTR_UWAG_WIDEO_DO_KLATEK.md) na `claude/friendly-franklin-mn4e88`. Istniejąca sesja Claude Code zapisuje zlecenia GRAF-API, oceny i Final Control w [media/grafika_api na gałęzi kontroli](https://github.com/maciejsieracki/Zero/tree/claude/grafika-api/media/grafika_api). W rejestrze utrzymuj jeden wpis na problem i odsyłacz do źródłowego wyniku. Właścicieli rozpoczętych wersji sprawdzaj w [przekazaniu Dota](../grafika_wyniki/E01_sc7_sc8/PRZEKAZANIE_DOT_SC7_SC8.md).

## Przekazanie dokładnej wersji

1. W istniejącym wpisie podaj scenę, ujęcie, START/END, rundę, Operatora, stan i właściciela następnego ruchu. Przypnij commit, ścieżkę PNG i SHA-256 jego bajtów, raport MD, wersje źródeł, natywny PNG, użyte maski i dawców, literalny prompt i negatyw, parametry oraz transformację eksportu. Użyj [instrukcji weryfikacji](INSTRUKCJA_WERYFIKACJI_ZDJEC.md) i [K-52](../../docs/produkcja/CHECKLISTY_KONTROLI_E01.md).
2. Orkiestrator przydziela pracę i potwierdza rzeczywisty START. Limit pięciu obejmuje łącznie faktycznie pracujących subagentów. Operator odpowiada również za Obronę. Niezależny Ewaluator ocenia dokładny PNG. Po PASS osobny Final Control otrzymuje identyczne bajty. Zapisz wynik AutoBota, odbiór przez niezależną kontrolę Claude oraz publikację w oddzielnych polach.
3. Claude zapisuje werdykt z wersją, SHA-256, dowodem i identyfikatorem GRAF-API. Orkiestrator potwierdza odbiór raz w tym samym wpisie Wideo. Przy FAIL wycofuje dokładny wariant z liczby przyjętych, wskazuje temu samemu Operatorowi wadę, obszar korekty i mierzalne kryterium odbioru. Historia ocen pozostaje. Do dziesięciu rzeczywiście wykonanych i ocenionych poprawek łącznie na klatkę; jedenasta wymaga zgody Macieja. WAIT, awaria i brak nowego obrazu nie zwiększają licznika.
4. Po DONE/FAIL/BLOCK przekaż od razu dopuszczalny ruch i zapisz dowód START albo konkretną blokadę z właścicielem. END wymaga formalnego odbioru dokładnego START. Kwalifikowaną wersję publikuj w osobnym katalogu. Odczytaj pliki z docelowego commita i porównaj SHA-256. Odbiór obrazu, test klipu oraz odbiór całej sceny mają odrębne dowody.

## Uzgodnienie kolejek

Watchdog orkiestratora co 10 minut sprawdza zatory, brak odbioru i przydziały bez START. Zapisuje przyczynę, działanie i wynik lub uruchamia niezależną pozycję gotową. Dwustronny przegląd Git co 15 minut porównuje zmiany obu gałęzi od ostatnich potwierdzonych commitów, wiąże odpowiedź z dokładnym SHA i przesuwa oba punkty odczytu po rozliczeniu zmian. Ponowny odczyt tego samego zdarzenia nie tworzy przydziału. Jeżeli wersja gałęzi zmieniła się przed zapisem, pobierz aktualny wpis i zachowaj równoległe zmiany.

Każdy mechanizm wymaga własnego dowodu aktywacji i pierwszego przebiegu. Istniejąca sesja Claude Code odpowiada za swój zegar i zapis po stronie kontroli. Test obiegu śledzi jedną rzeczywistą paczkę od commita produkcji przez zlecenie i odpowiedź GRAF-API do pojedynczego potwierdzenia oraz kolejnego ruchu w rejestrze.
