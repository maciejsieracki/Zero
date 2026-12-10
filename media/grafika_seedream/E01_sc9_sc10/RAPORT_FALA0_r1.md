# RAPORT_FALA0_r1

STATUS: DONE-WITH-NOTES (4 obrazy wygenerowane; K1 i K2 odrzucone, K3 i UJ11-25 kandydaci)

TEMAT: SEEDREAM-sc9-sc10-FALA0, runda 1.

GOAL: (1) zaktualizować INWENTARZ i BRIEF sc. 9–10 o ECHO-272…274; (2) wykonać falę 0: K1, K2, K3 (Seedream 5.5) i UJ11-25 (Flash), po jednym wariancie, limit 0,60 USD.

ZMIANY:
- INWENTARZ i BRIEF: pytania Q47–Q69 zamknięte (A), referencje przyjęte (ECHO-273). Bilans klatek: GOTOWA 44, KANDYDAT 1, WSTRZYMANA 22 (20 gabinet BV, 2 FA). Bilans baz: GOTOWE 7, KANDYDAT 1 (K3), WSTRZYMANE 5 (FA, BV1–BV4). Suma 67 + 13 zachowana, fale przeliczone.
- Skrypt `fala0.py` (dry-run: referencje, długość promptu, koszt). `zero_gen obraz` nie przyjmuje obrazów zewnętrznych, więc wywołanie jak w zlecenia_seedream_G.py.
- Wywołania (jedna próba każde, rejestr zgodny z logiem):
  1. K1, 5.5, 2 referencje: 0,051 USD
  2. K2, 5.5, 3 referencje: 0,059 USD
  3. K3, 5.5, 3 referencje: 0,059 USD
  4. UJ11-25, Flash, 1 referencja: 0,018 USD
  Razem 0,187 USD; rejestr 1,199 z 7 USD.
- Oceny w `OCENA_FALA0_r1.md`: K1 odrzucona (krzesełko dziecięce), K2 odrzucona (kamera nie KC, krzesełko), K3 kandydat z uwagami, UJ11-25 kandydat.

TESTY: dry-run przed płatnym wywołaniem; prompty 642, 597, 643, 298 słów (limit 650); macierz DIFF RAZEM = 0; skan błąd = 0; sumy stanów 44 + 22 + 1 = 67.

BLOKADY: prompty K1 i K2 nie mieściły się z blokiem negatywnym z briefu (limit 650 słów), a jego brak dopuścił krzesełko; to błąd Operatora. Nowe warianty K1 i K2 (ok. 0,11 USD) wymagają zgody, bo zlecenie dopuszcza jeden wariant. Klatki K1-zależne czekają na nową K1.

NASTĘPNY KROK: zgoda na K1 v2 i K2 v2 (z negatywem, krótszym opisem załączników); Evaluator i FC dla K3 i UJ11-25.

DEPLOY/PUSH: NIE WYKONANO
