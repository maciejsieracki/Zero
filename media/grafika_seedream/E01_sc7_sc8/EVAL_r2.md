# EVAL r2 — KLATKI-sc7-sc8-SEEDREAM-PRZYG (d020b15)

**Werdykt: PASS-WITH-NOTES.**

## FAIL z r1: zamknięte
1. **Klucz:** stała `AUTH = 'Bearer proxy-injected'`, bez `os.environ` i `ARK_API`.
2. **Układ współrzędnych:** dla 1672×941 wstęp promptu podaje „native 1672x941”. W UJ8-23 KONIEC, UJ8-24 i UJ9-02 punkty mają ten sam dopisek.

## Decyzje orkiestratora
- **Referencje:** SHA zgodne. M09 i UJ7-01_v5: odbiór FC.md w. 25, STATUS w. 70/126, DECYZJE w. 1643. Vera i Marek: FC_GRAF_sc7_D2_BRIEF w. 39, DECYZJE w. 1644. Marty i M10 nie ma.
- **Wyłączenia:** UJ8-14, UJ8-20, UJ8-12 i UJ9-17 są poza zestawem (DECYZJE w. 1646–1647). Zestaw 28 + 4 równa się 32.
- **Obrazy wejściowe:** najwięcej 9, łącznie 147. SHA wszystkich 28 obrazów wadliwych zgodne.
- **Negatywy:** bez instrukcji procesu. Punkt 3 STATUS stał się opisem artefaktów.
- **Rejestr** (podstawiony, `unshare -rn`): 6,99 + 0,075 daje kod 2.

## Sieć (`unshare -rn`)
- Dry-run dla 5.5 i dla Flash: 0 żądań, 0 błędów.
- Brak limitu, brak `--tylko`, brak `--fix-z F` albo model Flash dają kod 2, bez modułów sieci.
- Allowlista OK, sekretów i wieku liczbą brak. DIFF RAZEM = 0, polecenie (błąd) 0. GOAL dosłowny.

## Uwagi
- **N1.** `--fix-z F` przy braku sekcji F kończy się tracebackiem z kodem 1, nie 2. Dzieje się to przed siecią.
- **N2.** Ścieżka F daje `tekst_en = <<BRAK PRZEKLADU>>`, a kontrola wtedy odmawia. Po sekcji F potrzebny przekład i EVAL.
- **N3.** Identyfikator `dola-seedream-5-0-flash-260915` jest na docs.byteplus.com/en/docs/modelark/model-pricing (odczyt 2026-12-10) obok „$0.018” i „Free”. Endpoint niepotwierdzony; `potwierdzony=True` ustala orkiestrator. Dla 5.5: 2560×1440 = 3,69 MP mieści się w progu ≤ 2048²×1,05², więc cena 0,035 USD jest właściwa.
- **N4.** Przekłady sprawdziłem w całości (28 zleceń). Liczby i strony się zgadzają. Zmiany sensu:
  - UJ8-21: „Zalecenie … (w klipie z mową)” stało się twardym wymogiem.
  - UJ8-03: „bo Marek trzyma swoją w UJ8-05/06” stało się „Marek holds his own”. Model może dorysować kredę.
  - UJ8-27: pominięte „po korekcie pozy 4,8–5,0”.
  - UJ9-04: dopisane „logos”.
- **N5.** UJ9-07 i UJ9-10: pominięte „po D6” i „czekać na D6”. Skrypt nie blokuje UJ9-04…-07 i -10 do czasu D6.
- **N6.** „Flash: wejścia darmowe” ma przypis do EVAL RESEARCH-010 w. 11, a tego tam nie ma. Źródło to ECHO-257 (w. 1660) i cennik.
- **N7.** Trzy podejścia 5.5 kosztują 6,468 USD, czyli niemal cały limit 7 USD. Rachunek 28×0,035 + 147×0,008 = 2,156 USD jest spójny.
- **N8.** Zlecenia z Martą są bez jej referencji.
