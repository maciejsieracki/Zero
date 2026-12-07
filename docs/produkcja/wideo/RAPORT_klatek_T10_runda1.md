# RAPORT — klatki startowe wstawki T−10, runda 1

Temat: ZERO-E01-T10-KLATKI-009 (wyzwalacz ECHO-181). Rola: Operator. Data: 2026-12-07.
Zakres: 4 klatki startowe T10-01..04 (`media/wstawkaT10/klatki/`) jako start klipów wideo UJ6-01..04. Bez wideo i audio.

Źródła: karta `docs/produkcja/ujecia/UJ06_wstawka_t10.md` (sek. 3A–3C, 3.5, RZ-03…RZ-10, Q-03…Q-10), scenariusz
`scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (WSTAWKA MEDIALNA — T−10, między sceną 3 a 4), `autobot/DECYZJE.md`
(ECHO-111, 123, 157, 175, 181), rejestr `docs/produkcja/REJESTR_BLEDOW_E01.md` (B-061 monitor/laptop, B-017 dłonie,
B-030 rekwizyty), referencje `media/referencje/postacie/PREZENTERKA_35_40_*`, `media/referencje/miejsca/M08_STUDIO_TV_*`.

Metoda oceny: wyłącznie obejrzany obraz (pełna klatka + powiększone wycinki ×2–×3: dłonie i kartki, blat, ekrany
boczne w tle, kolczyki, tło po bokach studia). Prompt i meta.json nie były dowodem.

## 1. Lista kontrolna (dla każdej klatki)

| # | Punkt | Podstawa |
|---|---|---|
| K1 | Kadr zgodny z kartą: 01 plan szeroki studia, statyczny; 02 plan średni; 03 zbliżenie twarzy; 04 plan średni z drugiej kamery | karta 3A, 3.5 |
| K2 | Studio informacyjne, Prezenterka przy biurku | SCEN „Studio informacyjne. Prezenterka przy biurku.” |
| K3 | Dokładnie jedna osoba w kadrze (Prezenterka); brak Rzecznika WHO i innych osób | karta 1 (postacie), SCEN |
| K4 | Ta sama Prezenterka co w referencji: kasztanowo-rude włosy do ramion, zielono-brązowe oczy, ciemnobrązowa bluzka, małe kolczyki; spójna między klatkami | PREZENTERKA_35_40_*, karta 3C „nie zmienia ubioru ani pozycji” |
| K5 | Spójność studia między klatkami i z M08: niebieska abstrakcyjna ściana wideo, biurko z białym blatem i granatowym frontem, kratownice i lampy, ciemna podłoga | M08_STUDIO_TV_*, karta 3C |
| K6 | Rekwizyty na biurku: tylko kartki; brak monitora, laptopa, klawiatury (sprzęt nie może się pojawiać/zmieniać między ujęciami) | ECHO-157 „poprawka klatki monitor/laptop”, B-061, B-030, M08 (pusty blat) |
| K7 | Brak paska i grafiki w kadrze (pasek WHO, ident, napisy PL dodawane w montażu) | karta 3.5 „bez napisów w kadrze”, AN3 L-13 (PROPOZYCJA), LK-06 |
| K8 | Brak czytelnych napisów, liter, cyfr, zmyślonych marek i logo (także na kartkach i ekranach w tle) | karta RZ-10/Q-05, A02 M-14 |
| K9 | Styl anime spójny z referencjami (kreska, cel shading), chłodne światło studyjne | karta 3.5 / 3C, gen_obrazy_T10.py |
| K10 | Anatomia: dłonie 5 palców, bez dodatkowych dłoni; twarz bez deformacji | B-017 |
| K11 | Mimika: spokojna, profesjonalna, usta zamknięte (start klipu przed mową) | SCEN „Ton: profesjonalny. Zarządzany niepokój.”, karta 3B |
| K12 | Format 16:9 (1708×960), plik bezstratny | karta 3.5 „16:9”, wzorzec S6 |

## 2. Ocena klatek wejściowych (v1)

| Klatka | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 | K10 | K11 | K12 | Wynik |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T10-01_start | P | P | P | P | P | P (tylko 2 kartki) | P | P | P | P | P | P | **PRAWDA** |
| T10-02_start | P | P | P | P | P* | P (3 kartki) | P | P | P | P | P | P | **PRAWDA** |
| T10-03_start | P | P (tło: ściana studia) | P | P | P | n/d (biurko poza kadrem) | P | P | P | n/d | P | P | **PRAWDA** |
| T10-04_start | P | P | P | P | P | **F** | P | **F** | P | P | P | P | **FAŁSZ** |

Szczegóły z powiększeń:
- T10-04 (v1): na blacie stoi monitor na stopce z interfejsem i pseudo-tekstem na ekranie oraz czarny laptop-tablet
  z klawiaturą; na klapie laptopa czerwony znak przypominający logo producenta. W klatkach 01/02 i w referencji M08
  blat jest pusty (tylko kartki) → sprzęt „pojawia się” między ujęciami (B-061) i jest potencjalnym znakiem marki (K8).
- Kartki we wszystkich klatkach: tylko szare, nieczytelne linie (bez liter).
- *T10-02: ekrany po bokach za ścianą są jasnoniebieskie i rozmyte (w T10-01 te same miejsca są ciemnymi panelami).
  W powiększeniu brak jakichkolwiek znaków. Ocena: zgodne (inne oświetlenie paneli przy ciaśniejszym kadrze, ten sam
  układ), UWAGA dla Evaluatora — nie zmieniano.
- Dłonie (01, 02, 04): po 5 palców, przypisane do właściwych ramion. Kolczyki: małe sztyfty (03, 04) — spójne.
- T10-01: brak kamery TV w tle (karta 3A cytuje BEAT 0 „kamera telewizyjna w tle, ekrany z logo kanału” — źródło
  rzędu 4, PROPOZYCJA; logo zależne od Q-05). Nie wpisano do listy jako wymóg; nie dodawano.

## 3. Co zmieniono

| Plik | Zmiana | Metoda | Dlaczego |
|---|---|---|---|
| `T10-04_start_v2.jpg` (+ `.meta.json`) | usunięty monitor, laptop-tablet z klawiaturą, ich cienie i ślad kabla; w ich miejscu pusty biały blat i ciemne tło studia z kratownicą | łatka lokalna: wycinek (150,330)-(1000,800) → edycja → wklejenie miękką maską (wielokąt omija dłonie i kartki), kolor dopasowany do pasa 24 px wokół maski, rozmycie 0,5 px wg sąsiedztwa; zapis bezstratny (PNG w .jpg jak bazy) | K6, K8 (B-061, ECHO-157) |
| `odrzucone/T10-04_start.jpg` (+ meta) | przeniesione `git mv` | — | v2 lepsza (spełnia K6, K8) |
| `T10_klatki_FINAL_do_akceptacji.jpg` | plansza 2×2, duże BIAŁE podpisy na CZARNYM pasku: nazwa pliku, ujęcie, wersja i status | `zbuduj_arkusz_T10_r1.py` | wymóg ECHO-181 |
| `gen_obrazy_T10_r1.py`, `T10_koszt_log_r1.json` | skrypt łatki z kontrolą limitu przed wywołaniem; log kosztów | — | powtarzalność, limit 0,60 USD |

Kontrola techniczna v2: piksele poza maską identyczne z v1 (maks. różnica 0). Pierwsze sklejenie (ta sama odpowiedź
generatora) zostawiło szary cień laptopa pod dolną krawędzią maski i smugę kabla z lewej — maska rozszerzona
(bez nowego wywołania), ponownie obejrzana w powiększeniu ×2: blat czysty; zostaje tylko bardzo słaba linia cienia
tuż nad kartkami (czyta się jak cień kartki, nie jako obiekt).

Ocena T10-04_start_v2 (obejrzany obraz): K1–K12 = PRAWDA.

## 4. Wynik binarny

| Klatka finalna | Wersja | Wynik |
|---|---|---|
| T10-01_start.jpg | v1 | PRAWDA |
| T10-02_start.jpg | v1 | PRAWDA (uwaga: panele boczne, sek. 2) |
| T10-03_start.jpg | v1 | PRAWDA |
| T10-04_start_v2.jpg | v2 | PRAWDA |

**KRYTERIUM: PRAWDA** — każda z 4 klatek finalnych spełnia K1–K12 w obejrzanym obrazie (ocena Operatora; wymaga
niezależnej weryfikacji Evaluatora wg ECHO-181).

## 5. DECISION_REQUIRED (nie rozstrzygano)

1. **Zakres paska WHO (Q-03)** — wpływa na obraz tylko, jeśli pasek miałby być w klipie. Obecnie klatki są bez paska
   (K7), pasek w montażu.
   A) pasek tylko w UJ6-04, po kwestii (SCEN dosłownie) — klatki bez zmian;
   B) pasek przez całą wstawkę (BEAT) — klatki bez zmian, pasek w montażu na 4 klipach;
   C) pasek od UJ6-01, w UJ6-04 zastępowany nagłówkami „Gospodarka”, „Wybory lokalne w Austrii” — klatki bez zmian,
   grafika w montażu. Wariant „pasek wygenerowany w obrazie” odradzany (ryzyko błędnych liter).
   Dla A–C warto zostawić wolny dół kadru: T10-01/02/04 mają dół na biurku/podłodze — pasek zasłoni front biurka, nie twarz.
2. **Pauza po „Temat:”** — dotyczy audio i długości UJ6-02, nie klatki startowej. Bez wpływu na obraz.
3. **Głos UJ6-04** (czy Prezenterka mówi „Gospodarka. Wybory lokalne w Austrii.”, Q-08) — wpływa na ruch ust w klipie,
   nie na klatkę startową (usta zamknięte pasują do A i B). A) bez mowy; B) krótka zapowiedź (zmiana kanonu); C) tylko gest.
4. **Kamera TV w tle T10-01** (karta 3A z BEAT 0, PROPOZYCJA) — A) bez kamery (obecnie); B) dołożyć kamerę łatką
   lokalną (~0,04 USD, ryzyko napisów/marki na korpusie).

## 6. Koszt

1 wywołanie edycji obrazu × 0,04 USD = **0,04 USD** (limit tematu 0,60 USD). Log: `media/wstawkaT10/klatki/T10_koszt_log_r1.json`.

## 7. Następny krok

Niezależna ocena Evaluatora (ECHO-181) planszy `T10_klatki_FINAL_do_akceptacji.jpg` i plików pełnej rozdzielczości;
potem akceptacja właściciela i osobna zgoda na 4 klipy wideo (ok. 1,90 USD).

## 8. Runda 2 (FAIL Evaluatora dla T10-04_start_v2)

Błąd wskazany przez Evaluatora: rozmyta szara smuga po przedniej krawędzi usuniętej klawiatury, x ok. 600–745,
y ok. 693–716 (to była „bardzo słaba linia cienia” z sek. 3; moja ocena w rundzie 1 była błędna).

Poprawka bez generowania (0 USD), `media/wstawkaT10/klatki/latka_lokalna_T10_r2.py`: pas zamalowany gradientem blatu
z pikseli tuż nad nim (y 680–690, średnia kolumnowa wygładzona w poziomie) + szum σ 1,13 zmierzony w tym pasie;
maska omija kartki i dłonie; poza maską piksele identyczne z v2 (maks. różnica 0); zapis bezstratny.
Wynik: `T10-04_start_v3.jpg` (+ meta). v2 → `odrzucone/`. Plansza przebudowana (4. = v3); poprzednia jako
`odrzucone/T10_klatki_FINAL_do_akceptacji_v1.jpg`.

Profil jasności (L), kolumny co 20 px, spadek = średnia y 680–690 minus minimum w pasie y 690–(krawędź kartki):

| x | 600 | 620 | 640 | 660 | 680 | 700 | 720 | 740 |
|---|---|---|---|---|---|---|---|---|
| v2 spadek | 2 | 74 | 47 | 44 | 35 | 27 | 33 | 6 |
| v3 spadek | 2 | 4 | 2 | 2 | 2 | 2 | 3 | 2 |

Kontrola gęsta (każda kolumna 600–747): spadki > 5 występują tylko w wierszu tuż nad konturem kartek (y 711/717,
antyaliasing krawędzi kartki) i przy lewym rogu małej kartki (x 688–691, y 702) — to kontury kartek, nie smuga.
Obejrzane 1:1 i 3×: smugi brak, kartki i dłonie bez zmian. T10-04_start_v3: K1–K12 = PRAWDA (do weryfikacji Evaluatora).
Koszt rundy 2: 0 USD; suma tematu 0,04 USD.
