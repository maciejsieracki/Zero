# FC UJ11-27 kadr lokalny v1

**WERDYKT: Z ZASTRZEŻENIEM.** Kadr usuwa wadę, dla której zwrócono oryginał (przedramiona), i nie wprowadza nowych. Pudło A jest ukryte, nie naprawione.

**Sprawdzone**
- SHA-256 źródła (8a915d63...fe70) i wyniku (193e64cc...bdf6) zgodne z `.meta.json` i z EVAL. Rozmiar 2560x1440.
- Powtórzyłem wycięcie (x 120-1260, y 190-831, Lanczos, wyostrzenie 30%) niezależnie: wynik identyczny co do piksela. Źródło nietknięte, koszt 0 USD.
- Licznik: kadr lokalny to nie runda płatna; licznik rund zostaje bez zmian (runda 5.5 nieużyta), retuszy RL: 0. Oryginał flash_v1 kosztował 0,018 USD.
- „PWN" dotyczy celu (usunięcie grubych przedramion): spełniony. Obraz obejrzałem sam, także przy jasności x3: brak szwów i halo.

**Uwagi do EVAL**
- Pudło A to wymóg karty („ściana i brzeg pudła A") i element ujęcia: akcja 1,5-4,0 s przenosi ramkę do pudła. EVAL słusznie wymienia brak jako pierwszą wadę, ale „kosmetyka" jest zbyt łagodna: generator wideo musi dołożyć pudło spoza kadru, więc ryzyko dryfu pudła w UJ11-27 zostaje. Do kontroli klipu.
- Punkt o chłodniejszej ścianie nie potwierdza się: średni kolor ściany zbliżony do bazy BV1. Bez znaczenia.
- Dłonie: po pięć palców, naturalne; podwojony kontur kłębu i większa lewa dłoń to kosmetyka.

**Zalecenie dla meta**
Status w `.meta.json` można zmienić z „KANDYDAT" na „ZAAKCEPTOWANY Z ZASTRZEŻENIEM (FC)": jako start UJ11-27 (zastępuje oryginał, ZWROT zamknięty). Warunek zapisu: kontrola klipu pod kątem pudła A. Zmiany wykona orkiestrator, nie FC.
