# EVAL PORZADKI-sc7-sc8-05, runda 6

Data: 2026-12-10. Evaluator: niezależny (adwokat diabła). Ocenia commity Operatora 2ff2784 + 30e065c na tle FC r5 (58d25c0, odrzucenie tylko przez UJ8-10) i noty przed r6 (ef4093d).

## Werdykt: PASS-WITH-NOTES

Wszystkie kryteria r6 są spełnione. Jest jedno pilne zdarzenie zewnętrzne (GRAF-API-014, opisane w punkcie N1). Nie obciąża ono r6, ale wymaga od razu kolejnego kroku.

## Sprawdzenia (własne skrypty, po `git fetch origin`, 3 gałęzie origin)

| # | Kryterium | Wynik |
|---|---|---|
| 1 | 4 miejsca UJ8-10: §0 w.42, §1 w.3, Dispatch (1), §2 | OK. Każde mówi „delivered (16bddfd/c04f983), under verification; do not re-export or overwrite”. Żadne nie mówi ACCEPTED o eksporcie. „ACCEPTED (a)” w §1 w.3 dotyczy kadru P01, nie eksportu. |
| 2 | 0 istniejących plików jako nowe wyjście (whitelist, §0, §1, §2, Dispatch, wszystkie (h)) | OK: 0. Skrypt pomija ślady i bloki kodu i sprawdza nazwy na wszystkich gałęziach origin. Wolne nowe wyjścia: UJ8-01 v4, 04 v3, 11 v3, 12 v4, 23 START v3, 23 KONIEC v2, 24 v2, 29 v2, UJ9-02 v3, UJ9-16 v2. Każda wzmianka o istniejącym pliku stoi w kontekście delivered / never overwrite / FAIL / accepted / not attached. |
| 3 | Bloki kodu nietknięte w r6 | OK: 20/20 identycznych (6d6888f wobec HEAD). |
| 4 | Ślady „było → jest” | OK: pełne, 4/4, poza blokami kodu, a przy tabelach pod tabelą. |
| 5 | Regresje r1–r5 | Brak. Diff paczki w r6 zmienia tylko 10 linii treści. Współrzędne natywne z r5 (blat 759–1485/531–610, styk 1363–1402/582–592, ściana 1254–1358/423–444, szew 1256) są bez zmian. |
| 6 | Macierz zależności | OK: DIFF RAZEM = 0. |
| 7 | Skan zestawu | OK: polecenie (błąd) 0. |
| 8 | Raport r6 | OK: 372 słowa bez znaczników (`wc -w` daje 393), czyli ≤400. GOAL zacytowany dosłownie. |

## Uwagi

### N1 (pilna, zewnętrzna): GRAF-API-014 BLOCK dla eksportu UJ8-10

- Kolejność zdarzeń: commit Operatora 2ff2784 o 15:51:03Z, potem EVAL 62af514 o 15:51:33Z, FC 0517f44 o 15:52:14Z i wpisy w kanale 386c1a6 / e85ce8c o 15:52:35–46Z.
- Wynik GRAF-API-014: plik `eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png` jest obcięty. Sprawdziłem lokalnie: 786 455 B, SHA-256 03f55740…8423, brak IEND. Wersja 16bddfd też była uszkodzona. Wymagany jest ponowny push; oczekiwany SHA to eed8e95e…b474 (1 896 866 B).
- Paczka w 4 miejscach nadal mówi „under verification; do not re-export or overwrite”. Weryfikacja się już skończyła wynikiem BLOCK, więc ten zakaz jest nieaktualny i przeczy poprawce FC.
- Ocena: fakt pojawił się po commicie r6 i poza zakresem noty („Nic więcej”), tak samo jak w moim rozstrzygnięciu w r5. Nie jest to więc zarzut wobec artefaktu r6.
- Kanał wykonawcy jest już poprawiony: OD_ORKIESTRATORA w.9 i KOMUNIKACJA w.10 mówią o obciętym pliku i ponownym pushu. Wpis z 5d12a3a „Nie eksportuj go ponownie” został jednak pod nim jako starszy wpis.
- Wymagane od razu: nota orkiestratora, że wpis kanału ma pierwszeństwo przed paczką. Następnie, w kolejnej rundzie albo w zmianie statusu, trzeba zmienić te 4 miejsca na „BLOCK (truncated), re-push required; exported file must match SHA eed8e95e…”.

### N2: §3.1, linia Dependency (w.295)

Linia mówi, że blok 18 „must attach `E01_SC07_UJ8-01_start_v3.png` once it is accepted”. Wersja v3 ma FAIL, więc powinno być „v4 or later”, zgodnie z §0.6. Błąd istniał wcześniej i przeoczyłem go w r3–r5. Warunek nigdy nie zostanie spełniony, więc nie blokuje.

### N3: §4

Tekst nadal podaje UJ8-25 jako „output `E01_SC07_UJ8-25_start_v2.png`, pass 2 of 5”, a UJ8-25 jest już przyjęty. To nieaktualna wzmianka, nie nowe wyjście.

### N4: plik sprawdzenia Operatora

`RAPORT_PORZADKI_sc7_sc8_05_r6_sprawdzenie.txt` ma poprawny wynik końcowy (bad 0). Jego klasyfikator kontekstu oznacza jednak część wolnych nowych wyjść jako „not new”, np. (h) w.388, 469, 559, 705 i §1 w.189. Uwaga kosmetyczna.

## Rekomendacja

PASS-WITH-NOTES dla r6. N1 przekazać orkiestratorowi jako pilny kolejny krok, bez otwierania r7 tylko w tej sprawie, chyba że orkiestrator zdecyduje inaczej. N2 i N3 dołączyć do najbliższej rundy porządków.
