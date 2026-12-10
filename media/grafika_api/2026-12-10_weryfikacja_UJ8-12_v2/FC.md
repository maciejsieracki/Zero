# FC: GRAF-API-005, UJ8-12 START v2 (Final Control)

Klatka: `poprawki_paczka_01/E01_SC07_UJ8-12_start_v2.png`, 1920×1080 RGB, SHA-256 `d7ad12c9…05ece855` (przeliczony, zgodny). Baza P01: 1672×941, `7afe329a…4f849d49` (zgodny). Własne wycinki i diff: `scratchpad/fc_12/` (baza ×1,148 Lanczos → 1920×1080). Punktem odniesienia był obraz. Raport wykonawcy przejrzałem dopiero po werdykcie.

**Werdykt klatki: BLOCK + WAIT procesowy (K-52).** Według §7 instrukcji jest to FAIL w przebiegu 2 z 5, a nie BLOCK z wyczerpanego limitu. Wraca do Obrony, bez pytania A/B/C do właściciela.
**Werdykt oceny: PRZYJĘTA** (z poprawkami w pkt 2, 4 i 5).

## 1. Zlecenie przed oceną
ZLECENIE: commit a1aa6a7, 13:32:05. EVAL: commit 359bf84, 13:36:59. Kolejność poprawna. ID GRAF-API-005 jest takie samo w ZLECENIE, EVAL i tytułach commitów. SHA z GOAL i KONIEC zgadzają się z plikami. 80814d6 i e573de6 istnieją. TRUE.

## 2. Zarzuty Evaluatora sprawdzone na obrazie
- **Kremowy fragment szafki przy ramieniu Very: POTWIERDZONY.** Wycinek ×3 `c_seam_left.png` pokazuje schodkowy jasny pas między konturem ramienia a frontem szafki. Piksele x 872–885, y≈760 są identyczne z bazą (np. 143/116/97). Od x≈890 zaczyna się nowy brąz (101/76/57, 121/85/60). Zmieniona jest tylko część obszaru: 57,8% pikseli >20 w polu x 872–905, y 700–830. Naruszone: V-03, V-62 (C).
- **Niebieskoszara plama na blacie: POTWIERDZONA.** Widać ją na `c_worktop.png`. Ma zimny odcień, falistą górną granicę na wysokości lampy, a pod lampą przechodzi w ciepły beż. Blat ma trzy tony: z lewej 66/53/48, w środku 94/78/69, z prawej 125/101/87 z plamą. **Zgodność z M09: brak.** W `M09_…glowny` szafki są ciemnobrązowe (próbka 27/21/17), a blat jednolity i jasny w ciepłym świetle. W v2 szafki są jasne, płowobrązowe (125/86/61). Naruszone: V-36, V-41 (C) i V-51.
- **Zmiany poza maską (mój pomiar):** różnica >20 obejmuje 176 657 px. Poza M1 ∪ M2 w przeliczeniu na 1920 jest **3 891 px**, wszystkie w polu x 1568–1610, y 530–676: to resztka cienia mikroskopu (`outside_mask.png`). Przy progu >0 jest ich 9 099, z czego 8 968 w pasie x 1567–1626 i 61 w pasie x 869–879. Zarzut o pasie potwierdzam. Sprostowanie: przy progu >20 przy x≈871 nie ma żadnej zmiany. Strefy Very (x<869), tablicy (x>1710) i drzwi mają **0 px** zmian, także przy progu >0.
- **Braki w paczce: POTWIERDZONE.** Folder zawiera tylko PNG, MD i `MANIFEST_UJ8-12.json` (bez `export_transform` i masek). Brakuje pliku natywnego, masek M1/M2, promptu i negatywu, parametrów oraz SHA tych plików. Według 695da97 i K-52 daje to WAIT procesowy.
- **Skala ×1,148: POTWIERDZONA.** 1920/1672 = 1,148, mniej niż ×1,5, bez wycinka. Według 581464d jest dozwolona tylko z zapisaną skalą i plikiem natywnym, więc trafia do WAIT, nie do BLOCK.
- **Usta: POTWIERDZONE.** Zamknięte, niezasłonięte, szerokość 89 px (x 770–859), wysokość 26–38 px (`c_mouth.png`). Spełniają K-17. K-51 dotyczy planów średnich, a to zbliżenie, więc nie ma tu zastosowania. Klatka START wypada przed oknem mowy 1,51–4,02 s, więc zamknięte usta są prawidłowe.

## 3. Co mogło umknąć
- **Drzwi (17309b6):** stoją w ścianie S na wschód od środka. K1 patrzy na SW, więc drzwi powinny być w lewej części kadru, i są (x≈45–345). Klamka po prawej, zawiasy po lewej, drzwi zamknięte, 0 px zmian. TRUE.
- **Tekst:** brak (gniazdka nie są tekstem). TRUE.
- **Dłonie:** poza kadrem, n/d.
- **Tablica:** same prostokąty i strzałki, 1 kreda biała i 1 żółta na półce, 0 px zmian. TRUE. K-47 WAIT bez zmian.
- **Nowa drobna uwaga:** na ścianie w M2 jest pozioma krawędź jasności y≈495, x≈1440–1560. Spadek o ok. 10 poziomów (np. x 1450: 204→194), w bazie go nie ma (`wall_v2_contrast.png`). Kosmetyczne (<20 poziomów, B-190), mieści się w V-62.

## 4. Czy werdykt jest właściwy
BLOCK + WAIT jest właściwy co do treści: trzy zarzuty krytyczne (V-03, V-41/V-36, V-62) i niekompletna paczka. Werdykt nie ukrywa żadnej uwagi z rejestru, B-242 nie zachodzi. Do poprawy w raporcie:
- (a) słowo „BLOCK” trzeba zapisać jako FAIL z §7, RUN 2 z 5;
- (b) brakuje wpisu o numerze przebiegu;
- (c) „kilka przy x 871” nie zgadza się przy progu >20;
- (d) uwaga z pkt 3 o krawędzi y≈495.

## 5. NOWY-1…3 po porównaniu z rejestrem
- NOWY-1 → **duplikat B-234** (K-43): „na granicy maski pozostaje fragment”.
- NOWY-2 → **duplikat B-234** („oparcie tylko zmienia kolor”; „mała maska obejmuje CAŁY problem”) i **B-190** (odcień, R−G blatu ±2). Jako uzupełnienie reguły B-234 można dopisać: „zmiana koloru płaszczyzny obejmuje całą płaszczyznę; próbka w ≥3 punktach”.
- NOWY-3 → **duplikat B-235** (K-44: SHA maski, obwiednia zmian poza nią) oraz K-52 (695da97).

**Nowe błędy po scaleniu: 0.**

## 6. Minimalna poprawka (dla wykonawcy, v3, RUN 3 z 5)
```text
FIX for E01_SC07_UJ8-12_start_v2.png: change ONLY the following and keep everything else exactly identical (Vera x<869 pixel-identical, door, blackboard, chalk, lamp, sheets, wall, framing):
1. Strip between Vera's right shoulder contour and the cabinet, x 869-910, y 690-860: cream remnant -> the same cabinet front as next to it; use a contour mask along Vera's outline, not a rectangle.
2. Whole worktop plane, x 872-1705, y 640-775 (back edge to front edge): one light-grey worktop, warm lamp light gradient only; no blue-grey patch, no wavy border.
3. Cabinets x 872-1728, y 677-1080: dark brown wood as in M09 (drawers and pulls kept in place).
Do NOT: touch Vera, change resolution, resize the frozen base again, leave any mask edge.
Input images: E01_SC07_UJ8-12_start_v2.png + M09_UW_LABORATORIUM_TABLICA_glowny.jpg.
```
Paczka musi zawierać plik natywny, maski (w tym poszerzenie przy x 1567–1626), prompt i negatyw, parametry, `export_transform` ×1,148 oraz SHA-256 każdego pliku.

DEPLOY/PUSH: NIE WYKONANO
