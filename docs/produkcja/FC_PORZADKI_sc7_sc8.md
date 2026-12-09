# FC — PORZADKI-sc7-sc8-kosmetyka

Final Control. Commity `7286586` (r1), `b47ff8a` (r2), ocena `30295d4`. Runda 2/3. **WERDYKT: ODRZUCONA**

| # | Punkt | Wynik |
|---|---|---|
| 1 | GOAL i ID | Te same w r1, r2 i ocenie (PORZADKI-sc7-sc8, ECHO-224/225). |
| 2 | Rozszerzenie allowlisty r2 | `OPIS` w skrypcie: mieści się w GOAL, bo bez tej zmiany przebudowa przywróciłaby „B3” w INDEKS. Sek. 6 OKNA_UST: mieści się warunkowo, jako źródło liczb z nawiasów karty. To nie jest poszerzanie w biegu, ale r2 wprowadziło tam nową niespójność (pkt 4). |
| 3 | Dowody Evaluatora | Sprawdziłem sam. Z `os_v6.json` wychodzi: UJ8-20 kartka 2,38–3,08; UJ8-23 kartki 3,46–4,26, krzesło 3,90–**5,26**. „B3” w INDEKS, w skrypcie, w liście ZIP i w INDEKS wewnątrz ZIP: 0 trafień. |
| 4 | Kosmetyka a sprzeczności | **Krzesło:** karta UJ8-23 w nawiasie podaje 3,90–5,30. Oś daje 5,26, a sek. 6 nazywa 5,30 wartością błędną. Ta sprzeczność mieści się wprost w GOAL, więc nie jest kosmetyką. **Sek. 6:** w kolumnie „sygnał” wpisano liczby z osi JSON. Wiersz UJ8-17 trzyma się konwencji „sygnał (JSON …)”, więc metody są pomieszane. **`UJ7-02` w OPIS:** wpis martwy, nie trafia do ZIP. Nieszkodliwy. |
| 5 | Zakres i sekrety | Pliki w commitach mieszczą się w allowliście. Sekretów i identyfikatorów modeli poza stopką: 0. |
| 6 | Rundy | 2/3. Zostaje jedna. |

## Zakres r3 (ostatnia)
1. Karta UJ8-23: krzesło 3,90–5,30 → **3,90–5,26**, ze śladem „było → jest”.
2. Sek. 6, wiersze UJ8-20/23: wpisać wartość z sygnału i w nawiasie wartość z JSON, jak w UJ8-17. Albo jawnie oznaczyć, że wiersz podaje oś.
3. Opcjonalnie: usunąć martwy wpis `UJ7-02_start_v6.jpg` z `OPIS`.

**Najsłabsze ogniwo:** Evaluator uznał 5,30 za tolerancję ±0,05 s. Repo samo jednak oznacza tę wartość jako błędną.
