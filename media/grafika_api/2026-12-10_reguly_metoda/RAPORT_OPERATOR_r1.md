# RAPORT OPERATOR — GRAF-API-013-reguly-metoda-reka-kadr, runda 1

STATUS: GOTOWE DO OCENY (Operator nie ocenia przyjęcia)
TEMAT: GRAF-API-013-reguly-metoda-reka-kadr
GOAL: jak w ZLECENIE.md (3 znaleziska → rejestr, §5a, §11).

ZMIANY (tylko dopisy, baza b704c52; stan częściowy zapisał orkiestrator w 1bb694c; korekta zlecającego bez commita):
- `docs/produkcja/REJESTR_BLEDOW_E01.md`:
  - nowa sekcja „UZUPEŁNIENIE — GRAF-API-013” przed podsumowaniem: wiersz B-243 (metoda poprawki inna niż w paczce; UJ8-11 v2 „mouth-only”; §0.4, §3.3(c), decyzja PORZADKI-sc7-sc8-04/00a6b04);
  - pod tabelą tej sekcji „Dopis 2026-12-10 do B-227 (GRAF-API-013)” (UJ8-27 R4) i „Dopis 2026-12-10 do B-185 (GRAF-API-013)” (UJ9-01 r7/v2; EVAL P02-d w. 17, FC_P02 w. 27);
  - jednozdaniowe odsyłacze pod tabelami z oryginalnymi wierszami B-185 i B-227 (wiersze bez zmian);
  - licznik: pod „Razem po dopisie … (B-239…B-242) 242” dwa nowe wiersze: +1, razem 243.
- `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`: §5a „Uzupełnienie 2026-12-10 (2): GRAF-API-013” z K-53 (kadr), K-54 (ręka), K-55 (metoda); 3 wiersze w tabeli pokrycia.
- `docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md`: w §11 dopisek GRAF-API-013 z „rób / nie rób / sprawdź” dla B-243, B-227, B-185.

Sprawdzalność reguł:
- ręka: ucho widoczne → strona bliższa kamerze → bark → wycinek ×3 bark–łokieć–dłoń ze współrzędnymi → tabela wobec karty; nieprześledzalne = WAIT;
- kadr: plan, skala, linia cięcia postaci, obiekty wymagane w całości wobec karty oraz prompt zdanie po zdaniu; zakaz zbliżania i przycinania pod próg ust;
- metoda: paczka i noty wobec MANIFEST/`_produkcja.md` i plików (maska, łata, baza, EDIT SCOPE, diff z poprzednim przebiegiem) przed oceną pikseli; niezgodność = FAIL niezależnie od wyglądu.

TESTY:
- `git diff b704c52 -- docs/ | grep '^-[^-]'`: pusty; 50 dodanych linii.
- Kolumny (skrypt, bez `\|`): rejestr 384, checklisty 484, instrukcja 26 wierszy, 0 rozbieżności.
- Numery: 243 wiersze `| B-`, bez duplikatów; K-53…K-55 wcześniej nieużyte (grep w repo), bez duplikatów K.

BLOKADY: brak.
KOREKTA ZLECAJĄCEGO (runda 1): 21ffa34 to dokument wykonawcy, nie nota orkiestratora. W 7 miejscach (rejestr B-243 ×3, K-55 i nagłówek §5a, §11 ×3) występuje teraz wyłącznie jako przykład naruszenia obok UJ8-11 v2. Metodę wyznaczają §3.3(c), §0.4 i decyzja orkiestratora 2026-12-10 (PORZADKI-sc7-sc8-04, 00a6b04). Dopisałem: dokument wykonawcy nie zmienia metody. Uwaga: cytatu „FAIL z powodu metody, niezależnie od wyglądu” nie ma dosłownie w plikach 00a6b04. Źródło cytatu: korekta zlecającego.

NASTĘPNY KROK: Evaluator r1, FC.

DEPLOY/PUSH: NIE WYKONANO
