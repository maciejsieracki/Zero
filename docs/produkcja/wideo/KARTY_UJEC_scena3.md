# E01 — Scena 3 (Oslo, laboratorium BSL-4, T minus 14 dni): karty ujęć z rozpisaniem sekunda po sekundzie

> **ZERO-DOC-12/R1** · S01. Pozostaw oryginalny norweski szept również w EN. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Polecenie właściciela (2026-12-06, INSTRUKCJA §14): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych
błędów […] sekundę po sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ04_scena3.md` (zdarzenia Z01–Z18, kwestia K01, sek. 3A–3D, 5, 6, pytania Q-01…Q-11),
okna ust z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja „## UJ04_scena3”), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-S03-001), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`
(§0, §3, §9, §11, §12, §14 i dodatki ECHO-103 do S2-L v2), wzór `KARTY_UJEC_P1.md`. Obrazy referencyjne obejrzane na
planszach `/tmp/claude-0/plansze/UJ04_scena3_M05.jpg`, `_M05_rog.jpg`, `_M05_boks.jpg`, `_VERA64.jpg`; opisy referencji:
`docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md` (sek. 05) i `R01_postacie_E01_anime_spec.md` (Vera 64).
Ten plik niczego nie generuje i nic nie kosztuje.

## 0. Co zmieniam względem planu UJ04 (i dlaczego — z rejestru błędów)

| Plan UJ04 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ3-03 „w ostatnich 3 s bardzo powolne zbliżenie na wizjer” | jeden plan średni przez cały klip; najwyżej bardzo wolny najazd o kilka procent, BEZ dojścia do zbliżenia (zbliżenie wizjera = osobne ujęcie UJ3-08) | S2-H: zmiana planu w jednym klipie = przenikanie / skok |
| UJ3-03 „Vera w profilu po L, patrzy w prawo” (strony L/P w planie: PROPOZYCJA, sek. 3.1) | Vera po PRAWEJ, profil w LEWO, boks po lewej; tło = czarny wschodni koniec sali | geografia z referencji `M05…glowny` (boks przy lewej ścianie N); kadr w drugą stronę miałby w tle drzwi śluzy, a drzwi w tle = ryzyko, że generator je otworzy (S2-A) |
| UJ3-05 7 s: odwraca się, (dochodzi), wyjmuje karteczkę, zasłania obiektyw; droga „BRAK DANYCH” | 9 s; kamera STATYCZNA; droga po wolnej podłodze środkiem sali opisana skąd–dokąd; TRYB KLATEK (pierwsza + ostatnia klatka) | S2-C: dużo akcji = spóźnienia; S2-L v1/v2: chodzenie bez wyznaczonej drogi; „bez pośpiechu” (SCEN L277) nie mieści się w 7 s |
| Kamera przemysłowa na referencji tuż pod sufitem, nad wysoką stalową szafą (lodówką) | przed wideo poprawić referencję: kamera niżej w rogu (zasięg ręki), szafa usunięta (nie ma jej na liście zawartości w R02) | §10: niechciany element referencji wchodzi do wideo; bez poprawki Vera musiałaby na coś wejść (czego nie ma w SCEN) |
| UJ3-07 Vera „wchodzi w kadr z P, idzie w lewo do boksu” | bez zmiany kierunku; kamera statyczna, krótka droga po wolnej podłodze przed boksem; ręce wsuwa pod szybę dopiero po zatrzymaniu | S2-L: ruch między meblami przy ruchomej kamerze |
| UJ3-08 szept: okno 31,5–33,0 s sceny (szacunek 1,5 s) | okno ust z mowy NETTO 1,50–2,88 s klipu (1,38 s), klip 4 s z 1 s zapasu; ręce nieruchome przed oknem | S2-B, S2-D, §9 |
| UJ3-02, -04, -06 (inserty po 3 s) | generować 4 s (minimum generatora), w montażu 3 s | §12 pkt 1 (czasy całkowite, 4–15 s) |
| UJ3-04 „napis ma być czytelny” ([BEAT] L63) | krzywa wzrostu narysowana, podpis NIECZYTELNY w obrazie; słowo „Adam” jako nakładka w montażu (decyzja D-3) | AN3 R-45; generator psuje napisy; zakaz tekstu w obrazie |
| UJ3-11 napis „T−14” jako osobny klip 4 s (tabela audio) | bez osobnego klipu: UJ3-10 generowany 6 s, ostatnie 2 s = tło napisu (kadr pusty, nic się nie dzieje); napis tylko w montażu | ta sama klatka co UJ3-10 (plan 3C) — osobny klip = skok obrazu; oszczędność 4 s |
| UJ3-09 „nie pokazuje, co dzieje się z zawartością”, a UJ3-10 „fiolka jest pusta” | stan płynu na końcu UJ3-09 zapisany jawnie jako decyzja D-4 (bez niej płyn „znika” między ujęciami) | ECHO-103: rekwizyty znikają / zmieniają się między klipami |
| Kombinezon P3: brak obrazu referencyjnego (referencje Very 64 l. = ciemna koszulka, „no protective coverall”) | przed wideo: referencje Very w kombinezonie (sek. 5), opis stroju z nich | ECHO-103: opis stroju z obrazu referencyjnego, nie ze scenariusza |
| Wyjście Very (UJ3-10): „drzwi: BRAK DANYCH” | śluza = ściana W (`widok_W`), poza kadrem przez cały UJ3-10; Vera wychodzi lewą krawędzią kadru w jej stronę; drzwi śluzy NIE są pokazywane ani otwierane w kadrze (SCEN L286: „Kamera zostaje przy pustym boksie”) | S2-A: drzwi w kadrze muszą mieć rozpisane otwarcie i zamknięcie — tu ich w kadrze nie ma |
| Napisy PL do szeptu, napis „T−14” | tylko w montażu (prompt: zero tekstu w kadrze) | AN3 R-45 |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Laboratorium BSL-4 w Oslo (M05)**, jedna sala bez okien, z referencji `M05_OSLO_LAB_BSL4_*` (strony to etykiety planu,
nie kompas — R02). Widok `glowny`: kamera przy śluzie na zachodnim końcu, lekko powyżej oczu, patrzy wzdłuż sali na wschód.
- **Ściana N (lewa w `glowny`):** białe kafle, wydruki naukowe z wykresami, wśród nich jedna odręczna krzywa wzrostu
  (`widok_N`). Wydruki zaczynają się bliżej kamery (na zachód od boksu).
- **Boks laminarny:** stalowa szafa z przeszkloną komorą, ustawiona dłuższym bokiem wzdłuż ściany N; przednia szyba
  zwrócona do środka sali (na południe). Pod szybą szczelina na ręce. W komorze: drążek, filtr, perforowana ściana tylna;
  na blacie, blisko lewego przedniego rogu komory, **mała szklana fiolka ze srebrnym kapslem i bezbarwnym płynem**.
- **Ściana S (prawa w `glowny`):** białe kafle; w górnym rogu przy wschodnim końcu **kamera przemysłowa z czerwoną diodą**
  na wysięgniku, obiektyw skierowany na boks (`widok_S`). Pod kamerą stoi wysoka stalowa szafa dwudrzwiowa (lodówka) —
  NIE ma jej w spisie zawartości R02; do usunięcia z referencji (sek. 5).
- **Ściana E:** gładkie kafle i stalowy blat wzdłuż ściany (`widok_E`); w głębi czerń.
- **Ściana W — śluza (`widok_W`):** hermetyczne drzwi metalowo-szklane w ramie, zamknięte. Klamka (dźwignia) przy LEWEJ
  krawędzi skrzydła (widok od strony sali), zawiasy widoczne po PRAWEJ — z widocznych zawiasów wynika, że skrzydło
  otwiera się DO SALI (do potwierdzenia przy poprawie referencji). W tej sekwencji drzwi śluzy pozostają ZAMKNIĘTE i
  poza kadrem we wszystkich ujęciach.
- **Wolna podłoga:** pas środkiem sali między przednią szybą boksu a ścianą S, od śluzy (W) do rogu z kamerą (SE); po
  usunięciu szafy pod kamerą — wolne miejsce do stania pod kamerą. Na podłodze nic nie leży.
- **Wysokość kamery:** na referencji tuż pod sufitem (ok. 2,7 m), poza zasięgiem ręki. Do poprawy: ok. 2,1 m, tak by
  wysoka kobieta sięgała obiektywu wyprostowaną prawą ręką bez wchodzenia na cokolwiek (sek. 5).

**Oś akcji sceny 3:** kamera filmowa zawsze po południowej, otwartej stronie sali. Boks, fiolka i ściana z wydrukami są
zawsze po LEWEJ stronie kadru; kamera przemysłowa w prawym górnym rogu / po PRAWEJ. Vera przy boksie patrzy w LEWO
(na boks); do kamery przemysłowej idzie w PRAWO; wraca w LEWO; wychodzi LEWĄ krawędzią kadru w stronę śluzy w ujęciu
UJ3-10 (kadr patrzy na N, więc zachód = lewo).

**Barwa:** pierwsze zimne ujęcie odcinka (SCEN L261–L262): zimna fluorescencja, biel, stal, czerń w głębi; bez ciepłego
światła i bez żółci — jedynym ciepłym akcentem jest czerwona dioda, a po UJ3-05 żółta karteczka. Każdy prompt.

## 2. Postacie (opis z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Vera Strand (64) | ISTNIEJĄCE: `VERA_dzis64_glowny`, `_3_4_lewo` (patrzy w lewo), `_tyl`, `_profil_lewo` — tylko twarz i fryzura. BRAKUJE: Vera 64 w kombinezonie (sek. 5, krok 1) | Z referencji: wysoka, kanciasta twarz, wysokie kości policzkowe, prosty nos, jasne niebiesko-szare oczy, cienkie proste brwi, wąskie usta, jasna cera, bez makijażu i biżuterii, krótko ostrzyżone srebrnosiwe włosy z pasmami blondu. Strój NA REFERENCJI to ciemnoszara koszulka i ciemne spodnie — w scenie 3 zastąpić kombinezonem z nowej referencji. Robocza PROPOZYCJA kombinezonu (do akceptacji, Q-10): biały jednoczęściowy kombinezon ochronny z kapturem i dużym PRZEZROCZYSTYM wizjerem (twarz i usta widoczne), rękawice ochronne, kieszeń na prawym udzie (stąd karteczka, SCEN L276). Rekwizyt spoza referencji opisywany w każdym prompcie: jedna żółta karteczka samoprzylepna (do UJ3-05 w kieszeni). |
| Inne osoby | brak | w scenie jest DOKŁADNIE jedna osoba (UJ04 sek. 2); w każdym prompcie „EXACTLY ONE person … appears ONCE, no reflection of a second person in the glass of the cabinet” albo „no people” w ujęciach bez postaci |

Głos: Vera, E01-S03-001 „Już po wszystkim.”, plik `media/elevenlabs_historia/064_1795783536_yYbe00yNBZks231aknVN.mp3`
(plik 1,65 s, mowa 0,00–1,38 s, netto 1,38 s). Tylko w UJ3-08.

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt | UJ3-01 | UJ3-02 | UJ3-03 | UJ3-04 | UJ3-05 | UJ3-06 | UJ3-07 | UJ3-08 | UJ3-09 | UJ3-10 (+11) |
|---|---|---|---|---|---|---|---|---|---|---|
| Fiolka | stoi na blacie przy lewym przednim rogu komory, płyn bezbarwny, kapsel zamknięty | to samo (insert) | to samo | — (poza kadrem) | stoi (w głębi kadru) | — | stoi, pełna | poza kadrem | 0,5–1,8 s otwarta (kapsel odkręca PRAWA ręka, LEWA trzyma fiolkę), 3,0–4,0 s zakręcona, 4,0–4,6 s odstawiona na to samo miejsce; stan płynu na końcu: D-4 | stoi na tym samym miejscu, PUSTA (SCEN L287), kapsel zamknięty |
| Kapsel fiolki | na fiolce | na fiolce | na fiolce | — | na fiolce | — | na fiolce | — | 0,5–1,8 zdjęty, leży na blacie po prawej od fiolki; 3,0–4,0 zakręcony z powrotem | na fiolce |
| Żółta karteczka | w kieszeni na prawym udzie (niewidoczna) | — | w kieszeni | — | 3,8–4,6 s wyjmuje PRAWĄ ręką; 5,0–6,8 s przykleja na obiektyw; od 6,8 s na obiektywie | na obiektywie, dioda zasłonięta | na obiektywie (poza kadrem) | — | — | na obiektywie (poza kadrem) |
| Kamera przemysłowa | obiektyw odsłonięty, czerwona dioda widoczna | — | poza kadrem | — | odsłonięta do 5,0 s, potem zasłonięta | zasłonięta | poza kadrem | — | — | poza kadrem |
| Ręce Very | wzdłuż ciała | — | wzdłuż ciała | — | prawa: karteczka; lewa wzdłuż ciała | — | koniec: obie dłonie w szczelinie pod szybą, po nadgarstki | nieruchome w szczelinie (poza dolną krawędzią kadru) | w komorze nad blatem | 0,3–0,8 s wysuwa obie dłonie z komory, potem wzdłuż ciała |
| Drzwi śluzy (W) | zamknięte, poza kadrem (za kamerą) | — | poza kadrem | — | zamknięte, poza kadrem | — | poza kadrem | — | — | poza kadrem; NIE otwierają się w kadrze; Vera znika lewą krawędzią kadru przed nimi |
| Przednia szyba boksu | opuszczona, szczelina na ręce na dole | ta sama | ta sama | — | ta sama | — | ta sama | ta sama | ta sama (nikt jej nie podnosi) | ta sama |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu. „Okno ust” = jedyny czas, gdy Vera porusza ustami
(tylko UJ3-08); poza nim usta zamknięte. Każdy prompt zawiera: barwę z sek. 1, opis Very z referencji w kombinezonie
(sek. 2), oś akcji (boks po lewej, kamera przemysłowa po prawej), „EXACTLY ONE person, she appears ONCE, nobody close to
the camera, no second figure reflected in the glass” albo „no people, no hands”, „No cut inside the clip”, zakaz tekstu,
muzyki i logo. Dźwięk sceny: tylko szum wentylacji (SCEN L263) + szelest karteczki ([DZW] L60) + szept; brak muzyki.
Szum wentylacji ma być miękkim „powietrzem”, nie buczeniem — kontrola pasma < 200 Hz (≥ 15 dB ciszej) jak w sc. 2.

### UJ3-01 — pierwszy zimny kadr: Vera przy boksie (bez mowy) — 4 s
- **Kadr:** plan ogólny sali z zachodniego końca na wschód (`M05…glowny` PO poprawce z sek. 5); kamera statyczna,
  lekko powyżej oczu. Boks z lewej, czerwona dioda kamery przemysłowej w prawym górnym rogu, czerń w głębi.
- **Start:** Vera (mała, ok. 1/3 wysokości kadru) stoi na wolnej podłodze przed przednią szybą boksu, twarzą do boksu,
  widziana od tyłu w 3/4 (prawy bark bliżej kamery); ręce wzdłuż ciała; fiolka na blacie.
- **Sekunda po sekundzie:** 0–4,0 nikt się nie rusza; Vera stoi nieruchomo (tylko oddech); żadnego ruchu kamery;
  światło równe, bez migotania.
- **Koniec:** = start (Vera nieruchoma przed boksem).
- **Dźwięk:** szum wentylacji od pierwszej klatki (twarde wejście po bloku P1, bez muzyki); żadnych kroków.
- **NIGDY:** żadna inna postać ani sylwetka w szybie boksu; drzwi śluzy niewidoczne; brak napisów na wydrukach i szafach;
  Vera nie odwraca się do kamery.
- **Kontrola:** jedna postać; stopy na podłodze przed boksem (nie w boksie); dioda widoczna.

### UJ3-02 — insert: fiolka na blacie (bez postaci) — 4 s (w montażu 3 s)
- **Kadr:** zbliżenie fiolki przez przednią szybę boksu, z boku pod kątem (nie na wprost szyby, żeby nie było odbicia
  postaci); kamera statyczna; tło: perforowana tylna ściana komory, nieostra. Referencja: wycinek `M05…glowny` (fiolka).
- **Start:** mała szklana fiolka, srebrny kapsel, bezbarwny płyn, stoi na stalowym blacie.
- **Sekunda po sekundzie:** 0–4,0 nic się nie dzieje; płyn nieruchomy; kadr trwa („wystarczająco długo”, [INS] L39).
- **Koniec:** = start.
- **Dźwięk:** tylko wentylacja.
- **NIGDY:** dłonie, rękawice, ludzie lub ich odbicia w szybie; etykieta z napisem na fiolce; kolor płynu (bezbarwny).

### UJ3-03 — Vera patrzy na fiolkę (bez mowy) — 8 s
- **Kadr:** plan średni Very z boku (od pasa w górę), kamera na wysokości oczu, z południowo-zachodniej strony sali:
  Vera po PRAWEJ, w profilu, patrzy w LEWO na fiolkę w komorze boksu (boks w lewej połowie kadru); tło za Verą: czarny
  wschodni koniec sali. Kamera statyczna (dopuszczalny bardzo wolny najazd o kilka procent — bez zmiany planu).
  Referencje: `M05…glowny` po poprawce, Vera w kombinezonie `profil_lewo`.
- **Start:** jak koniec UJ3-01: Vera stoi przed szybą, ręce wzdłuż ciała, twarz za przezroczystym wizjerem widoczna.
- **Sekunda po sekundzie:** 0–8,0 patrzy na fiolkę długo, spokojnie, bez wahania (SCEN L268–L270); 0–3,0 bez ruchu;
  3,0–4,0 jeden powolny oddech (ramiona lekko w górę i w dół); 4,0–8,0 bez ruchu, spokój „osoby, która doszła tam, gdzie
  chciała”; usta zamknięte cały klip.
- **Koniec:** Vera w profilu przed boksem, ręce wzdłuż ciała.
- **NIGDY:** zbliżenie do wizjera w tym klipie; Vera nie mówi; nie dotyka boksu; drugiej osoby w odbiciu szyby nie ma.

### UJ3-04 — ściana: krzywa wzrostu wśród wydruków (bez postaci) — 4 s (w montażu 3 s)
- **Kadr:** zbliżenie fragmentu ściany N: kilka wydruków naukowych, pośrodku jedna odręcznie narysowana krzywa wzrostu
  na kartce, pod nią krótki odręczny podpis NIECZYTELNY (puste miejsce na nakładkę „Adam”, D-3). Kamera statyczna,
  prostopadle do ściany. Referencja `M05…widok_N`.
- **Sekunda po sekundzie:** 0–4,0 nic się nie dzieje; kartki nieruchome (bez falowania).
- **Dźwięk:** wentylacja.
- **NIGDY:** czytelne litery, cyfry, słowa (także „Adam”) w obrazie generatora; ludzie, dłonie, cienie postaci.

### UJ3-05 — Vera odwraca się, idzie pod kamerę i zasłania obiektyw (bez mowy) — 9 s (zamiast 7) — TRYB KLATEK
- **Kadr:** plan ogólny „z dystansu” (OPIS L36: jeden kadr, bez zbliżenia na twarz), z zachodniego końca jak `glowny`,
  ale niżej i ciaśniej (boks przy lewej krawędzi, róg z kamerą przemysłową w prawej górnej części kadru). Kamera
  STATYCZNA (statyw — Q-09 A; wersja „z ręki” z ROZP odrzucona przez rejestr S2-L).
- **Metoda:** pierwsza klatka (Seedream): Vera przed szybą boksu jak w UJ3-03, ale w tym kadrze; ostatnia klatka
  (Seedream): Vera stoi pod kamerą w rogu SE, twarzą do ściany S, prawa ręka opuszczona, na obiektywie żółta karteczka,
  dioda zasłonięta. Obie do akceptacji właściciela przed wideo.
- **Start:** Vera przed boksem, twarzą do boksu (w lewo), ręce wzdłuż ciała; kamera przemysłowa odsłonięta, dioda świeci.
- **Sekunda po sekundzie:** 0–1,0 Vera stoi; 1,0–1,8 obraca się w PRAWO w miejscu (przez prawe ramię) twarzą do kamery
  przemysłowej w rogu, unosi wzrok na nią; 1,8–3,8 idzie spokojnie (nie biegnie) po wolnej podłodze środkiem sali, po
  przekątnej w prawo w głąb, ok. 4 kroki, i zatrzymuje się pod kamerą, ok. 0,5 m od ściany S; 3,8–4,6 PRAWĄ ręką
  wyjmuje z kieszeni na prawym udzie jedną żółtą karteczkę i trzyma ją przed sobą; 4,6–5,0 unosi prawą rękę wysoko;
  5,0–5,8 przykleja karteczkę na obiektyw (dioda znika pod karteczką); 5,8–6,8 dociska karteczkę opuszkami palców,
  przesuwa po brzegach — dokładnie, bez pośpiechu (SCEN L277); 6,8–7,4 opuszcza prawą rękę; 7,4–9,0 stoi pod kamerą,
  patrzy na zasłonięty obiektyw; lewa ręka cały czas wzdłuż ciała.
- **Dźwięk:** szelest karteczki przy wyjmowaniu (ok. 4,0 s) i przyklejaniu (ok. 5,2 s) — momenty z klatek; kroków NIE
  dodajemy (spokojny chód, decyzja z sc. 2).
- **Koniec:** = ostatnia klatka: Vera pod kamerą, karteczka na obiektywie.
- **NIGDY:** Vera nie wchodzi na nic (krzesło, szafę) i nie skacze; nie przechodzi przez boks ani przez szafę; karteczka
  nie pojawia się na obiektywie, zanim ją przyklei; żadna druga karteczka; ruch kamery filmowej; zbliżenie twarzy.
- **Kontrola:** cały klip co 0,25 s + wycinek na stopy (droga po podłodze) i na rękę z karteczką (od kieszeni do obiektywu).

### UJ3-06 — insert: kamera przemysłowa „ślepa” (bez postaci) — 4 s (w montażu 3 s)
- **Kadr:** zbliżenie kamery przemysłowej w rogu z dołu, kamera statyczna; obiektyw zaklejony jedną żółtą karteczką,
  czerwonej diody nie widać. Referencja: `M05…widok_S` z karteczką (do przygotowania, sek. 5).
- **Sekunda po sekundzie:** 0–4,0 nic się nie dzieje; karteczka nieruchoma, nie odpada.
- **Dźwięk:** wentylacja.
- **NIGDY:** dłoń przy kamerze; świecąca dioda; napis na karteczce lub kamerze.

### UJ3-07 — Vera wraca do boksu i pochyla się (bez mowy) — 4 s (w montażu 3 s)
- **Kadr:** plan średni boksu (komora z fiolką w lewej połowie kadru, wolna podłoga przed nim w prawej), kamera STATYCZNA,
  od południa patrzy na N (`M05…widok_N` jako baza). Inny kąt niż UJ3-05.
- **Start:** prawa połowa kadru pusta; Vera poza kadrem przy PRAWEJ krawędzi (przychodzi od strony rogu z kamerą).
- **Sekunda po sekundzie:** 0–0,4 pusto; 0,4–2,2 Vera wchodzi w kadr z prawej, idzie spokojnie w lewo po wolnej podłodze
  przed szybą (2–3 kroki) i staje przed szczeliną na ręce, twarzą do boksu; 2,2–3,0 pochyla się lekko nad boksem;
  3,0–4,0 wsuwa obie dłonie w szczelinę pod szybą, po nadgarstki, i nieruchomieje; usta zamknięte.
- **Koniec:** Vera pochylona przed boksem, dłonie w szczelinie, wzrok na fiolkę.
- **NIGDY:** nie przechodzi przez boks, nie wchodzi za boks; nie podnosi szyby; nie dotyka jeszcze fiolki.

### UJ3-08 — „Już po wszystkim.” szeptem (okno Very) — 4 s
- **Kadr:** zbliżenie wizjeru i twarzy Very, 3/4, twarz lekko odwrócona i patrzy w LEWO-w dół na fiolkę (poza kadrem);
  w tle nieostra jasna szyba boksu. Kamera statyczna, z boku (nie przez szybę). Referencja: Vera w kombinezonie
  `3_4_lewo` (do przygotowania). Usta muszą być widoczne przez wizjer (D-2 / Q-10).
- **Start:** jak koniec UJ3-07 (pochylona, dłonie w szczelinie — poza dolną krawędzią kadru, nieruchome).
- **Sekunda po sekundzie:** 0–1,4 nieruchoma, patrzy w dół, usta zamknięte; 1,50–2,88 **szepcze do siebie** — bardzo
  mały ruch ust, bez gestów, głowa nieruchoma; 2,9–4,0 cisza, usta zamknięte, nieruchoma.
- **Okno ust:** Vera 1,50–2,88 (E01-S03-001, mowa netto 1,38 s; „one short whispered line, mouth moves only about
  1.4 s”). Plik audio wchodzi na 1,50 s klipu (mowa w pliku od 0,00 s).
- **Dźwięk:** szept (plik jak wyżej), wentylacja bez zmiany poziomu; napisy PL w montażu.
- **Koniec:** = start.
- **NIGDY:** ruch rąk; zbliżenie zmienia się w plan średni; usta ruszają się poza oknem; para na wizjerze zasłania usta.

### UJ3-09 — dłonie: otwiera fiolkę, krótka praca, zamyka (bez mowy) — 5 s
- **Kadr:** zbliżenie blatu w komorze boksu z fiolką pośrodku, z boku, lekko z góry; z Very widać tylko dwie dłonie w
  rękawicach i przedramiona wchodzące od dolnej-prawej krawędzi kadru (spod szyby). Kamera statyczna.
- **Start:** fiolka stoi na blacie, zakręcona; obie dłonie po obu stronach fiolki, nieruchome.
- **Sekunda po sekundzie:** 0–0,5 bez ruchu; 0,5–1,2 LEWA dłoń obejmuje fiolkę; PRAWA odkręca kapsel (dwa krótkie
  obroty); 1,2–1,8 prawa odkłada kapsel na blat po prawej od fiolki; 1,8–3,0 krótka, precyzyjna czynność dłoni przy
  otwartej fiolce — co dokładnie: D-4 (plan: ujęcie neutralne, Q-05 A); 3,0–4,0 prawa bierze kapsel i zakręca fiolkę;
  4,0–4,6 lewa odstawia fiolkę na to samo miejsce; 4,6–5,0 obie dłonie nieruchomieją obok fiolki.
- **Dźwięk:** odkręcenie/zakręcenie kapsla: źródła milczą (UJ04 3B) — domyślnie BEZ efektu; ewentualnie cichy klik na
  zmierzone klatki (D-5).
- **Koniec:** fiolka zakręcona na swoim miejscu (stan płynu: D-4), dłonie przy niej.
- **NIGDY:** więcej niż dwie dłonie; dłonie przenikające przez szybę lub blat; rozlany płyn; strzykawki, pipety ani inne
  przedmioty spoza listy (nie ma ich w SCEN); etykieta z napisem.

### UJ3-10 (+ UJ3-11) — Vera wychodzi, kamera zostaje przy pustym boksie (bez mowy) — 6 s (4 s akcji + 2 s pod napis) — TRYB KLATEK
- **Kadr:** plan średni boksu, ten sam kierunek co UJ3-07 (na N), ale szerszy (cała komora + wolna podłoga po obu
  stronach), kamera STATYCZNA na statywie. Zachód (śluza) = LEWA strona poza kadrem; drzwi śluzy nie są w kadrze.
- **Metoda:** pierwsza klatka = ostatnia klatka UJ3-09 przeniesiona do tego kadru (Seedream: Vera pochylona przed boksem,
  dłonie w szczelinie); ostatnia klatka (Seedream): ten sam kadr bez ludzi, fiolka PUSTA na swoim miejscu, kapsel
  zakręcony. Obie do akceptacji.
- **Start:** Vera pochylona przed boksem, dłonie w szczelinie.
- **Sekunda po sekundzie:** 0–0,3 bez ruchu; 0,3–0,8 wysuwa obie dłonie ze szczeliny i prostuje się; 0,8–1,3 obraca się
  w LEWO (w stronę śluzy); 1,3–2,8 idzie spokojnie w lewo po wolnej podłodze przed boksem i wychodzi z kadru LEWĄ
  krawędzią (cała sylwetka znika za krawędzią do 2,8 s); 2,8–6,0 kadr pusty: boks, pusta fiolka, nic się nie rusza
  (od 4,0 s ten sam kadr = tło napisu „T−14”, UJ3-11, nakładany w montażu).
- **Dźwięk:** wentylacja bez wygaszenia; kroków nie dodajemy; dźwięku śluzy poza kadrem nie dodajemy, chyba że D-6.
- **Koniec:** = ostatnia klatka (pusty boks, pusta fiolka). Napis tylko w montażu, 4,0–6,0 s.
- **NIGDY:** Vera nie wraca do kadru; drzwi w kadrze się nie pojawiają ani nie otwierają; fiolka nie znika z blatu
  (RZ-08); w pustym kadrze nie pojawia się żadna postać ani odbicie; tekst w obrazie.
- **Kontrola:** cały klip co 0,25 s; pierwsza klatka bez Very po 2,8 s; fiolka na miejscu w każdej klatce.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Referencje Very 64 l. w kombinezonie** (BRAKUJĄCE; Seedream na bazie `VERA_dzis64_glowny`, ok. 0,04 USD za obraz):
   `glowny` (wizjer i twarz), `3_4_lewo` (do UJ3-08), `tyl`/sylwetka z kieszenią na prawym udzie (do UJ3-01, -05) —
   3 obrazy, ok. 0,12 USD. Wcześniej decyzja D-2 (przezroczysty wizjer czy zasłonięta twarz, Q-10).
2. **Poprawa `M05…glowny`** (ok. 0,04 USD): usunąć wysoką stalową szafę spod kamery; obniżyć kamerę przemysłową w rogu
   SE do ok. 2,1 m nad podłogą; reszta bez zmian. Sprawdzić: brak napisów (także na szafach), fiolka na blacie.
3. **Poprawa `M05…widok_S`** do tego samego położenia kamery (ok. 0,04 USD) + **wersja z karteczką** na obiektywie i
   zasłoniętą diodą do UJ3-06 (ok. 0,04 USD). `wariant_swiatla` (pusta fiolka, karteczka) przerobić tak samo jak
   `glowny` (bez szafy, kamera niżej) — ok. 0,04 USD.
4. **Klatki do trybu klatek:** UJ3-05 (2 obrazy), UJ3-10 (2 obrazy) — ok. 0,04 USD każdy, 0,16 USD, każdy do akceptacji.
5. **Odsłuch E01-S03-001 „Już po wszystkim.”** (1,38 s netto, 3 słowa — długość naturalna, bez podejrzanej ciszy):
   (a) czy to szept (SCEN L281: „szeptem”); (b) nagranie jest po POLSKU, a SCEN L281 mówi „po norwesku — napisy
   polskie” (Q-04) — decyzja D-1, czy plik zostaje.

Razem obrazy przygotowawcze: 11 obrazów, ok. 0,44 USD.

### Decyzje dla właściciela (krótko)
- **D-1 (Q-04):** język szeptu — zostaje polskie nagranie czy nowe po norwesku (wtedy okno ust do przeliczenia).
- **D-2 (Q-10):** wizjer przezroczysty (twarz i usta widoczne — potrzebne do UJ3-03 i UJ3-08) czy zasłonięty (wtedy
  UJ3-08 bez widocznych ust, szept jako głos zza wizjera).
- **D-3:** „Adam” pod krzywą — nakładka odręcznym krojem w montażu (propozycja) czy próba w obrazie.
- **D-4 (Q-05):** co robią dłonie przy otwartej fiolce i czy na końcu UJ3-09 fiolka jest już pusta (SCEN L287: pusta
  w UJ3-10). Bez decyzji: ujęcie neutralne, fiolka w UJ3-09 trzymana tak, że poziomu płynu nie widać.
- **D-5 / D-6:** cichy klik kapsla w UJ3-09; dźwięk śluzy poza kadrem w UJ3-10 — źródła milczą, domyślnie brak.
- **Metraż (Q-01):** sekwencja w montażu 47 s (plan 45 s + 2 s w UJ3-05) wobec deklarowanych 150 s — bez zmian w treści.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Generować (s) | W montażu (s) | Koszt (USD) |
|---|---|---|---|
| UJ3-01 | 4 | 4 | 0,27 |
| UJ3-02 | 4 | 3 | 0,27 |
| UJ3-03 | 8 | 8 | 0,54 |
| UJ3-04 | 4 | 3 | 0,27 |
| UJ3-05 | 9 | 9 | 0,61 |
| UJ3-06 | 4 | 3 | 0,27 |
| UJ3-07 | 4 | 3 | 0,27 |
| UJ3-08 | 4 | 3 (1,0–4,0 s klipu) | 0,27 |
| UJ3-09 | 5 | 5 | 0,34 |
| UJ3-10 (+UJ3-11) | 6 | 4 + 2 | 0,41 |
| **Razem wideo** | **52 s** | **47 s** | **ok. 3,51 USD** (52 × 0,0675; suma zaokrągleń w wierszach 3,52) |
| Obrazy przygotowawcze (sek. 5) | 11 obrazów | — | ok. 0,44 USD |

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy chodzeniu (UJ3-05, -07, -10) dodatkowo 10 kl./s na
   wycinku stóp.
2. Stopy zawsze na podłodze; sylwetka nie nachodzi na boks, szybę, szafy ani ściany; Vera nie wchodzi na nic.
3. Liczba osób = 1 (albo 0 w insertach i po wyjściu w UJ3-10); nikt nie jest zdublowany, także w odbiciu w szybie
   boksu; w UJ3-09 dokładnie dwie dłonie.
4. Drzwi śluzy: nie widać ich i nie otwierają się w żadnym klipie; boks zawsze po lewej, kamera przemysłowa po prawej.
5. Usta: tylko UJ3-08, pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania).
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (fiolka i kapsel, karteczka, dioda kamery).
7. Brak tekstu w obrazie (wydruki, krzywa, fiolka, kamera); napisy i „T−14” tylko w montażu.
8. Po miksie: strumień audio i poziom > -60 dB; szum wentylacji bez buczenia (pasmo < 200 Hz ≥ 15 dB ciszej).

## Podgląd audio całej sceny (2026-12-05, przed wideo)
- `media/scena3/audio/S3_podglad_audio_cala_scena.mp3` (47 s, oś montażu z sek. 6).
- Tło: `S4_tlo_laboratorium_BSL4` (ElevenLabs, 30 s, zapętlone) przefiltrowane → `media/scena3/audio/S3_tlo_laboratorium_bez_buczenia.wav` (3× górnoprzepustowy 300 Hz, odszumianie, dolnoprzepustowy 12 kHz). Przed filtrem pasmo < 200 Hz było GŁOŚNIEJSZE od reszty (-40,7 vs -46,7 dB) — to było buczenie; po filtrze -67,1 vs -52,0 dB (15 dB ciszej). Głośność ×3, średnio -42,6 dB. **Poprawka właściciela („w laboratorium jest cicho”): tło ×0,8, średnio -53,8 dB (ok. 25 dB pod szeptem).**
- Szept Very (E01-S03-001, polski) na 33,5 s (UJ3-08 + 1,5 s), ×1,5, średnio -28 dB (ok. 14 dB nad tłem).
- Szelest karteczki 22,0 s i 23,2 s (UJ3-05): zastępczo wycinki `S2_raport_podanie` ×0,4 — docelowo osobny efekt.
- Bez kroków, bez klików kapsla, bez śluzy (D-5/D-6), bez muzyki.
- **Poprawka właściciela 2 („szept OK, ale bez dźwięków i szumu, jakby samochody za oknem”): tło laboratorium usunięte całkowicie.** Zostają tylko szept (33,5 s) i szelest karteczki (22,0 i 23,2 s); między nimi cisza cyfrowa.

## Wynik generowania i montaż (2026-12-05)

- **Koszt:** wideo 10 klipów, 52 s = 3,53 USD (Seedance 2.5 Flash 480p); obrazy Seedream (klatki, referencje, odrzucone) ok. 0,63 USD.
- **Plik sceny:** `media/E01_ADAM_do_testow/E01_SCENA03_ADAM_Oslo_BSL4_T_minus_14.mp4` — 49,5 s, 854×480, 24 kl/s.
  Skrypt: `media/scena3/montaz/zloz_scene3.sh`; dźwięk: `media/scena3/montaz/S3_audio_montaz_49_5s.wav`;
  kontrola klatek co 0,5 s: `media/scena3/montaz/S3_kontrola_klatki_co_0_5s.jpg`.
- **Oś montażu:** 01 0–4 | 02 4–7 | 03 7–15 | 04 15–18 („Adam” nakładką) | 05 18–27 | 06 27–30 | 07 30–33 (klip 1–4 s) |
  08 33–36 (klip 1–4 s) | 09 36–41 | 10 41–47 + stopklatka pustego kadru 47–49,5 z napisem „T−14”.
- **Dźwięk:** bez tła (cisza cyfrowa); szept „Już po wszystkim.” od 33,5 s (napis PL 33,5–35,3); szelest karteczki 22,5 i 23,25 s.
  Pomiar: poza szeptem i szelestem -91 dB (cisza); szept max -9,8 dB.
- **Weryfikacja klipów (co 0,25 s + zbliżenia):** 01, 02, 04, 06 statyczne; 03 profil w lewo; 05 marsz, karteczka 4,5 s,
  przyklejona 5,25 s; 07 wejście z prawej, pochylenie przy boksie bez przenikania; 08 usta tylko 1,75–2,75 s klipu;
  09 dwie dłonie, zakrętka zdjęta i założona; stopy na podłodze wszędzie.
- **Odchylenie UJ3-10:** Vera zostaje przy boksie do ok. 2,5 s, ok. 3,0 s odwraca się przodem do kamery, wychodzi prawą
  krawędzią dopiero ok. 5,5–5,75 s (karta: do 2,8 s). Rozwiązanie bez płatnej powtórki: stopklatka ostatniej klatki 2,5 s
  pod napis. Powtórka klipu (6 s ≈ 0,41 USD) tylko na polecenie.

## Połączenie scen 2 i 3 (2026-12-05)

`media/E01_ADAM_do_testow/E01_SCENA02-03_ADAM_PSE_i_Oslo.mp4` — 114,75 s (scena 2: 0–65,25 s, scena 3: od 65,25 s),
twarde cięcie, dźwięk 48 kHz. Karteczka na kamerze zostaje (decyzja właściciela).
