# EVAL ECHO-318 domknięcie (sc. 7, P2): PWN

Sprawdzone samodzielnie, przed protokołem.

- Kopie `_jezyk6` są bajtowo równe stanowi sprzed zmiany (HEAD~2). Diff zawiera tylko zamierzone zmiany: język, akcent, relacja, prompty Native Polish, usunięty wariant NO. Brak nowych faktów, dialogi nietknięte.
- Grep: w P2 (P2-015..017, G-VERA-P2, G-AGA-MALA) zero bieżących instrukcji NO. Wyjątek sc. 1 (szept) nietknięty.
- Parsery (inwentarz, spec TTS) dają identyczny wynik: 150 bloków, to samo pole tekstu. Testy zero_gen: 201 OK. Bez sieci.
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: kod 0.

Uwagi (nie blokują):
1. `e01_audiobook.pdf` jest nieodtworzony i sprzeczny z .md (P2 „po norwesku”, także P3/P4 sprzed ECHO-319). Lektor może wziąć PDF. Akcja: lokalna regeneracja `narzedzia/audiobook_md_do_pdf.py` (bezpłatna) albo oznaczenie PDF jako nieaktualnego. Nie jest to regeneracja płatna.
2. A04 RG-05 nie ma znacznika ZAMKNIĘTE, mimo że E01_elevenlabs_kwestie.txt pisze „zamknięte”.
3. G-VERA-P3: prompt nadal „Native Norwegian, speaking Polish” (zakres ECHO-319, nie sc. 7).

Werdykt: PWN. Zmiana poprawna i zakresowo czysta, ale PDF jest otwartym punktem.
