# Scena 4 — regeneracja: montaż, poprawki właściciela, zasady (szpital: korytarz + sala pacjenta)

Cel pliku: przy ponownym generowaniu sceny 4 w wyższej jakości **nie powtórzyć żadnego z błędów**, które właściciel już raz
odrzucił lub skomentował. Dosłowne polecenia przyjętych klipów są w [`PROMPTY_sceny_4.md`](PROMPTY_sceny_4.md) (zrzut z
`media/scena4/wideo/*.meta.json`) — tutaj tylko odwołania (`PROMPTY_sceny_4.md#uj5-…`), bez kopiowania.

Źródła: `media/scena4/` (wideo, wideo/odrzucone, klatki, klatki/odrzucone, plansze, montaz/naloz_glos.py, audio,
zbuduj_spec_scena4.py), `docs/produkcja/wideo/KARTY_UJEC_scena4.md`, `docs/produkcja/wideo/DECYZJE_karty_ujec.md`,
`docs/produkcja/wideo/INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§15–§18), `git log -- media/scena4`.
Czasy w tabelach zmierzone 2026-12-06 na pliku końcowym (różnice klatek ffmpeg + dopasowanie klatek do klipów źródłowych,
dokładność ±1 klatka = ±0,04 s; mowa: silencedetect w paśmie 150–4000 Hz, dokładność ok. ±0,15 s).
Brak danych oznaczam **BRAK DANYCH**.

---

## 0. Status

| Pozycja | Wartość |
|---|---|
| Plik końcowy | `media/scena4/SCENA4_FINAL_wideo_audio.mp4` (kopia: `media/scena4/S4_SCENA4_calosc_z_glosem.mp4`, commit d573322) |
| Parametry | 72,512 s, 854×480, 24 kl./s, H.264 + AAC 48 kHz |
| Generator | wszystkie klipy: `dreamina-seedance-2-5-flash-261115`, 480p, styl ANIME, jakość „draft”; klatki: Seedream 5.5 (`media/scena4/klatki/gen_obraz.py`) |
| Napis | „T MINUS 9 DNI” w montażu, 0–2,6 s na UJ5-01 (decyzja ABC: „A) w montażu na początku”) |
| Zamknięcie sceny | DECYZJE 2026-12-06: „SCENA 4 — ZAMKNIĘTA. Decyzja właściciela: scena 4 zamknięta. Plik końcowy `SCENA4_FINAL_wideo_audio.mp4` (71,25 s …)” |
| Poprawka po zamknięciu (wejście) | Właściciel: „klamka przy wejściu niezgodna z widokiem od środka; poprawić TYLKO to ujęcie (dalszych nie zmieniamy): od strony korytarza klamka po LEWEJ”; ręce: „otwarcie prawą ręką […] zamknięcie od środka lewą ręką”; zgoda na generowanie: „A, generuj klip”. UJ5-06c zastąpiło UJ5-06b → scena 72,5 s. Osobny cytat akceptacji UJ5-06c po wmontowaniu: **BRAK DANYCH** (DECYZJE zapisuje tylko wygenerowanie, kontrolę i wmontowanie) |
| Poprawka wyjścia (UJ5-16) | DECYZJE: „wyjście z kamery na wprost drzwi; klamka po prawej, Aga otwiera LEWĄ ręką, wychodzi, odwraca się i zamyka drzwi za sobą PRAWĄ ręką (drzwi nie zamykają się same); krzesło przy wezgłowiu i pacjent muszą być w kadrze (nic nie znika)” |
| Audio | „Teraz jest super, brzmi naturalnie.” (akceptacja audio sceny 4) |
| Uwagi pozostawione bez poprawki | chwyt klamki i klamka zewnętrzna w UJ5-16 v2 (INSTRUKCJA §18, uzupełnienie); różny wygląd drzwi między ujęciami; patrz sek. 2.4 |

---

## 1. Kolejność montażu (plik końcowy)

Cięcia zmierzone: 4,000 · 12,40 · 18,04 · 22,667 · 28,667 · 35,667 · 37,667 · 45,167 · 52,833 · ok. 57,75 · 63,25 · 66,500 · 72,51 s.
Wycinki klipów zgodne z DECYZJE/KARTY; dla UJ5-08 zakres odczytany z dopasowania klatek (start 0,50 s, MSE 0,3).

| # | Ujęcie | Klip źródłowy | Wycinek klipu (s) | Czas w scenie (s) | Kamera / plan | Tryb i wejścia | Prompt |
|---|---|---|---|---|---|---|---|
| 1 | Aga idzie korytarzem z wynikami | `wideo/UJ5-01.mp4` (4 s) | 0–4,0 | 0,000–4,000 (napis 0–2,6) | plan ogólny od tyłu, wysokość oczu, kamera jedzie za Agą; okna LEWA, drzwi/wózek/krzesła PRAWA | reference: `referencje/postacie/AGA_dzis34_tyl.jpg`, `referencje/miejsca/M06_SZPITAL_KORYTARZ_ODDZIALU_glowny.jpg` | [#uj5-01](PROMPTY_sceny_4.md#uj5-01) |
| 2 | Spotkanie, studenci mijają, „Obiad odpada…”, „Wiem. Jest zupa…” | `wideo/UJ5-02_rozmowa.mp4` (10 s) | 0–8,4 (przy 8,5 s skok kadru do klatki końcowej) | 4,000–12,40 | plan średni-ogólny ściśle z boku (kamera przy ścianie z drzwiami, na wprost ściany z oknami), statyczna | first_last_frame: `klatki/UJ5-02_start.jpg`, `klatki/UJ5-02_koniec.jpg` (Seedream 1708×960) | [#uj5-02_rozmowa](PROMPTY_sceny_4.md#uj5-02_rozmowa) |
| 3 | „Kochana jesteś.”, pocałunek w czoło, „Ty też.” | `wideo/UJ5-04_pocalunek.mp4` (6 s) | 0–5,6 | 12,40–18,04 | plan średni, dwójka od pasa: Aga LEWA, Paweł PRAWA, statyczna | first_frame: `klatki/UJ5-04_start.jpg` (Seedream 1708×960) | [#uj5-04_pocalunek](PROMPTY_sceny_4.md#uj5-04_pocalunek) |
| 4 | Rozejście (Paweł w lewo, Aga w prawo) | `wideo/UJ5-05_rozejscie.mp4` (5 s) | 0–4,6 (≈4,625) | 18,04–22,667 | jak UJ5-02 (z boku), statyczna | first_frame: `klatki/UJ5-02_koniec.jpg` | [#uj5-05_rozejscie](PROMPTY_sceny_4.md#uj5-05_rozejscie) |
| 5 | Wejście Agi do sali (od korytarza) | `wideo/UJ5-06c.mp4` (7 s) | 0–6,0 | 22,667–28,667 | drzwi NA WPROST od korytarza, statyczna; zawiasy PRAWA, klamka LEWA | first_frame: `klatki/UJ5-06c_start.jpg` (Seedream 1280×720; wejścia: `klatki/UJ5-16_start_lustro.jpg`, M06 `widok_N`, `AGA_dzis34_tyl`) | [#uj5-06c](PROMPTY_sceny_4.md#uj5-06c) |
| 6 | Aga podchodzi do łóżka, chowa wyniki, zakłada rękawiczki | `wideo/UJ5-07.mp4` (7 s) | 0–7,0 | 28,667–35,667 | plan ogólny sali (K1, odbita referencja M07 `glowny`), statyczna | first_last_frame: `klatki/UJ5-07_start.jpg`, `klatki/UJ5-07_koniec.jpg` (Seedream 1708×960) | [#uj5-07](PROMPTY_sceny_4.md#uj5-07) |
| 7 | „Kiedy pojawiła się wysypka?” | `wideo/UJ5-08.mp4` (4 s) | 0,5–2,5 | 35,667–37,667 | K1: od nóg łóżka na wprost, dwójka przez łóżko (Aga L, Joanna P, pacjent w środku), statyczna | first_frame: `klatki/UJ5-08_start.jpg` (v2, Seedream 1708×960) | [#uj5-08](PROMPTY_sceny_4.md#uj5-08) |
| 8 | „Wczoraj wieczór. Doktor Bryk…” | `wideo/UJ5-09.mp4` (10 s) | 0–7,5 | 37,667–45,167 | K1 (ten sam kadr) | first_frame: `klatki/UJ5-09_start.jpg` (= ostatnia klatka UJ5-08, 854×480) | [#uj5-09](PROMPTY_sceny_4.md#uj5-09) |
| 9 | „Wszyscy mężczyźni?” – „Tak.” + badanie wysypki palcem | `wideo/UJ5-10_11.mp4` (10 s) | 1,3–9,0 | 45,167–52,833 | K1 | first_frame: `klatki/UJ5-09_start.jpg` (czysty start, nie łańcuch) | [#uj5-10_11](PROMPTY_sceny_4.md#uj5-10_11) |
| 10 | „Zgłoś do nadzoru epidemicznego…” + kiwnięcie Joanny | `wideo/UJ5-13.mp4` (6 s) | 0–4,9 | 52,833–ok. 57,75 | K1 | first_frame: `klatki/UJ5-09_start.jpg` | [#uj5-13](PROMPTY_sceny_4.md#uj5-13) |
| 11 | „Już zleciłam. Pani doktor — myśli pani…”, Aga idzie do drzwi | `wideo/UJ5-14.mp4` (7 s) | 0–5,5 | ok. 57,75–63,25 | K1 | first_frame: `klatki/UJ5-14_start.jpg` (plik identyczny z `UJ5-09_start.jpg`, sha256 b7fb101…) | [#uj5-14](PROMPTY_sceny_4.md#uj5-14) |
| 12 | „Nie wiem jeszcze. Dlatego pytam.” (ręka na klamce) | `wideo/UJ5-15a.mp4` (5 s) | 0–3,25 (otwarcie drzwi z tego klipu NIE wchodzi) | 63,25–66,500 | K1 | first_last_frame: `klatki/UJ5-15_start.jpg` (= ostatnia klatka UJ5-14, 854×480), `klatki/UJ5-15_cel_drzwi_otwarte.jpg` (854×480; wersja 1280×720 obok) | [#uj5-15a](PROMPTY_sceny_4.md#uj5-15a) |
| 13 | Wyjście Agi: otwiera, wychodzi, zamyka za sobą | `wideo/UJ5-16.mp4` (v2, 6 s) | 0–6,0 | 66,500–72,51 | drzwi NA WPROST od środka sali, statyczna; zawiasy LEWA, klamka PRAWA; w prawym dolnym rogu wezgłowie z pacjentem i niebieskie krzesło | first_frame: `klatki/UJ5-16_start.jpg` (854×480, pochodzenie **BRAK DANYCH** — brak .meta.json) | [#uj5-16](PROMPTY_sceny_4.md#uj5-16) |

Nieużyte w finale, ale w `wideo/`: `UJ5-15.mp4` (v2, ujęcie boczne drzwi; [#uj5-15](PROMPTY_sceny_4.md#uj5-15)) i `UJ5-06b.mp4`
(meta zostaje w `wideo/UJ5-06b.meta.json`, wideo przeniesione do `wideo/odrzucone/UJ5-06b_v1_drzwi_z_boku_klamka.mp4`).
Planowane w karcie, a NIE zrealizowane: UJ5-12a (detal palca na szyi) i UJ5-12b (twarz Agi) — badanie wysypki jest w UJ5-10_11
w planie K1 (patrz 2.3, D4). Ustawienia K2/K3 z planu sali nie zostały użyte (cały dialog w sali w jednym kadrze K1).

---

## 2. Rejestr poprawek (rdzeń)

Format: **co było źle → decyzja właściciela → jak rozwiązuje to prompt/klatka finału → co MUSI być powiedziane wprost przy regeneracji.**

### 2.1 Korytarz

| Wersja / uwaga | Co było źle | Decyzja właściciela | Rozwiązanie w finale | Powiedzieć wprost przy regeneracji |
|---|---|---|---|---|
| `wideo/odrzucone/UJ5-02_03_v1_zdublowana_studentka.mp4` (reference, 9 s) | 6 osób zamiast 5 — zdublowana blondynka-studentka; Aga i Paweł zatrzymali się twarzą w twarz (w starej inscenizacji mieli się mijać) | odrzucony (partia 1) | nowa inscenizacja (poniżej), tryb first_last_frame zamiast reference | „At most FIVE people … each appears ONCE; at the end EXACTLY TWO”; STUD z wyglądem; liczyć osoby co 0,25 s |
| `UJ5-04_v1`, `UJ5-05_v1`, `UJ5-06_v1_stara_inscenizacja` | rozmowa w marszu, postacie za daleko od siebie, mówią oddalając się | „obecna inscenizacja »dziwaczna« — postacie za daleko od siebie, rozmawiają oddalając się. NOWA INSCENIZACJA: Aga i Paweł idą ku sobie, na czas dialogu zatrzymują się blisko siebie, po »Kochana jesteś.« Paweł całuje żonę w czoło, ona mówi »Ty też.«, potem każde idzie w swoją stronę. Naturalnie, bez dziwactw.” | UJ5-02_rozmowa (zatrzymują się ok. 0,8 m od siebie), UJ5-04_pocalunek, UJ5-05_rozejscie | „they meet and STOP … about 0.8 m apart, facing each other”; „Natural, relaxed married couple … nothing theatrical”; pocałunek w CZOŁO, krótki |
| Studenci | w starej wersji szli razem z Pawłem / zatrzymywali się | „studenci idą dalej korytarzem (mijają Agę i odchodzą), zatrzymuje się tylko Paweł przy Adze” | UJ5-02: studenci przechodzą ZA parą po stronie okien i wychodzą lewą krawędzią ok. 6,5 s klipu | „the three students do NOT stop … pass BEHIND the couple … leave the frame at the LEFT edge, so that from 5.5 s only Aga and Pawel are in the corridor” |
| `klatki/odrzucone/UJ5-02_start_v1…`, `UJ5-02_koniec_v1_perspektywa_przy_scianie.jpg` | widok perspektywiczny, postacie przy ścianie — „wychodzą ze ściany” | uwaga właściciela → klatki v2 | klatki v2: widok ściśle z boku, ściana równoległa do kadru, wszyscy na środku korytarza | INSTRUKCJA §16: ruch w poprzek korytarza = widok ściśle z boku, stopy na jednej linii podłogi |
| UJ5-02_rozmowa — skok kadru | przy 8,5 s klip „przeskakuje” do klatki końcowej | tolerowane przez cięcie | w montażu tylko 0–8,4 s | przy regeneracji dać mniej akcji przed końcem albo dłuższy klip; zawsze sprawdzić ostatnią sekundę first_last_frame |
| Kwestia 004 | „Wiem o tym.” (powtarzało „Wiem.” z 002; w pliku powiedziane dwa razy) | „E01-S04-004 »Wiem o tym.« → »Ty też.«” (z uśmiechem, żona do męża) | `audio/dialogi/E01-S04-004_Ty_tez.wav` | „Ty też.” — „two very short words, the mouth moves only about 0.7 s” |
| Przerwa „Kochana jesteś.” → odpowiedź | 2,96 s ciszy | „za duża przerwa … bez powtórzenia”; potem przerwy 0,6–0,8 s | w nowej inscenizacji przerwę wypełnia pocałunek (2,3 s — uzasadniona akcja) | pauza > 1 s tylko z akcją w kadrze |
| UJ5-04 v1 (stary) | 2 studentów zamiast 3 w głębi | przyjęte wtedy, potem cały klip wypadł | — | trzech studentów: dwie kobiety z kucykami (ciemny blond, czarne), mężczyzna jasny blond |

### 2.2 Drzwi — wejście (UJ5-06b → UJ5-06c)

| Wersja | Co było źle | Decyzja | Rozwiązanie |
|---|---|---|---|
| `wideo/odrzucone/UJ5-06b_v1_drzwi_z_boku_klamka.mp4` (reference, 6 s; był w montażu do d573322, wycinek od 1,25 s) | kamera z boku wzdłuż korytarza; drzwi z okienkiem; drzwi otworzyły się NA KORYTARZ (Aga ciągnęła je do siebie i weszła za skrzydło); drzwi zamknęły się same; 0–1,0 s plecy Agi tuż przy kamerze; klamka po stronie niezgodnej z widokiem od środka (UJ5-16) | „klamka przy wejściu niezgodna z widokiem od środka; poprawić TYLKO to ujęcie … od strony korytarza klamka po LEWEJ”; „otwarcie prawą ręką […] zamknięcie od środka lewą ręką” | UJ5-06c: kamera na wprost drzwi (§18), te same gładkie szare drzwi BEZ okienka co w UJ5-16 (klatka startowa zbudowana z lustrzanego odbicia `UJ5-16_start`), zawiasy PRAWA, klamka LEWA, otwierają się DO SALI; plansza `plansze/ciaglosc/UJ5-06c_plansza_wejscie_klamka_lewa.jpg` |

**Reguła wejścia (UJ5-06c) — powtórzyć w całości przy regeneracji:**
1. Kamera STATYCZNA na korytarzu, NA WPROST drzwi (nie wzdłuż ściany).
2. Drzwi: pojedyncze, gładkie, jasnoszare, bez okienka, metalowa ościeżnica; poręcz na ścianie po obu stronach na wysokości bioder.
3. Od korytarza: **zawiasy na PRAWEJ krawędzi, jedyna klamka-dźwignia na LEWEJ krawędzi** (po obu stronach drzwi w tym samym miejscu).
4. Drzwi otwierają się **DO SALI, OD kamery**; obrót wyłącznie wokół pionowej linii prawej krawędzi („swing door on hinges, NOT a sliding door … the right edge never moves”).
5. **Brak samozamykacza**: „There is NO door closer: the door moves ONLY when Aga moves it with her hand.”
6. 0–0,7 s Aga tyłem, **PRAWA dłoń na klamce, od góry** („hand over the lever, from above”), kartki opuszczone w LEWEJ.
7. 0,7–1,8 s PRAWĄ ręką naciska i PCHA drzwi — otwór rośnie po LEWEJ stronie.
8. 1,8–3,0 s dwa kroki do sali, prawa dłoń puszcza klamkę.
9. 3,0–3,8 s w sali odwraca się twarzą do korytarza/kamery i **przekłada kartki z LEWEJ do PRAWEJ ręki**.
10. 3,8–4,3 s **LEWĄ ręką chwyta klamkę WEWNĘTRZNĄ** (od strony sali); klamki korytarzowej nie dotyka.
11. 4,3–5,6 s LEWĄ ręką domyka drzwi; w zwężającej się szczelinie widać twarz i lewą dłoń na klamce wewnętrznej.
12. 5,6–7,0 s drzwi zamknięte, korytarz pusty. „She wears NO gloves.” EXACTLY ONE person.
Za drzwiami tylko jasna ściana sali — bez łóżka i ludzi. Montaż: 0–6,0 s; efekty: otwarcie @0,95 s, zamknięcie @5,45 s klipu.
Kontrola wyniku (DECYZJE): klamka korytarzowa nietknięta, drzwi zamknięte od ok. 5,6 s.

### 2.3 Sala — inscenizacja, ciągłość, szum

| Wersja / uwaga | Co było źle | Decyzja właściciela | Rozwiązanie w finale | Powiedzieć wprost |
|---|---|---|---|---|
| `klatki/odrzucone/UJ5-07_koniec_v1_dlon_na_barierce.jpg` | dłoń Agi na barierce, buty pod łóżkiem (ryzyko przenikania) | odrzucona przy przygotowaniu | `UJ5-07_koniec.jpg`: obie stopy na podłodze obok łóżka, ręce opuszczone, rękawiczki | PHYS: „nobody passes through … the bed”; Aga nie dotyka łóżka |
| `wideo/odrzucone/UJ5-08_v1_kamera_od_glowy.mp4` (reference) | kamera od WEZGŁOWIA; głowa pacjenta do góry nogami przy kamerze = **pacjent z DWIEMA głowami** (przeoczone w kontroli, wyłapał właściciel); wysypka niewidoczna, usta Agi nieczytelne | odrzucony; zasada §15 | wszystkie ujęcia sali w TRYBIE KLATEK (first_frame z Seedream od strony nóg łóżka) | ONE: „Every person has exactly ONE head, two arms and two legs”; dla leżącego „exactly ONE head, on the pillow at the far end of the bed”; liczyć głowy/ręce/nogi w pełnej klatce na początku, w środku, na końcu |
| `klatki/odrzucone/UJ5-08_start_v1_krotkie_lozko.jpg` | łóżko za krótkie (barierka pod klatką piersiową, pacjent „bez nóg”) | „decyzja B” → v2 | v2: łóżko ok. 2 m, zarys nóg i stóp pod prześcieradłem, Aga bliżej głowy | „the FULL-LENGTH bed” (jest w każdym prompcie sali) |
| Plansze sali z jednego obrazu Seedream (`plansze/UJ5-09…15_plansza*.jpg`) | niespójne i nierealistyczne: dwa łóżka, łóżko za blisko okna, Joanna raz przy łóżku, raz z boku | „rozmowa ma się toczyć naprzeciw siebie nad łóżkiem”; plansze z jednego obrazu odrzucone jako metoda | plan z góry `plansze/S4_plan_sali_pozycje_kamery.jpg`: jedno łóżko, Aga i Joanna po obu stronach na wysokości szyi pacjenta | „ONE bed”; „Aga (LEFT side of the bed) and Joanna (RIGHT side, by the window) … facing each other across the bed … nobody walks, nobody changes side” |
| Ciągłość klipów sali | nowe obrazy sali za każdym razem zmieniały kadr i ustawienie | „każdy klip sali zaczyna się od OSTATNIEJ klatki poprzedniego (bez nowych obrazów sali), ten sam kadr i ustawienie osób. Plansza = ta klatka + opis sekundowy.” | UJ5-09 od ostatniej klatki UJ5-08 itd. | patrz niżej: łańcuch ≤2–3 ogniwa |
| `wideo/odrzucone/UJ5-10_v1`, `UJ5-11_v1`, `UJ5-13_v1`, `UJ5-14_v1_szum_lancucha*` | łańcuch ostatnia→pierwsza klatka (09→10→11→13→14, 5 ogniw) kumuluje fioletowo-zielone plamy na ścianach, kamera zaczyna dryfować; `klatki/odrzucone/UJ5-14_start_v1_zaszumiona.jpg` | właściciel zauważył „narastający spadek jakości po »Wszyscy mężczyźni?«”. „Decyzja A: UJ5-10 i UJ5-11 połączone w UJ5-10_11 (10 s), UJ5-13 od nowa (6 s) — oba z czystej ostatniej klatki UJ5-08” | UJ5-10_11, UJ5-13 i UJ5-14 startują z `UJ5-09_start.jpg` (1 ogniwo od UJ5-08); porównanie `plansze/ciaglosc/S4_narastanie_szumu_09_11_13_14.jpg` | §17: łańcuch najwyżej 2–3 ogniwa, potem czysta klatka z tymi samymi pozycjami; odszumianie (hqdn3d, nlmeans) nie pomaga |
| Rękawiczki (D2, D3) | — | D2: „rękawiczki jasnoniebieskie”; D3: „Aga zdejmuje rękawiczki (poza kadrem w UJ5-14, wychodzi z gołymi dłońmi)” | **NIEZREALIZOWANE w finale:** prompty UJ5-14 („her right gloved hand on the door handle”), UJ5-15a („LEFT gloved hand”), UJ5-16 („LEFT gloved hand”, „RIGHT gloved hand”) każą trzymać rękawiczki; na klatkach 64 s i 69,6 s Aga ma jasnoniebieskie rękawiczki przy klamce i przy wyjściu | przy regeneracji wybrać i zapisać: albo wg D3 (w UJ5-14 Aga zdejmuje rękawiczki poza kadrem / jest odwrócona, od UJ5-15a „bare hands”), albo właściciel zmienia D3 — **do decyzji** |
| Wysypka jako dwa klipy (D4) | — | D4: „wysypka jako dwa klipy (UJ5-12a detal + UJ5-12b twarz)” | **NIEZREALIZOWANE:** po decyzji o jednym kadrze K1 badanie wysypki jest akcją w UJ5-10_11 (3,2–7,5 s klipu: palec wskazujący PRAWEJ dłoni w rękawiczce po wysypce, spod ucha w dół); brak klipów 12a/12b | przy regeneracji zapytać, czy wrócić do 12a/12b (detal + twarz) — wtedy przerwa 008→009 musi się zgadzać z ich długością |
| UJ5-14 – długość wycinka | kwestia 010 w dwóch częściach, Aga idzie do drzwi | montaż 0–5,5 s | Aga dochodzi do drzwi przed końcem wycinka; jej prawa dłoń na klamce (w rękawiczce) | Joanna „never walks”; Aga idzie po WOLNEJ podłodze wzdłuż lewego boku łóżka |

### 2.4 Drzwi — wyjście (UJ5-15 v1…v5, cel v1, 15a, 15b, 16 v1 → 16 v2)

| Wersja | Co było źle | Decyzja / wniosek |
|---|---|---|
| `wideo/odrzucone/UJ5-15_v1_klamka_zla_strona.mp4` (8 s, ujęcie K1, prompt bez geometrii drzwi: „opens the door INTO the room”) | klamka po złej stronie drzwi | „klamka po prawej stronie drzwi może zostać, Aga otwiera ją LEWĄ ręką i wychodzi przez otwór; poprawić tylko to ujęcie” |
| `wideo/UJ5-15.mp4` (v2, lewa ręka, drzwi do sali) | była w montażu 71,25 s wersji pośredniej; zastąpiona, bo ujęcie boczne nie daje poprawnych drzwi; szczegółowa uwaga właściciela do v2: **BRAK DANYCH** | DECYZJE: „Ujęcie boczne (kamera wzdłuż ściany z drzwiami) nie daje poprawnie otwieranych drzwi (v3–v5, 15a/15b odrzucone)” |
| `UJ5-15_v3/_v4/_v5_drzwi_odwrocone.mp4` | prompt: drzwi na ZEWNĄTRZ (na korytarz), prawa ręka, samozamykacz; generator odwracał zawias / przerzucał klamkę / otwierał do sali mimo coraz ostrzejszego opisu (v5: opis „w kategoriach ekranu”). Powód przejścia z „do sali” na „na zewnątrz” w v3: **BRAK DANYCH** (brak cytatu) | wniosek §18: z boku generator nie umie obrotu skrzydła |
| `klatki/odrzucone/UJ5-15_cel_v1_drzwi_do_sali.jpg` (Seedream, klatka docelowa) | drzwi otwarte do sali, gdy cel był „na zewnątrz” | odrzucona |
| `wideo/UJ5-15a.mp4` (first_last_frame, zawias po lewej, otwór po prawej) | otwieranie drzwi z tego klipu nieużyte | w finale tylko 0–3,25 s (kwestia 011 i ręka na klamce) |
| `wideo/odrzucone/UJ5-15b_v1_druga_postac.mp4` (od `klatki/UJ5-15b_start.jpg`; prompt: drzwi same się zamykają na samozamykaczu) | w kadrze pojawiła się druga postać | odrzucona; „nobody else enters” to za mało |
| `wideo/odrzucone/UJ5-16_v1_drzwi_same_sie_zamykaja.mp4` (5 s, na wprost, prawa ręka, drzwi otwierane OD kamery na korytarz) | drzwi zamknęły się same (samozamykacz), Aga nie zamyka za sobą | „Aga otwiera LEWĄ ręką, wychodzi, odwraca się i zamyka drzwi za sobą PRAWĄ ręką (drzwi nie zamykają się same)” |
| `klatki/odrzucone/UJ5-16_start_v1_krzeslo_przy_drzwiach.jpg` (+ `plansze/ciaglosc/UJ5-16_plansza_v1_krzeslo_przy_drzwiach.jpg`) | niebieskie krzesło przy drzwiach (sprzeczne z planem sali), pacjenta nie widać | „krzesło przy wezgłowiu i pacjent muszą być w kadrze (nic nie znika)” |
| `klatki/odrzucone/UJ5-16_start_v2_puste_lozko.jpg` | **puste łóżko** — plansza bez pacjenta (osoba obecna w sali zgubiona na obrazie) | odrzucona; plansza musi zawierać WSZYSTKIE osoby obecne w pomieszczeniu w danym kadrze |
| `wideo/UJ5-16.mp4` (v2) — **przyjęte z uwagami** | chwyt klamki: dłoń „podpiera” dźwignię zamiast obejmować ją od góry; przy zamykaniu nie jest jednoznacznie użyta klamka ZEWNĘTRZNA | INSTRUKCJA §18, uzupełnienie: „pozostawione bez poprawki” — do naprawy przy regeneracji |

**Reguła wyjścia (UJ5-16) — powtórzyć w całości przy regeneracji:**
1. Kamera STATYCZNA w sali, NA WPROST drzwi; w kadrze (prawy dolny róg) wezgłowie łóżka z leżącym pacjentem (głowa na poduszce, oczy półprzymknięte) i niebieskie plastikowe krzesło przy ścianie obok — **stoją przez cały klip, nic nie znika, nic się nie rusza**.
2. Od środka: **zawiasy na LEWEJ krawędzi, jedyna klamka-dźwignia na PRAWEJ** (po obu stronach drzwi w tym samym miejscu). To te same drzwi co w UJ5-06c oglądane z drugiej strony.
3. Drzwi otwierają się **DO SALI, KU kamerze**; obrót tylko wokół lewej krawędzi; „NOT a sliding door”; lewa krawędź się nie rusza.
4. **„There is NO door closer”** — drzwi ruszają się tylko ręką Agi.
5. 0–0,6 s Aga tyłem do kamery, **LEWA dłoń na klamce** — dłoń obejmuje dźwignię OD GÓRY, palce na dźwigni, kciuk po stronie drzwi (nie podpiera od spodu ani bokiem dłoni).
6. 0,6–1,6 s LEWĄ ręką naciska i CIĄGNIE drzwi do siebie; otwór rośnie po PRAWEJ.
7. 1,6–2,8 s wychodzi przez otwór na jasny korytarz.
8. 2,8–3,4 s na korytarzu odwraca się twarzą do drzwi i **PRAWĄ ręką chwyta klamkę ZEWNĘTRZNĄ** (od strony korytarza, przy prawej krawędzi): „from the corridor side she grips the OUTER lever (on the corridor face of the door); her hand never touches the room-side lever”.
9. 3,4–4,6 s PRAWĄ ręką domyka drzwi za sobą; w zwężającej się szczelinie widać jej prawą dłoń, ramię i część twarzy; nie wraca do sali.
10. 4,6–6,0 s drzwi zamknięte i nieruchome; w kadrze tylko pacjent; nikt nie wchodzi. „EXACTLY TWO people (Aga and the patient in the bed), then only the patient; nobody else.”
Efekty: otwarcie @0,45 s, zamknięcie @4,55 s klipu. Kolejność ręki = zgodna z ruchem: klamka po prawej → otwiera lewą → po przejściu odwraca się i zamyka prawą.

### 2.5 Dialog, mowa, odstępy

| Uwaga | Decyzja | Rozwiązanie |
|---|---|---|
| E01-S04-010 „Doktor, myśli pani…” | „Joanna mówi »Pani doktor«, nie »Doktor«. Kwestia: »Już zleciłam. Pani doktor — myśli pani, że to poważne?«” | nowe nagranie; w montażu dwa pliki `audio/dialogi/E01-S04-010a_Juz_zlecilam.wav` + `E01-S04-010b_Pani_doktor.wav` |
| Odstępy | „reakcja na pytanie/kwestię domyślnie szybka, MAKSYMALNIE do 1 s. Dłuższa pauza tylko zamierzona i uzasadniona kontekstem” | cisza na końcach klipów przycinana w montażu (cięcie, gdy klatka ≈ ostatnia, SSIM ≥ 0,95); wyjątki w sek. 4 |
| Usta poza oknem | w wielu klipach usta ruszały się wcześniej/później niż okno z promptu (np. UJ5-08: od ok. 0,75 s zamiast 1,50) | audio przesuwane do zmierzonego ruchu ust (bez ponownego generowania) — miejsca wstawienia w sek. 4 |
| „Ty też.” / „Wiem o tym” | nagrania z powtórzeniami odrzucone (STT) | v3 użyta, +6 dB |

---

## 3. Jak ma wyglądać (zasady stałe)

### 3.1 Korytarz (M06)
- Widok podstawowy na PÓŁNOC (`M06…glowny`/`widok_N`): **okna po LEWEJ** (cała ściana, jasne poranne światło), **drzwi sal po PRAWEJ**, poręcz wzdłuż ściany, przy prawej ścianie rząd 3 krzeseł i metalowy wózek; środek korytarza (ok. 3 m) wolny.
- **Kierunek ekranowy:** w ujęciach z boku Aga zawsze **od LEWEJ do PRAWEJ** (na północ), Paweł i studenci **od PRAWEJ do LEWEJ** (CORR w `zbuduj_spec_scena4.py`). W UJ5-04 Aga LEWA, Paweł PRAWA.
- Ujęcia z ruchem w poprzek: kamera przy ścianie z drzwiami, ściśle z boku na ścianę z oknami, ściana równoległa do kadru, wszyscy na środku korytarza (nie przy ścianie).
- Drzwi sali od korytarza: zawiasy PRAWA, klamka LEWA, otwierają się do sali (2.2). Drzwi w finale gładkie BEZ okienka (świadomie jak UJ5-16; referencja M06 ma drzwi z wąską szybką — nie używać jej wyglądu przy tych drzwiach).
- Żadnych napisów, numerów sal, czytelnego tekstu.

### 3.2 Sala pacjenta (M07 w LUSTRZE, decyzja D1)
- **Jedno łóżko**, jasnoniebieska pościel, metalowa rama z barierkami, biała poduszka; wezgłowie przy ścianie NA WPROST (K1), nogi łóżka ku kamerze; łóżko pełnej długości (~2 m, widać zarys nóg i stóp).
- **Drzwi na LEWEJ ścianie** (blisko kamery K1); **okno na PRAWEJ** ścianie; **niebieskie krzesło przy wezgłowiu po lewej** (po stronie drzwi) — NIGDY przy drzwiach.
- **Aga po LEWEJ stronie łóżka, Joanna po PRAWEJ (przy oknie), naprzeciw siebie, na wysokości szyi pacjenta**; nikt nie zmienia strony, Joanna nie chodzi. Wolna podłoga: szeroki pas między ścianą z drzwiami a lewym bokiem łóżka (droga Agi).
- Pacjent leży na plecach, nie siada, nie mówi, usta zamknięte; dokładnie jedna głowa na poduszce.
- Brak monitora w obrazie (sygnał tylko w dźwięku). Brak tekstu na ścianach i tabliczkach.
- **Kamery** (`plansze/S4_plan_sali_pozycje_kamery.jpg`): K1 — plan ogólny od nóg łóżka, wszyscy troje, drzwi z lewej, okno z prawej (użyte w UJ5-07…15a); K2 — Joanna od pasa przez ramię Agi, w tle okno; K3 — Aga od pasa przez ramię Joanny, w tle ściana z krzesłem i wezgłowiem (K2/K3 nieużyte). Dodatkowo kamera na wprost drzwi od środka (UJ5-16).

### 3.3 Postacie i kostiumy (bloki z `zbuduj_spec_scena4.py`)
| Postać | Opis (wg bloków AGA/PAWEL/JOANNA/PAC/STUD) |
|---|---|
| Aga (34) | ciemnobrązowy prosty bob do brody, długi biały fartuch do kolan z bocznymi kieszeniami, przygaszony róż pod spodem, granatowe spodnie, czarne płaskie buty, stetoskop na szyi, identyfikator bez czytelnego tekstu. Kartki wyników w LEWEJ ręce (korytarz) → w UJ5-07 składa je i chowa do LEWEJ kieszeni. Rękawiczki nitrylowe JASNONIEBIESKIE z PRAWEJ kieszeni, zakłada w UJ5-07 (lewa, potem prawa). W UJ5-06c: bez rękawiczek |
| Paweł (38) | potargane ciemnobrązowe włosy, kilkudniowy zarost, zielona bluza chirurgiczna w serek z krótkim rękawem, zielone spodnie, czarne buty, nic w rękach |
| Studenci (3) | dwie młode kobiety z DŁUGIMI włosami w kucykach (ciemny blond, czarne) i młody mężczyzna z krótkimi jasnymi włosami; krótkie białe fartuchy (do bioder/połowy uda — krótsze niż Agi) na jasnoszarych ubraniach, zeszyty; milczą; referencja `media/scena4/referencje/STUDENCI_3_glowny.jpg`. Nikt poza Pawłem w zieleni |
| Joanna (40+) | ciemnobrązowe włosy w niskim koku z kosmykami, jasnoniebieska tunika z okrągłym kołnierzykiem i guzikami, krótki rękaw, jasnoniebieskie spodnie, ręce splecione. Buty: prompt „white clogs”, karta „niebieskie chodaki” — **niezgodność do ujednolicenia** (w finale białe) |
| Pacjent (~45) | szpakowate potargane włosy, siwy zarost, zaczerwienione policzki, półprzymknięte oczy, kremowobiała koszula wiązana przy szyi; SYMETRYCZNA wysypka drobnych matowoczerwonych grudek po OBU stronach szyi, jak w `referencje/PACJENT_45_wysypka_3_4_prawo.jpg`; bez krwi i ran |

### 3.4 Liczba osób w kadrze
UJ5-01: 1 (statysta z promptu się nie pojawił — dopuszczalne) · UJ5-02: 5 na początku, 2 od ok. 5,5–6,5 s · UJ5-04: 2 · UJ5-05: 2, na końcu 0 · UJ5-06c: 1 · UJ5-07…15a: 3 (Aga, Joanna, pacjent) · UJ5-16: 2 (Aga, pacjent), potem 1. Nikt nie wchodzi z zewnątrz.

---

## 4. Audio

Skrypt: `media/scena4/montaz/naloz_glos.py` (słownik `KLIPY`: głośność tła, kwestie z momentem startu mowy w klipie, efekty).
Dźwięk z generatora wyciszony. Tło `media/scena4/audio/S4_tlo_oddzial_bez_buczenia.wav`: **korytarz ×0,8** (UJ5-01, -02, -04, -05, -06c), **sala ×0,25** (UJ5-07…16).
**Monitor** `S4_monitor_sygnal_72_min.wav` ×0,35 od UJ5-07 do końca (syntetyczny, 1 kHz, 72/min).

| Kwestia | Kto | Tekst | Klip @ start mowy w klipie | Czas w scenie (obliczony) | Zmierzony (silencedetect) |
|---|---|---|---|---|---|
| 001 | Paweł | Obiad odpada. Mam operację o czternastej i raport po. | UJ5-02_rozmowa @2,50 | 6,50–9,63 | 6,53–9,58 |
| 002 | Aga | Wiem. Jest zupa w termosie. | UJ5-02_rozmowa @6,30 | 10,30–12,38 | 10,32–12,35 |
| 003 | Paweł | Kochana jesteś. | UJ5-04 @0,75 | 13,15–14,34 | 13,20–14,25 |
| 004 | Aga | Ty też. | UJ5-04 @4,20 (plik od 0,06) | 16,60–17,41 | 16,61–17,37 |
| 005 | Aga | Kiedy pojawiła się wysypka? | UJ5-08 @0,80 | 35,97–37,57 | 36,01–37,54 |
| 006 | Joanna | Wczoraj wieczór. Doktor Bryk — mamy podobny przypadek w sali ósmej. I jeden na izbie przyjęć od rana. | UJ5-09 @0,60 | 38,27–44,95 | ok. 38,4–44,88 |
| 007 | Aga | Wszyscy mężczyźni? | UJ5-10_11 @1,90 | 45,77–47,09 | 45,90–46,96 |
| 008 | Joanna | Tak. | UJ5-10_11 @3,35 | 47,38–47,98 | 47,39–47,74 |
| 009 | Aga | Zgłoś do nadzoru epidemicznego. I zbierz wymazy od wszystkich trzech. | UJ5-13 @0,35 | 53,18–57,51 | 53,27–57,38 |
| 010a | Joanna | Już zleciłam. | UJ5-14 @0,50 | 58,39–59,51 | 58,44–59,29 |
| 010b | Joanna | Pani doktor — myśli pani, że to poważne? | UJ5-14 @2,75 | 60,68–63,15 | 60,75–63,08 |
| 011 | Aga | Nie wiem jeszcze. Dlatego pytam. | UJ5-15a @0,32 | 63,75–66,43 | 63,77–66,34 |

Okna ust w promptach a faktyczny start mowy (różnice skorygowane przesunięciem audio): UJ5-08 okno 1,50 → ust od ok. 0,75; UJ5-09 okno 1,50 → 0,60;
UJ5-10_11 okna 0,50/2,40 → 1,90/3,35; UJ5-13 0,30 → 0,35; UJ5-14 0,30/1,90 → 0,50/2,75; UJ5-15a 0,30 → 0,32; UJ5-02 okna 2,60/6,30 → 2,5/6,3; UJ5-04 0,80/4,30 → 0,75/4,2.

**Efekty (miejsce w klipie → w scenie):**
- kroki studentów `dzwieki_dodatkowe/S2_kroki_sala.mp3` ×0,3 — UJ5-02 od 0 s (4,0 s);
- drzwi `elevenlabs_nowe/efekty/S2_drzwi_otwarcie.mp3` ×0,7 — UJ5-06c @0,95 (23,62) i UJ5-16 @0,45 (66,95);
- drzwi `S2_drzwi_zamkniecie.mp3` ×0,7 — UJ5-06c @5,45 (28,12) i UJ5-16 @4,55 (71,05);
- rękawiczki `audio/S4_rekawiczki_zakladanie.mp3` ×0,6 — UJ5-07 @4,7 (33,37); wariant 2 nieużyty;
- UJ5-15a ma w KLIPY otwarcie drzwi @3,4 s — poza wycinkiem 0–3,25, więc w finale nie słychać.

**Odstępy (zmierzone):** 001→002 0,74 · 002→003 0,85 · **003→004 2,36 (pocałunek — wyjątek uzasadniony)** · 005→006 ok. 0,9 ·
006→007 ok. 1,0 · 007→008 0,43 · **008→009 5,53 (badanie wysypki — wyjątek)** · 009→010a ok. 1,06 · **010a→010b 1,46 (wewnątrz kwestii; Aga rusza do drzwi — wyjątek)** · 010b→011 0,69.
Kontrola końcowa (DECYZJE): STT — wszystkie kwestie w kolejności, każda raz; brak czarnych klatek; szczyt −3,7 dB.
Uwaga: karta zakładała tło ×0,8 przy otwartych drzwiach w scenie wyjścia; w UJ5-16 tło zostało ×0,25 przez cały klip — do rozważenia przy regeneracji (gwar korytarza przy otwartych drzwiach).

---

## 5. Uwagi do regeneracji

### 5.1 Klatki wejściowe — co trzeba zrobić od nowa
| Plik | Pochodzenie | Użycie w finale | Przy regeneracji |
|---|---|---|---|
| `klatki/UJ5-02_start.jpg`, `UJ5-02_koniec.jpg`, `UJ5-04_start.jpg` | Seedream 1708×960 (meta obok) | UJ5-02, UJ5-04, UJ5-05 | czyste — można użyć lub wygenerować w wyższej rozdzielczości tym samym promptem (`media/scena4/prompty/`) |
| `klatki/UJ5-07_start.jpg`, `UJ5-07_koniec.jpg` | Seedream 1708×960 (koniec = edycja startu) | UJ5-07 | czyste |
| `klatki/UJ5-08_start.jpg` (v2) | Seedream 1708×960 | UJ5-08 | czyste |
| `klatki/UJ5-06c_start.jpg` | Seedream 1280×720 (prompt `UJ5-06c_start_prompt.txt`) | UJ5-06c | czyste, ale wejście `UJ5-16_start_lustro.jpg` jest pochodną 480p |
| `klatki/UJ5-09_start.jpg` (= `UJ5-14_start.jpg`) | **ostatnia klatka UJ5-08, 854×480** | UJ5-09, UJ5-10_11, UJ5-13, UJ5-14 | **odtworzyć jako czystą klatkę Seedream** (ten sam kadr K1 i pozycje), wyższa rozdzielczość |
| `klatki/UJ5-15_start.jpg` | **ostatnia klatka UJ5-14, 854×480** (= `plansze/ciaglosc/UJ5-14_ostatnia_klatka.jpg`) | UJ5-15a | odtworzyć jako czystą klatkę (Aga przy zamkniętych drzwiach, dłoń na klamce, Joanna i pacjent na miejscu) |
| `klatki/UJ5-15_cel_drzwi_otwarte.jpg` | 854×480; obok wersja `_1280.jpg` | UJ5-15a (last_frame) | otwarcia z 15a nie używamy — przy regeneracji klatka docelowa zbędna, jeśli 15a kończy się na ręce na klamce |
| `klatki/UJ5-16_start.jpg` | 854×480, bez .meta.json — pochodzenie **BRAK DANYCH** | UJ5-16 | odtworzyć w Seedream w wyższej rozdzielczości: drzwi na wprost, zawiasy L, klamka P, Aga tyłem z LEWĄ dłonią na klamce (od góry), pacjent i krzesło przy wezgłowiu w kadrze |
| `klatki/UJ5-10_start.jpg`, `UJ5-11_start.jpg`, `UJ5-13_start.jpg`, `UJ5-15b_start.jpg` | ostatnie klatki 480p (łańcuch) | tylko klipy odrzucone | nie używać |

Zasady: łańcuch ostatnia→pierwsza klatka najwyżej 2–3 ogniwa (§17); każda nowa klatka i plansza zawiera **wszystkie osoby obecne w danym kadrze** (lekcja z pustego łóżka) i krzesło przy wezgłowiu; przed klipem plansza z kadrami co 1 s i akceptacja właściciela (§16).

### 5.2 Fragmenty promptów do wzmocnienia
- Drzwi: pełne reguły z 2.2 i 2.4 (strona zawiasów i klamki dla danej strony drzwi, kierunek otwierania, „NO door closer”, która ręka, klamka wewnętrzna vs ZEWNĘTRZNA, chwyt od góry). Zawsze kamera na wprost drzwi; w ujęciu bocznym kończyć na ręce na klamce i ciąć (§18).
- Rękawiczki: rozstrzygnąć D3 i opisać spójnie w UJ5-14, -15a, -16 (obecnie sprzeczność z D3).
- Krzesło: „the blue chair stays at the head of the bed on the left for the whole clip, nobody moves it” w każdym ujęciu sali i w UJ5-16.
- Druga postać: „nobody else enters” okazało się za słabe (15b) — dodać liczbę osób w każdej fazie klipu i „no other person appears in the doorway or in the corridor”.
- Głowy: blok ONE + dla pacjenta „exactly ONE head, on the pillow at the far end of the bed”.
- UJ5-02: dłuższy klip albo mniej akcji przed końcem (skok do klatki końcowej przy 8,5 s).
- Joanna: ujednolicić kolor butów (prompt „white clogs” vs karta „niebieskie chodaki”).
- Wygląd drzwi: jeden opis drzwi sali (gładkie, jasnoszare, bez okienka, dźwignia) we WSZYSTKICH ujęciach, także w K1 (UJ5-07…15a) — w finale wygląd drzwi różni się między ujęciami (tolerowane, do poprawy).

### 5.3 Otwarte sprawy
1. D3 (rękawiczki zdjęte przed wyjściem) — niezrealizowane; potrzebna decyzja: wykonać czy zmienić.
2. D4 (UJ5-12a + UJ5-12b) — niezrealizowane; badanie w planie K1 w UJ5-10_11. Decyzja przy regeneracji.
3. K2/K3 z planu sali niewykorzystane — dialog w sali w jednym statycznym kadrze K1 (wynik decyzji o ciągłości z ostatniej klatki); czy w wyższej jakości wprowadzić przeciwujęcia — do decyzji.
4. UJ5-16: chwyt klamki i klamka zewnętrzna (§18 uzupełnienie) — do naprawy.
5. Pochodzenie `klatki/UJ5-16_start.jpg` — BRAK DANYCH.
6. Gwar korytarza przy otwartych drzwiach w UJ5-16 (tło ×0,25 zamiast ×0,8) — do rozważenia.

## 6. Zmiana na następne wersje (właściciel 2026-12-06, ECHO-107)

- **UJ5-04 „Kochana jesteś.”:** Paweł nie tylko całuje Agę w czoło, ale też delikatnie obejmuje ją jedną ręką za ramię (bark). Polecenie w `media/scena4/zbuduj_spec_scena4.py` uzupełnione: „gently puts ONE arm around the shoulders of Aga (his hand rests lightly on her far shoulder) … then lets go of her shoulder”. Zaakceptowany klip zostaje bez zmian (tylko do następnych wersji). `PROMPTY_sceny_4.md` pokazuje polecenie wysłane dla przyjętego klipu, więc tego zdania tam nie ma. Przy regeneracji klatkę startową `UJ5-04_start.jpg` zostawić; objęcie zaczyna się w 2,3 s.
- Scenariusz E01 (scena 4) uzupełniony o tę zmianę i o całą inscenizację z produkcji.

## 7. Rękawiczki przy wyjściu (właściciel 2026-12-06, odpowiedź 6B, ECHO-110)

- Przy najbliższym generowaniu: Aga zdejmuje rękawiczki poza kadrem, zanim podejdzie do drzwi, i wychodzi z gołymi rękami. Scenariusz uzupełniony.
- Wyjście Very w prawo w scenie 3 (4A) zostaje w filmie bez zmian.

## 8. UJ5-04 v2 — czułe objęcie (ECHO-117)
- Treść ujęcia jak w `media/scena4/zbuduj_spec_scena4.py` (UJ5-04): 2,3–3,9 s Paweł przysuwa się, obejmuje JEDNYM ramieniem jej bark, przyciąga ją łagodnie i całuje w czoło; ona się wtula; do 3,9 s prostuje się, ręka zsuwa się z barku. NIE sztywno, NIE na odległość.
- Wynik: `wideo/UJ5-04_pocalunek_v2.mp4` (kontrola: objęcie 1,75–4,25 s, pocałunek 2,5–3,75 s). Montaż: cięcie 0–5,64 s, w scenie 12,40–18,04 s; głos 003 przy 0,75 s, 004 przy 4,2 s (bez zmian względem v1).
- **Zaakceptowane przez właściciela (ECHO-119):** „Poprawka sceny cztery wyszła super. Możesz zastosować.” — v2 wpięte do `SCENA4_FINAL_wideo_audio.mp4` (klatki 298–432 podmienione, długość 72,512 s bez zmian) i do złożenia 0-3-1-2-4.
