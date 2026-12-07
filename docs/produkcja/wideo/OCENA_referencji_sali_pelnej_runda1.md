# Ocena Evaluatora — ZERO-E01-REF-001-sala-pse-pelna, runda 1

Rola: niezależny Evaluator (AutoBot, adwokat diabła). Oceniane wyłącznie obrazy
`media/referencje/miejsca/M02_PSE_SALA*` (oryginał vs `_v2`), bez raportów Operatora, plików `.meta.json` nowych wersji
i skryptu generującego.

GOAL (ECHO-167): na każdym obrazie referencyjnym sali PSE przy każdym biurku siedzi pracujący operator; wolne jest
wyłącznie jedno krzesło (miejsce Marty).

Kanon użyty do oceny: scenariusz E01 rev (SCENA 3: „jedno wolne miejsce -- Marty”; zabezpieczenia: „nikt nie stoi i nie
chodzi”, „statysta niepodobny do Marty (K-04)”, „nikt blisko obiektywu (K-03)”; **SCENA 18 Zero Day: „Marta i dwie
kobiety przy konsolach. Osiemdziesiąt procent stanowisk pustych. Zostawione kubki. Krzesło przewrócone.”**),
`ANALIZA_pelna_sala_scena3.md`, `DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md`.

## Metoda

- Mapa różnic (skala szarości, rozmycie 4 px, próg 18) w siatce 8×8 oraz nakładka na obraz v2.
- Szukanie przesunięcia kadru: dopasowanie górnej części kadru (sufit, telebim, okna; y 100–600) w zakresie ±60/±30 px.
- Ocena krzeseł, osób i artefaktów wyłącznie na pełnej rozdzielczości: wycinki 1280×880 (lewa i prawa połowa dolnej
  części kadru) oraz powiększenia 1,5–4× miejsc spornych, z oryginałem nad v2.
- Postacie porównane z `media/referencje/postacie/MARTA_38_*` i `TOMEK_35_*`.
- Wycinki: `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/ewaluator_ref/`.

## Wynik pomiarów geometrii (przesunięcie górnej części kadru v2 względem oryginału)

| Para | Przesunięcie (dx, dy) | Uwagi |
|---|---|---|
| PL_glowny, PL_mapa_czerwona, PL_mapa_pomaranczowa, PL_popoludnie, PL_zero_day, PL_widok_N, PL_widok_S, PL_widok_W, glowny, wariant_swiatla, widok_E, widok_N | 0, 0 | górna część kadru zgodna (zmiany tylko w dolnej połowie, gdzie są ludzie) |
| PL_widok_E | −2, 0 | do pominięcia |
| PL_mapa_czerwona_v1_mapa_pomaranczowa | 0, −2 | cały kadr przerysowany (różnice w suficie 11–29%) |
| widok_S | 0, −2 | sufit przerysowany (18–38% zmian w lewej górnej części) |
| widok_W | 0, −6 | cały kadr przerysowany; treść telebimu ta sama, przesunięta |
| **PL_zero_day_v1_mapa_pomaranczowa** | **0, +40** | **kadr przesunięty o ok. 40 px; 43% powierzchni zmienione** |

Treść telebimu: we wszystkich 17 parach zgodna z oryginałem (te same mapy, linie, punkty). Uwaga: 5 obrazów bez „PL”
(glowny, wariant_swiatla, widok_N, widok_S, widok_W) ma na telebimie mapę Japonii, a widok_E pustą zieloną płaszczyznę —
tak było w oryginałach; v2 tego nie zmienił. Kanon wymaga mapy Polski, więc tych referencji nie należy używać jako tła.

## Ocena per obraz

Liczby krzeseł podaję dla krzeseł rozstrzygalnych na powiększeniu; krzesła w dalekim tle, przy których nie da się
stwierdzić, czy ktoś siedzi, są wypisane osobno. Nigdzie nie znalazłem osoby wyraźnie stojącej ani idącej.

### 1. M02_PSE_SALA_PL_glowny_v2 — **NIEUDANA**
- Wolne krzesło: 1 rozstrzygalne — przednie centralne biurko, prawe krzesło (ok. x 1620–1840, y 960–1300).
- Nierozstrzygalne: ciemne oparcie za monitorem rudej kobiety (ok. x 930–960, y 845–900), może być puste; 2–3 oparcia
  w ostatnich rzędach przy oknach.
- **Sobowtór Marty na pierwszym planie z lewej:** kobieta z ciemnobrązowym, nisko upiętym kokiem, w ciemnografitowej
  kurtce, z kubkiem kawy na biurku. Od tyłu to niemal 1:1 `MARTA_38_tyl`. Narusza K-04 („statysta niepodobny do Marty”).
  Widz w ujęciach A/L zobaczy „Martę” siedzącą, zanim ta wejdzie.
- **Mężczyzna przypominający Tomka** (przednie biurko, lewe krzesło): roztrzepane brązowe włosy, jasnoniebieska koszula
  z podwiniętymi rękawami.
- Geometria i telebim bez zmian. Artefaktów nie znalazłem.
- **Poprawka:** przemalować kobietę z kokiem (np. krótkie siwe lub jasne włosy, jasny sweter, bez kubka) i zmienić
  mężczyźnie przy przednim biurku kolor koszuli oraz włosów (np. siwy, zielona koszula).

### 2. M02_PSE_SALA_PL_mapa_czerwona_v2 — **OK-Z-UWAGĄ**
- Wolne: 1 — to samo przednie centralne prawe krzesło co w PL_glowny.
- Nierozstrzygalne: oparcie przy prawej krawędzi lewej połowy (ok. x 1245–1280, y 790–850).
- Geometria i telebim bez zmian.
- Uwaga: tłum jest inny niż w PL_glowny (na pierwszym planie siwy mężczyzna w beżowym swetrze zamiast kobiety z kokiem),
  choć to ta sama kamera i ta sama scena. Do montażu A→L trzeba wybrać jeden zestaw statystów.

### 3. M02_PSE_SALA_PL_mapa_pomaranczowa_v2 — **OK-Z-UWAGĄ**
- Wolne: 1 — to samo krzesło co wyżej.
- Nierozstrzygalne: 2 oparcia w dalekim tle przy oknach (ok. x 2175–2215, y 795–835 oraz x 1190–1235, y 795–835).
- Mapa różnic: cienkie kontury na krawędziach (subpikselowe przesunięcie), bez widocznej zmiany geometrii. Telebim bez
  zmian.
- Uwaga: tłum zgodny z PL_mapa_czerwona, ale inny niż w PL_glowny.

### 4. M02_PSE_SALA_PL_mapa_czerwona_v1_mapa_pomaranczowa_v2 — **NIEUDANA**
- Wolne: 1 — to samo krzesło, ale częściowo zasłonięte.
- **Przednie prawe biurko wydłużone w lewo o ok. 700 px** (w oryginale blat zaczynał się ok. x 2040, w v2 ok. x 1485).
  Nowy blat stoi między kamerą a wolnym krzesłem i odcina Marcie drogę do jej miejsca. To dodany mebel.
- Cały kadr przerysowany (−2 px, sufit 11–29% zmian). Treść telebimu ta sama.
- **Poprawka:** przywrócić oryginalny zasięg przedniego prawego biurka (maska tylko na osobę na krześle, bez blatu);
  siwy mężczyzna ma siedzieć na oryginalnym dużym krześle przy prawej krawędzi.

### 5. M02_PSE_SALA_PL_popoludnie_v2 — **NIEUDANA**
- Wolne: 1 — to samo przednie centralne prawe krzesło.
- Nierozstrzygalne: oparcie obok rudego mężczyzny w ostatnim rzędzie (ok. x 1855–1900, y 780–815).
- **Łysy mężczyzna z telefonem siedzi w przejściu przed szarą szafą**, za końcem lewego biurka: bez biurka i monitora
  przed sobą, przodem do przejścia, nogi wystają na podłogę (ok. x 170–420, y 770–1020). Nie pracuje przy stanowisku.
- **Dodany monitor** przy lewej krawędzi (ok. x 0–80, y 1015–1125), w miejscu, gdzie w oryginale było oparcie krzesła.
- Telebim bez zmian.
- **Poprawka:** usunąć łysego mężczyznę (odtworzyć podłogę i szafę z oryginału) i przywrócić oparcie krzesła
  w miejscu dodanego monitora.

### 6. M02_PSE_SALA_PL_zero_day_v2 — **NIEUDANA (sprzeczność z kanonem)**
- Kanon SCENA 18 (Zero Day): 80% stanowisk pustych, przewrócone krzesło, zostawione kubki. Oryginał to pokazywał:
  przewrócone krzesło na podłodze, wygaszone monitory, pusta sala.
- v2 **usunął przewrócone krzesło**, zapełnił salę i **zapalił monitory**. Obraz przestał przedstawiać Zero Day.
- Wolne: 1 (przednie centralne biurko); geometria górnej części kadru i telebim bez zmian.
- **Poprawka:** wycofać v2 i zostawić oryginał. GOAL ECHO-167 nie powinien obejmować wariantów `zero_day` — do decyzji
  Orkiestratora/właściciela, bo zapis GOAL („każdy obraz sali”) koliduje tu z kanonem.

### 7. M02_PSE_SALA_PL_zero_day_v1_mapa_pomaranczowa_v2 — **NIEUDANA**
- Te same zarzuty co w pkt 6: usunięte przewrócone krzesło, zapalone monitory, pełna sala.
- Dodatkowo **kadr przesunięty o ok. 40 px w pionie** (cały obraz przerysowany, 43% powierzchni zmienione), a przednie
  prawe biurko ma inny kształt i zasięg.
- Treść telebimu (pomarańczowa Polska z punktami) zgodna z oryginałem.
- **Poprawka:** wycofać v2 i zostawić oryginał (jak w pkt 6).

### 8. M02_PSE_SALA_PL_widok_N_v2 — **OK-Z-UWAGĄ**
- Wolne: 1 — pierwszy rząd, długie biurko, skrajne prawe krzesło (ok. x 1790–2100, y 1110–1440).
- W ostatnich rzędach dwie osoby siedzą lekko obok swoich oparć (ok. x 770–830 i x 1600–1640, y 780–860). Kosmetyczne,
  czyta się jako siedzący.
- Geometria i telebim bez zmian.

### 9. M02_PSE_SALA_PL_widok_E_v2 — **OK-Z-UWAGĄ**
- Wolne: 1 — lewy (północny) rząd, krzesło najbliżej kamery przy przejściu (ok. x 920–1190, y 900–1350).
- W lewym rzędzie w głębi trzy osoby „wiszą” przed oparciami: tułowie powyżej siedzisk (ok. x 1240–1350, y 785–900).
  Kosmetyczne z daleka, widoczne na powiększeniu.
- Za szklaną ścianą z prawej siedzą osoby w sąsiednim pomieszczeniu; to nie stanowiska sali.
- Telebim bez zmian.

### 10. M02_PSE_SALA_PL_widok_S_v2 — **OK-Z-UWAGĄ**
- Wolne: 1 — biurko przy drzwiach (krzesło ok. x 1620–1820, y 925–1160). Przy lewym końcu tego samego blatu siedzi
  mężczyzna w słuchawkach, więc biurko czyta się jako dwustanowiskowe z jednym wolnym miejscem.
- **Nierozstrzygalne:** oparcie między blondynką z telefonem a mężczyzną w słuchawkach (ok. x 1410–1495, y 795–820).
  Nikt w nim wyraźnie nie siedzi, więc może to być drugie wolne krzesło. Nie liczę go na korzyść.
- Pierwszy rząd (tyły monitorów) — operatorów nie widać; tak samo było w oryginale. Nierozstrzygalne.
- Drzwi szklane, zamknięte; geometria i telebim bez zmian.

### 11. M02_PSE_SALA_PL_widok_W_v2 — **OK-Z-UWAGĄ**
- Wolne: 1 — przednie prawe biurko, środkowe krzesło (ok. x 1660–1980, y 965–1430).
- Uwaga K-03: mężczyzna w prawym dolnym rogu siedzi bardzo blisko obiektywu (głowa ok. 300 px).
- Geometria i telebim bez zmian.

### 12. M02_PSE_SALA_glowny_v2 (bez PL) — **NIEUDANA**
- Wolne: 1 — to samo przednie centralne prawe krzesło co w rodzinie glowny.
- **Artefakt na pierwszym planie:** siwy mężczyzna z prawej pisze na kartce, która „wisi” w powietrzu na lewo od
  krawędzi biurka (ok. x 1580–1660, y 1310–1350).
- **Dodane meble i przedmioty:** przy lewym biurku nowy cokół lub szafka i torba na podłodze (ok. x 315–370, y 895–1000),
  a blat przedłużony w prawo o ok. 45 px. Mężczyzna z lewej trzyma słuchawkę telefonu i drugi przedmiot.
- Telebim: mapa Japonii (jak w oryginale) — referencja niekanoniczna.
- **Poprawka:** położyć kartkę na blacie (ręce mężczyzny na biurku) i usunąć dodany cokół oraz torbę, przywracając
  lewe biurko z oryginału. Jeśli ta referencja ma iść do produkcji, podmienić telebim na mapę Polski.

### 13. M02_PSE_SALA_wariant_swiatla_v2 — **OK-Z-UWAGĄ**
- Wolne: 1 — to samo krzesło; w v2 w dużej części zasłonięte głową i plecami siwego mężczyzny z pierwszego planu.
- Telebim: Japonia (jak w oryginale). Geometria bez zmian.

### 14. M02_PSE_SALA_widok_E_v2 (bez PL) — **OK-Z-UWAGĄ**
- Wolne: 1 — to samo miejsce co w PL_widok_E.
- **Dodana roślina doniczkowa** przy telebimie (ok. x 430–540, y 700–825). To drobny dodany obiekt.
- Telebim: pusta zielona płaszczyzna (decyzja 5 Orkiestratora: nie podawać w całości).

### 15. M02_PSE_SALA_widok_N_v2 (bez PL) — **OK**
- Wolne: 1 — pierwszy rząd, skrajne prawe krzesło; to samo co w PL_widok_N.
- Osób stojących ani artefaktów istotnych nie znalazłem. Telebim: Japonia (jak w oryginale).

### 16. M02_PSE_SALA_widok_S_v2 (bez PL) — **OK-Z-UWAGĄ**
- Wolne: 1 — biurko przy drzwiach, przy którym tu nikt nie siedzi.
- Głowy operatorów pierwszego rzędu wystają zza tyłów monitorów (kobieta w słuchawkach, ruda), co trochę gryzie się
  ze skalą. Sufit przerysowany (−2 px). Drzwi zamknięte. Telebim: Japonia.

### 17. M02_PSE_SALA_widok_W_v2 (bez PL) — **OK-Z-UWAGĄ**
- Wolne: 1 — przednie prawe biurko, środkowe krzesło; to samo co w PL_widok_W.
- Cały kadr przerysowany (przesunięcie −6 px), treść telebimu (Japonia) ta sama.
- Nierozstrzygalne: oparcie obok mężczyzny w ostatnim rzędzie (ok. x 820–895, y 815–860). Uwaga K-03 jak w pkt 11.

## Spójność wolnego miejsca między widokami

- **Rodzina `glowny`** (PL_glowny, PL_mapa_czerwona, PL_mapa_pomaranczowa, PL_mapa_czerwona_v1, PL_popoludnie,
  PL_zero_day*, glowny, wariant_swiatla): wolne jest zawsze to samo krzesło, prawe przy przednim centralnym biurku.
  **Spójne.** To ważne dla ujęć A i L (ten sam widok `glowny`).
- **Między widokami (N, E, S, W)** wolne miejsce **nie jest geometrycznie tym samym biurkiem**. W każdym widoku wybrano
  krzesło najbliższe kamerze:
  - N (kamera od południa, patrzy na telebim): pierwszy rząd od kamery, prawe (wschodnie) krzesło — południowa część sali.
  - E (kamera od zachodu): rząd od strony telebimu (północny), krzesło najbliżej kamery — północno-zachodnia część.
  - W (kamera od wschodu): biurko od strony telebimu, najbliżej kamery — północno-wschodnia część.
  - S: biurko przy drzwiach z prawej strony kadru.

  Pozycje E i W wykluczają się nawzajem (przeciwne końce sali), a obie wykluczają N (północ vs południe). Zastrzeżenie:
  oryginalne widoki same nie składają się w jedną spójną salę (np. w widoku S widać telebim, który według N jest na
  północnej ścianie; w W okna są po lewej). Nawet w tych granicach v2 nie trzyma jednego biurka — jest to „najbliższe
  krzesło” w każdym kadrze.
- **Rekomendacja:** przyjąć za kanon wolne miejsce z rodziny `glowny` i dla N/E/S/W wskazać na planie sali konkretne
  biurko. Jeśli z danego widoku nie jest widoczne, wszystkie krzesła w tym widoku mają być zajęte.

## Podsumowanie werdyktów

| # | Obraz v2 | Werdykt |
|---|---|---|
| 1 | PL_glowny | NIEUDANA |
| 2 | PL_mapa_czerwona | OK-Z-UWAGĄ |
| 3 | PL_mapa_pomaranczowa | OK-Z-UWAGĄ |
| 4 | PL_mapa_czerwona_v1_mapa_pomaranczowa | NIEUDANA |
| 5 | PL_popoludnie | NIEUDANA |
| 6 | PL_zero_day | NIEUDANA (kanon SCENA 18) |
| 7 | PL_zero_day_v1_mapa_pomaranczowa | NIEUDANA (kanon + kadr −40 px) |
| 8 | PL_widok_N | OK-Z-UWAGĄ |
| 9 | PL_widok_E | OK-Z-UWAGĄ |
| 10 | PL_widok_S | OK-Z-UWAGĄ (1 krzesło nierozstrzygalne) |
| 11 | PL_widok_W | OK-Z-UWAGĄ |
| 12 | glowny | NIEUDANA |
| 13 | wariant_swiatla | OK-Z-UWAGĄ |
| 14 | widok_E | OK-Z-UWAGĄ |
| 15 | widok_N | OK |
| 16 | widok_S | OK-Z-UWAGĄ |
| 17 | widok_W | OK-Z-UWAGĄ |

Wynik: 1 OK, 10 OK-Z-UWAGĄ, 6 NIEUDANYCH. GOAL nie jest spełniony dla całego zestawu: wolne miejsce nie jest spójne
między widokami N/E/S/W, a warianty `zero_day` po zmianie łamią kanon SCENY 18.
