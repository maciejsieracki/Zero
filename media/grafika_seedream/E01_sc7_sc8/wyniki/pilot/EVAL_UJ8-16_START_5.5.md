# EVAL — UJ8-16 START, Seedream 5.5 v1

**STATUS:** FAIL
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-PILOT
**GOAL:** sprawdzić, czy `UJ8-16_START_5.5_v1.png` (2560×1440) spełnia FIX ze STATUS_WERYFIKACJI_2026-12-10.md:144 i nie psuje reszty względem GPT (`paczka_02_16_do_weryfikacji/E01_SC07_UJ8-16_start.png`).
**Metoda:** podgląd całości, wycinki ×2–×8 (PIL, skala HD = natywne ×3/4), profil jasności linii ust, średnia różnica |Δ| względem GPT po strefach. Wycinki zostały w scratchpadzie, nie w repo.

## Ocena FIX
| Punkt | Wynik | Dowód |
|---|---|---|
| Krzesła ok. 1,5 m od tablicy | **NIESPEŁNIONY** | Puste krzesło Marka (HD x≈150–330, y≈640–1040) stoi bez zmian przy listwie tablicy. Odstęp nóg od ściany to ok. 20 px, czyli ok. 0,1–0,3 m (|Δ| względem GPT tylko 12). Przesunięto jedynie krzesło Very, w głąb i w prawo. Krzesła stoją teraz ok. 1 m od siebie zamiast ok. 0,5 m (brief, blok 15). |
| Vera w płaskich butach | **SPEŁNIONY** | Czarne baleriny z zaokrąglonym noskiem i obcasem ok. 1 cm (wycinek ×4, HD x 580–800, y 820–960). |
| Usta Marka ok. 40 px | **NIESPEŁNIONY** | Linia ust w HD x≈1359–1385, y≈321, czyli **≈26–27 px** (w GPT ≈27–30 px). Prawy kącik dochodzi do konturu żuchwy. Usta są zamknięte, co jest zgodne z START. |

## Wady poza FIX
- **Regresja:** brief żąda, żeby Vera była „softly out of focus”, a tutaj jest ostra (w GPT była rozmyta). Zmienia to hierarchię planów.
- Vera siedzi dalej od tablicy, ale para krzeseł nie stoi już obok siebie. Ciągłość z UJ8-14 i UJ8-18 („krzesła obok siebie, ok. 1,5 m od tablicy”) jest zerwana.
- Bez zmian względem GPT, więc jako ryzyko oceniam neutralnie: linie pseudotekstu na wierzchniej kartce (nieczytelne) i trzy otwory w tle (dwa okna i drzwi), co jest zgodne z K2.

## Artefakty
Ręce Marka mają po 5 palców i poprawny chwyt stosu. Oczy w porządku. Nie widać napisów, logo, znaku wodnego (sprawdzone 4 narożniki), halo ani pasa starego tła po dawnej pozycji Very. Są dokładnie 2 osoby. Kreda: jedna biała i jedna żółta.

## Tożsamość, styl, kompozycja
Marek ma tę samą twarz, fryzurę i koszulę (|Δ| w strefie 6,3). Vera ma blond włosy spięte z tyłu, granatową bluzkę i grafitowe spodnie, czyli zgodnie z P2. Sala, tablica, okna, drzwi z klamką po prawej, stolik z lampką i blat zostały zachowane. Styl anime jest spójny, kadr 16:9.

## Porównanie z GPT
**Porównywalny, marginalnie gorszy.** Zyskaliśmy płaskie buty. Główny błąd, czyli krzesło przy tablicy, został. Usta nie urosły, nawet się zwęziły. Doszła regresja w postaci ostrej Very i rozsuniętych krzeseł. Model zmienił tylko lokalny fragment wokół Very, a reszta jest prawie identyczna z GPT.

## Werdykt
**FAIL.** Do poprawki: (1) puste krzesło ok. 1,5 m od tablicy, obok krzesła Very (ok. 0,5 m); (2) usta Marka ≥ ok. 40 px HD przy zamkniętych wargach; (3) Vera z powrotem nieostra.
