# FC PORZADKI-sc7-sc8-05 — rundy 6–7 (Final Control)

Zakres oceny:
- moje poprzednie FC r5: 58d25c0, ODRZUCONA z powodu UJ8-10;
- noty: ef4093d (przed r6) i 66b9ce0 (przed r7, zmiana podejścia);
- commity Operatora: r6 2ff2784 i 30e065c, r7 87edb5b;
- Eval r6 1c5c5fc: PASS-WITH-NOTES; Eval r7 cba1b8b: PASS-WITH-NOTES.

Punkt odniesienia to wytwór: `POPRAWKI_PACZKA_01_sc7_sc8.md` i `REJESTR_UWAG_WIDEO_DO_KLATEK.md`. Porównuję go ze źródłami stanu: STATUS_WERYFIKACJI_2026-12-10, `FC_FIX_UJ8-12_korekta.md` (664c160) i GRAF-API-014. Wszystko sprawdziłem sam na bieżącym `origin` (3 gałęzie, po `git fetch`). `.git/MERGE_HEAD` nie istnieje.

**WERDYKT: PRZYJĘTA.** Uwagi U2 i K2 nie dotyczą GOAL. Proponuję je jako osobny drobny temat (pkt 5).

## 1. Proces (FC 1–7)
1. **ID i licznik.** ID jest jedno, licznik wynosi 7 i jest jawny w notach.
2. **Kolejność not i rund (czas UTC):**

   | Nota | Czas | Runda | Czas |
   |---|---|---|---|
   | ef4093d | 15:49:52 | r6 (2ff2784) | 15:51:03 |
   | 66b9ce0 | 15:54:51 | r7 (87edb5b) | 16:00:26 |

   Obie noty poprzedzają swoje rundy. Eval r6 (15:54:19) poprzedza notę r7. Pominięcie FC po r6 jest uzasadnione w nocie: uwaga N1 Eval r6 dotyczyła GOAL, więc temat wrócił jak przy FAIL. Postąpiono zgodnie z AutoBot.
3. **Zakres r7.** Diff paczki 6d6888f→HEAD obejmuje tylko 5 punktów noty: §0 (zasada nadrzędna), §3.4 (b)(c)(d)(g), UJ8-10 w 4 miejscach, §3.1 w. 300 i §4 UJ8-25.
   - Bloki kodu: 20/20, zmieniony tylko blok (d) §3.4, i w nim tylko zdanie EDIT SCOPE. Tekst od „STYLE:” jest identyczny, a w bloku nie ma śladu.
   - Rundy r6 i r7 nie zmieniły REJESTR_UWAG. Wszystkie 40 dopisanych od r5 linii pochodzi z cudzych commitów (0496e91, 5f5982f, 72498e2 i in.) i dotyczy innych sekcji, nie pól K-00x tego tematu.
4. **Ślady.** Każda zmiana r6 i r7 ma ślad z pełnym poprzednim tekstem. Ślady stoją pod tabelami i poza blokami kodu.
5. **Skrypty:** DIFF RAZEM = 0, polecenie (błąd) 0.
6. **Inne kontrole.** W diffie nie ma wieku dziecka podanego liczbą ani sekretów.
7. **Rejestr tematów** (`autobot/REJESTR_TEMATOW.md`, w. 160): „w toku, runda 7 (Operator 87edb5b) → EVAL r7”, werdykt „—”. Brak wpisów Eval r6 1c5c5fc i Eval r7 cba1b8b (oba PwN). Nie poprawiałem.

## 2. GOAL — sprawdzenie własne na bieżącym origin
- **Przebiegi w nagłówkach §3 i w tabelach §0.1 i §1** zgadzają się ze STATUS (sekcje A i C):

  | Klatka | Przebieg w paczce | Stan w STATUS |
  |---|---|---|
  | UJ8-01 | 4/5 | v3 = 3/5 |
  | UJ8-04 | 3/5 | v2 = 2/5 |
  | UJ8-11 | 3/5 | v2 = 2/5 |
  | UJ8-12 | 4/5 | v3 = 3/5 |
  | UJ8-20 | bez nowego przebiegu | 2/5, WAIT |
  | UJ8-23 START | 3/5 | v2 = 2/5 |
  | UJ8-25 | ACCEPTED | A |

  - Eksporty UJ8-22, UJ8-26 i UJ8-30 są w paczce przyjęte, zgodnie ze STATUS A.
  - Klatek UJ8-23 KONIEC, UJ8-24, UJ9-02 i UJ9-16 nie ma w STATUS. Ich liczniki wynikają z FC P01 i są bez zmian od r5, kiedy je sprawdziłem.
- **Pola (h)** sprawdziłem skryptem: 10 pól (h) wobec nazw plików ze wszystkich 3 gałęzi origin.
  - 9 nazw nowych wyników jest wolnych.
  - Jedyną istniejącą nazwą jest `E01_SC07_UJ8-20_start_v2.png`. To pole jest jednak opisane „no new image and no new pass … never overwrite it”, więc nie wskazuje istniejącego pliku jako nowego wyniku.
  - **Zero pól (h) wskazuje istniejący plik jako nowy wynik.**
- **UJ8-10 w 4 miejscach.** Tekst „BLOCK GRAF-API-014: file in repo truncated; re-push full file (SHA per MANIFEST) with Git read-back; see STATUS” jest w czterech miejscach:
  - §0 (akapit o eksportach);
  - §1, wiersz 3 (w dwóch kolumnach);
  - Dispatch (1);
  - §2, kolumna „Task”.

  Ten stan zgadza się z repo: plik na origin ma nadal 786 455 B i SHA `03f55740…`, czyli jest obcięty. Zgadza się też ze STATUS A. W tekście poza śladami nie zostało nigdzie „under verification” ani „do not re-export”. Wiersz §0.1 nr 3 („export only, no new pass”) nie podaje nazwy pliku i nie jest sprzeczny.

## 3. §3.4 = korekta FIX (664c160) — własny rysunek na v3_native
- **Liczby.** Porównałem wielokąt blatu, obszary 1a, 1b, 2 i 3 oraz obszary chronione z blokiem FIX korekty. W (b), (c) i (g) zgadzają się co do piksela, w obu układach. W (d) zgadzają się w układzie natywnym. Odsyłacz do pliku i data „read 2026-12-10” są w (b) i (c).
- **Rysunek.** Narysowałem wszystkie obszary na `E01_SC07_UJ8-12_start_v3_native.png` (1672×941) i obejrzałem wycinek całości oraz narożnik ×3:
  - wielokąt obejmuje całą płaszczyznę blatu i ciemną przednią krawędź; to zamyka moją uwagę z r5 o przednim pasie y≈610–655;
  - wcięcie (1465, 531–566) omija narożnik półki tablicy, a linia ochrony x≥1466/1489 biegnie po krawędzi tablicy i szafki;
  - obszary chronione leżą na kloszu i ramieniu lampy, na podstawie, kablu i kartkach;
  - prostokąt styku obejmuje linię listwy i blatu na całej długości do x 1487;
  - szew ściany wypada na prawo od klosza.

  Mój rysunek zgadza się z `dowody_PORZADKI_05_r7/` i z opisem Eval r7.
- **Brak HD w EDIT SCOPE (K1).** Uzasadniony: prompt opisuje piksele dołączonego pliku natywnego, a wartości HD są w (b).

## 4. Czy uwagi Eval r7 dotyczą GOAL — rozstrzygnięcie
- **U2: (h) §3.4 nadal mówi „The binding fix list for this pass is the FIX of FC GRAF-API-008 §6”. Nie dotyczy GOAL.**
  - GOAL obejmuje przebieg i nazwę wyniku. W (h) oba są poprawne: v4, 4 z 5, zakaz nadpisania v2 i v3.
  - Sprzeczność z (b)/(c) rozstrzygają dwa zapisy w samej paczce: zasada nadrzędna §0 („where this package differs, STATUS wins”) oraz (c): „Binding for this pass: the FIX of FC_FIX_UJ8-12_korekta.md … where this section differs from it or from STATUS, they win”. STATUS C, na który (h) odsyła, sam mówi, że korekta obowiązuje.
  - Inaczej niż przy UJ8-10 w r5: tam rozstrzygnięcie było tylko w osobnym kanale. Tu reguła pierwszeństwa jest w samym wiążącym dokumencie.
  - Mimo to zdanie w (h) jest nieaktualne i trzeba je poprawić (pkt 5).
- **K2: §0.2 „Do not overwrite … any existing file” wobec ponownego pushu UJ8-10. Nie dotyczy GOAL.**
  - Ponowny push to naprawa tego samego wyniku, a nie nowy wynik. Ma ten sam plik, docelowy SHA jest w MANIFEST, a sprawdza go GRAF-API-014.
  - Paczka nazywa go wprost „re-push”, a §0 każe stosować status eksportu według STATUS. Pole wyjścia nie podaje więc istniejącego pliku jako nowego wyniku.
  - Brak wyjątku w §0.2 to formalna niespójność, nie błąd GOAL.
- **K3 (cecha FC 664c160) i K4 (cudze zmiany w drzewie):** poza wytworem.
- **Własna drobna uwaga.** Zdanie §0 „Every frame state given in this package names its FC or STATUS file and the date it was read” jest szersze niż stan faktyczny. Nagłówki §3.2, §3.3 i §3.5–3.10 podają FC, ale bez daty odczytu. Nota r7 kazała dodać datę tylko w punktach 1–5, więc nie jest to brak rundy. To jednak deklaracja na wyrost.

## 5. Proponowany osobny temat (po przyjęciu, nie runda tego ID)
1. §3.4 (h): dopisać „as corrected by `FC_FIX_UJ8-12_korekta.md` (664c160)”.
2. §0.2: wyjątek „except a re-push that repairs a corrupted commit of the same file, per STATUS/FC”.
3. §0: zawęzić zdanie o dacie odczytu albo uzupełnić daty w nagłówkach §3.
4. Gdy GRAF-API-014 przyjmie ponowny push, zmienić UJ8-10 w 4 miejscach na ACCEPTED.

UJ8-12 pozostaje w STATUS „wstrzymana do poprawy paczki 01”. To FC zdejmuje tę przeszkodę od strony paczki. Zwolnienie samej klatki należy do orkiestratora.

## 6. Najsłabszy element
§3.4 (h) wskazuje jako wiążącą listę FIX z FC GRAF-API-008 §6, a nie korektę 664c160. Rozstrzyga to tylko reguła pierwszeństwa (§0 i (c)), nie samo pole.
