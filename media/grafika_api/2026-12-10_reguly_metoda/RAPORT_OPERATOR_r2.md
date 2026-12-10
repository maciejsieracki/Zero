# RAPORT OPERATOR — GRAF-API-013-reguly-metoda-reka-kadr, runda 2

STATUS: GOTOWE DO OCENY (Operator nie ocenia przyjęcia)
TEMAT: GRAF-API-013-reguly-metoda-reka-kadr
GOAL: jak w ZLECENIE.md (3 znaleziska → rejestr, §5a, §11).
PODSTAWA: EVAL_r1.md (FAIL: W1–W4), wiadomość orkiestratora z poprawkami 1–4. Baza: c97cf89. Bez commita.

ZMIANY (tylko w moich dopisach):
1. W1: zasadę „niezgodność metody = FAIL niezależnie od wyglądu” przypisuję teraz źródłu „według wiadomości orkiestratora do sesji graficznej 2026-12-10 (zlecenie GRAF-API-013 pkt 3)”:
   - B-243, kolumny „Zasada” i „Źródło”;
   - K-55 i nagłówek §5a (2);
   - §11 (nagłówek i WERYFIKACJA).
   00a6b04 zostaje tylko jako źródło metody: „pełna regeneracja, R5 UJ8-11 tylko jako wzór kadru”.
2. W2: zapis „(§0.4: lokalna edycja … → pełna regeneracja)” zastąpiłem zapisem „(§0.5 i punkty (c)/(g) klatki: przejście z lokalnej edycji na pełną regenerację)” w B-243, K-55 i §11. Do listy źródeł dodałem §0.5. „Diff według §0.4” zostaje, bo §0.4 opisuje dowody lokalnej edycji.
3. W3: K-55 brzmi teraz: „UJ8-11 v2 (łata ust, cd04f9a) oraz kolejna poprawka »wyłącznie w masce ust« zapowiedziana w przekazaniu Dot 21ffa34”. W §11 analogicznie: 21ffa34 zapowiada kolejną poprawkę tą samą metodą.
4. W4: w dopisie do B-227 tekst „czytelność twarzy zamiast planu ogólnego” jest opisany jako parafraza EVAL_a N1 i nie ma już cudzysłowu. Z kolumny „Przyczyna” B-243 usunąłem „tańszą”.

TESTY:
- `git diff 867fa72 -- docs/ | grep '^-[^-]'`: pusty; 3 pliki, 50 dodanych linii.
- Liczba kolumn sprawdzona skryptem, bez liczenia `\|`. Wiersze: rejestr 384, checklisty 484, instrukcja 26. Rozbieżności: 0.
- Licznik w rejestrze: 243 wiersze `| B-`. Razem: 238 → 242 → 243, spójnie.
- Duplikaty numerów:
  - B i K w rejestrze: brak.
  - Tabela pokrycia: B-185 i B-227 mają po drugim wierszu „(dopis 2026-12-10, GRAF-API-013)”. Ten sam wzór ma już B-112.
- `grep "00a6b04|tańszą|§0.4: lokalna"`: po jednym trafieniu na plik. Każde to 00a6b04 jako źródło metody.

BLOKADY: brak.
NASTĘPNY KROK: Evaluator r2, FC.

DEPLOY/PUSH: NIE WYKONANO
