# EVAL WIDEO-sc7-sc8-PRZYG-01 r2

Operator: a3d9a68 (raport). Zmiany kodu: 386c1a6. Nota zakresu: a0ecf59.

**WERDYKT: PASS-WITH-NOTES.**

## Zakres r2 (nota a0ecf59)
1. **UJ8-10 START:** TAK.
   - W `PRZYJETE` nie ma już wpisu UJ8-10.
   - Przebudowałem spec obu scen bez sieci (`unshare -n`). Wynik jest bajtowo identyczny z commitem (`git status` czysty).
   - Ścieżka eksportu UJ8-10 występuje w spec 0 razy.
   - UJ8-10 ma `first_frame` null, `gotowy_do_generacji` false i status OCZEKUJE z placeholderem.
   - Zgadza się to z GRAF-API-014 BLOCK (plik obcięty, STATUS w. 25 i 132).
2. **Przykład `--generuj`:** TAK.
   - README sc7 i docstring wskazują UJ8-22, a sc8 wskazuje UJ9-15. Żadne z nich nie jest zablokowane w karcie.
   - Wiersze „nie generować” w P2 (w. 197–222) dotyczą obrazu, nie wideo.
3. **T−9:** decyzja orkiestratora (lewy dolny róg, 0,5–4,5 s). Kod jest z nią zgodny.

## Klatki PRZYJĘTA a odbiór i SHA
Liczyłem `sha256` każdego pliku wskazanego w spec.

| Klatka | Odbiór | SHA |
|---|---|---|
| UJ8-22, -26, -30 | STATUS A, FC GRAF-API-012 CLEAR | `sha256sum -c`: 7/7 OK |
| UJ8-25 v2 | STATUS A, FC D2 | `18ef01cd…` = MANIFEST_UJ8-25 |
| UJ9-15 v2 | STATUS A, FC 012 CLEAR | `67fca974…` = MANIFEST_UJ9-15 |

## Brak regresji r1
Sprawdzone własnym skryptem z kart i osi, niezależnie od spec:
- ujęcia: 29/16;
- długość osi: 147,7917 / 88,8334 s, różnica 0 klatek;
- generowanie: 172/98 s;
- `--dry-run` sc7 i sc8 bez sieci: kod 0;
- bez `--generuj` brak żądań;
- macierz DIFF RAZEM = 0, skan „polecenie (błąd)” 0.

Raport r2 ma 332 słowa, GOAL jest dosłowny, test 1 („gotowe do generacji: 4 / 1”) jest zgodny z wynikiem.

## Uwagi
- **N1 (ślad commitów):** zmiany r2 w `zbuduj_spec_sc7.py`, spec, README i tabeli trafiły do 386c1a6.
  - Opis tego commitu to „Kanał grafiki: eksport UJ8-10 obcięty…” i zawiera też plik kanału grafiki.
  - a3d9a68 („r2: UJ8-10 START -> OCZEKUJE…”) zawiera tylko raport.
  - Treść mieści się w allowliście i zakresie: diff spec zmienia wyłącznie UJ8-10 START, `first_frame` i `gotowy_do_generacji`.
  - Ślad jest jednak mylący. W raporcie trzeba wskazać 386c1a6 jako commit zmian.
- **N2 (edycja tabeli r1):** dopuszczalna.
  - Wzorzec allowlisty `RAPORT_WIDEO_sc7_sc8_PRZYG_01*.md` ją obejmuje, a nota r2 wprost każe poprawić tabelę.
  - Nad tabelą jest ślad „było → jest”.
  - Lepiej jednak tworzyć osobną `_r2_tabela.md`, żeby r1 zostało dowodem oceny r1.
- **N3:** UJ8-25 ma `gotowy_do_generacji = true`, a karta P2 w. 41 każe czekać na decyzję właściciela (UJ8-25…27). Bramka `--generuj` tego nie egzekwuje. Pomaga zmiana przykładu, ale lepiej dodać blokadę do tematu WIDEO-SHA-KLATEK.
- **N4:** ponowne przyjęcie UJ8-10 będzie możliwe dopiero po ponownym pushu, SHA `eed8e95e…` po odczycie z Git i odbiorze w STATUS.
