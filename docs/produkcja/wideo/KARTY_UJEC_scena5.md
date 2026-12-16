# E01 — Scena 5 (Centrum PSE, popołudnie, T minus 9 dni): karty ujęć z rozpisaniem sekunda po sekundzie

> **ZERO-DOC-12/R1** · S06. Sprawdź 14 okien i końcówki mowy. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ07_scena5.md` (kwestie, kolejność, akcja: sek. 2, 3A–3G, 5, 6, 7), okna ust z realnego
audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja „## UJ07_scena5”), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-S05-001…009), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`
(§0, §3, §9, §11, §12, §14, dodatki ECHO-103), wzór `KARTY_UJEC_P1.md`, ta sama sala w `KARTY_UJEC_sceny_2.md`. Obrazy
referencyjne obejrzane na planszach `/tmp/claude-0/plansze/UJ07_scena5_sala1.jpg`, `_sala2.jpg`, `_marta.jpg`. Ten plik niczego
nie generuje i nic nie kosztuje.

**Aktualizacja ECHO-156 (2026-12-07):** czasy w sek. 4 przepisane wg ZMIERZONEGO audio sceny (73,7 s,
`media/scena5/montaz/S6_audio_podglad.json`, `S6_audio_os_czasu.md`): okna mowy i głosu, wycinki montażowe, czas w scenie (S)
i w klipie (K), momenty gestów sprawdzone względem zmierzonych słów, mimika start → zmiana → koniec, zabezpieczenia z checklist
`docs/produkcja/CHECKLISTY_KONTROLI_E01.md`. Ta sama oś czasu jest w scenariuszu E01, scena 6 (blok „SCENOPIS WG AUDIO —
ZMIERZONY”). Sekcje 0–3 i 5 to stan przed audio (ECHO-154), z dopiskami ECHO-156.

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
| Słuchawki (SCEN L374) — nie ma ich na referencji postaci | opisane w każdym prompcie UJ7-01…03; mikrofon na pałąku po LEWEJ stronie twarzy (od strony kamery), koniec przy kąciku ust, nie zasłania ust (rozstrzygnięcie orkiestratora, runda 1 klatek) | P1/ECHO-103: rekwizyt spoza referencji opisywać w każdym prompcie; §1: pomiar ust tylko na widocznych ustach |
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
klawiatury: prywatny smartfon w jasnym beżowym etui, ekranem w dół. Telefon stacjonarny (jeden) stoi przy prawym monitorze, w tylnej części biurka (jak na referencji; runda 1 klatek)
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
| Marta (38) | `MARTA_38_glowny`, `_3_4_lewo` (patrzy w lewo — większość ujęć), `_profil_lewo` (UJ7-02, -15), `_tyl` (UJ7-01) | ciemnobrązowe włosy upięte nisko w luźny kok, kilka luźnych pasm przy twarzy; ciemnografitowa, luźna kurtka na zamek ze stójką, ciemna koszulka pod spodem; ciemne proste spodnie, ciemne buty. Rekwizyty spoza referencji (opisywać w każdym prompcie, w którym są): czarne słuchawki nauszne z mikrofonem na pałąku po lewej stronie twarzy (od strony kamery) (UJ7-01…03, potem leżą na biurku); czarny smartfon służbowy; prywatny smartfon w jasnym beżowym etui |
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

## 4. Karty ujęć (czasy ZMIERZONE z audio — ECHO-156)

**Korekta ETAP 0 (ZERO-E01-S6-WIDEO-007, ECHO-180, 2026-12-07):** okna mowy i głosu oraz momenty słów sprawdzone w faktycznych
plikach audio (położenie kwestii w `S6_audio_podglad_v2.mp3` z korelacji ≥ 0,99; początek/koniec mowy = ramka 10 ms RMS ≥ −35 dBFS
na kwestii przetworzonej jak w miksie). Wartości z rozbieżnością > 40 ms poprawione i oznaczone **[E0]**; audio NIE było
przesuwane (położenie kwestii bez zmian). Tabela: `docs/produkcja/wideo/KONTROLA_czasow_scena6.md`, dane:
`media/scena5/montaz/S6_kontrola_czasow.json`. Blok scenopisu w scenariuszu ma wartości sprzed korekty — źródłem dla wideo są
karty po korekcie i `media/scena5/spec_S6_flash480.json`.

Oznaczenia: **K** = sekundy od początku generowanego klipu (klip generujemy w pełnej długości z karty); **S** = sekundy w
scenie (73,7 s); **wycinek** = część klipu użyta w montażu. Wszystkie czasy mowy i dźwięków wzięte z
`media/scena5/montaz/S6_audio_podglad.json` i `S6_audio_os_czasu.md` (podgląd audio 73,7 s — wzorzec; czasów audio nie
zmieniamy); momenty słów: STT (os czasu sek. 3) albo obwiednia nagrania (próg szczyt −20 dB, ramka 20 ms; „ok.” = ±0,05 s).
„Okno ust” = jedyny czas, gdy Marta porusza ustami; dźwięk kwestii zaczyna się DOKŁADNIE w klatce otwarcia ust (ECHO-153).
„Okno głosu” = gdzie w montażu wchodzi głos zza kadru (Marcin, Karolina) — Marta wtedy SŁUCHA, usta zamknięte. W poleceniu
wideo czasy w K, zaokrąglone do 0,1 s. Ten sam scenopis (oś czasu sceny) jest w scenariuszu E01, scena 6, blok
„SCENOPIS WG AUDIO — ZMIERZONY (ECHO-156)”.

Każdy prompt zawiera: barwę z sek. 1, opis Marty z sek. 2 (z rekwizytami), oś akcji, „EXACTLY ONE person in the foreground
(Marta), she appears ONCE, nobody close to the camera, no shoulder or head in the foreground”, „No cut inside the clip”, zakaz
tekstu (ekrany, mapa, telefon, klawisze bez czytelnych liter), muzyki i logo; „ONE wall screen only (green map of Poland)”;
„the chair, desk, keyboard and phones are solid, her hands never pass through them”.

**Ton nagrań → mimika (pomiar źródeł EBU R128, bez płatnego STT).** Kwestie robocze Marty (002, 005) ok. −25 LUFS — głos pełny,
normalna artykulacja. „Hej. Co tam?” (003) −31 LUFS, „Hej” przeciągnięte (0,68 s) — miękko, mniejsze otwarcie ust. „I co?
Przypomina?” (007) i „Tak. Idź… Dobranoc kochanie.” (009) −35 LUFS (ok. 10 LU ciszej niż w pracy), 007 niżej (mediana tonu
ok. 170 Hz wobec ok. 190–200 Hz) — „innym głosem”: cicho, blisko, MAŁE ruchy ust. W miksie poziomy wyrównane do −26 LUFS, ale
barwa cichego głosu zostaje i twarz ma się z nią zgadzać (K-20, W-27, A-07).

**Zabezpieczenia wspólne (checklisty `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`).** Geografia (G-02, G-05, G-08, G-09,
G-13, G-14, G-15): jedne szklane drzwi, zamknięte; okna w rzędzie po prawej stronie sali; jeden telebim z zieloną mapą Polski,
szara szafa z jego lewej; jeden telefon stacjonarny na biurku; krzesło obrotowe na kółkach obraca się w miejscu (W-04, W-09).
Telefon służbowy w PRAWEJ ręce przy PRAWYM uchu, ekranem do policzka (nie na zewnątrz), dłoń nie zasłania ust (K-07, K-17,
W-13). **DO DECYZJI WŁAŚCICIELA: prawe vs lewe ucho** — zostaje prawe (dalsze od kamery, usta odsłonięte), ale generator
obrazu systematycznie myli stronę; każda klatka i klip sprawdzane osobno. Stan rekwizytów na start i koniec = tabela sek. 3
(K-07, K-08, W-10). Zakazy w każdym ujęciu: czytelny tekst i litery na klawiszach (K-13); drugi telebim/druga mapa (K-12);
drugi telefon stacjonarny, trzeci smartfon (W-10); druga osoba podobna do Marty (K-03, K-04, W-02); łzy, drżenie ust,
melodramatyczne gesty (W-24); ruch ust poza oknem (W-20); kamera inna niż w karcie (W-16); cięcie jak urwana klatka (W-18).

### UJ7-01 — sala PSE, Marta przy konsoli (bez mowy) — klip 4 s; wycinek K 0,0–4,0 = S 0,00–4,00
- **Kadr:** plan ogólny sali z wysokości stojącego człowieka, od strony szklanych drzwi (`M02_PSE_SALA_PL_popoludnie`);
  kamera statyczna (ROZP L440). Telebim z zieloną mapą w głębi na środku, okna z prawej.
- **Start:** Marta siedzi przy biurku w drugim rzędzie, w PRAWEJ połowie kadru, widziana z tyłu w 3/4 (`MARTA_38_tyl`),
  przodem do monitorów i telebimu, słuchawki na głowie; prawa dłoń na myszy. Sala PRAWIE PEŁNA (ECHO-122): operatorzy
  siedzą przy niemal każdym biurku, dalsi nieostrzy; wolne są tylko biurka tuż obok Marty. Szklane drzwi na prawym pierwszym planie ZAMKNIĘTE.
- **Sekunda po sekundzie:** 0–1,5 wszyscy pracują spokojnie, nikt nie wstaje; Marta patrzy w lewy monitor; 1,5–3,0
  przesuwa wzrok z lewego monitora na prawy (lekki obrót głowy, widać zarys policzka); **3,55** (S 3,55) trzask radia →
  3,55–4,0 głowa minimalnie się unosi, prawa dłoń zatrzymuje się na myszy (reakcja ≤ 0,5 s; było „3,0–4,0 nieruchomieje”,
  czyli przed dźwiękiem).
- **Mimika** (widać tylko zarys policzka): start skupiona praca → zmiana K 3,55 nasłuchuje → koniec nieruchoma, słucha.
- **Koniec:** Marta siedzi, słuchawki na głowie, patrzy w prawy monitor.
- **Dźwięk:** tło sali −45 LUFS (klawiatury, kliknięcia, bez buczenia, bez głosów) przez całą scenę; trzask radia S 3,55–3,90.
- **NIGDY:** szklane drzwi się nie otwierają, nikt nie wchodzi ani nie przechodzi przez kadr; mapa nie zmienia koloru
  (żadnych pomarańczowych/czerwonych punktów — NIE używać `_mapa_pomaranczowa` ani `M02_PSE_SALA_*` bez „PL”, tam jest
  mapa Japonii); żaden statysta nie wygląda jak Marta; brak napisów.
- **Zabezpieczenia:** G-02, G-05 (drzwi jedne, zamknięte); G-08 (okna z prawej); K-12, G-14 (jeden zielony telebim, szara
  szafa z lewej); G-16, W-12 (sala prawie pełna, nikt nie stoi); K-03, K-04 (jedna Marta, statyści niepodobni); krzesło
  przodem do monitorów (tab. sek. 3).

### UJ7-02 — Marcin przez radio (okno głosu Marcina) — klip 12 s; wycinek K 0,0–8,9 = S 4,00–12,90
- **Kadr:** plan średni Marty (od pasa), z przodu-lewej strony, poziomo; Marta w PRAWEJ połowie kadru, w 3/4 profilu
  patrzy w LEWO na monitory (`MARTA_38_profil_lewo` + `_3_4_lewo`); tło: okna z popołudniowym światłem i fragment
  telebimu z lewej, nieostre (`M02_PSE_SALA_PL_widok_E`). Kamera statyczna.
- **Start:** jak koniec UJ7-01 (inny kąt); słuchawki na głowie, mikrofon po lewej stronie twarzy (od strony kamery), nie zasłania ust; prawa dłoń na myszy,
  lewa na blacie; wzrok na prawym monitorze.
- **Sekunda po sekundzie:** 0–1,5 patrzy w prawy monitor; 1,5–3,0 słucha, brwi minimalnie ściągnięte; 3,0–5,5 obie dłonie
  na klawiaturze, wpisuje kilka słów (notatka), wzrok na lewym monitorze; **ok. 4,5 jedno małe kiwnięcie głową** na końcu
  „jak myśleliśmy” (słowa K 3,70–4,26 [E0]; było 2,8 — przed słowami); 5,5–8,4 przestaje pisać, dłonie zostają na klawiaturze,
  szczęka zwarta; **ok. 7,5 wstrzymuje oddech na pół sekundy** („zgody na odłączenie” K 6,86–7,88 — zgodne); **8,4–8,9** po
  końcu kwestii (8,28 [E0]) przenosi wzrok na prawy monitor (wykres obciążenia — motywuje „Sprawdzę obciążenie”); 8,9–12,0 poza
  montażem: patrzy na wykres, nieruchomo.
- **Okno głosu:** MARCIN S05-001 **K 1,51–8,28** (S 5,51–12,28; mowa netto 6,77 s) [E0: było 1,50–8,36] — tylko w montażu, z szumem radia
  (S 5,25–12,65) i trzaskiem końca (K 8,55). **Marta: usta zamknięte przez cały klip.** Do generatora nie podajemy nagrania.
- **Mimika:** start skupiona, neutralna → K 1,5–3,0 słucha, brwi minimalnie ściągnięte → K 4,5 potwierdzające kiwnięcie →
  K 6,9–7,9 szczęka zwarta, wstrzymany oddech (odłączenie to ryzyko) → koniec rzeczowa ocena, wzrok na wykresie.
- **Dźwięk:** klawisze S 7,0–9,5 (K 3,0–5,5).
- **Koniec:** siedzi przodem do monitorów, dłonie na klawiaturze, wzrok na prawym monitorze.
- **NIGDY:** Marta nie mówi i nie porusza ustami; nikt inny nie wchodzi w kadr; na monitorach brak czytelnych liter i cyfr.
- **Zabezpieczenia:** K-17, W-20 (usta zamknięte, mikrofon nie zasłania ust); K-13 (bez liter na klawiszach i monitorach);
  G-08, W-19 (tło zgodne z `widok_E`); W-22 (kiwnięcie ±0,3 s od 4,5); słuchawki na głowie, krzesło przodem do monitorów.

### UJ7-03 — „Daj mi pół godziny…” i zdejmuje słuchawki (okno Marty) — klip 9 s; wycinek K 1,0–9,0 = S 12,90–20,90
- **Kadr:** plan zbliżony (od piersi), bardziej z przodu niż UJ7-02, lekko z dołu; Marta w PRAWEJ połowie kadru, 3/4 w
  lewo (`MARTA_38_3_4_lewo`); tło: sala za nią, nieostra (`widok_E`). Kamera statyczna.
- **Start:** słuchawki na głowie, mikrofon na pałąku po lewej stronie (od kamery), przy kąciku ust (NIE zasłania ust); dłonie na
  klawiaturze (dół kadru); wzrok na prawym monitorze.
- **Sekunda po sekundzie:** 0–1,3 patrzy w prawy monitor, nieruchomo (0–1,0 poza montażem); 1,3 podnosi wzrok prosto przed
  siebie; **1,50–4,32 mówi** [E0] zdecydowanie, rzeczowo (brwi lekko w górę przy „pół godziny” K 1,96–2,37; pauza ok. 2,37–3,08 [E0];
  od „Sprawdzę” K 3,08 wzrok na monitor); 4,5–5,5 krótki wydech nosem, usta zamknięte; 5,5–6,0 PRAWĄ ręką naciska przycisk
  na prawej muszli słuchawek; 6,0–7,5 oboma rękami zdejmuje słuchawki z głowy (kok i włosy bez zmian); 7,5–8,5 opuszcza je i
  kładzie na blat z lewej przed klawiaturą — kontakt z blatem **8,30** (S 20,20); 8,5–9,0 dłonie na blacie, patrzy w monitor.
- **Okno ust:** Marta S05-002 **K 1,50–4,32** (S 13,40–16,22; mowa netto 2,82 s) [E0: było 1,50–4,46], normalna artykulacja.
- **Mimika:** start skupiona, wzrok w monitorze → K 1,96–2,37 brwi lekko w górę (decyzja) → K 3,08 rzeczowo, wzrok na monitor →
  K 4,5 wydech = sprawa zamknięta → koniec spokojna, zawodowa.
- **Dźwięk:** słuchawki na blat S 20,20 (zastępczo stuknięcie zeszytu).
- **Koniec:** bez słuchawek, dłonie na blacie; słuchawki leżą na blacie z lewej.
- **NIGDY:** ruch rąk do słuchawek przed końcem mowy (4,32 [E0]); słuchawki nie znikają w powietrzu — widać, jak schodzą w dół
  do blatu; nie dotyka telefonu.
- **Zabezpieczenia:** W-20, W-21, A-10 (usta tylko 1,50–4,32 [E0], start w klatce otwarcia); W-10, K-07 (słuchawki do blatu);
  K-05, W-04 (dłonie, blat); K-15, K-16 (plan i kąt inne niż UJ7-02); A-11 (stuknięcie na klatce kontaktu).

### UJ7-04 — telefon wibruje, dłoń odbiera (insert, bez mowy) — klip 4 s; wycinek K 0,0–4,0 = S 20,90–24,90
- **Kadr:** detal blatu z góry (prawie pionowo), kamera statyczna; w kadrze: dolny brzeg klawiatury u góry kadru, czarny
  smartfon służbowy na środku-prawo, słuchawki leżące z lewej, prywatny telefon w beżowym etui ekranem w dół w lewym górnym
  rogu. Telefonu stacjonarnego NIE ma w kadrze. Twarzy i tułowia Marty nie widać. Najlepiej pierwsza klatka z Seedream
  (sek. 5, pkt 3).
- **Start:** smartfon leży ekranem do góry; ekran ciemny przez pierwsze 0,2 s.
- **Sekunda po sekundzie:** **0,2** (S 21,10) ekran rozświetla się ekranem połączenia przychodzącego (jasne tło, okrągła
  ikona, BEZ czytelnych liter) i RAZEM z nim zaczyna się wibracja; 0,2–2,2 telefon wibruje w miejscu — NIE przesuwa się po
  blacie; 2,2–3,0 (S 23,1–23,9) PRAWA dłoń Marty wchodzi w kadr od prawej dolnej krawędzi i bierze telefon (kciuk na
  ekranie); 3,0–4,0 (S 23,9–24,9) podnosi telefon i wynosi go z kadru w górę (do ucha). Słuchawki i prywatny telefon leżą
  bez ruchu.
- **Napis:** „Karolina” — nakładka w montażu na ekran K 0,3–2,2 (S 21,2–23,1).
- **Dźwięk:** wibracja **S 21,10–23,10 (K 0,20–2,20)**; brak dzwonka; odebranie bez dźwięku.
- **Mimika:** brak twarzy w kadrze.
- **Koniec:** na blacie zostają słuchawki i prywatny telefon; służbowego brak (jest w dłoni poza kadrem).
- **NIGDY:** dzwoni ani świeci telefon stacjonarny lub prywatny; druga dłoń; tekst na ekranie; telefon zmienia kolor.
- **Zabezpieczenia:** A-11 (wibracja = klatka rozświetlenia); W-13, K-05 (jedna, prawa dłoń); W-10 (słuchawki i beżowy
  telefon nieruchome); K-13 (brak tekstu); K-08 (ten sam czarny smartfon co w UJ7-05…13).

### UJ7-05 — „Hej. Co tam?” (okno Marty) — klip 5 s; wycinek K 0,5–3,9 = S 24,90–28,30
- **Kadr:** zbliżenie (od ramion), 3/4, Marta patrzy w LEWO, poziomo; PRAWA połowa kadru; tło: sala nieostra (`widok_E`),
  JEDEN telebim. Kamera statyczna.
- **Start:** czarny telefon w PRAWEJ ręce przy PRAWYM uchu (strona dalsza od kamery — widać dłoń i krawędź telefonu za
  policzkiem), ekranem do policzka; usta i bliższy kamerze policzek odsłonięte; bez słuchawek na głowie; krzesło przodem do
  monitorów.
- **Sekunda po sekundzie:** 0–0,5 telefon już przy uchu, nieruchomo (poza montażem); 0,5–1,3 uśmiech zaczyna się w oczach i
  kącikach ust, ramiona lekko opadają (rozluźnienie); **1,50–3,19 mówi** [E0] miękko, ciepło, ciszej niż w UJ7-03: „Hej” K
  1,50–2,18 (przeciągnięte), pauza ok. 2,18–2,70, „Co tam?” ok. 2,70–3,19 (pytająco w górę); 3,19–3,9 słucha, usta zamknięte,
  głowa lekko pochylona ku telefonowi (3,9–5,0 poza montażem).
- **Okno ust:** Marta S05-003 **K 1,50–3,19** (S 25,90–27,59; mowa netto 1,69 s; [E0: było 1,50–3,24] „one short line, mouth moves only about
  1.7 s”), małe, miękkie otwarcie ust.
- **Mimika:** start zawodowa (koniec UJ7-03) → K 0,5–1,3 CIEPŁO: uśmiech w oczach, potem w kącikach ust → K 1,50–2,18 „Hej” z
  uśmiechem w ustach → K 2,70 przy „Co tam?” brwi lekko w górę → koniec ciepły półuśmiech, oczy miękkie, usta zamknięte.
- **Koniec:** telefon przy prawym uchu, siedzi przodem do monitorów, usta zamknięte.
- **NIGDY:** telefon nie przechodzi do lewej ręki ani do lewego ucha; dłoń nie zasłania ust; słuchawki nie wracają na głowę.
- **Zabezpieczenia:** K-17, W-13 (telefon prawa ręka/prawe ucho — DO DECYZJI WŁAŚCICIELA strona ucha; ekran do policzka;
  usta odsłonięte); K-12 (jeden telebim — runda 1 klatek: dwa = błąd); K-07 (słuchawki na blacie); W-27, A-07 (twarz ciepła
  jak nagranie).

### UJ7-06 — Karolina: „Mamo, byliśmy z Michałem…” (okno głosu Karoliny) — klip 7 s; wycinek K 1,1–5,5 = S 28,30–32,70
- **Kadr:** plan zbliżony (od piersi), z boku-przodu, trochę wyżej niż UJ7-05; PRAWA połowa kadru; na początku Marta w
  3/4 w lewo (`_3_4_lewo`), na końcu prawie en face (`_glowny`). Kamera statyczna.
- **Start:** jak koniec UJ7-05 (krzesło przodem do monitorów, telefon przy prawym uchu).
- **Sekunda po sekundzie:** 0–1,5 słucha, brwi lekko uniesione (zaciekawienie); 1,5–3,4 wzrok mięknie i odrywa się od
  monitorów, półuśmiech, minimalne kiwnięcie; **3,5–5,0** (S 30,7–32,2) powoli obraca się na krześle o ok. 30° od monitorów,
  w stronę kamery (obraca się całe krzesło i tułów, w miejscu; telefon zostaje przy prawym uchu, lewa dłoń opada na kolano);
  5,0–5,5 siedzi nieruchomo, wzrok przed siebie tuż obok obiektywu z lewej (5,5–7,0 poza montażem).
- **Okno głosu:** KAROLINA S05-004 **K 1,57–4,54** (S 28,77–31,74; mowa netto 2,97 s; fraza 1 ok. 1,57–3,37, fraza 2 „na tej
  wystawie…” ok. 3,54–4,54) [E0: było 1,50–4,70] — tylko w montażu, pasmo telefonu. **Marta: usta zamknięte cały klip.**
- **Mimika:** start ciepły półuśmiech (koniec UJ7-05) → K 1,5 przy „Mamo” oczy jeszcze bardziej miękną → K 2,0–3,4 półuśmiech,
  słucha z przyjemnością → K 3,54–4,54 brwi lekko w górę, jakby przypominała sobie, o której wystawie mowa → koniec
  zaciekawienie, półuśmiech (motywuje „Tej w Zachęcie?”).
- **Dźwięk:** skrzyp krzesła — brak w podglądzie (A-13: do decyzji, efekt albo zapis „bez”).
- **Koniec:** Marta obrócona ok. 30° od monitorów, telefon przy prawym uchu, lewa dłoń na kolanie.
- **NIGDY:** Marta mówi; krzesło odjeżdża po podłodze (obraca się w miejscu); obrót dalej niż do ok. 30°.
- **Zabezpieczenia:** K-09, W-09, W-15 (obrót: start jak UJ7-05, koniec jak start UJ7-07); W-04 (krzesło nie przez biurko);
  W-23 (słucha, reaguje, nie manekin); W-20 (usta zamknięte); W-22 (zmiany ±0,3 s).

### UJ7-07 — „Tej w Zachęcie?” (okno Marty) — klip 5 s; wycinek K 1,1–3,3 = S 32,70–34,90
- **Kadr:** zbliżenie twarzy prawie en face (lekko z lewej), z lekko niższej pozycji; PRAWA połowa kadru; tło nieostre.
  Kamera statyczna. (Inny kąt niż UJ7-06 i inny niż UJ7-05.)
- **Start:** jak koniec UJ7-06 (obrócona ok. 30°, telefon przy prawym uchu).
- **Sekunda po sekundzie:** 0–1,2 słucha (0–1,1 poza montażem); 1,2 brwi idą w górę; **1,50–2,68 mówi** krótko, z
  zaciekawieniem, głowa lekko przechylona; 2,68–3,3 słucha z półuśmiechem, usta zamknięte (3,3–5,0 poza montażem).
- **Okno ust:** Marta S05-005 **K 1,50–2,68** (S 33,10–34,28; mowa netto 1,18 s; „one short line, mouth moves only about
  1.2 s”), normalna artykulacja.
- **Mimika:** start zaciekawienie, półuśmiech → K 1,2 brwi w górę, głowa przechylona → K 1,50–2,68 mówi z zaciekawieniem →
  koniec półuśmiech, czeka na odpowiedź.
- **Koniec:** telefon przy prawym uchu, półuśmiech, usta zamknięte.
- **Zabezpieczenia:** K-15, K-16 (inny plan/kąt niż UJ7-05 i -06 — runda 1 klatek: za podobne do UJ7-05); K-12 (jeden
  telebim); K-07 (telefon prawa ręka, ekranem do policzka); W-21 (długość ruchu ust 1,18 s ±0,2).

### UJ7-08 — Karolina: obraz z wodospadem, „przypomina tatę” (okno głosu Karoliny) — klip 10 s; wycinek K 1,1–8,0 = S 34,90–41,80
- **Kadr:** plan zbliżony (od piersi), 3/4 w lewo, z lekko wyższej pozycji, kamera statyczna; PRAWA połowa kadru (inny kąt
  niż UJ7-07, inny plan niż UJ7-06).
- **Start:** jak koniec UJ7-07.
- **Sekunda po sekundzie:** słucha; ruchy małe, ale żywe (było „0–7,0 nieruchomo, bez gestów” — ryzyko manekina, W-23):
  ok. 1,7 przy „Tak.” ledwie widoczne kiwnięcie; 3,5–5,0 oczy lekko się zwężają, jakby widziała obraz („ten wielki z
  wodospadem” ok. 3,52–4,94 [E0]); 5,4–6,5 spokojna, półuśmiech jeszcze jest; **6,56–7,0** przy „przypomina” półuśmiech powoli
  gaśnie; **7,0–7,38** [E0] przy „tatę” oczy przestają się poruszać, oddech zatrzymany (zgodne z kartą 7,0–7,5); **7,38–8,0**
  zastyga: wzrok w jednym punkcie, usta zamknięte (8,0–10,0 poza montażem).
- **Okno głosu:** KAROLINA S05-006 **K 1,50–7,38** (S 35,30–41,18; mowa netto 5,88 s; „przypomina tatę” K 6,56–7,38) [E0: było 1,50–7,44] —
  tylko w montażu. **Marta: usta zamknięte cały klip.**
- **Mimika:** start półuśmiech, czeka → K 1,7 kiwnięcie → K 3,5–5,0 wyobraża sobie obraz → K 6,56 półuśmiech gaśnie → K 7,0
  ZAMARCIE → koniec twarz nieruchoma, wzrok w jeden punkt. Bez reakcji „z góry” przed słowem „tatę”.
- **Koniec:** nieruchoma twarz, wzrok w jeden punkt, telefon przy prawym uchu.
- **NIGDY:** łzy, drżenie ust, melodramatyczny gest (BEAT L92); Marta mówi.
- **Zabezpieczenia:** W-23 (reaguje do 7,0, zastyga dopiero od „tatę”); W-24 (łzy/gest = FAIL); W-10 (jeden telefon
  stacjonarny — runda 1 klatek: dwa = błąd); K-15 (plan od piersi, nie od ud); W-22 (zamarcie ±0,3 s od 7,0).

### UJ7-09/10 — cisza, potem „I co? Przypomina?” (okno Marty) — klip 8 s; wycinek K 1,0–6,8 = S 41,80–47,60
- **Kadr:** duże zbliżenie twarzy (od brody do czoła z zapasem), en face, kamera ZABLOKOWANA, bez najazdu, bez cięcia
  (OPIS L66); PRAWA połowa kadru; tło całkowicie nieostre.
- **Start:** jak koniec UJ7-08: nieruchoma twarz, telefon przy prawym uchu (krawędź telefonu i palce za policzkiem).
- **Cisza po stronie Marty:** S 41,18–45,30 = **4,12 s** [E0] (0,62 s końcówki UJ7-08 + K 1,0–4,5 tego ujęcia); samo tło.
- **Sekunda po sekundzie:** 0–1,0 nieruchomo (poza montażem); **1,0–4,0 cisza**: nic się nie zmienia na zewnątrz, oddech
  wstrzymany, wzrok w jednym punkcie, brwi rozluźnione, usta zamknięte; dopuszczalne JEDNO wolne mrugnięcie ok. 2,5 (żeby nie
  wyglądało na stopklatkę); **4,0–4,4** powolny cichy wdech, spojrzenie „wraca” z daleka, wewnętrzne końce brwi lekko w górę;
  **4,50–6,16 mówi** [E0] ciszej, cieplej i bardziej skupiona („innym głosem”): „I co?” K 4,50–4,91, pauza 4,91–5,48 (usta
  zamknięte), „Przypomina?” K 5,48–6,16 [E0]; 6,16–6,8 czeka na odpowiedź, usta zamknięte (6,8–8,0 poza
  montażem).
- **Okno ust:** Marta S05-007 **K 4,50–6,16** (S 45,30–46,96; mowa netto 1,66 s) [E0: było 4,50–6,22], małe ruchy ust (cichy głos).
- **Mimika:** start zamarcie → K 1,0–4,0 nieruchoma (jedno mrugnięcie ok. 2,5) → K 4,0–4,4 wdech, powrót spojrzenia → K 4,50
  „I co?” innym głosem → K 5,48–6,16 „Przypomina?” z ledwie widocznym, smutnym (nie radosnym) półuśmiechem w kącikach →
  koniec czeka, skupiona, usta zamknięte.
- **Dźwięk:** K 1,0–4,5 tylko tło sali; cichy wdech ok. 4,0 — brak w podglądzie, tylko jeśli właściciel zaakceptuje (P4).
- **Koniec:** twarz skupiona, czeka, telefon przy uchu.
- **NIGDY:** kamera się rusza; łzy; ruch ust w ciszy (1,0–4,50).
- **Zabezpieczenia:** W-16 (kamera nieruchoma); W-20 (usta w ciszy zamknięte); W-24 (łzy = FAIL); K-16 (plan inny niż
  UJ7-08 i UJ7-11); K-07 (telefon przy prawym uchu); A-10 (start „I co?” w klatce otwarcia ust).

### UJ7-11 — Karolina: „Nie wiem. Może trochę. Mamo — wszystko dobrze?” (okno głosu Karoliny) — klip 9 s; wycinek K 1,1–6,3 = S 47,60–52,80
- **Kadr:** plan zbliżony (od piersi), 3/4 w lewo, poziomo, kamera statyczna; PRAWA połowa kadru (inny plan niż UJ7-09/10);
  telebim w głębi z lewej, okna za Martą.
- **Start:** jak koniec UJ7-09/10.
- **Sekunda po sekundzie:** 1,5–3,5 słucha skupiona, półuśmiech znika („Nie wiem.” ok. 1,51–1,98 [E0]; „Może trochę.” ok.
  2,58–3,54); ok. 3,0 ledwie widoczne przełknięcie; 3,54–4,34 (pauza Karoliny) nieruchoma; 4,34 przy „Mamo” oczy wracają
  do „tu i teraz”; **ok. 5,0** przy „wszystko dobrze?” (K 5,03–5,74 [E0]) wewnętrzne końce brwi minimalnie w górę i ku sobie —
  przyłapana (było 4,5 — przed pytaniem); **5,3–5,8** wzrok schodzi na pół sekundy w dół, 5,8–6,3 wraca przed siebie, szczęka
  się zwiera (postanawia nie mówić); palce prawej dłoni minimalnie zaciskają się na telefonie. 6,3–9,0 poza montażem (po
  wycięciu „Mhm.” kwestia kończy się 0,51 s wcześniej).
- **Okno głosu:** KAROLINA S05-008 **K 1,50–5,76** (S 48,00–52,26; mowa netto 4,26 s; plik od 0,46 s, „Mhm.” wycięte) — tylko
  w montażu. **Marta: usta zamknięte cały klip.**
- **Mimika:** start czeka, ledwie półuśmiech → K 1,5–3,5 skupiona, półuśmiech znika → K 4,34 powrót uwagi → K 5,0 brwi
  (przyłapana) → K 5,3–5,8 wzrok w dół → koniec opanowana, szczęka zwarta, usta zamknięte.
- **Koniec:** patrzy przed siebie, telefon przy prawym uchu.
- **Zabezpieczenia:** K-07 (beżowy telefon leży na blacie z lewej, jeśli blat w kadrze — runda 1 klatek: brak = błąd);
  K-16 (plan inny niż UJ7-09/10); W-12, W-22 (reakcja ≤ 0,5 s od słowa); W-23, W-24 (żywa, bez przesady).

### UJ7-12 — „Tak. Idź oglądać wystawę. Dobranoc kochanie.” i rozłącza (okno Marty) — klip 9 s; wycinek K 1,1–9,0 = S 52,80–60,70
- **Kadr:** zbliżenie (od ramion), 3/4 w lewo, poziomo, kamera statyczna (jak UJ7-05 — nie sąsiaduje z nim); PRAWA połowa
  kadru; telebim w głębi z LEWEJ, okna za Martą (oś jak UJ7-11 i UJ7-13).
- **Start:** jak koniec UJ7-11.
- **Sekunda po sekundzie:** 0–1,4 patrzy przed siebie (0–1,1 poza montażem), 1,1–1,4 mały wdech; **1,50–5,50 mówi** cicho,
  ciepło, ale zamyka rozmowę: „Tak.” od 1,50 krótko; „Idź oglądać wystawę.” ok. 2,44–3,69 [E0] z lekkim uspokajającym uśmiechem;
  pauza ok. 3,69–4,44 (usta domknięte, uśmiech słabnie); „Dobranoc kochanie” K 4,44–5,48 [E0] wolniej, powieki opadają o ułamek na
  „kochanie” (ok. 5,0–5,4); 5,5–6,5 usta zamknięte, maska schodzi, uśmiech gaśnie; **6,5–7,3** (S 58,2–59,0) PRAWĄ ręką
  opuszcza telefon od ucha na wysokość piersi (ekran ku sobie); **7,3–8,0** (S 59,0–59,7) kciukiem prawej dłoni dotyka ekranu
  (rozłączenie); 8,0–9,0 trzyma telefon przy piersi, twarz pusta, wzrok przed siebie.
- **Okno ust:** Marta S05-009 **K 1,50–5,50** (S 53,20–57,20; mowa netto 4,00 s), małe ruchy ust (cichy głos).
- **Mimika:** start opanowana, szczęka zwarta → K 1,50 „Tak.” spokojnie (maska) → K 2,44–3,69 uspokajający uśmiech → K 3,69
  słabnie → K 4,44–5,48 ZAMKNIĘCIE: ciepło, powieki opadają na „kochanie” → K 5,5–6,5 maska schodzi → koniec twarz pusta.
- **Dźwięk:** rozłączenie bez dźwięku (karta, P7).
- **Koniec:** telefon w prawej dłoni na wysokości piersi, obrócona od monitorów.
- **NIGDY:** opuszcza telefon przed końcem mowy (5,50); telefon przechodzi do lewej ręki.
- **Zabezpieczenia:** G-08, G-13 (okna NIE po lewej, telebim NIE za głową z prawej — runda 1 klatek: lustro = błąd); W-13
  (prawa ręka, kciuk); W-20, W-21 (usta 1,50–5,50, w pauzach domknięte); A-13 (rozłączenie „bez dźwięku” zapisane).

### UJ7-13 — chwila, która zostaje (bez mowy) — klip 4 s; wycinek K 1,0–4,0 = S 60,70–63,70
- **Kadr:** plan średni (od pasa), prawie en face, z lekko wyższej pozycji, kamera ZABLOKOWANA (OPIS L66: „tu stoi i
  czeka”); PRAWA połowa kadru; tło: sala nieostra, telebim w głębi z lewej.
- **Start:** jak koniec UJ7-12 (inny plan): telefon w prawej dłoni przy piersi, lewa dłoń na kolanie.
- **Chwila po rozłączeniu:** S 57,20–64,50 = 7,30 s samego tła (koniec „kochanie” w UJ7-12 → odłożenie telefonu w UJ7-14).
- **Sekunda po sekundzie:** 0–1,0 nieruchomo (poza montażem); 1,0–2,0 wzrok przed siebie w jeden punkt, usta zamknięte
  (mogą być lekko rozchylone, nieruchome); **ok. 2,0** (S 61,7) mikroruch przełknięcia; **2,5–3,8** (S 62,2–63,5) powolny wdech
  i wydech, ramiona unoszą się i opadają; 3,8–4,0 nieruchomo.
- **Mimika:** start twarz pusta → K 2,0 przełknięcie → K 2,5–3,8 oddech → koniec nieruchoma, oczy suche.
- **Dźwięk:** samo tło sali, bez głosów i efektów (DZW L24).
- **Koniec:** jak start.
- **NIGDY:** łzy, gest „z góry”, ruch kamery, ruch ust.
- **Zabezpieczenia:** W-24, W-16, W-20; K-09, W-09 (obrócona od monitorów jak w UJ7-12); W-25 (emocja spójna z końcem UJ7-12).

### UJ7-14 — prywatny telefon, wiadomość do Agi (insert, bez mowy) — klip 5 s; wycinek K 0,0–5,0 = S 63,70–68,70
- **Kadr:** ten sam detal blatu z góry co UJ7-04 (ta sama pierwsza klatka z Seedream, sek. 5), kamera statyczna; w kadrze
  słuchawki z lewej, prywatny telefon w beżowym etui ekranem w dół w lewym górnym rogu; puste miejsce po służbowym telefonie.
  Twarzy nie widać.
- **Start:** puste miejsce po prawej (służbowy telefon jest w dłoni poza kadrem).
- **Sekunda po sekundzie:** 0–1,0 PRAWA dłoń wchodzi od prawej dolnej krawędzi z czarnym telefonem i kładzie go ekranem w
  dół na dawne miejsce — kontakt z blatem **0,80** (S 64,50); 1,0–1,6 ta sama dłoń sięga po beżowy telefon i odwraca go
  ekranem do góry, unosi nad blat; 1,6–2,2 lewa dłoń wchodzi od dołu, telefon trzymany oboma rękami nad blatem; kciuk
  odblokowuje; **2,2–4,2** (S 65,9–67,9) oba kciuki piszą krótką wiadomość, bez pośpiechu; ok. 3,8 krótka pauza palców przed
  ostatnim słowem (wahanie); 4,2–4,5 kciuk dotyka ekranu (wysłanie); 4,5–5,0 telefon nieruchomo w obu dłoniach.
- **Ekran:** nieczytelny (kąt, rozmycie) — treść wiadomości („Aga, jutro możesz pogadać?…”) NIE w obrazie (Q-06 A; wariant B
  = osobna nakładka w montażu, decyzja właściciela).
- **Dźwięk:** telefon na blat S 64,50; stuknięcia kciuków S 65,9–67,9 (tymczasowe).
- **Mimika:** brak twarzy; wahanie pokazują kciuki.
- **Koniec:** prywatny telefon w obu dłoniach nad blatem; służbowy leży ekranem w dół; słuchawki bez zmian.
- **NIGDY:** trzeci telefon; dłonie przenikają przez telefony lub blat; czytelny tekst; telefon stacjonarny w kadrze.
- **Zabezpieczenia:** K-13 (ekran nieczytelny); W-10 (dwa smartfony, bez stacjonarnego); W-04, K-05 (dłonie); K-14 (układ blatu
  jak UJ7-04); A-11 (stuknięcie na klatce kontaktu 0,80).

### UJ7-15 — chowa telefon, wraca do monitorów (bez mowy) — klip 5 s; wycinek K 0,0–5,0 = S 68,70–73,70
- **Kadr:** plan średni szeroki z boku-przodu (jak UJ7-02, ale szerzej, widać krzesło i biurko z monitorami), `widok_E`;
  Marta w PRAWEJ połowie kadru, monitory i telebim w głębi z lewej. Tu dozwolony bardzo wolny odjazd kamery (nikt nie chodzi;
  bez zmiany planu).
- **Start:** siedzi obrócona od monitorów, prywatny telefon w obu dłoniach na wysokości piersi; słuchawki i służbowy
  telefon leżą na blacie.
- **Sekunda po sekundzie:** 0–1,0 patrzy w dół na telefon; **1,0–2,0** (S 69,7–70,7) PRAWĄ ręką wsuwa telefon do prawej
  kieszeni kurtki (lewa ręka opada na blat); **2,0–3,2** (S 70,7–71,9) obraca się na krześle z powrotem przodem do monitorów
  (w lewo kadru); 3,2 obie dłonie na klawiaturze, prostuje plecy; od **3,5** (S 72,2) pisze; 4,0–5,0 pracuje spokojnie.
- **Mimika:** start zamyślona, zmęczona, wzrok na telefonie → K 2,0–3,2 wzrok nabiera zawodowej ostrości → koniec pracuje,
  brwi minimalnie ściągnięte, usta zamknięte.
- **Dźwięk:** klawisze S 72,2–73,7; wyciszenie tła S 71,7–73,7 (pod przejście do sceny 7, Q-03); szelest kurtki i skrzyp
  krzesła — brak w podglądzie (A-13: do decyzji); brak muzyki.
- **Koniec (ostatnia klatka sekwencji):** Marta przy konsoli przodem do monitorów, profil w lewo, dłonie na klawiaturze;
  telebim zielony. Przejście do sceny 7 (dawny P2): DISSOLVE albo CUT — Q-03 (RZ-17) bez zmian w tym pliku.
- **NIGDY:** zakłada z powrotem słuchawki (nie ma tego w planie); telefon „znika” poza kieszenią; krzesło przejeżdża przez
  biurko; ktoś wchodzi przez szklane drzwi.
- **Zabezpieczenia:** W-09, W-04 (obrót odwrotny do UJ7-06, w miejscu); K-07 (słuchawki na blacie); W-10 (telefon do
  kieszeni, nie znika); G-05 (drzwi zamknięte); K-12 (jeden zielony telebim); W-16 (odjazd bardzo wolny, bez zmiany planu).

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Wybór referencji sali** — bez kosztu: tylko `M02_PSE_SALA_PL_*` (mapa Polski, zielona). `M02_PSE_SALA_glowny/_widok_*`
   bez „PL” i `_wariant_swiatla` mają mapę Japonii — NIE używać; `_mapa_pomaranczowa`/`_mapa_czerwona` — nie w tej scenie
   (SCEN L373 „Telebimy spokojne”; Q-07). Uwaga: widoki M02 nie są w pełni spójne między sobą (np. `widok_W` ma okna z lewej
   i telebim z prawej) — w tej scenie używamy tylko `popoludnie` (UJ7-01) i `widok_E` (pozostałe), żeby nie odwrócić osi.
2. **Stanowisko Marty z boku** (Seedream na bazie `M02_PSE_SALA_PL_widok_E` + `popoludnie`, ok. 0,04 USD): jedno biurko z
   bliska z dwoma monitorami bez czytelnego tekstu, klawiaturą, czarnym smartfonem po prawej, beżowym telefonem ekranem w dół
   po lewej, jednym telefonem stacjonarnym przy prawym monitorze, puste krzesło obrotowe; popołudniowe światło. Tło dla UJ7-02, -03,
   -05…-13, -15.
3. **Detal blatu z góry** (Seedream, ok. 0,04 USD): klawiatura u góry, czarny smartfon (ekran ciemny), słuchawki z lewej,
   beżowy telefon ekranem w dół w lewym górnym rogu, bez telefonu stacjonarnego — pierwsza klatka UJ7-04; wariant bez
   czarnego smartfona (ok. 0,04 USD) — pierwsza klatka UJ7-14. Oba do akceptacji.
4. **Opcjonalnie: Marta ze słuchawkami** (Seedream na bazie `MARTA_38_3_4_lewo`, ok. 0,04 USD) — mikrofon po lewej (od kamery)
   stronie twarzy, usta odsłonięte; dla UJ7-01…03, gdyby opis słowny nie wystarczył.
5. **Odsłuchy przed generowaniem — WYKONANE (ECHO-156, `S6_audio_os_czasu.md` sek. 3–4):** E01-S05-008 miał dodatkowe
   „Mhm.” na początku — wycięte (plik od 0,46 s, mowa netto 4,26 s); E01-S05-009 pauzy 0,60 i 0,84 s — bez pośpiechu, zgodne;
   E01-S05-004 ostatnie słowo nie jest ucięte. Żadna kwestia nie jest dłuższa od okna; żadne ujęcie nie zostało wydłużone.
6. **Decyzje właściciela (krótko):** (a) „Karolina” na ekranie: nakładka w montażu (proponuję) czy próba w generatorze;
   (b) barwa: chłodne światło sali + ciepłe słońce z okien (`popoludnie`) — RZ-15; (c) prywatny telefon w beżowym etui leżący
   na biurku i chowany do prawej kieszeni kurtki — PROPOZYCJA (LK-07); (d) zdjęcie słuchawek na końcu UJ7-03 zamiast w UJ7-04
   (RZ-12); (e) telefon przy prawym uchu (dalszym od kamery) zamiast ucha od strony kamery — **DO DECYZJI WŁAŚCICIELA: prawe vs lewe
   ucho** (generator obrazu systematycznie myli stronę; ECHO-156); (f) połączenie UJ7-09 i UJ7-10 w
   jeden klip; (g) jeśli tekst SMS ma być czytelny (Q-06 B) — tylko nakładka w montażu.
7. **Brakujące referencje:** brak obrazu stanowiska Marty z bliska i detalu blatu (pkt 2–3); brak słuchawek i obu
   smartfonów na referencji postaci (pkt 4 opcjonalnie; inaczej opis w każdym prompcie). Marcin nie ma referencji — niepotrzebna
   (tylko głos). Karolina ma referencje, ale w tej scenie jej nie widać.

Koszt przygotowania: 3 obrazy obowiązkowe (pkt 2, 3 ×2) + 1 opcjonalny = ok. 0,12–0,16 USD.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s) — przeliczone ECHO-156

| Ujęcie | Generować (s) | Koszt generowania (USD) | Wycinek w montażu (K, s) | W filmie (s) | Koszt części użytej (USD) |
|---|---|---|---|---|---|
| UJ7-01 | 4 | 0,27 | 0,0–4,0 | 4,0 | 0,27 |
| UJ7-02 | 12 | 0,81 | 0,0–8,9 | 8,9 | 0,60 |
| UJ7-03 | 9 | 0,61 | 1,0–9,0 | 8,0 | 0,54 |
| UJ7-04 | 4 | 0,27 | 0,0–4,0 | 4,0 | 0,27 |
| UJ7-05 | 5 | 0,34 | 0,5–3,9 | 3,4 | 0,23 |
| UJ7-06 | 7 | 0,47 | 1,1–5,5 | 4,4 | 0,30 |
| UJ7-07 | 5 | 0,34 | 1,1–3,3 | 2,2 | 0,15 |
| UJ7-08 | 10 | 0,68 | 1,1–8,0 | 6,9 | 0,47 |
| UJ7-09/10 | 8 | 0,54 | 1,0–6,8 | 5,8 | 0,39 |
| UJ7-11 | 9 | 0,61 | 1,1–6,3 | 5,2 | 0,35 |
| UJ7-12 | 9 | 0,61 | 1,1–9,0 | 7,9 | 0,53 |
| UJ7-13 | 4 | 0,27 | 1,0–4,0 | 3,0 | 0,20 |
| UJ7-14 | 5 | 0,34 | 0,0–5,0 | 5,0 | 0,34 |
| UJ7-15 | 5 | 0,34 | 0,0–5,0 | 5,0 | 0,34 |
| **Razem** | **96 s (14 klipów)** | **ok. 6,48 USD** | — | **73,7 s** | **ok. 4,97 USD** |
| Obrazy przygotowawcze (sek. 5) | 3–4 obrazy | ok. 0,12–0,16 USD | — | — | — |

Scena w filmie = **73,7 s** (zmierzone audio) → 73,7 × 0,0675 ≈ **4,97 USD** to koszt samej części użytej; płacimy za pełne
klipy z kart, **96 s ≈ 6,48 USD** (22,3 s zapasu na wejściach i końcówkach). Długości klipów do generowania bez zmian (os
czasu sek. 1). Nic nie zostało wygenerowane — to tylko liczby.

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
