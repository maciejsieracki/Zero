# EVAL — PORZADKI-sc7-sc8-03 (Evaluator AutoBot)

## r1 — commity 05801bc, 0465ab0; raport `RAPORT_PORZADKI_sc7_sc8_03_r1.md`

**WERDYKT: PASS-WITH-NOTES**

| # | Kryterium | Wynik | Dowód |
|---|---|---|---|
| 1 | Diff tylko w bloku 26 + raport | TAK | `git diff 894e35f 05801bc`: 4 hunki w l. 912–950 (Blok 26, przed „#### Blok 27”). Tekst briefu poza blokiem 26 identyczny z 894e35f (porównanie skryptem). Nic nie usunięto poza 4 zamienionymi wierszami (prompt START, KONIEC, 2 negatywy). |
| 2 | Stół w kadrze, stan zgodny ze źródłami | TAK | Karta P2 UJ8-27: KA, plan średni-ogólny, wydruk na brzegu stołu; tabela sek. 3: kartki Marka „na stole” UJ8-23…29, wydruk od UJ8-27. K-012 i §3.8: 3 puste kartki, talerz na podkładce, kubek ze sztućcami. Blok 28 ma to samo brzmienie. M10 obejrzany (Read): talerz na plecionej podkładce z widelcem, kubek z przyborami. Nie dopisano rekwizytów spoza źródeł. |
| 3 | Negatywy | TAK | Oba negatywy: usunięto 0 pozycji, dodano 4: empty table, missing sheets, missing plate, missing mug (jak w bloku 28). |
| 4 | Ślad „było → jest” | TAK | Ślad jest poza blokiem kodu. Poprzedni tekst trzech miejsc jest pełny i dosłowny (sprawdzone z 894e35f), negatyw podany w całości. W 4 blokach ```text brak „było/jest/ECHO/PORZADKI/[”. |
| 5 | Wiek dziecka | TAK | Jest „young child”. „about 29/35/41” to czas akcji i dorośli. |
| 6 | Narzędzia | TAK | `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: polecenie (błąd) 0. |
| 7 | M10_mirrored.png | potwierdzone, celowo poza repo | `git ls-files` i `find /` nie znajdują go w repo. W repo jest tylko oryginał `media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg` (+ widoki E/N/S/W). Kopia `M10_mirror.jpg` leży tylko w scratchpadzie sesji. Paczka 01 §0.6 i `INSTRUKCJA_DLA_CZATU.md` krok 4 pkt 3 każą sesji graficznej zrobić plik lokalnie (jedno odbicie) i podać SHA-256. Blok 26 „Dołącz” podaje URL źródła i ten przepis. Nie odsyła do brakującego pliku repo, więc temat nie jest zablokowany. |
| 8 | GOAL i limit raportu | TAK | GOAL jest dosłownie taki jak w zleceniu. Raport ma 396 słów (`wc -w` = 409, bo liczy też znaczniki markdown). |

**Uwagi (nieblokujące):**
- N1: Prompt START mówi „the same props as in the attached M10_mirrored image: exactly THREE loose blank sheets…”. M10 nie ma kartek, ma tylko talerz i kubek, więc kotwica jest nieścisła. Lista jawna rozstrzyga. Przy kolejnej edycji lepiej napisać „a plate on a placemat and a mug with cutlery as in M10_mirrored, plus exactly THREE loose blank sheets”.
- N2 (do orkiestratora): `M10_mirrored.png` jako kanoniczna baza kuchni nie ma w repo ani pliku, ani wzorcowej sumy SHA-256. Każda sesja tworzy własną kopię. Kolumna „Dołącz (obrazy z repo)” (np. l. 725, 749, blok 26) sugeruje plik z repo. Proponuję zapisać `M10_mirrored.png` albo jego SHA-256 w `media/referencje/miejsca/`. To osobny temat.
- N3: Wiersz raportu „PUSH: NIE WYKONANO (w chwili pisania raportu)” jest po pushu nieaktualny. To kosmetyka.
- N4: Klatka r8 UJ8-27 nie ma talerza. Po tej zmianie wymaga ponownej generacji albo edycji lokalnej. Decyzja należy do orkiestratora i sesji graficznej, zgodnie z UWAGAMI raportu.

## r2 — commit 0c2bac5; raport `RAPORT_PORZADKI_sc7_sc8_03_r2.md`

**WERDYKT: PASS**

| # | Kryterium | Wynik | Dowód |
|---|---|---|---|
| 1 | N1 | TAK | Obejrzałem M10 przez Read. Na stole jest talerz na plecionej podkładce z widelcem i kubek z przyborami, kartek nie ma. Nowy prompt START: „a plate on a placemat and a mug with cutlery, as in the attached M10_mirrored image, plus exactly THREE loose blank sheets of paper”. Z M10 bierze tylko to, co widać na obrazie. Kartki ślad przypisuje karcie P2 (sek. 3: na stole od UJ8-23), K-012 i §3.8. |
| 2 | Ślad „było → jest” | TAK | Ślad r2 jest nad tabelą bloku 26, poza blokiem kodu. Zawiera dosłowne i pełne zdanie r1 (sprawdzone skryptem z a736e2e). Starego zdania nie ma w żadnym bloku ```text. W 4 blokach promptów brak „było/jest/ECHO/PORZADKI/[”. |
| 3 | N3 | TAK | Wiersz PUSH opisuje stan rzeczywisty (push razem z commitem). |
| 4 | Brak regresji | TAK | 0c2bac5 zmienia tylko BRIEF (+3 l. śladu, 1 zamieniony wiersz START) i raport r2. Tekst briefu poza blokiem 26 jest identyczny z a736e2e. Prompt KONIEC i oba negatywy są identyczne z r1. Diff 0465ab0..0c2bac5 obejmuje też DECYZJE, PRZEKAZANIE i REJESTR_TEMATOW, ale pochodzą one z commitów orkiestratora 0c381e1 i 857edb6, nie z wytworu Operatora. |
| 5 | Narzędzia | TAK | `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: polecenie (błąd) 0. |
| 6 | GOAL i limit | TAK | GOAL jest dosłownie taki jak w zleceniu. Raport ma 291 słów. Brak liczby lat dziecka. |

**Widelec na talerzu M10 (uwaga Operatora): NIEBLOKUJĄCE.** Uzasadnienie:
- M10_mirrored jest dołączany, a prompt każe wziąć talerz „as in the attached M10_mirrored image”, więc widelec przechodzi z obrazu.
- Słowo „cutlery” go nie wyklucza, a żaden negatyw nie zabrania sztućców przy talerzu.
- Źródła kanoniczne (K-012, §3.8, blok 28) nie wymieniają widelca osobno. Dopisanie go tylko w bloku 26 rozjechałoby brzmienie z blokiem 28.
- Jeśli FC uzna widelec za element ciągłości, trzeba go dopisać w blokach 26 i 28 jednocześnie, w osobnym temacie.

Uwaga N2 z r1 (baza kuchni bez pliku i SHA-256 w repo) zostaje u orkiestratora i nie dotyczy tego tematu.
