# UJ9-17 START R4 — zakresowy wyjątek K-52

**Decyzja orkiestrowa.** Na podstawie GRAF-API-015 §4 udzielam wąskiego wyjątku wyłącznie dla brakującego, historycznego zapisu wytworzenia dawcy tęczówek użytego w R2 i obecnego w obrazie R3. Dotyczy dawcy o SHA-256 `01d4957917d5fa11612689f14c8d79af2ebde83c0bf37f3688d30fe5eb264a4a`. Oryginalny model/narzędzie, literalny prompt, negatyw i parametry nie zostały odzyskane. Nie odtwarzam ich z pamięci ani nie przedstawiam jako znanych.

Podstawa wyjątku: niezależny Final Control GRAF-API-015 §4 dopuszcza zastąpienie tych niedostępnych danych notą orkiestratora zapisaną w commicie: [FC dla UJ9-17 R3](https://github.com/maciejsieracki/Zero/blob/a198866c077778ff49b05b9dc816704e9ab1ac8f/media/grafika_api/2026-12-10_weryfikacja_UJ9-17_R3/FC.md). Odczytany pakiet R3 wskazuje ten hash dawcy i zachowuje jego dokładne bajty.

Zakres wyjątku nie obejmuje ani nie uchyla pozostałych wymagań K-52. Dokładny zapis operatora dla deterministycznej poprawki R4, skrypt, wejścia, maski, natywny PNG, eksport HD, transformacja i SHA-256 pozostają wymagane. Nota dotyczy kandydata R4: native SHA-256 `530cd2f5a6ba6ec29e9e964381d6de583e6f02ca0f88a494fcaff293f27c42cc`; HD SHA-256 `7858145ebbfb00d3d255741698fcc186aff0c7a01c6a72b73475d4342ba4ada0`.

Ten commit dokumentuje wyłącznie wyjątek procesowy. Nie stanowi akceptacji obrazu ani zastępstwa za niezależny EVAL, Final Control, odbiór Wideo lub formalne przyjęcie UJ9-17 START R4.
