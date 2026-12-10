# EVAL P02-d — sc. 8, UJ9-01 / -03 / -15 / -17 (Evaluator, runda 1)

Baza: de4b822, `media/grafika_wyniki/E01_sc7_sc8/paczka_02_16_do_weryfikacji/`. Wzorce: brief bloki 30, 32, 43, 45 + §2.4, §3, §4.3; karta sc. 8 (`KARTY_UJEC_scena6.md`: §1, §3, A0.5, UJ9-01/-03/-15/-17); kanon `media/scena5/klatki/UJ7-01_start_v5.jpg`, `M02_PSE_SALA_PL_popoludnie_v6.jpg`; `MARTA_38_glowny`/`_3_4_lewo`/`_tyl`, `TOMEK_35_*`. Kadry własne (PIL, ×2–×10, autokontrast, mapa różnic): `/tmp/claude-0/s/401935945138/scratchpad/eval_d/`. Raport wykonawcy przeczytany dopiero po werdykcie.
Uwaga o (f): `KARTY_UJEC_P2.md` nie zawiera UJ9 (0 trafień) — dla sc. 8 użyto karty `KARTY_UJEC_scena6.md` (sc. 8 = dawna sc. 6).

| Klatka | Plik | px | SHA-256 (8) | Natywna ostrość* | Werdykt |
|---|---|---|---|---|---|
| UJ9-01 | `E01_SC08_UJ9-01_start_1920x1080_r7.png` | 1920×1080 | `7cc73425` | pełna (2,05) | **BLOCK** |
| UJ9-03 START | `E01_SC08_UJ9-03_start_1920x1080.png` | 1920×1080 | `20f5c217` | pełna (1,27) | **BLOCK** |
| UJ9-15 | `E01_SC08_UJ9-15_start.png` | 1920×1080 | `d17783fa` | przeskalowana (0,29) | **CLEAR** (z uwagami) |
| UJ9-17 | `E01_SC08_UJ9-17_start.png` | 1920×1080 | `e11d4e3c` | przeskalowana (0,30) | **CLEAR** (z uwagami) |

\* średnia |obraz − (zmniejszenie ×1,5 i powrót)|; UJ9-15/-17 tracą ~4× mniej detalu niż UJ9-01/-03 → natywnie ok. ≤1280 px szer., podniesione do 1920. Ogląd 1:1 i ×4: linie włosów, oczu i ust ciągłe, bez bloków i schodków na postaci — dla zbliżenia z nieostrym tłem **akceptowalne**. Eksport 16:9 pełny, bez pasów — wszystkie TRUE (K-14). Natywnego pliku kandydata ani masek w paczce brak → ECHO-215 pkt 1–2 n/d dla UJ9-01/-03, dla -15/-17 tylko dowód pośredni (pomiar wyżej).

## UJ9-01 (blok 30) — BLOCK
Pokrycie: (a) §1 K-01…K-22, (b) G-01…G-16, (c) §5a K-23…K-46 + ECHO-215, (d) 10 błędów, (e) blok 30 + §2.4, (f) karta UJ9-01.
TRUE: jeden telebim, zielona mapa Polski (K-12, K-28); szafa dwudrzwiowa zamknięta z lewej od telebimu, panel głośnika z prawej, okna na prawej ścianie (G-08); szklane drzwi zamknięte, prawy pierwszy plan (G-05); 2 bohaterów + siedzący operatorzy, nikt w tle nie stoi, brak sobowtórów (K-03, K-04, K-24; `01_rowsL/R` ×3); 3 zajęte rzędy przed konsolą Marty → 4. rząd (A0.5; `01_rowsL`); Marta 3/4 z tyłu, kok nisko, kurtka grafitowa, długopis w PRAWEJ, siedzi na krześle (K-01, K-05; `01_marta` ×2); jej telefon na prawo od prawego monitora x≈1520–1590,y≈705–760; puste stanowisko po jej LEWEJ, telefon na lewym końcu x≈575–645,y≈725–775, słuchawka na widełkach po lewej, krzesło odsunięte (`01_emptydesk`); Tomek x≈365–395,y≈535–685: niebieska koszula, granatowe spodnie, brązowe buty, profil twarzą w PRAWO, puste ręce, brak otwarcia ust przy ×4 (K-17, K-22; `01_tomek`); brak czytelnego tekstu — na ramkach monitorów plamki 5–8 px bez liter (K-29 UWAGA; `bezels` ×10). Mowa: brak (n/d K-17 okno). Drzwi zwykłe G-02…G-07: jedyne drzwi zamknięte, ruch n/d.
FALSE:
- **Główny — G-09 / K-37 / G-15 (B-228), waga wysoka:** sala inna niż kanon tego samego popołudnia i tej samej kamery (`UJ7-01_start_v5`, `popoludnie_v6`): (1) brak 5. rzędu między kamerą a konsolą Marty (kanon i A0.5: operator w białej koszuli z prawej, operator z papierami z lewej przejścia) — obszar x≈450–1650,y≈960–1080 to pusta podłoga; (2) po lewej stronie przejścia z kanałami (x≈290–420) zamiast rzędów zajętych biurek jest pusta podłoga x≈170–420,y≈690–1080 i jedno biurko x≈0–165 ustawione bokiem do ściany. Stanowisko Marty jest przez to w pierwszym planie zamiast w środku sali.
- K-08/K-25 (uwaga): roślina stoi na szafie dwudrzwiowej; w kanonie i w UJ9-03 na osobnej niskiej szafce obok — niespójność rekwizytu między UJ9-01 a UJ9-03.
- K-26 (uwaga): na telefonie pustego stanowiska nie widać spiralnego przewodu ani zielonej lampki (blok 30) — przy tej skali niejednoznaczne.
**Minimalna poprawka (tylko ta klatka):** dodać 5. rząd zajętych biurek przed konsolą Marty i rzędy po lewej stronie przejścia wg `UJ7-01_start_v5`; nie ruszać Marty, Tomka, pustego stanowiska, telebimu, szafy, drzwi; roślinę przenieść na niską szafkę obok szafy.

## UJ9-03 START (blok 32) — BLOCK
Pokrycie (a)–(f) jak wyżej; tryb klatek: oceniono tylko START; K-39 n/d (END poza węzłem).
TRUE: kamera z tyłu-z prawej, wysokość stojącego (K-15); telebim zielony w głębi, okna z prawej, przejście z kanałami przy lewym końcu konsoli (G-08, A0.5); 3 rzędy zajęte przed konsolą, brak stojących i sobowtórów (rudowłosa, siwy, blondynka, łysi; `03_bg` ×1,5) (K-23, K-24, K-40); jedna osoba na pierwszym planie (K-03); Marta: twarz/kok/strój zgodne z `MARTA_38_tyl`/`_3_4_prawo`, długopis w PRAWEJ, 5 palców (`03_hand` ×4), siedzi na krześle (`03_marta`); puste krzesło sąsiadki odsunięte ok. 0,5 m (x≈560–860); telefon pustego stanowiska x≈360–475,y≈615–705: słuchawka po lewej, spiralny przewód, zielony wyświetlacz bez znaków (`03_phoneL` ×5); słuchawki z mikrofonem i smartfon na blacie Marty; usta — profil, zamknięte; brak czytelnego tekstu (pseudo‑UI na prawym monitorze i plamki na ramkach nieczytelne — K-29 UWAGA, `03_screen`, `bezels`).
FALSE:
- **Główny — K-30 / G-10 / K-27 (blok 32 „facing her monitors”, „chair pulled in to the desk”; karta: dwa kroki ≈1,5 m do telefonu sąsiadki), waga wysoka:** Marta siedzi na prawym końcu blatu (głowa x≈1630, tułów x≈1500–1730), poza swoimi monitorami (środek pary x≈1140) i **na prawo od własnego telefonu** (x≈1315–1430) — telefon wypada po jej LEWEJ, między nią a pustym stanowiskiem; w UJ9-01 ten sam telefon jest po jej PRAWEJ (K-07/K-08). Odległość Marta → telefon sąsiadki ≈1200 px przy szerokości biurka sąsiadki ≈700 px (x≈330–1030) → ok. 2,5–3 m, nie dwa kroki 4,8–6,2 s (A0.5); trasa mija jej własny telefon (karta NIGDY: nie dotyka go).
- K-25 (uwaga): na pustym biurku leży kartka x≈475–590,y≈690–715, której nie ma w UJ9-01.
**Minimalna poprawka:** przesunąć Martę z krzesłem w lewo na wprost jej dwóch monitorów (oś x≈1140), klawiatura przed nią, jej telefon po jej PRAWEJ; usunąć kartkę z pustego biurka; reszta kadru bez zmian.

## UJ9-15 (blok 43) — CLEAR (z uwagami)
Pokrycie (a)–(f); drzwi G-02…G-07, G-12 n/d (brak drzwi/ruchu w kadrze), K-23 n/d dla nieostrego tła (sylwetki operatorów przy biurkach, nikt nie stoi).
TRUE: jedna osoba; twarz = `MARTA_38_glowny`/`_3_4_lewo` (kształt brwi, oczu, nosa, ust, zmarszczki, pasma przy twarzy, niski kok, kurtka ze stójką i suwakiem, ciemna koszulka) (K-01, K-02); PRAWA połowa kadru, 3/4 w LEWO (G-13, K-27); wzrok w dół‑w lewo na monitor przy lewej krawędzi (`15_eyes` ×4) (K-22, karta Start); usta zamknięte, wargi zwarte (`15_mouth` ×5) (K-17); brak łez, neutralna twarz (K-20); tło nieostre, okna za nią zgodne z kamerą z przodu‑lewej patrzącą w głąb‑w prawo (G-08, K-28: brak telebimu i mapy); telefon biurkowy przy monitorze, słuchawka z lewej, klawisze i wyświetlacz bez znaków (`15_phone`) (K-26, K-29); dłonie poza kadrem (K-05 n/d).
UWAGI (nie blokują): K-45/K-32 — w tle przy włosach prosta ukośna, schodkowa granica jasności x≈995–1040, y≈530–640 (`15_seam2` ×4, `15_edges`), czytelna przy 1:1 jako smuga światła; natywnie niska rozdzielczość (tabela).

## UJ9-17 (blok 45) — CLEAR (z uwagami)
Pokrycie (a)–(f) jak UJ9-15. Mapa różnic z UJ9-15: zmienione tylko 1452 px w dwóch obszarach oczu — x 1159–1186, y 469–497 i x 1279–1317, y 459–488; średnia różnica poza nimi 0,0005/255 (K-31: ten sam kadr i głowa, zgodnie z blokiem 45 „exactly the same framing”; K-16 n/d — karta przewiduje ten sam kadr z insertem pomiędzy).
TRUE: tęczówki przesunięte dalej w LEWO i do góry pod powiekę, wzrok ponad monitorami (`17_eyes` ×4 vs `15_eyes`); słabsze refleksy = „cień w oczach”; głowa nieruchoma; usta zamknięte (piksele ust niezmienione); reszta jak UJ9-15.
UWAGI: K-32 — na dolnej krawędzi lewego oka (kadr) poszarpane ciemne punkty x≈1165–1185, y≈492–497 i utrata obrysu tęczówki prawego oka (`17_eyes5` ×5) — widoczne dopiero od ×3; ta sama smuga tła co UJ9-15.

## Po werdykcie: raporty wykonawcy
Przeczytane po zapisaniu werdyktów; werdykty bez zmian. Raport UJ9-15 potwierdza mój pomiar: eksport = Lanczos z wycinka 1152×648 (okno 432,0,1584,648 natywnego efektu), skala ×1,667. Raporty UJ9-01/-03 nie odnoszą się do 5. rzędu i rzędów po lewej przejścia (UJ9-01) ani do położenia Marty względem jej monitorów i telefonu (UJ9-03) — ich „PASS” nie obejmuje zarzutów głównych.

## NOWE BŁĘDY (spoza REJESTR_BLEDOW_E01)
1. **N-d1 „bohater obok własnego stanowiska”** (UJ9-03, x≈1500–1730): postać siedzi przy biurku, ale przesunięta poza swoje monitory i za własny telefon; zmienia stronę rekwizytu względem postaci i długość trasy z karty. Przyczyna: generator ustawia postać tam, gdzie blat jest wolny i dobrze oświetlony (smuga słońca), a „facing her monitors” traktuje luźno. Generowanie: w prompcie kotwica pozioma „seated centred in front of her two monitors, her own desk telephone to her RIGHT, keyboard directly in front of her”; START z dwoma krokami — podać odległość „one desk width”. Weryfikacja: zmierzyć x środka głowy vs środek pary monitorów (odchyłka > ½ szerokości monitora = FAIL) i stronę telefonu względem postaci we wszystkich klatkach stanowiska.
2. **Okrojona sala w planie ogólnym** (UJ9-01): częściowo B-228/B-182 (geografia/obsada), nowy aspekt — brakujące rzędy *między kamerą a bohaterem* i po drugiej stronie przejścia, przy poprawnej liczbie rzędów przed bohaterem. Generowanie: w bloku planu ogólnego wymienić także rząd(y) za bohaterem i strefę po lewej przejścia, dołączyć kanon tej samej kamery. Weryfikacja: nałożyć klatkę na kanon tej samej kamery i policzyć rzędy po obu stronach przejścia i przed/za konsolą bohatera.
3. Ślady maski w oczach (UJ9-17) — B-234/B-190; skokowa granica w nieostrym tle (UJ9-15/-17) — B-236; plamki na ramkach monitorów — B-187.

DEPLOY/PUSH: NIE WYKONANO
