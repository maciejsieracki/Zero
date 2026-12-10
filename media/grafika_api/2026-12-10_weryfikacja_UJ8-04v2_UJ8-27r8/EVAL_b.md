# EVAL_b — GRAF-API-010, węzeł b: UJ8-27 START r8 (blok 26, KA)

Evaluator, runda 1. Źródła: kopia src6 (wszystkie z ORKIESTRACJA §2). Etap 1 (werdykt z obrazu) zapisany przed lekturą `.md` wykonawcy. Wycinki: scratchpad `eval_27r8/` (poza repo). Współrzędne = eksport 1920×1080, chyba że napisano „natywnie”.

## Werdykt: **BLOCK** (+ DECISION_REQUIRED B-030, + WAIT ciągłości)

| Pole | Wartość |
|---|---|
| Plik | `E01_SC07_UJ8-27_start_r8.png`, 1920×1080, SHA-256 `9a361ef2…a654198e` (= SHA256SUMS, `sha256sum -c` OK dla 8 plików) |
| Natywny | `_native.png` 1672×941, `c877a480…`; eksport = Lanczos(natywny): 0 różnych px, max 0 (BICUBIC: 1,14 mln px różnych) |
| Skala | 1920/1672 = ×1,148 ≤ ×1,5 (581464d); pełny kadr, bez wycinka. K-49: wskaźnik 1,85 (> 0,5, obraz nieprzeskalowany z małego wycinka) |
| Retusz | maska natywnie x 1139–1284, y 493–802 (20 233 px). Natywny vs baza R6: 20 219 px zmienionych, **0 poza maską**. W masce donor R7 (różni się w 7929 px, max 42 — mieszanie) |
| Przebieg | 2 z 5 (R4 = przebieg 1; R5–R7 to próby wewnętrzne, B-237) |

**Liczenie:** osoby = 2 (Vera, Aga); przejście puste; łyżka 1 (w garnku); garnek 1, pokrywka na blacie; czajnik 1; krzesła przy stole 3; krzesełko dziecięce 1, puste; kartki na stole 3 (puste); kubek z ołówkami 1; talerz 0.

## Punkty FIX z FC GRAF-API-006 (R4) na r8

| Zarzut R4 | r8 | Dowód |
|---|---|---|
| F1 plan za ciasny, Vera na 1. planie, kuchenka ucięta (B-227) | **USUNIĘTY** | widok KA na całą kuchnię; kuchenka x≈12–315, cała w kadrze (`lewa_krawedz.png`); Vera i Aga w całości (stopy y≈990–1048), nikt przy obiektywie; kotwice M10_mirrored (ościeżnica, obraz, makatka, kredens, okno, krzesełko) w tej samej kolejności (`porownanie_kuchnia.png`) |
| F3 spojrzenia w obiektyw (B-068/B-070) | **USUNIĘTY** | Vera patrzy w dół na garnek, Aga w górę ku Verze (`vera_glowa.png`, `aga_glowa.png`) |
| F2 talerz (B-030) | **OTWARTY** | stół x≈1075–1505, y≈680–790: 3 kartki + kubek, brak talerza na podkładce; pytanie Q1 FC do orkiestratora bez odpowiedzi w DECYZJE |
| Paczka niekompletna (K-52) | zob. etap 2 | |

## Checklista §3 (A–K)

- **A.** V-01 TRUE. V-02 TRUE. **V-03 FALSE (C)** — F1 niżej. V-04: 0 px zmian poza maską (TRUE liczbowo), ale treść przy granicy — F1. V-05 TRUE (stopy na podłodze, krzesła stoją).
- **B.** V-06, V-07 (ciepła lampa sufitowa + dzień w oknie), V-08 (lodówka retro, kuchenka spiralna) TRUE.
- **C.** V-09 TRUE (2). V-10 TRUE. V-11 TRUE: Vera = `VERA_P2_35_glowny` (kanciasta twarz, blond upięty, pasma, granatowa bluzka, grafitowe spodnie, czarne baleriny; `vera_vs_glowny.png`); twarz Agi zgodna z A/C/D (okrągłe policzki, duże ciemnobrązowe oczy, bob do linii brody, przedziałek z boku, pasma na czole). **Nic we włosach — brak kokardy i spinki** (×4). **V-12 FALSE (C)** — F2 niżej. V-13/V-14 TRUE (sweter przybrudzony róż ze ściągaczami, spodnie łupkowoniebieskie, białe trampki, bez nadruku). V-15 n/d. V-16 TRUE: prawa dłoń Very trzyma łyżkę (4 palce + kciuk), lewa przy udzie; dłonie Agi 5/5, luźno. V-17 TRUE: usta zamknięte; szerokość: Aga ≈16 px, Vera ≈10 px. START nie ma okna mowy (1,51 s), więc wystarczy „zamknięte” (FC GRAF-API-006). V-18 TRUE (Aga zadowolona, „young child”). V-19 TRUE. V-20 TRUE. V-21 TRUE (Vera lewo, Aga prawo). V-22 TRUE: Vera zwrócona do widza w ¾, łyżka w ręce po lewej stronie kadru = jej PRAWA.
- **D.** V-23 TRUE (liczby wyżej). V-24 TRUE. **V-25: krzesło Marka odsunięte — TRUE wizualnie** (tylne krzesło x≈1340–1460 odsunięte od blatu); **talerz — DECISION_REQUIRED (B-030)**; zgodność z poprzednikiem **WAIT** (UJ8-24 START v2 nieprzyjęta, B-230). V-26 n/d. V-27 TRUE.
- **E.** V-28 TRUE (mapa M10_mirrored, KA). V-29 TRUE (przejście bez drzwi). V-30/V-31 n/d. V-32 TRUE (drzwi w głębi zamknięte, `przejscie.png`). V-33 TRUE. V-34 n/d. V-35/V-36/V-41 TRUE (lodówka z lewej w głębi, krzesełko–przejście–kredens na tylnej ścianie, okno z firanką i zlew po prawej, dywanik, okrągły stół z 3 krzesłami). V-37/V-38/V-39/V-40 TRUE. V-42 n/d.
- **F.** V-44 TRUE: kartki puste; tabliczka lodówki (x≈240–275, y≈425–435) po autokontraście ×12 = rozmyta, nieczytelna; włącznik i dozownik bez znaków. V-45 TRUE.
- **G.** V-46/V-47 TRUE. V-48 OK.
- **H.** V-49 TRUE (KA, średni-ogólny: postacie w całości, przejście w środku kadru). V-50 TRUE (inny plan i kamera niż KC w UJ8-25/-26 i KB w UJ8-28).
- **I.** V-51 TRUE dla zdań START bloku 26, poza talerzem (nie ma go w bloku) i stanem ciągłości. V-52: DECISION_REQUIRED Q1 (talerz) i Q2 (usta Agi w oknie mowy w KA, ≈16 px ≪ 40 px — sprawa klipu i END).
- **J.** V-53 TRUE (ECHO-246). V-54 n/d.
- **K.** V-55 TRUE (≥3 kotwice niewspółliniowe zgodne z M10_mirrored). V-56 TRUE. **V-62 FALSE**, V-63 — F1. K-49 TRUE. K-50: F1 i F3 to uwagi z numerem rejestru, więc CLEAR niemożliwy.

## Ustalenia

- **F1 — V-03 (C), V-62/K-43 (B-234, B-190): ślad usuniętego krzesła przy granicy maski.** Pod oprawą stołu, eksport x≈1313–1440, y≈812–822 (natywnie x 1170–1250, y 705–712): granica maski idzie schodkami 1–2 px, a nad nią zostały piksele bazy R6 — jasnoszare plamki z siedziska krzesła, które w R6 stało pod stołem. Przy prawej nodze stołu (x≈1433–1437) jasny pionowy pasek. Dowód: `szew_natywny_R6_R7_r8_maska_x8.png` (rzędy: R6 / donor R7 / wynik / wynik + obrys maski), `szew_gora_x6.png`, `szew_prawy_x6.png`. Maska nie objęła całego śladu (K-43: „najwęższy obszar obejmujący CAŁY problem”). Według K-50 wielkość powiększenia nie obniża wagi.
- **F2 — V-12 (C) / V-11: proporcje Agi odbiegają od wzorca B.** Pomiar tą samą metodą (czubek włosów → broda = 1 głowa): **B** — głowa 527 px, rąbek swetra 2,36 gł., stopy 4,19 gł., nogi (rąbek→stopy) 1,83 gł. **r8** — głowa ≈103 px (y 467–570), rąbek ≈2,70 gł. (y≈745), stopy ≈5,10 gł. (y≈992), nogi ≈2,40 gł. **R4** (dla porównania): rąbek ≈2,46 gł. Kamera stoi wyżej niż głowa Agi, więc perspektywa raczej powiększa głowę, nie zmniejsza. Postać jest smuklejsza i ma dłuższe nogi niż na B: czyta się jako starsze dziecko, nie „young child” z wzorca („a large head in relation to the body”). Aga/Vera wysokość ≈0,69. Dowód: `aga_A_D_vs_r8.png`, `aga_glowa_siatka.png`, `aga_stopy_siatka.png`, `aga_rabek_siatka.png`, `B_cala_siatka.png`, `R4_aga_siatka.png`. Twarz, włosy i strój są zgodne; odchylenie dotyczy proporcji ciała.
- **F3 — V-25 (B-030), DECISION_REQUIRED:** brak talerza na podkładce z widelcem, który jest w M10, UJ8-23 v2, UJ8-24 i jest wymagany w UJ8-29 (K-012). Bez noty orkiestratora do bloku 26 talerz znika i wraca między ujęciami.
- **F4 — ciągłość WAIT (B-230):** poprzednik UJ8-24 START v2 nieprzyjęty.

## FIX (przebieg 3 z 5)

```text
FIX for E01_SC07_UJ8-27_start_r8.png: change ONLY the following and keep everything else exactly identical (KA framing, camera, Vera, kitchen, light, all props):
1. Aga (frame-right of Vera): a young child with the proportions of the attached AGA_P2_mala_sylwetka (B): larger head in relation to the body, shorter legs and torso (whole figure about 4 heads tall, sweater hem about 2.4 head-heights below the crown); same face, hair, clothes, pose and gaze.
2. Under the table (frame-right, below the table apron): no trace of the removed chair: no grey seat remnants or stepped edge along the apron, no light strip at the right table leg; floor and apron shadow continuous.
Do NOT: move the camera, change Vera, add a bow or clip in Aga's hair, add text.
Input images: E01_SC07_UJ8-27_start_r8.png + AGA_P2_mala_sylwetka.png (+ AGA_P2_mala_glowny.png).
```
Retusz pkt 2: nowa maska obejmująca cały ślad z marginesem i inną geometrią granicy (K-43). Talerz tylko po nocie orkiestratora (Q1).

## Etap 2 (po werdykcie): paczka 695da97 / K-52 i raport wykonawcy

| Element | Stan |
|---|---|
| plik natywny | jest (R8 `c877a480…`) |
| maski i łaty | maska R8, baza R6 (`9533c315…`), donor R7 (`d8238b08…`) — pliki są, SHA zgodne. Kandydat R7 i jego maska tylko jako SHA (niewykorzystane w R8) |
| prompt i negatyw dosłownie | R6: blok 26 dosłownie + negatyw bloku 26 + dopisek zgodny z FIX FC (kamera dalej po tej samej osi KA, bez pozy). R7 (donor): prompt edycji z ograniczeniami w treści, bez osobnego negatywu. R8: bez generacji |
| parametry | jedno wywołanie, 1672×941; pozostałe „unexposed” (jak przy przyjętej UJ8-25 v2) |
| skala | 1,1483 × 1,1477, Lanczos, bez wycinka (MANIFEST) |
| SHA-256 | wszystkie pliki, `sha256sum -c` OK |

K-52: **TRUE** — paczka kompletna, WAIT procesowy z R4 usunięty.

Czego raport nie mówi albo mówi błędnie: „Usunięto … pozostałe ślady krzesła” — nieprawda, zob. F1 (szare resztki siedziska R6 nad granicą maski). O proporcjach Agi (F2) raport milczy. Talerza świadomie nie dodano (zgodne z FC, ale B-030 pozostaje otwarte). Raport nie podaje szerokości ust.

## Pytania do orkiestratora
- Q1 (z FC GRAF-API-006, bez odpowiedzi): czy dopisać do bloku 26 talerz na podkładce z widelcem (ciągłość UJ8-24 → UJ8-29, K-012)?
- Q2: w oknie mowy Agi (1,51–4,17 s) usta w KA będą miały ok. 16 px (≪ 40 px, K-17). Rozwiązaniem może być wyjątek jak w ECHO-226 albo zmiana karty. Ta sprawa dotyczy klipu i END, nie tego START.
- Q3: czy dla małej Agi ustalić liczbową tolerancję proporcji względem B (np. wysokość postaci w głowach ±10%)? Bez niej F2 zależy od oceny.

DEPLOY/PUSH: NIE WYKONANO (bez commita, bez płatnego API).
