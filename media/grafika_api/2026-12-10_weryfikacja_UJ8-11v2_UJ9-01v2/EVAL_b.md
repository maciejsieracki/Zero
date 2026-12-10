# EVAL b — GRAF-API-009, UJ9-01 START v2 (sc. 8, blok 30) — Evaluator, runda 1

Baza: kopia gałęzi produkcyjnej @ 4ec48ea, `media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/uj9_01_v2/`. Źródła wg ORKIESTRACJA §2: INSTRUKCJA_WERYFIKACJI_ZDJEC §2–§7 (V-01…V-65), skill `zero-weryfikacja`, CHECKLISTY §1/G/§5a, REJESTR do B-242, brief blok 30 + §2.4 + §4.3, karta `KARTY_UJEC_scena6.md` (UJ9-01, A0.5, tabela rekwizytów; `KARTY_UJEC_P2.md` nie zawiera UJ9 — 0 trafień), kanon tej samej kamery `media/scena5/klatki/UJ7-01_start_v5.jpg` + `M02_PSE_SALA_PL_popoludnie_v6.jpg`, wzorce `MARTA_38_tyl`/`_3_4_lewo`, `TOMEK_35_glowny`/`_sylwetka`. Wycinki własne (PIL, ×2–×8, autokontrast, obrys maski): `/tmp/claude-0/s/401935945138/scratchpad/eval_9_01v2/`. Pliki .md wykonawcy przeczytane dopiero po zapisaniu werdyktu.

| Klatka | px | SHA-256 (8) | Werdykt |
|---|---|---|---|
| `E01_SC08_UJ9-01_start_v2.png` | 1920×1080 | `a2d3169b` | **BLOCK** |

## Dowód techniczny (liczone samodzielnie)
- SHA256SUMS: 10/10 OK (w tym manifest, natywny, maski, DOWOD_*).
- Eksport = natywny 1672×941 → 1920×1080 Lanczos, różnica 0/255 na wszystkich pikselach; skala ×1,148 (≤ ×1,5, 581464d — TRUE). Wskaźnik detalu: natywny 2,77, eksport 1,83 — natywna rozdzielczość, bez cyfrowego zbliżenia (B-241 n/d).
- Maska 49 432 px (natywnie x 271–1321, y 354–788): trzy obszary — sylwetka Tomka + podłoga/ściana, blat między parami monitorów (usunięty telefon), telefon Marty. `DOWOD_R8_native` → natywny: 31 335 zmienionych px, **0 poza maską** (V-04 siatka TRUE). `R9_native` → 329 px, 0 poza maską.

## Zarzuty FC_P02 — sprawdzone na v2
1. **5. rząd między kamerą a konsolą Marty (G-09/K-37/B-228): USUNIĘTY.** Operator w białej koszuli z prawej (x≈1450–1670, y≈700–1080) i operator w beżowym swetrze z papierami po lewej przejścia (x≈0–300, y≈680–1080) — jak w `UJ7-01_start_v5`. Pas x≈450–1400, y≈960–1080 to podłoga i podstawa pustego krzesła sąsiadki — w kanonie tej samej kamery ten pas też jest podłogą. 3 rzędy przed konsolą Marty (liczone po telefonach i krzesłach, `rowsA/B/C`).
2. **Pusta podłoga po lewej przejścia: USUNIĘTA.** Po lewej kanałów (x≈290–560) zajęte biurka: 2 operatorów ze słuchawkami (x≈0–70 i 120–230, y≈590–750) + operator z papierami; każde widoczne krzesło zajęte (`left_rows` ×2).
3. **Roślina na szafie: USUNIĘTA** — roślina na osobnej niskiej szafce z lewej od szafy (x≈75–130, y≈510–620), jak kanon.
Kotwice wobec kanonu (V-35/V-55): narożniki telebimu, panel głośnika z prawej, czarny panel z lewej (jest też w kanonie), szafa, linia okien, rama szklanych drzwi, kanał kablowy — zgodne położeniem i kierunkami zbiegu; ta sama kamera.

## TRUE (wybrane, z miejscem)
V-01 16:9 bez pasów; V-02; V-06/V-07 styl i światło (słońce z prawych okien, cienie w lewo); V-08 współczesność; V-09 dwie postacie na pierwszym planie, każda raz; V-10; V-15 brak sobowtórów (blondynka x≈1130–1180 — długie jasne włosy, nie Marta); V-42 wszystkie widoczne krzesła zajęte poza krzesłem sąsiadki (wycinki rzędów ×3); nikt w tle nie stoi; V-43 jeden telebim, zielona mapa Polski; V-29/V-32 szklane drzwi zamknięte, prawy pierwszy plan; szafa zamknięta; V-36 rzędy przodem do telebimu, przejście z kanałami, wolny pas przed ścianą.
- **Telefon ECHO-224 (V-23/V-24/V-60):** na pustym biurku po LEWEJ Marty, lewy koniec przy lewym monitorze, x≈650–750, y≈705–760: niska skośna obudowa, słuchawka na widełkach wzdłuż LEWEGO boku, czarny spiralny przewód, klawiatura i szary wyświetlacz bez znaków, zielona lampka (`phone_neigh` ×5). Krzesło sąsiadki odsunięte ok. 0,5 m, przodem do biurka. Telefon Marty — jeden, z jej prawej, x≈1445–1510, y≈690–740, ten sam model; brzeg maski czysty (`seam_phone`).
- **Tomek** (x≈325–360, y≈510–700): na wolnym pasie pod lewą częścią telebimu, profil twarzą w PRAWO, jasnoniebieska koszula z podwiniętymi rękawami, granatowe spodnie, brązowe buty, puste ręce przy bokach; łata maski: płytki, cienie i kanał ciągłe (`seam_tomek` ×2,5). Twarz ok. 20 px natywnie — tożsamość tylko co do fryzury/sylwetki (włosy nieco bardziej kręcone niż wzorzec, w planie ogólnym bez wagi).
- **Marta:** prawa połowa, z tyłu w 3/4, niski kok, grafitowa kurtka ze stójką, ciemne spodnie i buty, siedzi; usta niewidoczne (profil zakryty), mowy brak (V-17 n/d okna).
- **V-44:** na ekranach tylko rozmyte paski i bloki; przy ×6 z autokontrastem drobne „pseudo-wiersze” w lewych górnych rogach monitorów (np. x≈760–820, y≈645) bez rozpoznawalnych znaków — nieczytelne (K-29 UWAGA, B-187).

## FALSE
- **F1 — V-22 / K-27 / B-185 (krytyczny): długopis w LEWEJ ręce Marty.** Blok 30, karta UJ9-01 („czarny długopis w PRAWEJ ręce”), tabela rekwizytów i §3 wymagają PRAWEJ. Na `marta_arm_bright` (x≈1210–1420, y≈630–880, ×4): ramię z długopisem wychodzi z barku po stronie kadr-LEWEJ, rękaw biegnie wzdłuż lewego konturu pleców do łokcia przy biodrze (x≈1270, y≈775), przedramię idzie w lewo-przód do dłoni x≈1235–1265, y≈720–760. Marta siedzi tyłem do kamery, zwrócona w lewo (nogi i twarz w lewo kadru, widoczny lewy policzek) — jej lewy bok jest bliżej kamery, więc ręka przy lewym konturze to ręka LEWA; prawa jest schowana za tułowiem i oparciem. To samo ułożenie było w r7 (EVAL P02-d i FC_P02 wpisały tam „PRAWA” — w mojej ocenie błędnie). Skutek: w klipie Marta stuka długopisem lewą ręką, a w UJ9-03 odkłada go prawą — zerwana ciągłość rekwizytu i ręki.
- **F2 — V-03 / V-62 / K-43 / B-234 (krytyczny, mały): ślad usuniętego telefonu.** W obszarze maski na blacie między lewym monitorem Marty a monitorem sąsiadki (x≈1095–1140, y≈720–745) został przewód wychodzący zza monitora i kończący się w powietrzu ciemną plamą — w R8 prowadził do telefonu, który usunięto (`mid_compare`: obrys maski | R8 | v2; `seam_mid` ×5). Rejestr B-234 opisuje dokładnie ten przypadek („na granicy maski pozostaje fragment przewodu”).
- **Uwaga (nie da się stwierdzić → nie zaliczam V-23 w całości):** słuchawek z mikrofonem i smartfona Marty (brief §4.3, UJ9-03) nie widać na odsłoniętym blacie x≈1095–1290; mogą być za jej tułowiem. Mysz z prawej niewidoczna (zasłonięta). Do potwierdzenia przy poprawce F1, bez osobnego WAIT, bo werdykt już jest BLOCK.

## Werdykt: **BLOCK**
Zarzuty główne FC_P02 (5. rząd, lewa strona przejścia, roślina) są usunięte, geografia zgodna z kanonem tej samej kamery, telefon zgodny z ECHO-224, eksport i paczka w porządku. Blokują F1 (krytyczny V-22: ręka z długopisem) i F2 (krytyczny V-03, wpis rejestru B-234 — nie współistnieje z CLEAR).

**Minimalna poprawka (tylko ta klatka):**
```text
FIX for E01_SC08_UJ9-01_start_v2.png: change ONLY the following and keep everything else exactly identical (framing, camera, room, all operators, Tomek, both telephones, chairs, light):
1. Marta's pen is in her LEFT hand (arm along the frame-left side of her back) -> the black pen in her RIGHT hand: her right forearm comes from behind her torso, the right hand holds the pen above the sheet; her left hand rests on the desk edge or on the keyboard.
2. Desk between Marta's left monitor and the neighbour's right monitor, x≈1095–1140, y≈720–745: a cable ends in mid-air with a dark smudge -> clean empty desk surface, the cable either removed or running behind the monitor stand; no shadow of the removed telephone.
Do NOT: move Marta, her chair, her telephone or the empty desk; add a second phone; change the room.
Input images: E01_SC08_UJ9-01_start_v2_native.png + media/scena5/klatki/UJ7-01_start_v5.jpg + MARTA_38_tyl.jpg.
```
Kontrola po poprawce: wycinek ×4 ręki (bark–łokieć–dłoń), mapa różnic tylko w masce, brzeg maski ×3, blat Marty (słuchawki, smartfon).

## Nowe błędy / korekta wcześniejszej oceny
- **N-b1 (do rejestru, wariant B-185):** „ręka bliższa kamerze w ujęciu z tyłu w 3/4” — przy postaci zwróconej w lewo kadru generator daje rekwizyt w rękę po stronie kamery (tu lewą), a ocena czyta ją jako prawą, bo „widać dłoń z przodu”. Sprawdź: bark, z którego wychodzi rękaw, i stronę widocznego policzka; ręka przy konturze od strony kamery = lewa dla postaci patrzącej w lewo. Dotyczy też r7 (EVAL P02-d/FC_P02: przeoczenie).
- F2 = B-234 (bez nowego ID).

## Po werdykcie: raporty wykonawcy
Przeczytane po zapisaniu werdyktu; werdykt bez zmian. Raport potwierdza mój pomiar eksportu (jeden Lanczos 1672×941 → 1920×1080, bez kadrowania) i 0 zmian poza maską (ostatni przebieg R10: 492 px, linia łączenia paneli telebimu = `maska_linia`). Ani raport, ani jego wewnętrzny „Final Control” nie sprawdzają, w której ręce Marta trzyma długopis, ani przewodu po usuniętym telefonie, więc ich wynik nie obejmuje F1 ani F2.

DEPLOY/PUSH: NIE WYKONANO
