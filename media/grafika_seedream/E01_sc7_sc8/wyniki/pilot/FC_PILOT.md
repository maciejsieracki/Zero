# FC — KLATKI-sc7-sc8-SEEDREAM-PILOT

**STATUS:** FAIL 6/6 POTWIERDZONY, bez korekt.
**GOAL i ID:** zgodne ze zleceniem bfd9ff1.

## Kontrola formalna
SHA-256 zgodne z rejestrem 6/6. Suma 0.271 USD (≤ 1 USD). Pliki < 6 MB. Brak sekretów i identyfikatorów modeli asystenta. Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0.

## Piksele (wycinki własne)
- **UJ8-02 5.5:** drzwi i blat na ścianie stykającej się z tablicą, kamera frontalna. Vera za Markiem, kreda przy jego barku.
- **UJ8-02 Flash:** brak Marka, pisze Vera, tablica przerysowana z pseudopismem.
- **UJ8-16:** puste krzesło w obu wersjach przy listwie tablicy. 5.5: baleriny, usta ≈26 px. Flash: obcas jak w GPT, usta ≈30 px, rozchylone.
- **UJ9-01:** w obu poza Marty jak w GPT, długopis w lewej ręce. Smuga i kabel naprawione. 5.5: słuchawki i smartfon, ale operator po prawej stracił długopis. Flash: tylko słuchawki. Myszy brak.

## Sprzeczności
- Ostrość Very (UJ8-16): brief, blok 15, mówi „softly out of focus”. Rację ma Evaluator 5.5 (regresja).
- Tablica (UJ8-02): sprzeczności brak. 5.5 zachował stan A, Flash go przerysował.

## Tabela
| Klatka | Model | FIX | Werdykt |
|---|---|---|---|
| UJ8-02 | 5.5 | 0/2 | FAIL |
| UJ8-02 | Flash | 0/2 (1 częściowo) | FAIL |
| UJ8-16 | 5.5 | 1/3 | FAIL |
| UJ8-16 | Flash | 0/3 | FAIL |
| UJ9-01 | 5.5 | 1/3 (+1 częściowo) | FAIL |
| UJ9-01 | Flash | 1/3 (+1 częściowo) | FAIL |

PASS-WITH-NOTES nie przysługuje żadnemu obrazowi, bo w każdym główny punkt FIX jest niespełniony.

## Wzorzec błędu
Model kopiuje obraz 1. Zmiany pozy, geometrii, kamery i mebli wykonał 1 raz na 8, a jedyny przypadek to Flash UJ8-02, kosztem usunięcia Marka. Lokalne atrybuty (buty, kabel, smuga, słuchawki, smartfon) wyszły 6 razy na 10. Wymiarów liczbowych model nie realizuje. Całość kadru jest przerysowana, co daje regresje poza FIX. Model 5.5 jest lepszy. Flash jest najsłabszy i niszczy postacie.

## Rekomendacja
1. Seedream 5.5 stosować tylko do lokalnych poprawek atrybutów i rekwizytów, z kontrolą różnic poza FIX.
2. Flasha nie używać do edycji klatek z postaciami.
3. Pozy, geometrii i kamery (K1, krzesła, ręka Marty) nie ponawiać tą metodą. Potrzebna jest generacja z briefu bez obrazu 1 jako bazy albo retusz maską. Decyzja należy do Orkiestratora i właściciela.
4. Wymiary w px sprawdzać pomiarem, nie promptem.
