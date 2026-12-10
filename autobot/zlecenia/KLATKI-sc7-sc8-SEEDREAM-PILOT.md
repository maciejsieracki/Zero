# Zlecenie: KLATKI-sc7-sc8-SEEDREAM-PILOT

- **Wyzwalacz:** polecenie właściciela z 2026-12-10: „Zrób na razie trzy poprawki tego co w GPT było zrobione … musisz to ocenić przez Autobota. Działaj.” Zgoda na koszt: ECHO-254 (limit 7 USD). Decyzja pilota: DECYZJE 4257ca6. Odblokowanie zależności: FC d33e9b8 (PRZYJĘTA Z ZASTRZEŻENIEM, pilot może ruszyć).
- **GOAL:** wygenerować 6 obrazów pilota (UJ8-02, UJ8-16, UJ9-01 × Seedream 5.5 i 5.0 Flash) przyjętym skryptem, z SHA i wpisami w rejestrze wydatków, bez zmian w kodzie.
- **Komendy:** w `media/grafika_seedream/E01_sc7_sc8/`, `--generuj --pilot --limit-usd 1 --tylko UJ8-02_START,UJ8-16_START,UJ9-01_START`, osobno dla `--model 5.5` i `--model 5.0-flash`.
- **Allowlista:** `media/grafika_seedream/E01_sc7_sc8/wyniki/pilot/` (6 plików PNG), `REJESTR_WYDATKOW_SEEDREAM.json`, `RAPORT_PILOT.md`.
- **Reguła przeciw samooszukiwaniu:** zakaz ponawiania, zmiany kodu, promptów lub ID w celu „naprawienia” wyniku. Zakaz oceniania jakości obrazów (robią to osobni Evaluatorzy). Błąd API oznacza raport INFRA, a nie obejście.
- **Kryterium binarne:** istnieje 6 plików `<klatka>_<model>_v1.png`, ich SHA-256 zgadza się z rejestrem, a suma rejestru ≤ 1 USD dla pilota i ≤ 7 USD łącznie. PRAWDA/FAŁSZ.
- **Procedura naprawcza:** przy błędzie partia się przerywa (kod 5). Operator raportuje INFRA z treścią błędu bez sekretów. Orkiestrator decyduje, a o każdy nowy koszt pyta.
- **Dalej:** każdy obraz trafia do osobnego Evaluatora, który porównuje go z FIX ze STATUS, z referencjami i z wersją GPT. Potem FC, potem właściciel.
