# EVAL — GRAF-API-015: UJ9-17 START R3 (przebieg 3/5)

Evaluator niezależny. S = src9 @ 4113ac3, obiekt 7995666. Dowody: `/tmp/claude-0/s/401935945138/scratchpad/g015/`. Sekcje 1–5 zapisane przed lekturą EVAL_R3/FC_R3; `_produkcja.md`/`production.json` tylko do kompletności.

**WERDYKT: BLOCK + WAIT procesowy.** Przebieg 3/5 = FAIL, następny 4/5.

## 1. Tożsamość i technika

| Plik | Wymiar | SHA-256 | IEND |
|---|---|---|---|
| `E01_SC08_UJ9-17_start_v3.png` (HD) | 1920×1080 RGB | `60dfb9664a999ddcae1d308c067524bcd2980247c5f790fab94392dbaffcd93e` | ✔ |
| `_v3_native.png` | 1672×941 RGB | `4c3dbda8737c6d305a7413a3e3c19f8ee62ab2a882f903e2ab063d4df2841509` | ✔ |
| `_v3_mask.png` | 1672×941 L 0/255 | `c23f00fb…f43fd6` | ✔ |
| baza UJ9-15 v2 native | 1672×941 | `b50929eb…a80274` ✔ | ✔ |

- `sha256sum -c SHA256SUMS.txt`: 11/11 OK.
- HD = natywny Lanczos, maks. różnica 0. Skala ×1,148 / ×1,148, czyli ≤ ×1,5 (581464d). Test „×1,5 i powrót” daje 0,661. K-49 T.
- Diff R3 vs baza: 1632 px zmienionych, **0 poza maską**. Maska ma 2 składowe (L x 1008–1040, y 408–435; P x 1111–1168, y 403–428) i obejmuje w całości prostokąty FIX (L 60/60, P 44/44 px). V-04 T.
- R3 vs v2 zmienia tylko 15 px: L y 433, x 1019–1026; P y 426, x 1126–1132.

## 2. FIX GRAF-API-012 §6: oczy (×4–×8)

- **Lewe oko: T.** Ciemna wcinka zniknęła. Wiersz y 433 (x 1019–1026) ma teraz L 98–112, wcześniej 31–67. Linia dolnej powieki jest ciągła i przechodzi w linię za maską (L 90–121). Wycinki: `Leye_nat_15_v2_v3_x8.png`, `Leye_hd_15_v2_v3_x8.png`.
- **Prawe oko: F (V-03/V-62, B-234/B-190).** Ciemna wcinka x 1126–1132 zniknęła. W obszarze FIX zostały jednak nieprzemalowane piksele starej tęczówki:
  - natywny x 1134, y 425: L 128, to dawny obrys tęczówki (bajtowo jak w bazie);
  - natywny x 1133–1134, y 426: L 153/176 przy linii powieki 124–134;
  - natywny x 1135–1136, y 425: L 196/192, jasny róg starej twardówki.
  - W HD odpowiada to x 1301–1304, y 488–489. Linia powieki ma jasną przerwę (L 150–174 przy linii 124–131), a obok niej ciemną kropkę 131 przy jasnym 200. Skok wynosi +40 poziomów, a próg B-190 to 20.
  - Nad przerwą biegnie pionowa granica tonu twardówki, HD x≈1304–1305, y 485–487, +11…+20. To krawędź maski v2.
  - Widoczne przy ×4 (`eyes_hd_v3_x4.png`) i ×8 (`Reye_*_x8.png`); B-242 wyklucza CLEAR.
- Wzrok: tęczówki w lewej części szpar pod górną powieką, czyli w lewo i lekko w górę, zgodnie z blokiem 45 i kartą. Oczy symetryczne. V-20 T.

## 3. Checklista A–K (poza maską kadr bajtowo = UJ9-15 v2)

- **F:** V-03 i K-43/V-62 (pkt 2).
- **WAIT:** K-52 (pkt 4).
- **n/d:** V-16 i V-22 (brak dłoni), V-29–34 (brak drzwi), V-54, K-54.
- **T:** wszystkie pozostałe punkty. Dowody dla wybranych:
  - V-09: jedna osoba.
  - V-11–14: Marta zgodna z `MARTA_38_glowny` i `_3_4_lewo` (brązowe oczy, niski kok, grafitowa kurtka ze stójką, wiek ~38).
  - V-17/K-51: usta zamknięte (`mouth_x4.png`).
  - V-21: Marta w prawej połowie kadru.
  - V-23/44: jeden telefon biurkowy, bez znaków na klawiszach i wyświetlaczu (`phone_x3.png`).
  - V-42: operatorzy siedzą.
  - V-49/K-53: kadr = UJ9-15.
  - K-44: SHA bazy, dawcy, maski i wyniku.
  - K-55: lokalna edycja na bazie UJ9-15 v2, zgodnie z FIX §6.

## 4. Paczka (695da97, K-52)

Jest: natywny, maska z SHA, skala, parametry i wywołanie (`operator_r3.py`), narzędzie (Pillow 13.0.0, NumPy 2.3.5), dawca `01d49579…`, skrypt kompozycji. **Brak promptu i negatywu dawcy tęczówek v2**, którego piksele są w masce wyniku; FIX §6 tego wymagał. Wynik: WAIT procesowy.

## 5. FIX (tylko UJ9-17, 3/5 → 4/5)

```text
FIX UJ9-17 START v3 → v4 (4/5): local edit on E01_SC08_UJ9-15_start_v2_native.png (b50929eb…) using the v3 native as start; change ONLY the right eye (frame-right) lower-lid junction:
native x 1130–1138, y 420–427 (HD x 1298–1307, y 482–490): repaint the leftover old-iris corner (x1134 y425; x1133–1134 y426; x1135–1136 y425) so the lower-lid line is continuous at L≈124–134 and the sclera above has no vertical tone step (≤10 levels).
Do NOT touch: left eye, irises, upper lids, lashes, brows, mouth, everything outside this box; 0 px changed outside the mask; same grid, one Lanczos export 1672×941→1920×1080.
Deliver: native, mask + SHA, script, scale, v2 iris-donor prompt+negative verbatim.
```

Licznik: 3/5 FAIL. Następny krok: Operator (Obrona) `/root/uj916`.

## 6. Po werdykcie: raporty wykonawcy

- EVAL_R3 i FC_R3: PASS na samych liczbach (0 px poza maską, eksport), bez wycinka oczu, wbrew B-234. Resztki rogu tęczówki nie zauważono.
- FC_R3 notuje brak promptu dawcy, a daje PASS, wbrew K-52.
- Werdykt bez zmian.
