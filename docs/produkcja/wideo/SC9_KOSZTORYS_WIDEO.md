# SC9 kosztorys wideo (scena 9 filmu, Oslo, UJ13-01...12)

Cena: Flash 480p, 0,0675 USD za sekunde generacji (jak w SC7_KOSZTORYS_WIDEO, zrodlo `narzedzia/zero_gen/budget_guard.py`). Generowanie 61 s, na ekranie 57 s. Dzwiek zapisany osobno (`generate_audio=false`). Nic nie wydano: 0 USD.

| Wariant | Opis | 1 przebieg | +25% | 2 podejscia | 3 podejscia |
|---|---|---|---|---|---|
| A | Flash 480p, wszystkie 12 ujec (61 s) | 4,12 USD | 5,15 | 8,24 | 12,35 |
| C | wideo tylko dla 01, 03, 05, 06, 08, 09, 10, 12 (43 s); 02, 04, 07, 11 jako stopklatki (18 s oszczednosci) | 2,90 USD | 3,63 | 5,81 | 8,71 |
| C-min | wideo tylko dla ryzykownych 05, 06, 09, 10 (21 s) | 1,42 USD | 1,77 | 2,84 | 4,25 |

Liczenie: 61 x 0,0675 = 4,1175; 43 x 0,0675 = 2,9025; 21 x 0,0675 = 1,4175.

Dzwiek: dialog sc. 9 jest nagrany (57,000 s, cisza, 0 kwestii), koszt 0 USD. Muzyki dla sc. 9 w repo nie ma; jej wygenerowanie to ok. 0,15 USD za minute (cena API, orientacyjnie). Cena efektow dzwiekowych (foley, tlo Oslo) nie jest w repo; nie szacuje.

Obrazy sa juz oplacone (cala scena 9: 1,301 USD wg `KOSZT_SC9.md`; rejestr lacznie 13,507 USD). Wstawka T-7 (UJ10, 38 s, ok. 2,57 USD) jest osobnym wsadem i nie wchodzi do tych kwot.

Ryzyko: UJ13-05 (EVAL FAIL, przyjete ECHO-296) i UJ13-10 KONIEC (FC ZWROT, przyjete ECHO-290/296) moga wymagac powtorek; rezerwa 2-3 podejscia jest sensowna tylko dla nich. Rekomendacja: A z rezerwa do ok. 8 USD.
