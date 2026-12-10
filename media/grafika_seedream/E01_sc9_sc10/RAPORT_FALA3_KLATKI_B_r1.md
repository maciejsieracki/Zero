# RAPORT_FALA3_KLATKI_B_r1

**STATUS:** DONE_WITH_CONCERNS (15 klatek wygenerowanych, 7 kandydatów, 8 odrzuconych; koszt w limicie; odstępstwo od kolumny „Tryb": 5.5 zamiast Flash)

**TEMAT:** SEEDREAM-sc9-sc10-FALA3-KLATKI-B, runda 1

**GOAL:** wygenerować klatki sc. 10 o spełnionych zależnościach, bez B1, B2, K2, BV1–BV4, FA, UJ11-06 i klatek z kolejki grafika. Wynik: 15 klatek (UJ11-08b KONIEC, UJ11-11…24); klatki sc. 9 zależą od B1/B2 (odrzucone), UJ11-08a od K2.

**ZMIANY**

| Plik | Zmiana |
|---|---|
| `media/grafika_seedream/E01_sc9_sc10/fala3_klatki_b.py` | nowy skrypt, `Bearer proxy-injected`, dry-run domyślnie, limit 1,20 USD |
| `media/grafika_seedream/E01_sc9_sc10/E01_SC10_UJ11-*_v1.png` (15) | nowe obrazy, nic nie nadpisano |
| `media/grafika_seedream/E01_sc9_sc10/OCENA_FALA3_KLATKI_B_r1.md` | ocena każdej klatki po obejrzeniu (Read) |
| `media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json` | 15 wpisów |
| `media/grafika_seedream/E01_sc9_sc10/log_wywolan.jsonl` | 15 wpisów |
| `docs/produkcja/grafika/INWENTARZ_sc9_sc10.md` | stany 15 klatek, liczby, akapit fali 3B |

Kandydaci: UJ11-08b KONIEC, -11 (zastrz.), -16, -18, -20, -22 (zastrz.), -24. Odrzucone: -12, -13, -14, -15, -17, -19, -21, -23 (dublowanie postaci, zbliżenia jako plan szeroki, drugi garnek, czwarte krzesło).

**TESTY:** dry-run i liczenie słów przed wywołaniem: prompty 512–638 słów (limit 650), negatyw w pełnym brzmieniu; SHA-256 plików zgodne z rejestrem i logiem; koszt rundy 1,037 USD z 1,20, razem 4,979 USD z 7; `macierz_zaleznosci.py check` DIFF RAZEM = 0; `skan_zestawu.py` błąd 0.

**BLOKADY:** odstępstwo od inwentarza (Flash) uzasadnione wnioskiem z fali 2A i kwotą limitu; do potwierdzenia przez Evaluatora. Zbliżenia nie działają z pełną bazą jako referencją. UJ11-08a czeka na decyzję K2 (Q105).

**NASTĘPNY KROK:** osobny Evaluator (≤ 250 słów) na każdego kandydata, potem Final Control na partię. Poprawki odrzuconych tylko po EVAL, z wycinkiem K1/K3 jako referencją kadru (0 USD lokalnie).

**DEPLOY/PUSH:** NIE WYKONANO (deploy); push gałęzi roboczej po commicie, bez force.
