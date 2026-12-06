# E01 — Scena 5 (Centrum PSE, popołudnie, T minus 9 dni): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ07_scena5.md` (kwestie, kolejność, akcja: sek. 2, 3A–3G, 5, 6, 7), okna ust z realnego
audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja „## UJ07_scena5”), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-S05-001…009), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`
(§0, §3, §9, §11, §12, §14, dodatki ECHO-103), wzór `KARTY_UJEC_P1.md`, ta sama sala w `KARTY_UJEC_sceny_2.md`. Obrazy
referencyjne obejrzane na planszach `/tmp/claude-0/plansze/UJ07_scena5_sala1.jpg`, `_sala2.jpg`, `_marta.jpg`. Ten plik niczego
nie generuje i nic nie kosztuje.

Cechy tej sekwencji: w kadrze jest TYLKO Marta. Marcin (radio) i Karolina (telefon) to głosy zza kadru. Dlatego w ujęciach
z ich kwestiami „okno” z tabeli audio to miejsce pliku dźwiękowego w montażu, a NIE ruch ust w obrazie: Marta ma wtedy usta
zamknięte przez cały klip.

## 0. Co zmieniam względem planu UJ07 (i dlaczego — z rejestru błędów)

| Plan UJ07 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ7-09 (cisza, zbliżenie, „kamera nie rusza się”) i UJ7-10 (zbliżenie, „ta sama poza i oświetlenie”) — dwa klipy z tym samym kadrem po sobie | jeden klip „UJ7-09/10” (8 s): cisza 3 s, oddech, „I co? Przypomina?” | rejestr scen 0–1 (§3, §10): ten sam punkt widzenia po cięciu = „urwana klatka”; dwa klipy z jednym cięciem → jedno ujęcie |
| Same zbliżenia Marty UJ7-05…UJ7-13 (plan: „Zbliżenie Marty” 6 razy) | każde ujęcie inny plan lub kąt (sek. 4); ten sam plan i kąt nigdy więcej niż dwa razy z rzędu | §11 |
| UJ7-04 insert: dłoń Marty „zdejmuje słuchawki i odkłada je”, potem odbiera — przy twarzy poza kadrem słuchawki musiałyby „wjechać” do kadru z powietrza | zdjęcie słuchawek przeniesione na KONIEC UJ7-03 (po kwestii, w kadrze, oboma rękami); w UJ7-04 słuchawki już leżą na biurku od pierwszej klatki, dłoń tylko podnosi telefon | ECHO-103: rekwizyty pojawiają się/znikają; S2-C: akcja fizyczna po oknie mowy, nie przed |
| UJ7-04: na ekranie telefonu napis „Karolina” (SCEN L383) | ekran podświetlony, układ połączenia przychodzącego BEZ czytelnego tekstu; imię „Karolina” nakładane w montażu na ekran (telefon nieruchomy 0–2,2 s, żeby nakładka trzymała się ekranu) — **decyzja właściciela** | AN3 R-45 / P1: generator psuje napisy; tekst tylko w montażu |
| UJ7-14: „odblokowuje drugi telefon” — skąd się bierze, BRAK DANYCH (LK-07) | prywatny telefon leży na biurku od pierwszego ujęcia (ekranem w dół, jasne beżowe etui — PROPOZYCJA, „wyraźnie inny” wg BEAT L94); w UJ7-15 chowa go do prawej kieszeni kurtki | ECHO-103: rekwizyt bez ustalonego miejsca = pojawia się znikąd |
| UJ7-02 „notuje” (czym: BRAK DANYCH) | wpisuje kilka słów na klawiaturze (bez nowego rekwizytu) | ECHO-103: każdy nowy rekwizyt to ryzyko ciągłości |
| Słuchawki (SCEN L374) — nie ma ich na referencji postaci | opisane w każdym prompcie UJ7-01…03; mikrofon na pałąku po PRAWEJ stronie twarzy (z dala od kamery), żeby nie zasłaniał ust | P1/ECHO-103: rekwizyt spoza referencji opisywać w każdym prompcie; §1: pomiar ust tylko na widocznych ustach |
| Telefon „ucho zwrócone ku kamerze” (sek. 3.1, ZAŁOŻENIE) | telefon w PRAWEJ ręce przy PRAWYM uchu, czyli po stronie dalszej od kamery — usta i policzek bliższy kamerze odsłonięte | §1 i §9: pomiar ust na zbliżeniu; dłoń z telefonem nie może zasłaniać ust |
| Wygląd Marty wg BEAT L10 („marynarka”, sek. 3G) | strój przepisany z referencji `MARTA_38_*`: ciemnografitowa kurtka na zamek ze stójką (jak w sc. 2) | ECHO-103: strój z obrazu referencyjnego, nie ze scenariusza (RZ-10, Q-09) |
| Dźwięk „PSE hum”, „hum serwerów i klimatyzacji” (sek. 3B) | tło sali jak w sc. 2 po poprawce: cichy gwar, wentylatory komputerów, klawiatury — BEZ buczenia; „cisza” = samo tło, bez głosów | dodatki ECHO-103: tło bez buczenia (pasmo < 200 Hz); właściciel o `S6_tlo_PSE`: „brzmiał jak transformator” |
| Okna mowy z planu (tempo 2,5 sł./s, sek. 4.1) | okna z mowy NETTO realnego audio (tabela UJ07_scena5), +1 s zapasu; ruchy fizyczne poza oknem mowy Marty | S2-B, S2-C, S2-D |
| Długości: UJ7-15 3 s, UJ7-14 4 s (plan), 4 s (tabela audio) | UJ7-14 i UJ7-15 po 5 s | S2-C: dużo akcji w krótkim klipie = spóźnienia |
| Ujęcia 3 s (Q-12) | wszystkie klipy ≥ 4 s (wymóg generatora); nadmiar wycinany w montażu | §9, §12 pkt 1 |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Sala dyspozytorska PSE (M02, wersja z mapą Polski).** Referencje: `M02_PSE_SALA_PL_popoludnie` (widok od szklanych drzwi,
ciepłe popołudniowe światło — podstawowa dla tej sceny), `M02_PSE_SALA_PL_glowny`, `_widok_N`, `_widok_E`, `_widok_S`.
Z obrazów: na ścianie czołowej (widok `glowny`/`popoludnie`/`widok_N`) duży telebim z ZIELONĄ, spokojną mapą Polski
z białymi liniami sieci; z lewej od telebimu szara szafa, z prawej strony sali rząd dużych okien z popołudniowym słońcem
(ciepłe smugi na podłodze); sufit z kasetonami klimatyzacji i korytami kablowymi. Biurka-konsole stoją rzędami przodem do
telebimu: na każdym dwa monitory, klawiatura, czarny telefon stacjonarny; czarne krzesła biurowe na kółkach (obrotowe).
Podłoga jasna, z liniami podłogi technicznej. **Szklane drzwi** w ścianie od strony kamery (`glowny`: prawa krawędź na
pierwszym planie; `widok_S`: na wprost, klamka-pochwyt pionowy po lewej krawędzi skrzydła, czytnik kart obok) — w tej
scenie ZAMKNIĘTE przez całą sekwencję, nikt ich nie dotyka, nikt nie wchodzi ani nie wychodzi. Nikt w tej scenie nie
chodzi: Marta siedzi cały czas (obrót krzesłem w UJ7-06 i UJ7-15), więc ryzyko przechodzenia przez meble nie występuje.

**Stanowisko Marty (PROPOZYCJA na podstawie sek. 3.1 planu).** Biurko w drugim rzędzie, w prawej połowie sali, przodem do
telebimu. Patrząc z jej miejsca: przed nią dwa monitory (lewy — ogólny, prawy — wykres obciążenia bez czytelnych opisów),
klawiatura, mysz po prawej. Na blacie po PRAWEJ od klawiatury: czarny smartfon służbowy ekranem do góry; po LEWEJ od
klawiatury: prywatny smartfon w jasnym beżowym etui, ekranem w dół. Telefon stacjonarny stoi w lewym tylnym rogu biurka
i w tej scenie NIE dzwoni i nikt go nie dotyka. Obok miejsca Marty nikt nie siedzi.

**Oś akcji:** Marta zawsze w PRAWEJ połowie kadru. Przy pracy patrzy w LEWO kadru (na monitory i telebim w głębi z lewej).
Od UJ7-06 do UJ7-13 jest lekko obrócona krzesłem od monitorów, twarzą bardziej do kamery, wzrok „przed siebie” tuż obok
obiektywu z lewej strony. W UJ7-15 obraca się z powrotem w lewo, do monitorów. Kamera zawsze po tej samej stronie
(od przodu-lewej strony Marty, od strony telebimu); nie przechodzimy na drugą stronę.

**Barwa:** chłodne, robocze światło sali + ciepłe smugi popołudniowego słońca z okien, jak na `M02_PSE_SALA_PL_popoludnie`
(łączy SCEN L13 „ciepłe barwy” i TECH L30 „chłodne, robocze”; RZ-15 — decyzja właściciela w sek. 5) — każdy prompt.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Marta (38) | `MARTA_38_glowny`, `_3_4_lewo` (patrzy w lewo — większość ujęć), `_profil_lewo` (UJ7-02, -15), `_tyl` (UJ7-01) | ciemnobrązowe włosy upięte nisko w luźny kok, kilka luźnych pasm przy twarzy; ciemnografitowa, luźna kurtka na zamek ze stójką, ciemna koszulka pod spodem; ciemne proste spodnie, ciemne buty. Rekwizyty spoza referencji (opisywać w każdym prompcie, w którym są): czarne słuchawki nauszne z mikrofonem na pałąku po prawej stronie twarzy (UJ7-01…03, potem leżą na biurku); czarny smartfon służbowy; prywatny smartfon w jasnym beżowym etui |
| Marcin | brak (tylko głos przez radio, BEAT L11: „tylko głos, nie widać twarzy”) | nie pojawia się w obrazie |
| Karolina (19) | `KAROLINA_19_*` istnieją, ale w tej scenie NIE są używane (tylko głos z telefonu, BEAT L91) | nie pojawia się w obrazie |
| Statyści (tylko UJ7-01) | bez referencji | 2–3 operatorów daleko w głębi przy biurkach, siedzą, nieostrzy; NIKT nie ma ciemnych włosów upiętych w kok ani ciemnografitowej kurtki (żeby nie powstała druga Marta) i nikt nie przypomina Tomka ze sc. 2 |

Głosy do generatora: w ujęciach, w których mówi Marta — jej głos (`E01-S05-00x`) jako „Marta (voice of Audio 1)”, Marta =
Image 1. W ujęciach z głosem Marcina lub Karoliny NIE podajemy ich nagrań do generatora (generator mógłby poruszyć ustami
Marty pod cudzy głos); głos z radia/telefonu wchodzi tylko w montażu.

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt | UJ7-01 | UJ7-02 | UJ7-03 | UJ7-04 | UJ7-05 | UJ7-06–08 | UJ7-09/10–11 | UJ7-12 | UJ7-13 | UJ7-14 | UJ7-15 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Słuchawki z mikrofonem | na głowie | na głowie | na głowie; 6,0–7,5 s zdejmuje oboma rękami, 7,5–8,5 kładzie na blat z lewej przed klawiaturą | leżą na blacie z lewej, nikt ich nie rusza | na blacie (poza kadrem) | na blacie | na blacie | na blacie | na blacie | leżą w kadrze z lewej, nieruszane | na blacie |
| Smartfon służbowy (czarny) | na blacie po prawej od klawiatury, ekranem do góry, ciemny | j.w. | j.w. | 0–2,2 s wibruje, ekran podświetlony; 2,2–3,0 PRAWA ręka podnosi; 3,0–4,0 wynosi z kadru w górę | w PRAWEJ ręce przy PRAWYM uchu | przy prawym uchu | przy prawym uchu | do 6,5 s przy uchu; 6,5–7,3 opuszcza do piersi; 7,3–8,0 kciuk rozłącza | w prawej ręce na wysokości piersi | 0–1,0 prawa ręka kładzie go ekranem w dół na dawne miejsce | leży na blacie |
| Smartfon prywatny (beżowe etui) | na blacie po lewej od klawiatury, ekranem w dół | j.w. | j.w. | leży w kadrze z lewej u góry, NIE wibruje, nieruszany | leży | leży | leży | leży | leży | 1,0–1,6 bierze go prawą ręką, odwraca; potem w obu dłoniach | w obu dłoniach; 1,0–2,0 PRAWA ręka wsuwa go do prawej kieszeni kurtki |
| Krzesło Marty (obrotowe) | przodem do monitorów | przodem do monitorów | przodem do monitorów | — | przodem do monitorów | UJ7-06 3,5–5,0 s obraca się o ok. 30° od monitorów, ku kamerze; dalej tak | obrócone | obrócone | obrócone | — | 2,0–3,2 s obraca się z powrotem przodem do monitorów |
| Szklane drzwi sali | zamknięte (prawy pierwszy plan) | poza kadrem, zamknięte | zamknięte | — | — | — | — | — | — | — | zamknięte, jeśli w kadrze |
| Telebim (mapa Polski) | zielona, spokojna | zielona (w tle z lewej) | zielona | — | nieostra | nieostra | nieostra | nieostra | nieostra | — | zielona |
| Telefon stacjonarny na biurku | stoi, cicho | stoi | stoi | poza kadrem | — | — | — | — | — | poza kadrem | stoi |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem 1 s przed mową; zapas wycinany w montażu).
„Okno ust” = jedyny czas, gdy Marta porusza ustami. „Okno głosu” = gdzie w montażu wchodzi głos zza kadru (Marcin,
Karolina) — Marta ma wtedy usta zamknięte. Liczby okien przepisane z tabeli „## UJ07_scena5” w
`E01_ujecia_dopasowane_do_audio.md`. Każdy prompt zawiera: barwę z sek. 1, opis Marty z sek. 2 (z rekwizytami), oś akcji,
„EXACTLY ONE person in the foreground (Marta), she appears ONCE, nobody close to the camera, no shoulder or head in the
foreground”, „No cut inside the clip”, zakaz tekstu (ekrany, mapa, telefon bez czytelnych liter), muzyki i logo; „the
chair, desk, keyboard and phones are solid, her hands never pass through them”.

### UJ7-01 — sala PSE, Marta przy konsoli (bez mowy) — 4 s
- **Kadr:** plan ogólny sali z wysokości stojącego człowieka, od strony szklanych drzwi (`M02_PSE_SALA_PL_popoludnie`);
  kamera statyczna (ROZP L440). Telebim z zieloną mapą w głębi na środku, okna z prawej.
- **Start:** Marta siedzi przy biurku w drugim rzędzie, w PRAWEJ połowie kadru, widziana z tyłu w 3/4 (`MARTA_38_tyl`),
  przodem do monitorów i telebimu, słuchawki na głowie; prawa dłoń na myszy. Sala PRAWIE PEŁNA (ECHO-122): operatorzy
  siedzą przy niemal każdym biurku, dalsi nieostrzy; wolne są tylko biurka tuż obok Marty. Szklane drzwi na prawym pierwszym planie ZAMKNIĘTE.
- **Sekunda po sekundzie:** 0–1,5 wszyscy pracują spokojnie, nikt nie wstaje; Marta patrzy w lewy monitor; 1,5–3,0
  przesuwa wzrok z lewego monitora na prawy (lekki obrót głowy, widać zarys policzka); 3,0–4,0 nieruchomieje, jakby
  zaczęła słuchać (prawa dłoń zostaje na myszy).
- **Koniec:** Marta siedzi, słuchawki na głowie, patrzy w prawy monitor.
- **Dźwięk:** tło sali (cichy gwar, wentylatory komputerów, pojedyncze kliknięcia klawiszy — bez buczenia, kontrola jak w
  sc. 2); w ostatniej sekundzie cichy szum radia (wejście pod UJ7-02).
- **NIGDY:** szklane drzwi się nie otwierają, nikt nie wchodzi ani nie przechodzi przez kadr; mapa nie zmienia koloru
  (żadnych pomarańczowych/czerwonych punktów — NIE używać `_mapa_pomaranczowa` ani `M02_PSE_SALA_*` bez „PL”, tam jest
  mapa Japonii); żaden statysta nie wygląda jak Marta; brak napisów.
- **Kontrola:** jedna Marta; mapa zielona = mapa Polski; nikt nie wstaje.

### UJ7-02 — Marcin przez radio (okno głosu Marcina) — 12 s
- **Kadr:** plan średni Marty (od pasa), z przodu-lewej strony, poziomo; Marta w PRAWEJ połowie kadru, w 3/4 profilu
  patrzy w LEWO na monitory (`MARTA_38_profil_lewo` + `_3_4_lewo`); tło: okna z popołudniowym światłem i fragment
  telebimu z lewej, nieostre (`M02_PSE_SALA_PL_widok_E`). Kamera statyczna.
- **Start:** jak koniec UJ7-01 (inny kąt); słuchawki na głowie, mikrofon po prawej stronie twarzy; prawa dłoń na myszy,
  lewa na blacie.
- **Sekunda po sekundzie:** 0–1,5 patrzy w prawy monitor; 1,5–3,0 słucha, brwi minimalnie ściągnięte; ok. 2,8 jedno małe
  kiwnięcie głową („jak myśleliśmy”); 3,0–5,5 obie dłonie na klawiaturze, wpisuje kilka słów (notatka), wzrok na monitorze;
  5,5–8,5 przestaje pisać, dłonie zostają na klawiaturze, szczęka zwarta, oddech równy; ok. 7,5 wstrzymuje oddech na pół
  sekundy („zgody na odłączenie”); 8,5–10,0 przenosi wzrok na drugi monitor (wykres obciążenia); 10,0–12,0 patrzy na
  wykres, nieruchomo.
- **Okno głosu:** MARCIN S05-001 1,50–8,45 (mowa netto 6,95 s) — tylko w montażu, z szumem i lekkimi zakłóceniami radia.
  **Marta: usta zamknięte przez cały klip.** Do generatora nie podajemy nagrania Marcina.
- **Koniec:** siedzi przodem do monitorów, dłonie na klawiaturze, wzrok na prawym monitorze.
- **NIGDY:** Marta nie mówi i nie porusza ustami; nikt inny nie wchodzi w kadr; na monitorach brak czytelnych liter i cyfr.

### UJ7-03 — „Daj mi pół godziny…” i zdejmuje słuchawki (okno Marty) — 9 s
- **Kadr:** plan zbliżony (od piersi), bardziej z przodu niż UJ7-02, lekko z dołu; Marta w PRAWEJ połowie kadru, 3/4 w
  lewo (`MARTA_38_3_4_lewo`); tło: sala za nią, nieostra (`widok_E`). Kamera statyczna.
- **Start:** słuchawki na głowie, mikrofon na pałąku po prawej stronie, przy kąciku ust (NIE zasłania ust); dłonie na
  klawiaturze (dół kadru).
- **Sekunda po sekundzie:** 0–1,3 patrzy w prawy monitor, nieruchomo; 1,3 podnosi wzrok prosto przed siebie;
  1,50–4,77 **mówi** zdecydowanie, rzeczowo (brwi lekko w górę przy „pół godziny”, przy „Sprawdzę” wzrok na monitor);
  4,8–5,5 krótki wydech nosem, usta zamknięte; 5,5–6,0 PRAWĄ ręką naciska przycisk na prawej muszli słuchawek (koniec
  łączności); 6,0–7,5 oboma rękami zdejmuje słuchawki z głowy (kok i włosy bez zmian); 7,5–8,5 opuszcza je i kładzie na
  blat z lewej przed klawiaturą (ręce schodzą do dolnej krawędzi kadru); 8,5–9,0 dłonie na blacie, patrzy w monitor.
- **Okno ust:** Marta S05-002 1,50–4,77 (mowa netto 3,27 s).
- **Dźwięk:** zdjęcie i odłożenie słuchawek — ciche stuknięcie o blat na zmierzoną klatkę (ok. 8,3 s).
- **Koniec:** bez słuchawek, dłonie na blacie; słuchawki leżą na blacie z lewej.
- **NIGDY:** ruch rąk do słuchawek przed końcem mowy (4,77); słuchawki nie znikają w powietrzu — widać, jak schodzą w dół
  do blatu; nie dotyka telefonu.

### UJ7-04 — telefon wibruje, dłoń odbiera (insert, bez mowy) — 4 s
- **Kadr:** detal blatu z góry (prawie pionowo), kamera statyczna; w kadrze: dolny brzeg klawiatury u góry kadru, czarny
  smartfon służbowy na środku-prawo, słuchawki leżące z lewej, prywatny telefon w beżowym etui ekranem w dół w lewym górnym
  rogu. Telefonu stacjonarnego NIE ma w kadrze. Twarzy i tułowia Marty nie widać. Najlepiej pierwsza klatka z Seedream
  (sek. 5, pkt 3).
- **Start:** smartfon leży ekranem do góry; ekran ciemny przez pierwsze 0,2 s.
- **Sekunda po sekundzie:** 0,2–2,2 ekran rozświetla się ekranem połączenia przychodzącego (jasne tło, okrągła ikona, BEZ
  czytelnych liter), telefon wibruje w miejscu — NIE przesuwa się po blacie; 2,2–3,0 PRAWA dłoń Marty wchodzi w kadr od
  prawej dolnej krawędzi i bierze telefon (kciuk na ekranie); 3,0–4,0 podnosi telefon i wynosi go z kadru w górę (do ucha).
  Słuchawki i prywatny telefon leżą bez ruchu.
- **Napis:** „Karolina” — nakładka w montażu na ekran 0,3–2,2 s (jeśli właściciel wybierze napis w obrazie, osobna decyzja,
  sek. 5).
- **Dźwięk:** wibracja telefonu o blat — impulsy nakładane na zmierzone klatki drgania (ok. 0,2–2,2 s); brak dzwonka.
- **Koniec:** na blacie zostają słuchawki i prywatny telefon; służbowego brak (jest w dłoni poza kadrem).
- **NIGDY:** dzwoni ani świeci telefon stacjonarny lub prywatny; druga dłoń; tekst na ekranie; telefon zmienia kolor.

### UJ7-05 — „Hej. Co tam?” (okno Marty) — 5 s
- **Kadr:** zbliżenie (od ramion), 3/4, Marta patrzy w LEWO, poziomo; PRAWA połowa kadru; tło: sala nieostra (`widok_E`).
  Kamera statyczna.
- **Start:** czarny telefon w PRAWEJ ręce przy PRAWYM uchu (strona dalsza od kamery — widać dłoń i krawędź telefonu za
  policzkiem); usta i bliższy kamerze policzek odsłonięte; bez słuchawek na głowie.
- **Sekunda po sekundzie:** 0–0,5 telefon już przy uchu, nieruchomo; 0,5–1,3 uśmiech zaczyna się w oczach i kącikach ust,
  ramiona lekko opadają (rozluźnienie); 1,50–3,36 **mówi** miękko, ciepło, ciszej niż w UJ7-03 („Hej” lekko przeciągnięte);
  3,4–5,0 słucha, usta zamknięte, wzrok miękki, głowa lekko pochylona ku telefonowi.
- **Okno ust:** Marta S05-003 1,50–3,36 (mowa netto 1,86 s; „one short line, mouth moves only about 1.9 s”).
- **Koniec:** telefon przy prawym uchu, siedzi przodem do monitorów, usta zamknięte.
- **NIGDY:** telefon nie przechodzi do lewej ręki ani do lewego ucha; dłoń nie zasłania ust; słuchawki nie wracają na głowę.

### UJ7-06 — Karolina: „Mamo, byliśmy z Michałem…” (okno głosu Karoliny) — 7 s
- **Kadr:** plan zbliżony (od piersi), z boku-przodu, trochę wyżej niż UJ7-05; PRAWA połowa kadru; na początku Marta w
  3/4 w lewo (`_3_4_lewo`), na końcu prawie en face (`_glowny`). Kamera statyczna.
- **Start:** jak koniec UJ7-05.
- **Sekunda po sekundzie:** 0–1,5 słucha, brwi lekko uniesione (zaciekawienie); 1,5–3,5 wzrok mięknie i odrywa się od
  monitorów, półuśmiech; 3,5–5,0 powoli obraca się na krześle o ok. 30° od monitorów, w stronę kamery (obraca się całe
  krzesło i tułów, telefon zostaje przy prawym uchu, lewa dłoń opada na kolano); 5,0–7,0 siedzi nieruchomo, spokojny oddech,
  wzrok przed siebie tuż obok obiektywu z lewej.
- **Okno głosu:** KAROLINA S05-004 1,50–4,97 (mowa netto 3,47 s) — tylko w montażu, pasmo telefonu, w tle bardzo cichy
  gwar lokalu. **Marta: usta zamknięte cały klip.**
- **Koniec:** Marta obrócona od monitorów, telefon przy prawym uchu, lewa dłoń na kolanie.
- **NIGDY:** Marta mówi; krzesło odjeżdża po podłodze (obraca się w miejscu); obrót dalej niż do ok. 30°.

### UJ7-07 — „Tej w Zachęcie?” (okno Marty) — 5 s
- **Kadr:** zbliżenie twarzy prawie en face (lekko z lewej), z lekko niższej pozycji; PRAWA połowa kadru; tło nieostre.
  Kamera statyczna. (Inny kąt niż UJ7-06.)
- **Start:** jak koniec UJ7-06.
- **Sekunda po sekundzie:** 0–1,2 słucha; 1,2 brwi idą w górę; 1,50–2,78 **mówi** krótko, z zaciekawieniem, głowa lekko
  przechylona; 2,8–5,0 słucha z półuśmiechem, wzrok w bok (w lewo od obiektywu), usta zamknięte.
- **Okno ust:** Marta S05-005 1,50–2,78 (mowa netto 1,28 s; „one short line, mouth moves only about 1.3 s”).
- **Koniec:** telefon przy prawym uchu, półuśmiech, usta zamknięte.

### UJ7-08 — Karolina: obraz z wodospadem, „przypomina tatę” (okno głosu Karoliny) — 10 s
- **Kadr:** plan zbliżony (od piersi), 3/4 w lewo, z lekko wyższej pozycji, kamera statyczna; PRAWA połowa kadru (inny kąt
  niż UJ7-07, inny plan niż UJ7-06).
- **Start:** jak koniec UJ7-07.
- **Sekunda po sekundzie:** 0–7,0 słucha nieruchomo, twarz spokojna, oddech równy, mikroruchy minimalne (bez gestów);
  7,0–7,5 oczy przestają się poruszać; 7,5–10,0 zastyga: wzrok w jednym punkcie, usta zamknięte, brak reakcji „z góry”.
- **Okno głosu:** KAROLINA S05-006 1,50–7,52 (mowa netto 6,02 s) — tylko w montażu. **Marta: usta zamknięte cały klip.**
- **Koniec:** nieruchoma twarz, wzrok w jeden punkt, telefon przy prawym uchu.
- **NIGDY:** łzy, drżenie ust, melodramatyczny gest (BEAT L92); Marta mówi.

### UJ7-09/10 — cisza, potem „I co? Przypomina?” (okno Marty) — 8 s (jeden klip zamiast dwóch)
- **Kadr:** duże zbliżenie twarzy (od brody do czoła z zapasem), en face, kamera ZABLOKOWANA, bez najazdu, bez cięcia
  (OPIS L66); PRAWA połowa kadru; tło całkowicie nieostre.
- **Start:** jak koniec UJ7-08: nieruchoma twarz, telefon przy prawym uchu (krawędź telefonu i palce za policzkiem).
- **Sekunda po sekundzie:** 0–1,0 nieruchomo (zapas); 1,0–4,0 **cisza** (3 s): nic się nie zmienia na zewnątrz, oddech
  wstrzymany, wzrok w jednym punkcie, brwi rozluźnione, usta zamknięte; 4,0–4,4 powolny cichy wdech, spojrzenie „wraca” z
  daleka, wewnętrzne końce brwi lekko w górę; 4,50–6,30 **mówi** ciszej, cieplej i bardziej skupiona („innym głosem”), mała
  pauza po „I co?”; 6,3–8,0 czeka na odpowiedź, ledwie widoczny półuśmiech, usta zamknięte.
- **Okno ust:** Marta S05-007 4,50–6,30 (= okno 1,50–3,30 z tabeli dla UJ7-10, przesunięte o 3,00 s ciszy UJ7-09; mowa
  netto 1,80 s).
- **Dźwięk:** 1,0–4,5 tylko tło sali (bez głosów, bez efektów); cichy wdech ok. 4,0 tylko jeśli właściciel zaakceptuje
  (PROPOZYCJA planu).
- **Montaż:** wejście od 1,0 s (zapas wycięty) — cisza na ekranie 3,0 s jak w planie.
- **Koniec:** twarz skupiona, czeka, telefon przy uchu.
- **NIGDY:** kamera się rusza; łzy; ruch ust w ciszy (1,0–4,5).

### UJ7-11 — Karolina: „Nie wiem. Może trochę. Mamo — wszystko dobrze?” (okno głosu Karoliny) — 9 s
- **Kadr:** plan zbliżony (od piersi), 3/4 w lewo, poziomo, kamera statyczna; PRAWA połowa kadru (inny plan niż UJ7-09/10).
- **Start:** jak koniec UJ7-09/10.
- **Sekunda po sekundzie:** 0–3,5 słucha, oczy skupione; ok. 4,5 (przy „wszystko dobrze?”) brwi minimalnie się ściągają;
  4,8–5,8 wzrok schodzi na sekundę w dół i wraca; 6,3–9,0 patrzy przed siebie (tuż obok obiektywu z lewej), oddech cichy,
  usta zamknięte; palce prawej dłoni minimalnie zaciskają się na telefonie.
- **Okno głosu:** KAROLINA S05-008 1,50–6,27 (mowa netto 4,77 s) — tylko w montażu. **Marta: usta zamknięte cały klip.**
  Odsłuch (sek. 5).
- **Koniec:** patrzy przed siebie, telefon przy prawym uchu.

### UJ7-12 — „Tak. Idź oglądać wystawę. Dobranoc kochanie.” i rozłącza (okno Marty) — 9 s
- **Kadr:** zbliżenie (od ramion), 3/4 w lewo, poziomo, kamera statyczna (jak UJ7-05 — nie sąsiaduje z nim); PRAWA połowa
  kadru.
- **Start:** jak koniec UJ7-11.
- **Sekunda po sekundzie:** 0–1,0 patrzy przed siebie; 1,0–1,4 mały wdech; 1,50–5,54 **mówi** ciepło, ale zamknięcie: „Tak.”
  krótko, „Dobranoc kochanie” wolniej, powieki opadają o ułamek na „kochanie”; 5,6–6,5 usta zamknięte, nieruchomo; 6,5–7,3
  PRAWĄ ręką opuszcza telefon od ucha na wysokość piersi (ekran ku sobie); 7,3–8,0 kciukiem prawej dłoni dotyka ekranu
  (rozłączenie); 8,0–9,0 trzyma telefon przy piersi, twarz gaśnie do neutralnej, wzrok przed siebie.
- **Okno ust:** Marta S05-009 1,50–5,54 (mowa netto 4,04 s). Odsłuch (sek. 5).
- **Dźwięk:** klik rozłączenia — BRAK DANYCH, nie dodajemy (plan).
- **Koniec:** telefon w prawej dłoni na wysokości piersi, obrócona od monitorów.
- **NIGDY:** opuszcza telefon przed końcem mowy (5,54); telefon przechodzi do lewej ręki.

### UJ7-13 — chwila, która zostaje (bez mowy) — 4 s
- **Kadr:** plan średni (od pasa), prawie en face, z lekko wyższej pozycji, kamera ZABLOKOWANA (OPIS L66: „tu stoi i
  czeka”); PRAWA połowa kadru; tło: sala, okna z lewej ciepło, nieostre.
- **Start:** jak koniec UJ7-12 (inny plan): telefon w prawej dłoni przy piersi, lewa dłoń na kolanie.
- **Sekunda po sekundzie:** 0–1,0 nieruchomo (zapas); 1,0–2,0 wzrok przed siebie w jeden punkt, usta zamknięte (mogą być
  lekko rozchylone, nieruchome); ok. 2,0 mikroruch przełknięcia; 2,5–3,8 powolny wdech i wydech; 3,8–4,0 nieruchomo.
- **Dźwięk:** 3 s samego tła sali, bez głosów i efektów (DZW L24).
- **Koniec:** jak start.
- **NIGDY:** łzy, gest „z góry”, ruch kamery, ruch ust.

### UJ7-14 — prywatny telefon, wiadomość do Agi (insert, bez mowy) — 5 s (zamiast 4)
- **Kadr:** ten sam detal blatu z góry co UJ7-04 (ta sama pierwsza klatka z Seedream, sek. 5), kamera statyczna; w kadrze
  słuchawki z lewej, prywatny telefon w beżowym etui ekranem w dół w lewym górnym rogu; puste miejsce po służbowym telefonie.
  Twarzy nie widać.
- **Start:** puste miejsce po prawej (służbowy telefon jest w dłoni poza kadrem).
- **Sekunda po sekundzie:** 0–1,0 PRAWA dłoń wchodzi od prawej dolnej krawędzi z czarnym telefonem i kładzie go ekranem w
  dół na dawne miejsce; 1,0–1,6 ta sama dłoń sięga po beżowy telefon i odwraca go ekranem do góry, unosi nad blat; 1,6–2,2
  lewa dłoń wchodzi od dołu, telefon trzymany oboma rękami nad blatem; kciuk odblokowuje (przesunięcie w górę); 2,2–4,2 oba
  kciuki piszą krótką wiadomość, bez pośpiechu; ok. 3,8 krótka pauza palców przed ostatnim słowem; 4,2–4,5 kciuk dotyka
  ekranu (wysłanie); 4,5–5,0 telefon nieruchomo w obu dłoniach.
- **Ekran:** nieczytelny (kąt, rozmycie) — treść wiadomości („Aga, jutro możesz pogadać?…”) NIE w obrazie (Q-06 A; wariant B
  = osobna nakładka w montażu, decyzja właściciela).
- **Dźwięk:** ciche stuknięcia kciuków o szkło na zmierzone klatki (2,2–4,2); telefon kładziony na blat ok. 0,8 s.
- **Koniec:** prywatny telefon w obu dłoniach nad blatem; służbowy leży ekranem w dół; słuchawki bez zmian.
- **NIGDY:** trzeci telefon; dłonie przenikają przez telefony lub blat; czytelny tekst; telefon stacjonarny w kadrze.

### UJ7-15 — chowa telefon, wraca do monitorów (bez mowy) — 5 s (zamiast 3)
- **Kadr:** plan średni szeroki z boku-przodu (jak UJ7-02, ale szerzej, widać krzesło i biurko z monitorami), `widok_E`;
  Marta w PRAWEJ połowie kadru, monitory i telebim w głębi z lewej. Tu dozwolony bardzo wolny odjazd kamery (nikt nie chodzi;
  bez zmiany planu).
- **Start:** siedzi obrócona od monitorów, prywatny telefon w obu dłoniach na wysokości piersi; słuchawki i służbowy
  telefon leżą na blacie.
- **Sekunda po sekundzie:** 0–1,0 patrzy w dół na telefon; 1,0–2,0 PRAWĄ ręką wsuwa telefon do prawej kieszeni kurtki
  (lewa ręka opada na blat); 2,0–3,2 obraca się na krześle z powrotem przodem do monitorów (w lewo kadru), wzrok wędruje na
  monitory i nabiera zawodowej ostrości; 3,2–4,0 obie dłonie kładzie na klawiaturze, prostuje plecy; 4,0–5,0 pracuje
  spokojnie, brwi minimalnie ściągnięte, usta zamknięte.
- **Dźwięk:** tło sali, klawisze wracają ok. 3,5 s (na zmierzone klatki); brak muzyki (muzyka dopiero w P2).
- **Koniec (ostatnia klatka sekwencji):** Marta przy konsoli przodem do monitorów, profil w lewo, dłonie na klawiaturze;
  telebim zielony. Przejście do P2: DISSOLVE albo CUT — Q-03 (RZ-17) bez zmian w tym pliku.
- **NIGDY:** zakłada z powrotem słuchawki (nie ma tego w planie); telefon „znika” poza kieszenią; krzesło przejeżdża przez
  biurko; ktoś wchodzi przez szklane drzwi.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Wybór referencji sali** — bez kosztu: tylko `M02_PSE_SALA_PL_*` (mapa Polski, zielona). `M02_PSE_SALA_glowny/_widok_*`
   bez „PL” i `_wariant_swiatla` mają mapę Japonii — NIE używać; `_mapa_pomaranczowa`/`_mapa_czerwona` — nie w tej scenie
   (SCEN L373 „Telebimy spokojne”; Q-07). Uwaga: widoki M02 nie są w pełni spójne między sobą (np. `widok_W` ma okna z lewej
   i telebim z prawej) — w tej scenie używamy tylko `popoludnie` (UJ7-01) i `widok_E` (pozostałe), żeby nie odwrócić osi.
2. **Stanowisko Marty z boku** (Seedream na bazie `M02_PSE_SALA_PL_widok_E` + `popoludnie`, ok. 0,04 USD): jedno biurko z
   bliska z dwoma monitorami bez czytelnego tekstu, klawiaturą, czarnym smartfonem po prawej, beżowym telefonem ekranem w dół
   po lewej, telefonem stacjonarnym w lewym tylnym rogu, puste krzesło obrotowe; popołudniowe światło. Tło dla UJ7-02, -03,
   -05…-13, -15.
3. **Detal blatu z góry** (Seedream, ok. 0,04 USD): klawiatura u góry, czarny smartfon (ekran ciemny), słuchawki z lewej,
   beżowy telefon ekranem w dół w lewym górnym rogu, bez telefonu stacjonarnego — pierwsza klatka UJ7-04; wariant bez
   czarnego smartfona (ok. 0,04 USD) — pierwsza klatka UJ7-14. Oba do akceptacji.
4. **Opcjonalnie: Marta ze słuchawkami** (Seedream na bazie `MARTA_38_3_4_lewo`, ok. 0,04 USD) — mikrofon po prawej
   stronie twarzy, usta odsłonięte; dla UJ7-01…03, gdyby opis słowny nie wystarczył.
5. **Odsłuchy przed generowaniem (bez kosztu):**
   - **E01-S05-008** Karolina „Nie wiem. Może trochę. Mamo — wszystko dobrze?” — 8 słów, mowa netto 4,77 s (cel planu
     2,8 s, różnica +1,97 s; ok. 1,7 sł./s): czy to tylko pauzy, czy w pliku jest coś dodatkowego.
   - **E01-S05-009** Marta „Tak. Idź oglądać wystawę. Dobranoc kochanie.” — 6 słów, 4,04 s (cel 2,4 s, +1,64 s): pasuje do
     „bez pośpiechu”, ale sprawdzić, czy pauzy nie są za długie.
   - **E01-S05-004** Karolina „Mamo, byliśmy z Michałem…” — mowa kończy się dokładnie na końcu pliku (3,47 = 3,47 s):
     sprawdzić, czy ostatnie słowo („mówiłam”) nie jest ucięte.
   - (E01-S05-001 Marcin 6,95 s przy 17 słowach ≈ 2,4 sł./s — w normie; E01-S05-003 „Hej. Co tam?” 1,86 s — w normie przy
     „miękko”.)
6. **Decyzje właściciela (krótko):** (a) „Karolina” na ekranie: nakładka w montażu (proponuję) czy próba w generatorze;
   (b) barwa: chłodne światło sali + ciepłe słońce z okien (`popoludnie`) — RZ-15; (c) prywatny telefon w beżowym etui leżący
   na biurku i chowany do prawej kieszeni kurtki — PROPOZYCJA (LK-07); (d) zdjęcie słuchawek na końcu UJ7-03 zamiast w UJ7-04
   (RZ-12); (e) telefon przy prawym uchu (dalszym od kamery) zamiast ucha od strony kamery; (f) połączenie UJ7-09 i UJ7-10 w
   jeden klip; (g) jeśli tekst SMS ma być czytelny (Q-06 B) — tylko nakładka w montażu.
7. **Brakujące referencje:** brak obrazu stanowiska Marty z bliska i detalu blatu (pkt 2–3); brak słuchawek i obu
   smartfonów na referencji postaci (pkt 4 opcjonalnie; inaczej opis w każdym prompcie). Marcin nie ma referencji — niepotrzebna
   (tylko głos). Karolina ma referencje, ale w tej scenie jej nie widać.

Koszt przygotowania: 3 obrazy obowiązkowe (pkt 2, 3 ×2) + 1 opcjonalny = ok. 0,12–0,16 USD.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Generować (s) | Koszt (USD) |
|---|---|---|
| UJ7-01 | 4 | 0,27 |
| UJ7-02 | 12 | 0,81 |
| UJ7-03 | 9 | 0,61 |
| UJ7-04 | 4 | 0,27 |
| UJ7-05 | 5 | 0,34 |
| UJ7-06 | 7 | 0,47 |
| UJ7-07 | 5 | 0,34 |
| UJ7-08 | 10 | 0,68 |
| UJ7-09/10 | 8 | 0,54 |
| UJ7-11 | 9 | 0,61 |
| UJ7-12 | 9 | 0,61 |
| UJ7-13 | 4 | 0,27 |
| UJ7-14 | 5 | 0,34 |
| UJ7-15 | 5 | 0,34 |
| **Razem wideo** | **96 s (14 klipów)** | **ok. 6,48 USD** (96 × 0,0675; suma zaokrągleń w wierszach 6,50) |
| Obrazy przygotowawcze (sek. 5) | 3–4 obrazy | ok. 0,12–0,16 USD |

Porównanie: tabela audio dla UJ07 = 94 s w 15 klipach; tu +2 s (UJ7-14 i UJ7-15 po 5 s), jeden klip mniej (UJ7-09/10).
Po wycięciu zapasów 1 s (10 klipów) zostaje 86 s; końcówki przycinane w montażu do długości z planu po audio (78,8 s).

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy obrocie krzesła (UJ7-06, -15) i przy dłoniach (UJ7-03, -04,
   -12, -14) dodatkowo 10 kl./s na wycinku dłoni/krzesła.
2. Dłonie i telefony nie przenikają przez blat, klawiaturę ani siebie nawzajem; krzesło obraca się w miejscu, nie
   przejeżdża przez biurko.
3. Liczba osób: w pierwszym planie tylko Marta, jedna; w UJ7-01 statyści daleko i niepodobni do Marty; Marta zawsze w prawej
   połowie kadru.
4. Szklane drzwi zamknięte; telefon stacjonarny nie dzwoni; mapa na telebimie zielona, mapa Polski.
5. Usta: pomiar na wycinku ust co 0,1 s; w ujęciach z głosem Marcina/Karoliny (UJ7-02, -06, -08, -11) usta Marty zamknięte
   przez cały klip; plik audio przesuwany do ruchu ust (bez ponownego generowania).
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (słuchawki, dwa telefony, prawa ręka/prawe ucho).
7. Brak czytelnego tekstu w obrazie (ekran telefonu, monitory, mapa).
8. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz); głos z radia i telefonu z zawężonym
   pasmem, bez dodanego pogłosu.
