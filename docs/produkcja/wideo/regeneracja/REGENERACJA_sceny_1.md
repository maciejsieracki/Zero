# Scena 1 (E01 ADAM, Nowy Świat — Michał i Karolina) — poprawki i zasady na ponowne generowanie

Cel: przy ponownym generowaniu w wyższej jakości nie powtórzyć żadnego błędu, który już poprawialiśmy, i zachować wszystko, co właściciel przyjął.
Dosłowne polecenia przyjętych klipów: `PROMPTY_sceny_1.md` (nie kopiuję ich tutaj). Polecenia wersji odrzuconych są w historii gita: `git show <commit>:media/scena1/spec_scena1_flash480.json` (commity w tabeli 2a).
Źródła: `media/scena1/`, `ROZPISKA_sceny_1_czasy_z_audio.md`, `PLAN_sceny_0_1_2_do_akceptacji.md`, `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`, commity i wpisy ECHO-084…102 w `autobot/DECYZJE.md`.
Oznaczenia: **[W]** = uwaga lub decyzja właściciela (cytat); **[O]** = moja obserwacja przy przeglądzie, właściciel jej nie zgłaszał (do potwierdzenia).

---

## 0. Status

> **Stan na 2026-12-07 (ECHO-148):** tabela niżej opisuje v17 (historycznie). Poprzednia zaakceptowana wersja to **v19** (sekcja 7). W odcinku od ECHO-149 jest **v21 z przytuleniem** (`media/scena1/SCENA1_wideo_audio_v21_audio_v10.mp4`, 81,0 s) — sekcja 8.

| Pole | Wartość |
|---|---|
| Plik końcowy (roboczy) | `media/scena1/SCENA1_wideo_audio_v17.mp4` |
| Kopia do oglądania | `media/E01_ADAM_do_testow/E01_SCENA01_ADAM_Nowy_Swiat_Michal_i_Karolina.mp4` (identyczna, ta sama suma MD5) |
| Długość, format | 76,5 s; 854×480, 24 kl./s; H.264 CRF 23 + AAC 160 kb/s |
| Audio | `media/scena1/SCENA1_audio_pod_wideo_v6.mp3` (+ `.json`) |
| Klipy montażu | `media/scena1/montaz_v17/` (c1…c78, przycięte, bez dźwięku) + `lista_concat_v17.txt` + `README.md` z poleceniem ffmpeg |
| Generator | Seedance 2.5 Flash (`dreamina-seedance-2-5-flash-261115`), 480p, 16:9, styl ANIME, tryb referencji (obrazy; w K04–K06 także audio) |
| Akceptacja | 2026-12-05, ECHO-101 → ECHO-102. Po v17 właściciel nie zgłosił uwag do sceny 1 i polecił: „Pamiętaj, żeby zapisać wszystkie poprawki, które mieliśmy i błędy, które wykryliśmy oraz rozwiązania […] Zapisz wszystko i przechodzimy do sceny drugiej.” oraz „połącz mi w jeden klip scenę zero i scenę pierwszą” (ECHO-102). Jawnego słowa „akceptuję”: BRAK DANYCH. v17 to wersja wskazana w `media/E01_ADAM_do_testow/README.md`. |
| Wersje pośrednie | v1–v13 i v17 w repozytorium; v14 i v16 nie zapisane (ECHO-101: „v16 pośrednia”); v15 zastąpiona przez v17 w commicie `3c2c9bf`. |

---

## 1. Kolejność montażu (stan końcowy v17)

Zakresy z `montaz_v17/README.md`; potwierdzone: cięcia wykryte w 9 / 15 / 19 / 39 / 61 / 66,5 s, a pierwsza klatka każdego `c*.mp4` zgadza się z klatką 0 klipu źródłowego (PSNR 46–48 dB).

| # | Ujęcie | Plik źródłowy | Zakres w klipie (s) | Czas w scenie (s) | Plan / kamera / kąt | Tryb i obrazy wejściowe | Polecenie |
|---|---|---|---|---|---|---|---|
| 1 | K01 ulica z góry, tramwaj | `wideo/S1-K01.mp4` (9,04 s) | 0–9,0 | 0–9 | wysoki plan ogólny, kamera zjeżdża do poziomu ulicy (od ok. 7 s) | referencja: `media/referencje/miejsca/M01_NOWY_SWIAT_SZYNY_POZIOME_widok_N.jpg` | [PROMPTY_sceny_1.md#s1-k01](PROMPTY_sceny_1.md#s1-k01) |
| 2 | K02 dwójka na murku, patrzą na siebie | `wideo/S1-K02.mp4` (6,04 s) | 0–6,0 | 9–15 | plan średni, dwójka, statyczna | `MICHAL_22_glowny.jpg`, `KAROLINA_19_glowny.jpg`, `M01_NOWY_SWIAT_MUREK_glowny.jpg` | [#s1-k02](PROMPTY_sceny_1.md#s1-k02) |
| 3 | K03 insert: dłoń Karoliny chwyta sweter obok dinozaura | `wideo/S1-K03.mp4` (4,04 s) | 0–4,0 | 15–19 | zbliżenie piersi Michała (twarz poza kadrem), bardzo wolny najazd | `MICHAL_22_glowny.jpg`, `KAROLINA_19_glowny.jpg` | [#s1-k03](PROMPTY_sceny_1.md#s1-k03) |
| 4 | K04 dialog o swetrze, śmiech, telefon wibruje | `wideo/S1-K04.mp4` (20,06 s) | 0–20,0 | 19–39 | plan średni, dwójka, statyczna, jedno ujęcie | jak K02 + audio: `media/test_scena1/ref_audio/karolina_ref.mp3`, `michal_ref.mp3` | [#s1-k04](PROMPTY_sceny_1.md#s1-k04) |
| 5 | K05 „Moja mama”, rozmowa z Martą, Michał wstaje | `wideo/S1-K05.mp4` (22,08 s) | 0–22,0 | 39–61 | j.w. | j.w. | [#s1-k05](PROMPTY_sceny_1.md#s1-k05) |
| 6 | K06 „kawa po wykładzie”, wstają | `wideo/S1-K06.mp4` (8,06 s) | **0–5,5** (przycięty) | 61–66,5 | j.w. (Michał stoi) | j.w. | [#s1-k06](PROMPTY_sceny_1.md#s1-k06) |
| 7 | K0708 idą, stają przy torach, tramwaj, przechodzą przez tory | `wideo/S1-K0708.mp4` (10,04 s) | 0–10,0 | 66,5–76,5 | szeroki, statyczny, od tyłu 3/4, nowy kąt (widok S lokalizacji) | `MICHAL_22_glowny.jpg`, `KAROLINA_19_glowny.jpg`, `M01_NOWY_SWIAT_MUREK_widok_S.jpg` | [#s1-k0708](PROMPTY_sceny_1.md#s1-k0708) |

Uwaga do `PROMPTY_sceny_1.md`: sekcje **S1-K07** (= `S1-K07.mp4`, identyczny z `S1-K07_v8_widok_S_ida_do_konca.mp4`) i **S1-K08** (druga wersja K08) dotyczą klipów, które **nie weszły** do v17 — zastąpiło je jedno ujęcie K0708 (ECHO-099). Nie generować ich ponownie jako osobnych ujęć.

Polecenia K04–K06 w specyfikacji są te same, z których powstały przyjęte klipy (bez zmian od commitu `84290de`); K02, K03, K01, K0708 — ostatnia zmiana polecenia w tym samym commicie co przyjęty klip.

---

## 2. Rejestr poprawek

### 2a. Każda odrzucona wersja i uwaga właściciela

| # | Ujęcie / wersja (plik archiwalny) | Co było źle | Decyzja właściciela (cytat, ECHO) | Jak rozwiązano | Co MUSI zostać przy regeneracji |
|---|---|---|---|---|---|
| 1 | całość, v1 (`SCENA1_wideo_audio_v1.mp4`, 79 s) | Głosy nie trafiały w usta: „Czasem na dialogi Michała chodzi film i mówi Karolina i na odwrót wszystko jakoś dziwnie przesunięte.” | **[W] ECHO-088:** „Musisz teraz przesunąć audio w stosunku do tego filmu, ponieważ nie będziemy generować kolejnego filmu, bo jest to drogie” | Pomiar ruchu ust w K04–K06, linie ElevenLabs przyspieszone `atempo` 1,0–1,3 i ułożone pod usta (`SCENA1_audio_pod_wideo_v1` → v6). | Przy regeneracji odwrócić kolejność: **najpierw wideo, potem audio** (ECHO-099) albo okna mowy w poleceniu = mowa netto nagrania (ECHO-100, §9). Bez przyspieszania dialogów. |
| 2 | K02 v1 (`S1-K02_v1_wskazuje_dinozaura.mp4`) | Michał wskazuje palcem dinozaura na swetrze — „dziwnie wygląda” (ECHO-088). | **[W] ECHO-089:** „niech Michał nie pokazuje palcem na tego dinozaura, tylko niech sobie na początkowej scenie siedzą spokojnie i patrzą na siebie […] Nie cały film, tylko te wycinki.” | K02 od nowa (0,41 USD, commit `2016bb6`): siedzą spokojnie, ok. 1,5 s odwracają głowy do siebie, kontakt wzrokowy do końca; w poleceniu: „Nobody points at anything, nobody touches or gestures at the sweater, no pointing gestures at all.” | Zdanie-strażnik „does not point” w każdym ujęciu ze swetrem. Początek sceny: spokój, patrzą na siebie. |
| 3 | K07 v1 (`S1-K07_v1_dinozaur_nagle.mp4`) | Na końcu dinozaur „nagle” pojawia się na plecach Michała, którego wcześniej tam nie było. | **[W] ECHO-089:** „Ten dinozaur też niech będzie na plecach, tylko żeby był na wszystkich scenach.” **[W] ECHO-090:** „znowu na końcu pojawia się ten dinozaur nagle nie wiadomo skąd, więc niech będzie od początku zawsze na każdej scenie na tylnym […] mała naszywka tego dinozaura takiej samej wielkości jak z przodu.” | Kanon: naszywka z przodu **i** na plecach (scenariusz SC l. 73). K07 od nowa z naszywką widoczną w każdej klatce (0,34 USD, commit `1abe4b8`). | Naszywka dinozaura w okularach z przodu i na plecach, ta sama wielkość, w KAŻDYM poleceniu i każdym ujęciu (instrukcja §2). |
| 4 | K06 (pełne 8 s) | Klip kończył się widokiem Michała od tyłu **bez** naszywki — źródło „pojawiania się znikąd”. | ECHO-090 (odczyt orkiestratora, bez sprzeciwu właściciela): przyciąć zamiast generować. | K06 przycięty do 0–5,5 s (koniec kwestii Karoliny, przed obrotem plecami); scena 79 → 76,5 s; audio przeliczone (`pod_wideo_v2`). | Przy regeneracji K06 wygenerować tak, żeby nie trzeba było ciąć: jeśli pokazuje plecy — naszywka na plecach; długość pod rzeczywistą akcję. |
| 5 | K03 v1 (`S1-K03_v1_bez_dotyku.mp4`) | Insert swetra bez dotyku. | **[W] ECHO-090:** „zanim Karolina pyta się, skąd ty coś takiego masz, musi być na początku element taki, że dotyka tego jego swetra w pobliżu tego dinozaura. Tak chwyta swetr w ręce” | K03 od nowa (0,27 USD): dłoń Karoliny (zielony rękaw, bez pierścionków) wchodzi z prawej ok. 0,6 s, 1,2–3,5 s szczypie i ciągnie dzianinę obok dinozaura; dinozaur cały czas widoczny. Dotyk jest w osobnym ujęciu PRZED K04 (nie w trakcie kwestii). | Dotyk swetra przed pytaniem „Skąd ty w ogóle masz takie rzeczy.”; dinozaur nie zasłonięty dłonią. |
| 6 | K07 v2 (`S1-K07_v2_blisko_od_tylu.mp4`) | Po „Kawa po wykładzie” cięcie wygląda jak urwana klatka (ten sam punkt widzenia, postacie tylko „skaczą”). | **[W] ECHO-091:** „musisz to dać całkowicie z innego ujęcia, bo to wygląda jakby przerwana klatka. […] trochę bardziej z lewej lub trochę bardziej z prawej lub trochę z dalsza” | K07 od nowa: szeroki plan z dalsza, od lewej, 3/4 od tyłu (0,34 USD). | Cięcie po K06 = **inny kąt** (instrukcja §3), nie tylko inna odległość. |
| 7 | K07 v3 (`S1-K07_v3_wide_z_lewej.mp4`) | Nadal wygląda jak przeskok. | **[W] ECHO-093:** „Ten kadr musi być dalszy, bo nadal wygląda jak przeskok. Dwa razy dalej musi być ujęcie kamerą […] przesunięte trochę bardziej w lewą stronę.” | Kolejny K07 (0,34 USD); „dwa razy dalej” osiągnięte częściowo (postacie ok. 1/3 wysokości kadru). | Słowne „dalej / bardziej w lewo” jest słabe — model trzyma się referencji miejsca (lekcja z #10). |
| 8 | K07 v4 (`S1-K07_v4_dalej_z_lewej_nadal_ucieta.mp4`) | „Dalej wygląda jak ucięcie kadru.” | **[W] ECHO-095:** „Ten kadr musi być totalnie przesunięty w lewo i odległość dwukrotnie większa niż obecnie.” | K07: ekstremalnie daleki plan z lewego końca ulicy, postacie ok. 1/10 kadru (0,3391 USD). | Proporcja postaci w kadrze podawana liczbowo („about one eighth of the frame height”). |
| 9 | K07 v5 (`S1-K07_v5_daleko_za_murkiem_znikaja.mp4`) | Postacie idą za murkiem i znikają w ostatniej klatce. | **[W] ECHO-096:** „sam kadr i odległość jest już okej, ale trzeba poprawić, żeby szli po prawej, po lewej stronie murku i szli do samego końca, a nie znikali na samym końcu.” oraz „upewnij się, żeby […] sweat z tyłu, jak i wszystkie elementy zostały bez zmian.” | K07 z tym samym kadrem: postacie na bruku po stronie ulicy, przed murkiem, widoczne od stóp do głów, do ostatniej klatki (0,3391 USD). | Strona murku (street side, przed nim, nigdy za nim), „fully visible head to feet in every frame”, „remain clearly visible in the very last frame, do NOT disappear/fade out”. |
| 10 | K07 v6 (`S1-K07_v6_ten_sam_punkt_widzenia.mp4`) | Kamera faktycznie nieprzesunięta (ten sam punkt widzenia). | **[W] ECHO-097:** „kamera musi przesunąć się o sześćdziesiąt stopni w lewo […] Po drugie muszą być po prawidłowej stronie murku.” | Zmiana zdjęcia miejsca na inny widok tej samej lokalizacji. | Zmianę kąta robi się **zmianą referencji miejsca** (`_widok_N/E/S/W`), nie słowami. |
| 11 | K07 v7 (`S1-K07_v7_bez_referencji_inne_kamienice.mp4`) | Próba bez zdjęcia miejsca: inne, szare kamienice i szyldy. | **[W] ECHO-097:** „Zdjęcie referencyjne powinno być podobne, ale na podstawie tego zdjęcia ma wygenerować inne ujęcie, żeby znowu nie pojawiły się inne kamienice i inne szyldy.” | Referencja `M01_NOWY_SWIAT_MUREK_widok_S.jpg` + „keep EXACTLY the same buildings, shop fronts and signs (Bookshop, Cafe, Pharmacy) … do not invent other buildings or signs”. | NIGDY nie usuwać referencji miejsca. |
| 12 | K07 v8 = `S1-K07.mp4` (`S1-K07_v8_widok_S_ida_do_konca.mp4`) | Przyjęty w v11 (ECHO-097); później zastąpiony przez K0708 (#14). | — | — | — |
| 13 | K08 v1 (`S1-K08_v1_tramwaj_skreca_poprzeczny_murek.mp4`) | Sam tramwaj po zniknięciu postaci; poprzeczny murek, tramwaj skręca w lewo przez budynki. | **[W] ECHO-098:** „ten murek poprzeczny nie powinien tam być, bo przecież w tej scenie za tym murem były tory tramwajowe […] ten tramwaj musi jechać na wprost, a nie skręcać w lewo przez budynki.” „Zmienimy tylko i wyłącznie tą scenę” | K08 od nowa z widokiem S (ten sam kąt co K07), tory prosto przez cały kadr, „does NOT turn, does NOT curve, does NOT drive through … any building” (0,3391 USD). Murek na pierwszym planie widoku S zostawiony jako część lokalizacji (odczyt orkiestratora). | Tramwaj jedzie prosto po torach; tor w kadrze musi biec na wprost. |
| 14 | K07+K08 → K0708 v1 (`S1-K0708_v1_stoja_do_konca.mp4`) | Najpierw (v12) cięcie K07→K08 i „znikanie” postaci. Potem w jednym ujęciu postacie stały do końca, choć tramwaj już przejechał. | **[W] ECHO-099:** „Jedynie co mi nie pasuje to to znikające […] oni idą i zatrzymują się, bo jedzie tramwaj. Tramwaj przejeżdża, oni stoją czekając aż przejedzie tramwaj i tak kończy się scena, ale nie znikają nigdzie”. **[W] ECHO-101:** „Zaczynają przechodzić przez ulicę jak tylko troszkę ich tramwaj minie, a nie czekają aż cały przejedzie, tak ludzie robią.” „Tramwaj musi dosłownie minąć ich troszkę.” | v1 (0,6753 USD) = moje błędne odczytanie („stoją do końca”). Końcowy K0708 (0,6753 USD): idą 0–4 s, stają przy torach ok. 4 s, tramwaj od ok. 4,5 s, tył mija ich ok. 7–7,5 s, od razu przechodzą przez tory, widoczni do końca, tramwaj wyjeżdża ok. 9 s. | Jedno ujęcie zamiast dwóch; podać sekundę, w której tył tramwaju mija postacie, i że ruszają „immediately … the moment the rear has just gone past them … They do not wait for the tram to leave the frame”. |
| 15 | K01 v1 (`S1-K01_v1_murek_wyrasta_za_tramwajem.mp4`) | Między 6 a 8 s za tramwajem „wyrasta” murek; tramwaj wygląda, jakby przejeżdżał przez murek. Przyczyna: murek był na referencji `M01_NOWY_SWIAT_MUREK_widok_N.jpg`. | **[W] ECHO-100:** „Tego murka tam w ogóle nie powinno być.” „wygeneruj wszystko pierwszej sekundy do momentu aż się pojawia Michał […] Tu nie można oszczędzać, bo to spiesza scena i zaraz ktoś będzie mówił, że AI.” | Nowa referencja **bez murka** `M01_NOWY_SWIAT_BEZ_MURKA_widok_N.jpg` (Seedream, ok. 0,04 USD; `spec_ref_K01_bez_murka.json`) i cały K01 od nowa (0,6081 USD). W poleceniu: „there is NO stone wall anywhere in this shot … nothing grows or appears out of the ground”. | Najpierw poprawić REFERENCJĘ, potem wideo (§10). W K01 nie ma żadnego murka od 0 do 9 s; pierwszy murek dopiero w K02. |
| 16 | K01b v1 (`S1-K01b_v1_kontynuacja_odrzucona.mp4`, 4 s) | Kontynuacja od klatki 5 s (`klatki/K01_klatka_5s.jpg`, z K01 v1) zostawiała murek od początku. | ECHO-100 (wynik): odrzucona; właściciel chciał całego ujęcia od nowa. | — (0,27 USD stracone) | Kontynuacja `first_frame` dziedziczy błąd z klatki — nie łatać, przerobić cały klip. |
| 17 | K01 v2 (`S1-K01_v2_tramwaj_obok_szyn.mp4`, był w v15) | Tramwaj jedzie obok szyn. | **[W] ECHO-101:** „nadal tramwaj nie jedzie po torach, tylko po szynach, tylko gdzieś koła idą na beton” | Druga próba z dopiskiem „TRAM ON RAILS” na tej samej referencji → v3. | — |
| 18 | K01 v3 (`S1-K01_v3_kola_na_bruku.mp4`) | Koła na bruku. Przyczyna: szyny na referencji biegną ukośnie, tramwaj w wideo jedzie poziomo. | ECHO-101 (j.w.). | Nowa referencja `M01_NOWY_SWIAT_SZYNY_POZIOME_widok_N.jpg` (Seedream 0,043 USD, `spec_ref_K01_szyny_poziome.json`): jeden wyraźny tor z dwóch szyn poziomo przez cały kadr, równolegle do fasady, brak ukośnych szyn, brak murka. K01 od nowa (0,6081 USD). | Tor na referencji równoległy do kierunku jazdy; w poleceniu blok „TRAM ON RAILS” (oba wózki na szynach w każdej chwili, nie skręca, nie zmienia pasa). Po generacji powiększyć dół kadru (koła). |

Kolejność wpisów ECHO o numerach wersji K01 v2/v3 w ECHO-101 jest opisana niejednoznacznie; przypisanie wyżej potwierdzają rozmiary plików (v2 = 5 097 414 B = K01 z v15, commit `d013d01`).

Koszt wersji odrzuconych (z ECHO): K07 ×7 ok. 2,37 USD, K01 ×3 + K01b ok. 2,09 USD, K0708 v1 0,68 USD, K02/K03/K08 v1 ok. 1,01 USD (pierwsze generowanie, kwoty z rozpiski: 0,40 + 0,27 + 0,34), referencje M01 ok. 0,08 USD.

### 2b. Usterki przyjęte bez poprawki — naprawić przy regeneracji

| Usterka | Źródło | Status | Przy regeneracji |
|---|---|---|---|
| Różne tła w K04 / K05 / K06 (K04: ściana budynku z oknami; K05: witryna sklepu i drzwi; K06: ulica pod słońce) | **[W]** ECHO-088: „Otwarte (do późniejszej zmiany, nie teraz)”; instrukcja §2: „Problem otwarty” | tolerowane | Ten sam widok referencji i ta sama oś kamery w K02, K04–K06; ewentualnie wspólna klatka startowa (czysta, nie z łańcucha). |
| Napis „Bukinatary” na szyldzie w K05 | **[W]** ECHO-088 (otwarte) | tolerowane | Szyldy bez czytelnego tekstu albo dokładnie te z referencji (Bookshop/Cafe/Pharmacy). |
| Błysk na okularach dinozaura w K03 (ok. 2,5 s klipu) | ECHO-090: „Znany artefakt” | tolerowane | Sprawdzić klatki K03 co 0,25 s. |
| Dialogi przyspieszone `atempo` do 1,3× (np. „Skąd ty…” 1,30; „Moja mama.” 1,30; „No weź, odbierz.” 1,30) | **[W]** ECHO-099: „niektóre dialogi przyspieszasz” | przyjęte w scenie 1, zakazane dalej | Wideo-najpierw lub okna mowy netto; tempo 1,0–1,05 (§9). |
| K06 przycięty (5,5 s z 8 s) | ECHO-090 | przyjęte | Patrz 2a #4. |
| **[O]** Inny typ tramwaju: w K01 żółty, stary tramwaj („yellow Warsaw tram”), w K0708 nowoczesny srebrno-biały („modern tram”) | arkusz klatek v17 | nie zgłaszane | Ustalić jeden tramwaj (najlepiej obraz referencyjny pojazdu) i opisać go tak samo w K01 i K0708. |
| **[O]** Strony postaci: w ujęciach od przodu (K02–K06) Michał po LEWEJ kadru; w K0708 (od tyłu) polecenie też każe mu być po LEWEJ — fizycznie oznacza to zamianę stron między ujęciami | polecenia K04–K06 i K0708 | nie zgłaszane | Zdecydować świadomie (oś akcji, rejestr ECHO-103): albo Michał po prawej w widoku od tyłu, albo pokazać, że zamieniają się stronami przy wstawaniu. |
| **[O]** Polecenia K02, K04–K06 mówią „exactly ONE cartoon dinosaur … (on the chest)” — w świetle kanonu z ECHO-089/090 (druga naszywka na plecach) zdanie jest sprzeczne | polecenia | nie zgłaszane | Pisać: „one dinosaur patch on the chest and one same-size patch on the back”. |
| **[O]** Brak efektu przejazdu tramwaju zsynchronizowanego z K01 i K0708 (jest tylko tło „ulica Warszawa tramwaj”) | `SCENA1_audio_pod_wideo_v6.json` | nie zgłaszane | Do decyzji: dźwięk przejazdu na zmierzone klatki. |
| **[O]** K02, K04, K05, K06 to ten sam plan średni z tej samej strony (4 kolejne ujęcia) | §11 instrukcji (zasada od sceny 2) | właściciel kazał zmieniać kadry „w innych scenach” (ECHO-101) | Do decyzji właściciela, czy przy regeneracji wprowadzić zmienne plany także w scenie 1. |

---

## 3. Jak ma wyglądać (zasady sceny)

### Geografia i referencje miejsca (M01 Nowy Świat, murek przed budynkiem uniwersytetu)
| Ujęcie | Referencja miejsca | Co na niej poprawiono / co ma być |
|---|---|---|
| K01 | `M01_NOWY_SWIAT_SZYNY_POZIOME_widok_N.jpg` (pochodna `M01_NOWY_SWIAT_BEZ_MURKA_widok_N.jpg` ← `M01_NOWY_SWIAT_MUREK_widok_N.jpg`) | **Bez murka** (ECHO-100), **jeden tor poziomo** przez cały kadr, równolegle do fasady (ECHO-101). Kamienice, szyldy (Cafe, zielony szyld), te same drzwi ze schodkami. Ruch: tramwaj ok. 3–7 s z lewej do prawej po torze; przechodnie z kawą, rowery, pies; od ok. 7 s kamera na poziomie ulicy. |
| K02, K04, K05, K06 | `M01_NOWY_SWIAT_MUREK_glowny.jpg` | Niski szary kamienny murek przed budynkiem uniwersytetu; siedzą na murku. Uwaga: ta referencja ma ukośne szyny — przy ujęciach z tramwajem jej nie używać. |
| K03 | brak referencji miejsca (insert swetra) | — |
| K0708 | `M01_NOWY_SWIAT_MUREK_widok_S.jpg` | Nowy kąt po cięciu (ok. 60° w lewo wg ECHO-097). Te same budynki i szyldy (Bookshop, Cafe, Pharmacy), murek na pierwszym planie, tory prosto przez cały kadr przed witrynami, nic ich nie przecina. |

- Kierunek ruchu: tramwaj zawsze z **lewej do prawej**, prosto po torze, nie skręca (K01, K0708).
- Postacie w K0708 idą **od kamery**, po bruku po stronie ulicy przed murkiem (nigdy za nim), ok. 1/8 wysokości kadru.

### Oś akcji
- Michał zawsze po **LEWEJ** kadru, Karolina po **PRAWEJ** (wszystkie polecenia, także K0708) — patrz uwaga [O] w 2b.
- Image 1 = Michał, Image 2 = Karolina, Image 3 = miejsce; w K04–K06: Karolina = głos z Audio 1, Michał = głos z Audio 2.

### Stroje (z obrazów referencyjnych — `media/referencje/postacie/`)
- **Michał** (`MICHAL_22_glowny.jpg`, `_tyl.jpg`, `_sylwetka.jpg`): jasnożółty sweter w warkocze, z przodu zielony dinozaur w okrągłych okularach, **na plecach taki sam dinozaur tej samej wielkości** (referencja `_tyl` to pokazuje); ciemnobrązowe spodnie, brązowe buty, brązowe włosy. Nie wskazuje dinozaura.
- **Karolina** (`KAROLINA_19_glowny.jpg`, `_tyl.jpg`, `_sylwetka.jpg`): ciemne włosy do ramion, oliwkowozielona kurtka na kremowej bluzce, jasne (kremowe) spodnie, jasne buty; dłonie bez pierścionków.
- Przy widoku od tyłu (K0708) dodać referencje `_tyl` obu postaci (dziś podawane są tylko `_glowny`).

### Rekwizyty i ciągłość
- Naszywka dinozaura: przód + plecy, w każdym klipie i każdym poleceniu („visible in every frame”).
- Telefon Karoliny: leży na murku obok niej (K04), ok. 19,2 s klipu K04 zapala się i wibruje; w K05 odbiera ok. 5,5 s, rozłącza ok. 19,0 s i chowa.
- W K04 po śmiechu Michał bierze Karolinę za rękę; w K05 od 20 s Michał wstaje i podaje rękę; w K06 Karolina bierze rękę i wstaje; w K0708 idą trzymając się za ręce.

### Liczba osób i widoczność
- K02–K06: dokładnie dwie osoby (Michał, Karolina). K01: przechodnie na chodniku (kobiety i mężczyźni). K0708: tylko Michał i Karolina, plus tramwaj.
- Postacie w szerokich planach widoczne **od stóp do głów w każdej klatce, do ostatniej**; nie znikają, nie wychodzą z kadru, nie wtapiają się.

### Kamera
- K02–K06: statyczna, plan średni, „Single continuous shot without camera cuts, no zoom changes”.
- Cięcie K06 → K0708: inny kąt (inna referencja widoku), nie ten sam punkt widzenia.
- K0708: jedno ujęcie 10 s, statyczne, bez cięcia (zastępuje K07 + K08).

### Zachowanie ludzi
- Mowa: tylko mówiący rusza ustami, słuchacz ma usta zamknięte; Marta słyszalna tylko z telefonu (nikt w kadrze nie mówi, Karolina słucha z zamkniętymi ustami).
- Śmiech: Karolina cicho, przez uśmiech („z drobnego żartu”); Michał w K04 cicho, krócej, po niej; w K0708 Michał **nie** śmieje się na głos, tylko uśmiecha się i rozkłada ręce.
- Przy torach: stają, bo jedzie tramwaj; ruszają przez tory, gdy tylko tył tramwaju ich minie.

---

## 4. Dźwięk

Plik końcowy: `media/scena1/SCENA1_audio_pod_wideo_v6.mp3` (76,5 s), skrypt `narzedzia/zloz_audio_scena1_pod_wideo.py` (moduł `narzedzia/zloz_audio_scen.py`). Dźwięk Seedance usunięty ze wszystkich klipów (w K04–K06 służył tylko do pomiaru). Nagrania głosów: `media/elevenlabs_historia/NNN_*.mp3`, nowe: `media/elevenlabs_nowe/`.

### Kwestie i efekty (czasy w scenie, v6)
| Start (s) | Kto | Tekst / efekt | Plik | Tempo / obróbka |
|---|---|---|---|---|
| 19,40 | Karolina | „Skąd ty w ogóle masz takie rzeczy.” | 006 | ×1,30 |
| 21,60 | Michał | „Mama kupiła na świętego Mikołaja. Powiedziałem, że ładny.” | 008 | ×1,25 |
| 26,05 | Karolina | „Mikołaj przynosi dzieciom do szóstego roku życia.” | 012 | ×1,15 |
| 29,60 | Michał | „A mi przynosi do teraz, bo mama mówi, że jestem grzeczny.” | 016 | ×1,17 |
| 33,30 | efekt | śmiech Karoliny, krótki, delikatny | `S1_smiech_Karolina_krotki_delikatny.mp3` | szczyt −14 dB |
| 34,70 | efekt | cichy śmiech Michała (take A) | `media/elevenlabs_nowe/Michal_smiech_delikatny_takeA.mp3` | szczyt −17 dB (ciszej niż Karolina) |
| 37,80 | efekt | wibracja telefonu | `S1_telefon_wibracja.mp3` | szczyt −12 dB |
| 40,92 (mowa 41,40–42,15) | Karolina | „Moja mama.” | 007 | ×1,30, ogon przycięty 1,75 s, wyciszenie 0,15 s |
| 42,10 | Michał | „No weź, odbierz.” (troskliwie, spokojnie) | `Michal_no_wez_odbierz_takeB.mp3` | ×1,30, szczyt −12 dB |
| 45,50 | Karolina | „Mamo, tak, już wychodziłam, wiem, że...” | 011 | ×1,00 |
| 48,30 | Marta (telefon) | kwestia 018 (urwana, „bo --”) | 018 | ×1,20, filtr telefonu, przycięta do 2,0 s, wyciszenie 0,25 s |
| 50,05 | Karolina | „Mamo, mam zajęcia za osiem minut.” | 013 | ×1,25 |
| 53,80 | Marta (telefon) | kwestia 010 | 010 | ×1,00, filtr telefonu |
| 61,40 | Michał | „No to co, kawa po wykładzie?” | 009 | ×1,20 |
| 64,90 | Karolina | „Kawa po wykładzie.” | 017 | ×1,30 |
| 68,90 | efekt | śmiech Karoliny (odwraca się w K0708) | `S1_smiech_Karolina_krotki_delikatny.mp3` | szczyt −14 dB |

Tekst kwestii Marty (018, 010): w `docs/produkcja/audio/E01_elevenlabs_kwestie.txt` (nie powtarzam).
Filtr telefonu: `highpass=350 Hz, lowpass=3200 Hz, +2 dB`. Tło: `media/elevenlabs_projekt/tla/S1_tlo_ulica_Warszawa_tramwaj_2026-11-27T14-20-08.mp3` (z projektu ElevenLabs właściciela), zapętlone, −4 dB, wejście 1,5 s, zanik 2 s.

### Historia decyzji audio
| Wersja | Co | Decyzja |
|---|---|---|
| `audio_scena1_z_lektorem` / `bez_lektora` | z Lektorem i bez | **[W] ECHO-084:** film bez Lektora. |
| `SCENA1_audio_pelne_tlo_dialogi` → `pelne_v2` | tło + dialogi, potem + śmiechy, telefon | v2: śmiech Karoliny odrzucony: **[W] ECHO-085** „Ten śmiech jest Karoliny zbyt intensywny. To powinien być taki śmiech z drobnego żartu, bardziej przez uśmiech”. |
| `pelne_v3` | nowe „Odbierz, odbierz.” (trzy podejścia) | **[W] ECHO-085:** „A odbierz, odbierz nadal jest źle wygenerowane. Zmieńmy tekst […] Spokojnym głosem, takim troskliwym, że to przecież mama.” → odrzucone. |
| `pelne_v4` → `SCENA1_audio_FINAL` (v1) | „No weź, odbierz.” (podejście B), delikatne śmiechy | „No weź, odbierz.” ZAAKCEPTOWANE; scenariusz SC l. 96 zmieniony (ECHO-086). Oba śmiechy = zaakceptowany krótki delikatny śmiech Karoliny (commit `b96576b`); plik wspólnego śmiechu `…_Michal_delikatny.mp3` nie wszedł. |
| `SCENA1_audio_FINAL_v2_smiech_Michala` = `SCENA1_audio_FINAL` | dodany cichy śmiech Michała, take A (z A/B/C), −17 dB, w K04 | **[W] ECHO-087:** wybór „a”; ZAAKCEPTOWANE (commit `eb06c06`). Poprzednia: `SCENA1_audio_FINAL_v1_bez_smiechu_Michala.mp3`. W K07 Michał się nie śmieje. |
| `SCENA1_audio_pod_wideo_v1` | linie przesunięte i przyspieszone pod ruch ust | ECHO-088 |
| `pod_wideo_v2` | scena skrócona do 76,5 s (K06 przycięty) | ECHO-090 |
| `pod_wideo_v3` | śmiech Karoliny przy K07 → 68,8 s | ECHO-091 |
| `pod_wideo_v4` | „Moja mama.” 1 s wcześniej (39,75 → 38,75 s) | **[W] ECHO-092** — błędny pomiar (ruch głowy/włosów, nie ust). |
| `pod_wideo_v5` | śmiech 68,9 s | ECHO-093 |
| `pod_wideo_v6` (**końcowa**) | „Moja mama.” wg pomiaru na zbliżeniach ust: mowa 41,40–42,15 s | **[W] ECHO-094:** „Karolina mówi moja mama sekundę wcześniej niż ma miejsce wideo […] musisz to zmierzyć dokładnie w którym momencie ruszałem się usta. […] Pozostałe jak nie przesuwaj, bo wszystko jest dobrze.” |

---

## 5. Uwagi do regeneracji

1. **Wejścia pochodzące z klipów 480p:** w przyjętych klipach — **brak**. Wszystkie końcowe klipy powstały w trybie referencji (obrazy 2560×1440 + audio referencyjne), bez `first_frame` i bez łańcucha ostatnia→pierwsza klatka. Jedyna klatka z klipu 480p, `media/scena1/klatki/K01_klatka_5s.jpg` (z odrzuconego K01 v1, z murkiem), była użyta tylko w odrzuconym K01b — **nie używać**. Jeśli przy regeneracji wprowadzimy klatki startowe (np. dla jednolitego tła K04–K06), robić je czyste w Seedream, nie z klatek 480p (instrukcja §17).
2. **Do odtworzenia w wyższej jakości:** wszystkie 7 klipów (K01, K02, K03, K04, K05, K06, K0708). Referencje miejsca i postaci są w 2560×1440 — zostają. K07 i K08 jako osobne ujęcia nie są potrzebne.
3. **Audio vs wideo przy regeneracji:** dzisiejsze audio v6 jest dopasowane do ruchu ust klipów 480p — po nowym wideo przestanie pasować. Postępowanie wg ECHO-099/100 i §8–9: nowe wideo → pomiar ust na zbliżeniach (krok 0,1 s; początek mowy = pierwsza klatka z otwartymi ustami) → przesunięcie linii bez `atempo` (do ok. 0,2 s, tempo 1,0–1,05) albo nowe nagranie. Okna mowy w poleceniach K04–K06 pochodzą z `SCENA1_audio_FINAL.json` (plan 79 s), nie z v6 i nie z mowy netto — przeliczyć z `docs/produkcja/audio/E01_czasy_realne.json` (mowa_od_s–mowa_do_s) i dać 1 s zapasu przed pierwszą kwestią (rejestr ECHO-103).
4. **Fragmenty poleceń do wzmocnienia:**
   - K02, K04–K06: „one dinosaur patch on the chest and one same-size patch on the back” zamiast „exactly ONE dinosaur”; „does not point at the dinosaur”;
   - K04–K06: ten sam widok tła (rozwiązać ECHO-088), szyldy bez wymyślonych napisów;
   - K06: koniec ujęcia bez potrzeby cięcia (naszywka na plecach przy obrocie);
   - K0708: referencje `_tyl` obu postaci; ten sam tramwaj co w K01; świadoma decyzja o stronach postaci od tyłu; zachować blok czasowy (4 s stop, 4,5 s wjazd, ok. 7–7,5 s tył mija, od razu przechodzą, widoczni do końca);
   - K01: blok „TRAM ON RAILS” i „NO stone wall” bez zmian; po generacji sprawdzić powiększenie kół.
5. **Kontrola po generacji (obowiązkowa):** cały klip co 0,25 s w pełnej rozdzielczości; liczba osób, głów i dłoni; naszywka przód/tył; murek tylko tam, gdzie ma być; koła na szynach; postacie widoczne w ostatniej klatce; usta tylko u mówiącego (instrukcja §7, §14 p. 7, §15).
6. **Otwarte sprawy (do decyzji właściciela):** punkty [O] z 2b (typ tramwaju, strony postaci od tyłu, dźwięk tramwaju, zmienne plany w K02–K06); zmiana procesu na „wideo najpierw” dla sceny 1 przy regeneracji (dla scen 2+ już obowiązuje).
7. Przed regeneracją przeczytać `INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0–§14, rejestr błędów scen 0–1); płatne generowanie tylko po zgodzie z kwotą, po jednym ujęciu (ECHO-101: zadania nie da się anulować).

## 6. Poprawki dokumentów 2026-12-06 (polecenie właściciela: „dokumenty popraw”)

- **Dinozaur w poleceniach K02, K04, K05, K06:** było „exactly ONE cartoon dinosaur in round glasses (on the chest)”, jest „one cartoon dinosaur patch in round glasses on the chest and one same-size dinosaur patch on the back” (zgodnie z referencją: naszywka z przodu i z tyłu). Zaakceptowane klipy powstały ze starym brzmieniem (commit `84290de`).
- **Okna mowy K04–K06:** zastąpione zmierzonymi oknami ruchu ust z zaakceptowanych klipów (pierwsza klatka z otwartymi ustami, pomiar co 1/24 s). Dzięki temu audio v8 (`SCENA1_audio_pod_wideo_v8.mp3`) pasuje do klipu wygenerowanego ponownie.
  - K04: Karolina 0,2–1,9; Michał 2,7–5,9; Karolina 7,1–9,9; Michał 10,2–13,6; śmiech od 14,1.
  - K05: Karolina 2,4–3,1 („Moja mama”); Michał 3,6–5,0 („No weź, odbierz” — kwestia dłuższa niż ruch ust; właściciel 2026-12-06: zostawiamy); Karolina 6,9–8,9; głos mamy z telefonu 9,0–11,3; Karolina 11,4–13,5; telefon 14,0–18,6.
  - K06: Michał 0,3–2,1; Karolina 3,85–4,8.
  - Poprzednie okna pochodziły z planu 79 s i nie zgadzały się z ruchem ust w klipach.

## 7. Akceptacja v19 (właściciel 2026-12-06, odpowiedź 1B, ECHO-110)

- Zaakceptowana wersja sceny 1: `media/scena1/SCENA1_wideo_audio_v19.mp4` (76,5 s; kwestie przesunięte pod zmierzony ruch ust, audio v8). Zastępuje v17.
- Skopiowana do `media/E01_ADAM_do_testow/E01_SCENA01_ADAM_Nowy_Swiat_Michal_i_Karolina.mp4`; przebudowane złożenia 00–01 oraz `…kolejnosc_0-3-1-2-4.mp4`.
- Tła, szyld i tramwaj (7A): zostają na później — nie poprawiamy teraz.

## 8. Przeróbka: przytulenie i kwestie w naturalnym tempie — v21 (ECHO-146, ECHO-148, ECHO-149)

**Status:** v21 + audio v10 w pliku sceny 01 i w złożeniach 00–01 i 00–05 (ECHO-149, commit 702bb51); poziomy kwestii wyrównane w całej scenie (decyzja 4A); ostateczna ocena właściciela później.

| Pole | Wartość |
|---|---|
| Plik | `media/scena1/SCENA1_wideo_audio_v21_audio_v10.mp4` (81,04 s) |
| Poprzednie kroki | `SCENA1_wideo_audio_v20.mp4` (K02_v2 + K04_v2, audio v9), `SCENA1_wideo_audio_v20_audio_v10.mp4`, `SCENA1_wideo_audio_v21.mp4` (+ K03_v2, audio v9) |
| Specyfikacja | `media/scena1/spec_scena1_v2_przytulenie.json` (K02_v2, K03_v2, K04_v2; dosłowne polecenia także w `media/scena1/wideo/S1-K0*_v2.meta.json`) |
| Audio | `media/scena1/SCENA1_audio_pod_wideo_v10.mp3` (+ `.json`), skrypt `narzedzia/zloz_audio_scena1_pod_wideo_v10.py` (poprzednio v9: `…_v9.py`) |
| Tempo K04 | `narzedzia/k04_v2_naturalne_tempo.py` → `media/scena1/wideo/S1-K04_v2_tempo_naturalne.mp4` (24,58 s) |
| Podglądy klatek | `media/scena1/klatki/S1_v20_9-43s_co_1s.jpg`, `S1_v21_9-44s_co_1s.jpg`, `media/scena1/wideo/S1-K03_v2_co_0_1s.jpg` |

### 8a. Polecenie właściciela (ECHO-146)
K02 i dialog K04 (do wibracji telefonu) mają być w przytuleniu: Michał obejmuje Karolinę, ona wtulona, dłoń na jego piersi. Kwestie Michała nie mogą być przyspieszone. Przy telefonie Karolina odsuwa się, żeby pasowało do K05 (K05 bez generowania). Insert K03 przerobiony później na głaskanie swetra (K03_v2) — osobnego wpisu ECHO z cytatem właściciela brak; patrz ECHO-148.

### 8b. Nowa oś czasu sceny (v21)

| Czas w scenie (s) | Ujęcie | Plik | Co się dzieje |
|---|---|---|---|
| 0–9 | K01 | `wideo/S1-K01.mp4` | bez zmian |
| 9–15 | **K02_v2** | `wideo/S1-K02_v2.mp4` (6 s) | dwójka na murku, statyczna: Michał (LEWA) obejmuje Karolinę lewym ramieniem, ona wtulona w jego bok, głowa przy jego ramieniu, prawa dłoń płasko na jego piersi obok dinozaura; patrzą na siebie; nikt nie mówi |
| 15–19 | **K03_v2** | `wideo/S1-K03_v2.mp4` (4 s) | zbliżenie piersi Michała (twarz poza kadrem), nadal przytuleni, jego dłoń na jej ramieniu; opuszki palców LEWEJ dłoni Karoliny delikatnie GŁASZCZĄ sweter obok dinozaura (nie szczypie, nie chwyta, dzianina nie ciągnięta); dinozaur cały czas widoczny; bardzo wolny najazd |
| 19–43,58 | **K04_v2** | `wideo/S1-K04_v2_tempo_naturalne.mp4` (24,58 s) | dialog w przytuleniu (kwestie niżej); śmiech Karoliny 37,8; cichy śmiech Michała 38,3; Michał bierze jej dłoń ok. 38,9–39,6; wibracja telefonu 41,15 (rozświetlenie ekranu; telefon na murku z prawej Karoliny); od ok. 42,1 Karolina wysuwa się z objęcia i sięga po telefon (pasuje do pierwszej klatki K05) |
| 43,58–65,58 | K05 | `wideo/S1-K05.mp4` | bez zmian względem v19, przesunięte o +4,583 s |
| 65,58–71,08 | K06 | `wideo/S1-K06.mp4` (0–5,5 s) | bez zmian, +4,583 s |
| 71,08–81,08 | K0708 | `wideo/S1-K0708.mp4` | bez zmian, +4,583 s (plik kończy się na 81,04 s) |

Kwestie K04 (czas = pierwsza klatka z otwartymi ustami, pomiar obrazu v20 co 1/8 s, tempo głosu 1,0):

| Start mowy (s) | Kto | Tekst |
|---|---|---|
| 19,875 | Karolina | „Skąd ty w ogóle masz takie rzeczy.” |
| 22,875 | Michał | „Mama kupiła na świętego Mikołaja.” |
| 26,875 | Michał | „Powiedziałem, że ładny.” |
| 28,875 | Karolina | „Mikołaj przynosi dzieciom do szóstego roku życia.” |
| 33,125 | Michał | „A mi przynosi do teraz, bo mama mówi, że jestem grzeczny.” |

Kwestie K05–K07 (start pliku głosu, tempo jak w v19): „Moja mama.” 45,38; „No weź, odbierz.” 47,04; „Mamo, tak, już wychodziłam…” 50,29; Marta 52,88; „Mamo, mam zajęcia za osiem minut.” 54,78; Marta 58,38; „No to co, kawa po wykładzie?” 65,66; „Kawa po wykładzie.” 69,26; śmiech Karoliny 73,48. Uwaga: te kwestie mają nadal tempo 1,2–1,4 z v19 (nie były przerabiane).

Nagrania Michała do K04: `media/elevenlabs_nowe/E01_S1_przytulenie/E01-S1_MICHAL_mama_kupila_cz1.mp3` i `…_powiedzialem_ze_ladny_cz2.mp3` (kwestia 008 podzielona na dwie części z pauzą); pozostałe z `media/elevenlabs_historia/` (006, 012, 016).

### 8c. Metoda: naturalne tempo mowy bez przyspieszania głosu
1. Okna mowy w poleceniu K04_v2 = zmierzona mowa nagrań ElevenLabs w tempie 1,0 (006 2,29 s; 008 4,22 s z pauzą 0,9 s; 012 3,40 s; 016 3,64 s).
2. Seedance i tak skrócił okna mowy (np. „Mama kupiła…” ok. 1,5 s zamiast 2,1 s). Głosu NIE przyspieszamy — zamiast tego obraz K04_v2 jest spowolniony tylko w oknach mowy (kamera statyczna, więc niewidoczne): mnożniki ×1,07–1,34, poza oknami ×1,0; klip 22,05 s → 24,58 s. Mapa odcinków w `narzedzia/k04_v2_naturalne_tempo.py`.
3. Audio v9: kwestie K04 w tempie 1,0 pod spowolniony obraz (v20).
4. Audio v10 (pod obraz v20/v21): start każdej kwestii K04 = pierwsza klatka z otwartymi ustami minus początek mowy w pliku (v9 zaczynało 4 z 5 kwestii 0,1–0,33 s za późno); śmiechy i wibracja wg obrazu (37,8 / 38,3 / 41,15 — pomiar jasności ekranu telefonu); głośność wyrównana: dialogi na ekranie ok. −26 LUFS, Marta przez telefon ok. −28 LUFS, wibracja z ok. −14 do ok. −22 LUFS. K05–K0708 bez zmian względem v9/v8 (względem klipu).
5. Dźwięk Seedance z K04_v2 usunięty w montażu (służył tylko do pomiaru).

### 8d. Klatki startowe i koszty (wszystko za zgodą właściciela z kwotą)

| Pozycja | Plik | Koszt (USD) |
|---|---|---|
| Klatka startowa K02_v2 (Seedream) | `klatki/S1-K02_start_v2.jpg` | ok. 0,04 |
| Klatka startowa K04_v2 (Seedream) | `klatki/S1-K04_start_v2.jpg` | ok. 0,04 |
| Klatka K03_v2 (zbliżenie w przytuleniu, dłoń szczypie — zastąpiona) | `klatki/S1-K03_start_v2.jpg` | kwota nie zapisana w meta; stawka Seedream ok. 0,04 |
| Klatka K03_v3 (głaskanie, pierwsza klatka K03_v2) | `klatki/S1-K03_start_v3.jpg` | kwota nie zapisana w meta; stawka Seedream ok. 0,04 |
| Klip S1-K02_v2 (6 s, tryb pierwszej klatki) | `wideo/S1-K02_v2.mp4` | **0,406** |
| Klip S1-K04_v2 (22 s, tryb pierwszej klatki, dźwięk do pomiaru) | `wideo/S1-K04_v2.mp4` | **1,482** |
| Klip S1-K03_v2 (4 s, tryb pierwszej klatki) | `wideo/S1-K03_v2.mp4` | **0,272** |
| **Razem klipy** | | **2,160** (+ klatki ok. 0,16) |

### 8e. Co MUSI zostać przy regeneracji (po akceptacji v21)
- K02 i K04 do wibracji telefonu: przytulenie (lewe ramię Michała na jej barkach, Karolina wtulona, jej dłoń na jego piersi obok dinozaura — dinozaur zawsze cały widoczny).
- K03: głaskanie opuszkami LEWEJ dłoni, „does NOT pinch, does NOT grab, the fabric is NOT pulled”; tylko jedna dłoń Karoliny w kadrze, pięć palców.
- K04: po wibracji Karolina wysuwa się z objęcia i odsuwa wzdłuż murku, tak by koniec K04 zgadzał się z pierwszą klatką K05; Michał opuszcza ramię.
- Kwestie zawsze w tempie 1,0. Jeśli generator skróci okna mowy — zwalniać obraz w oknach mowy (statyczna kamera), nigdy nie przyspieszać głosu.
- Start kwestii = pierwsza klatka z otwartymi ustami (pomiar na zbliżeniu ust co 1/8 s lub gęściej).
- Głośność: dialogi ok. −26 LUFS, telefon ok. −28 LUFS, wibracja ok. −22 LUFS.
- `PROMPTY_sceny_1.md` (zrzut skryptem) nie zawiera jeszcze poleceń K02_v2/K03_v2/K04_v2 — źródłem są specyfikacja i pliki meta wyżej.
