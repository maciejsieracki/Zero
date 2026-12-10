# KARTY-sc9-A03: karta sc9 zgodna z ECHO-230

## Wyzwalacz
- Operator i Evaluator KARTY-sc9-sc10-SYNC-01 zgłosili sprzeczność, a FC 027dbaf ją potwierdził:
  - punkt A0.3, pkt 8 karty `KARTY_UJEC_scena8.md` (dzisiejsza sc9) nadal mówi „D-S9-1 … UJ13-07, UJ13-09 WSTRZYMANE”;
  - ECHO-230 (Q45 = B) rozstrzygnęło D-S9-1: zdjęcie w telefonie generujemy według karty, a jego wygląd właściciel akceptuje przed wideo.

## GOAL
Karta sc9 nie wstrzymuje już UJ13-07 i UJ13-09 z powodu D-S9-1. Zamiast tego podaje jedyny pozostały warunek: wygląd zdjęcia w telefonie (FA) zaakceptowany przez właściciela przed wideo (ECHO-230). Treść jest spójna we wszystkich miejscach karty.

## Allowlista
- `docs/produkcja/wideo/KARTY_UJEC_scena8.md`, wyłącznie wpisy o D-S9-1 i o statusie UJ13-07 i UJ13-09.
- `docs/produkcja/wideo/RAPORT_KARTY_sc9_A03_r*.md`.

## Kryterium końca (PRAWDA/FAŁSZ)
1. W karcie jest 0 wpisów, które wstrzymują UJ13-07 lub UJ13-09 z powodu D-S9-1 bez ECHO-230. Grep po „D-S9-1”, „UJ13-07”, „UJ13-09” pokazuje stan spójny.
2. Każdy wpis o tych ujęciach wymienia warunek akceptacji FA przed wideo (ECHO-230).
3. Każda zmiana ma ślad „było: …”.
4. Macierz DIFF 0, skan 0.

## Reguła przeciw samooszukiwaniu
- Nie usuwać warunku akceptacji FA.
- Nie zmieniać inscenizacji ani wyglądu.
- Nie zdejmować blokad z innych powodów (Q55, Q56, Q74, Q75).

## Procedura naprawcza
Poprawka tylko miejsc wskazanych przez Evaluatora, pod tym samym ID.
