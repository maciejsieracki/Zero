# EVAL KOSMETYKA-G-sc7-sc8-ZBIORCZE r1 (b36e2ee)

**WERDYKT: PASS-WITH-NOTES**

1. Allowlista: 10 plików, wszystkie ze zlecenia. W 5 plikach tekstowych i kodzie różnice to wyłącznie cyfry (0 zmian nienumerycznych). ZLECENIA_sc7_sc8.json po normalizacji numerów jest identyczny z poprzednikiem, więc promptów nie ruszono. Wiersze 22/25/28/31/34 bramka_klatek.py mają ten sam skrót md5. Zmieniono tylko l. 43 (370 na 372).
2. Cytaty: sprawdziłem 125 (95 w JSON, 30 w innych plikach), każdy wobec treści i nagłówka sekcji wiersza STATUS. Niedopasowań 0, poza notą N1.
3. test_zlecenia_G.sh, 2 przebiegi: 62 OK, WSZYSTKIE OK. sha256 REJESTR_WYDATKOW przed i po jest identyczny (9ea0d65e…). Kopia testu poza repo daje ODMOWA, rc=2.
4. macierz: DIFF RAZEM = 0. skan_zestawu: błąd 0.

## Noty
- N1. zlecenia_seedream_sc7_sc8.py:101 „B i A jak w STATUS w. 93”: w. 93 zawiera tylko wzorzec B. Właściwe są w. 326-327 (UJ8-27 i UJ8-29: „AGA_B i AGA_A”). „A–D” to w. 24. Sam komentarz.
- N2. PROMPTY_PILOT_G.md:10 i README:64 wskazują M09 na w. 300 (lista przyjętych, ogólna) i w. 133 (wzmianka „+ M09”). Kotwica słaba, ale wcześniej była taka sama.
- N3. Strażnik testu: gdy brak pliku rejestru, sha256 jest puste i test odmawia dopiero później. Domyślne T wskazuje scratchpad starej sesji.
- N4. UJ9-06/07 (653 i 670 słów, limit 650): odmowa w teście poprawnie utrwala decyzję A (DECYZJE.md:1751) i jest zabezpieczeniem, a nie błędem. Test zablokuje te klatki, aż ktoś zdecyduje inaczej. Osobny temat: SEEDREAM-G-UJ9-06-07-LIMIT. Skrócić o 3 i 20 słów bez usuwania poprawek z G albo podnieść limit dla klatek. Potem odwrócić asercję w teście.


