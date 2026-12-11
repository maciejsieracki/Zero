# SC8 kosztorys wideo

Stan 2026-12-11. Nic nie wygenerowano, tego zadania nie obciąża żadna kwota. Stawka: Seedance 2.5 Flash 480p, **0,0675 USD za sekundę** (`KARTY_UJEC_scena6.md` sek. 6, `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`). Liczymy czas generowania klipów (4-30 s na klip), nie czas na ekranie. Dźwięk 0 USD: miks v3 i wszystkie 8 nagrań są gotowe. Obrazy sc. 8 do tej pory: 2,053 USD (34 wywołania, `KOSZT_SC8.md`).

| Wariant | Opis | Sekundy | 1 przebieg | z rezerwą |
|---|---|---|---|---|
| A | cała scena jako wideo, 16 klipów, Flash 480p | 98 | **6,62 USD** (6,615) | +20-30 %: 7,94-8,60; do 3 podejść na ujęcia ryzykowne: ok. 10,67 |
| B | to samo w pełnej jakości 720p, 0,2311 USD/s (osobna zgoda) | 98 | 22,65 USD | +25 %: 28,3 |
| C | wideo tylko dla 5 ujęć ryzykownych (UJ9-03, 07, 08, 13, 14), reszta stopklatki z dźwiękiem | 30 | **2,03 USD** (2,025) | 3 podejścia: 6,08 |

Sposób liczenia A: 98 s × 0,0675 = 6,615. Sprawdzenie wg tokenów (98 s × 854 × 480 × 24 / 1024 × 7,00 USD za milion) daje 6,59 USD, różnica 0,4 %; przyjmujemy wyższą liczbę.

Sceny 7 i 8 razem w wariancie A: 270 s = **18,23 USD** (172 s + 98 s).

Zasady: generowanie tylko na wyraźne polecenie właściciela z kwotą; `--generuj` wymaga jawnych ID i `--limit-usd`, przekroczenie limitu to odmowa przed siecią. Limit dotyczy jednego wywołania, nie sumy. Każdy płatny klip wpisujemy do rejestru wydatków. Limit 3 rund na ujęcie.

Do optymalizacji: UJ9-16 to wstawka 1 s z klipu 4 s (minimum generatora), UJ9-09 używa 2,4 s ze 4 s; nie da się ich skrócić.
