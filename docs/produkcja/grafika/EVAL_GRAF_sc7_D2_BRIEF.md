# EVAL GRAF-sc7-D2-BRIEF (Evaluator, niezależny)

## r1

Zakres oceny: commity Operatora 23e2356 i cca429f względem zlecenia `autobot/zlecenia/GRAF-sc7-D2-BRIEF.md` (ECHO-246). Wszystko sprawdziłem sam od zera (`git show`, własne skrypty w katalogu roboczym sesji, obrazy A–D obejrzane narzędziem Read). Raport Operatora przeczytałem na końcu.

**WERDYKT r1: PASS-WITH-NOTES.** Kryterium zlecenia jest spełnione. Uwaga N1 blokuje odblokowanie bloku 28 po przyjęciu UJ8-24 START v2, ale nie tę rundę: blok 28 zostaje WSTRZYMANY.

### 1. Diff i allowlista
- Zmienione pliki: brief sc7–8, INSTRUKCJA_DLA_CZATU, POPRAWKI_PACZKA_01, KARTY_UJEC_P2 (1 wiersz: Aga), KARTY_UJEC_scena6 (tylko wiersze macierzy A0.5, ze skryptu), raport. Nie ma zmian w obrazach, wzorcach A–D, DECYZJE.md, INDEKS.txt ani w ZIP.
- Brief: zmiany są w §0 pkt 5 (przykład wstrzymania), w §3 (wiersz małej Agi i akapit D2), w macierzy (6 wierszy D2), w blokach 23–28 i w §6 (wiersz D2). Bloki 22, 25 i 29 oraz bloki sc. 8 są nietknięte. Statusy bloków spoza D2 też się nie zmieniły (w diffie macierzy zmieniło się tylko 6 wierszy D2).
- Paczka 01: zmiany są w §4 (z 5 wierszy zostały 2 i dopisano akapit „było → jest”) i w zdaniach o D2 (nagłówek PL, w. 42, 132, 177, 689, 915, 935). Każda zmiana ma ślad. Usunięcie 3 wierszy §4 (UJ8-25, -27, -28) wynika z GOAL: te ujęcia przeszły do tabeli A.

### 2. Wiek (S-WIEK), własny szeroki skan
Skan objął 5 plików (brief, INSTRUKCJA, paczka 01, karta P2, REF_MALA_AGA). Użyłem dwóch przebiegów:
- (a) zdania ze słowem o dziecku (Aga, child, girl, dziec, dziewczyn, mała, córk, daughter, small) × wzorce wieku: year(s), yrs, lat, latk, letni, wiek, age, toddler, preschool, przedszkol, liczebniki two…eight, cztero-/pięcio-/sześcio-, „about N”, „ok. N”, „N–N lat/years”, „(N)”, gołe cyfry 3–8;
- (b) wzorce globalne: „N–N”, „4–5”, „5–7”, „N lat”, „N-year”, „year-old”, „N years”.

Każde trafienie przejrzałem ręcznie, osobno w blokach kodu i poza nimi:
- W blokach kodu (prompty i negatywy) jest **0** liczb lat dziecka. „about 41” to Marek, „about 35” to Vera, „about 30” to dyżurna, „29 years ago” to epoka.
- 16 bloków kodu w sekcji bloków 23–28 nie zawiera „było/jest/→/[/ECHO”.
- Ślady historyczne zastępują liczbę napisem „[liczba lat — usunięta, ECHO-223]” albo „z liczbą lat”. Żaden ślad nie wstawia liczby do treści, którą czat czyta jako polecenie. Stare „4–5” i „5–7” zniknęły z §3, §6 briefu i z karty P2.
- Pozostałe trafienia to okna czasowe, numery sekcji i „klatki” (fałszywy alarm „latk”).

### 3. Wygląd a obrazy A–D (Read)
Obrazy pokazują ciemnobrązowe, proste włosy: bob od linii brody do szyi, w D prawie do ramion, przedziałek lekko z boku, pasma na czole i policzkach, nic we włosach. Oczy są duże, ciemnobrązowe, cera jasna. Strój z B: gładki sweter w kolorze przybrudzonego różu z okrągłym dekoltem i ściągaczami, luźne spodnie łupkowoniebieskie, białe trampki, bez nadruków. Opis w 6 promptach („chin-length bob, parted slightly off-centre, side-swept strands, nothing in her hair; dusty-pink knitted crew-neck sweater with ribbed cuffs and hem, loose slate-blue trousers, white sneakers”) jest z tym zgodny. Nie ma sprzeczności. Drobiazg: „chin-length” jest trochę krótsze niż na D, ale rozstrzygają dołączone obrazy.

### 4. Wzorce w „Dołącz” (oceniłem treść kadru)
- **23 koniec: A, B, C.** Plan ogólny, cała sylwetka, więc B. Aga stoi z prawej strony Very i patrzy w górę ku lewej krawędzi kadru. To dokładnie poza C (¾ w lewo, wzrok w górę), więc dodanie C jest słuszne. Start bez Agi nie dostaje wzorców, poprawnie.
- **24: A, C, D.** Zbliżona dwójka, Aga z prawej patrzy w górę na Verę, więc C. „Eyes wide, eyebrows raised” odpowiada ekspresji D. B zbędne przy zbliżonej dwójce.
- **26 start/koniec: A, B, D.** Plan średni-ogólny, więc B. Radość i wołanie do taty, więc D. Uwaga N3 dotyczy C.
- **27: A, B.** Marek podnosi Agę, więc B.
- **28: A, B oraz UJ8-24 START v2.** Plan ogólny, więc B.

Dotychczasowe wejścia (M10_mirrored, Vera, Marek) zostały we wszystkich blokach.

### 5. Negatywy
We wszystkich 6 negatywach z Agą dopisano „hair bow, bows, ribbons, hair ribbon, hair clip, teenager, adult proportions, blond hair, blue eyes, long hair, ponytail, print on sweater”. Każda linia „−” ma odpowiadającą linię „+” z pełnym starym tekstem, więc niczego nie wycięto. Negatyw startu bloku 23 (bez Agi) jest bez zmian.

### 6. Ślady
Ślady „było → jest” są w cytatach poza blokami kodu (nagłówki 23, 24, 26, 27, 28, §0, §3, §6, instrukcja pkt 5, paczka). Bloki promptów są czyste (pkt 2).

### 7. Statusy
- **23 koniec i 28:** wejściem jest `E01_SC07_UJ8-24_start_v2.png`, które w rejestrze K-010 ma status W POPRAWIE (przebieg 2 z 5), a w paczce 01 §3.8 nie jest przyjęte. Status WSTRZYMANY jest więc poprawny. Zależność 28 od 23 start wynika z paczki 01 (§4 i w. 937, K-012) oraz z REF §6 („+ accepted UJ8-24 START v2”). Nie jest to nowy wymysł.
- **24, 26, 27:** wejścia to M10_mirrored (wspólne dla wszystkich gotowych bloków kuchni), referencje Very i Marka oraz wzorce A–D zatwierdzone przez ECHO-246. Żadne nie jest nieprzyjętą klatką. 26 koniec dołącza 26 start z tego samego bloku, tak jak 6, 14 i 16 w tabeli A. Blok 27 nie dołącza końca UJ8-27, więc ciągłość jest tylko opisana w prompcie (bez zmian względem stanu sprzed rundy). Rejestr uwag: K-011 (UJ8-25) czekał tylko na wzorzec. Prompt 24 spełnia warunek K-011: oczy szeroko, brwi w górę, usta zamknięte, do tego D. Dla UJ8-27 i UJ8-28 nie ma wpisów w rejestrze (nie były w paczce 01).

### 8. Narzędzia, ZIP, dostęp czatu
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0 (kod wyjścia 0).
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) = 0.
- ZIP: `zbuduj_paczke.py` bierze do ZIP tylko pliki `media/…jpg` z briefu. INDEKS opiera się na etykiecie bloku (numer i UJ) i polu „Dołącz” dla tych plików. Symulacja logiki skryptu na briefie sprzed i po zmianie dała identyczne: listę referencji, mapę plik → bloki i blok „WKLEJ NAJPIERW”. Brak przebudowy jest więc słuszny.
- A–D (`.png`) nie trafiają do ZIP. Czat dostaje je przez regułę ścieżka → raw URL (INSTRUKCJA w. 3–9: „fetch every file yourself”). W polach „Dołącz” są pełne ścieżki `media/referencje/postacie/AGA_P2_mala_*.png`, a pliki istnieją w repo (1728×2304).

### 9. Raport
- GOAL w raporcie jest parafrazą, nie kopią GOAL ze zlecenia. Brakuje w nim „są gotowe do generowania” i listy UJ (N4).
- Raport ma 402 słowa wg `wc -w` (liczone ze znacznikami markdown). Przekroczenie jest minimalne (N4).
- Nie ma sekretów ani identyfikatorów modelu asystenta (stopki commitów są zgodne z przypisaniem).

### Uwagi
- **N1 (blokuje odblokowanie bloku 28, nie tę rundę):** prompt bloku 28 (UJ8-29) nie zawiera warunków K-012 ani przyczyn odrzucenia FC P01-c (paczka 01 w. 937: „table props, spoon F1”). Brakuje: łyżki w prawej ręce opuszczonej wzdłuż biodra jak w UJ8-30, 3 luźnych kartek, talerza na podkładce i kubka ze sztućcami na stole, wydruku na brzegu stołu od strony przejścia. Prompt mówi tylko „holding exactly ONE wooden spoon” i „One thick printout lies on the table”. Dołączony UJ8-24 START v2 jest opisany jako wzorzec stołu, ale tekst promptu mu nie odpowiada. Przed zwolnieniem bloku 28 trzeba poprawić prompt, inaczej odrzucenie się powtórzy.
- **N2 (poza allowlistą):** rejestr uwag K-011 i K-012 podaje „edycja lokalna … POPRAWKI §4.1 / §4.2”. Tymczasem brief robi nową generację bez dołączania odrzuconych klatek z paczki 01 (zgodnie z REF L5), a sekcji §4.1 i §4.2 nie ma. Orkiestrator powinien zgrać rejestr z briefem.
- **N3:** w 26 koniec Aga ma „face in profile turned up to him”. C nie jest dołączone. To zgodne z REF §6 (A, B, D), ale niespójne z uzasadnieniem dodania C w 23 koniec. Do rozważenia przy pierwszej ocenie klatki.
- **N4:** w kolejnych raportach GOAL należy kopiować dosłownie i trzymać się ≤ 400 słów wg `wc -w`.
- **N5:** ECHO-246 uzasadnia „bez kokard” odwołaniem do ECHO-190, a ECHO-190 dotyczy ukłonu. Operator słusznie to zgłosił. Orkiestrator powinien poprawić odwołanie notą. Dopisanie kokard do negatywów jest i tak spójne z negatywami REF (hair bow).
- **N6:** ZIP nie zawiera A–D. Przy pracy wyłącznie z ZIP czat nie miałby wzorców. Obecna instrukcja wymaga pobierania z raw URL, więc nie jest to błąd.
