# EVAL UJ8-12 START v5 lokalny (retusz 0 USD)

**Werdykt: PASS-WITH-NOTES. Zalecenie: przyjąć v5 zamiast v4.**

Kolejność lektury: karta UJ8-12, FC_FIX_UJ8-12_korekta, baza v3, v4 i v5 (całość 1:1, powiększenia 4-5x: kabel, kartki, styk, szew, lampa), diff v4 do v5, na końcu raport retuszu i EVAL v4.

**Kontrole twarde**
- SHA-256 wyniku, HD, maski, bazy v3, v4 i skryptu zgodne z meta.json. HD to dokładnie Lanczos z v5.
- Diff: 4843 px, bbox x 1014-1487, y 408-613, jak w meta; maska = diff.
- Zmiany: Vera x<762 0; tablica z półką 0; klosz i ramię 0; stos kartek 0. W prostokątach kabla (230 px) i podstawy (63 px) zmieniły się wyłącznie jasne piksele otoczki; ciemne i średnie pasma kabla (lum<118) 0 zmian.
- Nowych obiektów, tekstu, halo: brak.

**Odstępstwo operatora (1075 px poza maską v4, x 1134-1319): uzasadnione.** Smuga na styku leżała tam, gdzie v4 nie sięgał; tylko poszerzenie dało poprawkę. Baza v3 vs v4 poza maską v4: 0, więc to jedyny obszar rozszerzony.

**v5 vs v4**
- Styk ściana/blat: linia prosta, miękka, smuga zniknęła. Wyraźnie lepiej.
- Szew x≈1256: nieco gładszy; blady pionowy uskok przy y 440+ nadal ledwo widoczny (jak w v4).
- Kabel: pomarańczowa otoczka zredukowana, wnętrze pasm nadal pomarańczowe, postrzępione. Lepiej, nie idealnie.
- Dolne krawędzie kartek: bez zmian.
- Nigdzie gorzej niż v4.

**Uwagi (nie blokują)**
1. Pomarańczowe wnętrze i ząbkowanie kabla przy 4-5x.
2. Pomarańczowe kreski pod kartkami (x 895-960).
3. Dziedzictwo: postrzępiony lewy brzeg podstawy, ciemny pas blatu x 760-900, lampa ciemna vs jasna w UJ8-13.

Płatna generacja zbędna.
