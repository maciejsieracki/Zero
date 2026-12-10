# FC KOSMETYKA-G-sc7-sc8-ZBIORCZE r1

**WERDYKT: ACCEPTED** (runda 1 z 3; READY_FOR_DEPLOY nie wystawiam)

Punkt odniesienia: wytwór b36e2ee/a9d1d60 na 95b826c, osobny worktree, usunięty po pracy.

1. Zlecenie: autobot/zlecenia/KOSMETYKA-G-sc7-sc8-ZBIORCZE.md ma jeden commit (83b1f3d). GOAL (a)(b)(c) niezmieniony, bez edycji po starcie.
2. Wytwór: 10 plików, wszystkie z allowlisty. DECYZJE.md nie ruszona, l. 1643 zgłoszona orkiestratorowi.
3. Własny test: 20 losowych cytatów JSON (60 możliwych) wskazuje wiersz STATUS z właściwą treścią, 0 błędów. test_zlecenia_G.sh uruchomiony w kopii pod unshare: WSZYSTKIE OK, sha256 REJESTR_WYDATKOW przed i po taki sam (c949bad5…). macierz: DIFF RAZEM = 0. skan_zestawu: błąd 0. Płatnych wywołań brak.
4. EVAL oparty na artefaktach (125 cytatów, hasze wierszy bramki, rejestr). Ustalenia potwierdzam.
5. N1–N4 kosmetyczne: N1 to komentarz w kodzie, N2 słabe kotwice, N3 strażnik testu, N4 (653/670 słów, limit 650) to decyzja o limicie, odrębna od zlecenia. Żadna nie dotyka GOAL, dowodu ani granic. Nadają się na osobne tematy; N1 jest do poprawy przy okazji.

**Najsłabszy punkt:** test spójności cytatów nie wychwycił N1. Dla w. 93 oczekuje „wzorcu B”, a komentarz mówi „B i A”, więc kotwica jest zbyt wąska. Kontrola jest tak mocna, jak fragment tekstu w teście. Wada nie psuje generacji, ale ten sam błąd mógłby wrócić.
