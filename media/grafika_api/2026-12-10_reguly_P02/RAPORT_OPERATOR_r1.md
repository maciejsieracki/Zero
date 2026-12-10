# RAPORT OPERATOR — GRAF-API-003-reguly-P02, runda 1

STATUS: GOTOWE DO OCENY (Evaluator, potem FC; Operator nie ocenia przyjęcia)
DOMAIN: produkcja ZERO E01 — rejestr błędów, checklisty, instrukcja klatek
TEMAT: GRAF-API-003-reguly-P02
GOAL: 4 nowe błędy z FC_P02 p. 7 wpisane do rejestru, z regułą generowania (rób / nie rób) i weryfikacji (sprawdź) w checklistach i instrukcji. Uwzględniono uzupełnienie zlecenia: decyzja orkiestratora 2026-12-10 (f1a8ded).

ZMIANY:
- `docs/produkcja/REJESTR_BLEDOW_E01.md`: nowa sekcja „UZUPEŁNIENIE — błędy z weryfikacji paczki 02…” przed „## Podsumowanie”. Nowe pozycje:
  - B-239: stan rysunku na tablicy (NOWY-1);
  - B-240: postać poza przypisanym miejscem (NOWY-2, ze wskazówką K4 z f1a8ded);
  - B-241: eksport z cyfrowego zbliżenia (NOWY-3, zakaz z f1a8ded);
  - B-242: CLEAR mimo uwag z rejestru (NOWY-4).
  W sekcji są też dopis do B-112 (próg ust) i reguła zawartości paczki. Dodatkowo: odsyłacz pod tabelą USTA, wiersz w liczniku oraz nowy wiersz „Razem po dopisie … 242”. Wiersz „Razem 238” został bez zmian.
- `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`: w §5a, przed „### 5b”, podsekcja „Uzupełnienie 2026-12-10: błędy z weryfikacji paczki 02 (GRAF-API-002)” z punktami K-47…K-50 (B-239…B-242), K-51 (dopis K-17/B-112) i K-52 (zawartość paczki). W tabeli pokrycia 5 wierszy po B-238.
- `docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md`: na końcu nowa §11 z regułami GENEROWANIE rób / nie rób i WERYFIKACJA sprawdź dla każdego B-xxx, dla B-112 i dla paczki.

Duplikaty: numery B-239…B-242 sprawdzone grepem jako wolne. Żaden z 4 błędów nie był wcześniej opisany. Najbliższe istniejące pozycje to B-033/B-030 (stan rekwizytu, a nie treść rysunku generowana od nowa), B-051/B-078 (ruch i dystans, a nie statyczna kotwica miejsca) oraz B-235/B-237 (maska i zapis, a nie powiększanie wycinka). Dlatego nadano nowe numery, a te pozycje wpisano jako pokrewne. Rozstaw K4 i próg ust zapisano wyłącznie według f1a8ded, jako wskazówki weryfikacji.

TESTY: `git diff --stat`: 3 pliki, +71/−0. `git diff | grep '^-[^-]'` zwraca pusty wynik. Każdy z B-239…B-242 występuje we wszystkich 3 plikach.

BLOKADY: brak. Numery V-xx (`media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md`) nie zostały nadane, bo ten plik jest poza allowlistą.

NASTĘPNY KROK: Evaluator, potem FC. Scala orkiestrator.

DEPLOY/PUSH: NIE WYKONANO (bez commita)
