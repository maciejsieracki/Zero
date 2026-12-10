# EVAL P02-b, runda 2: UJ8-14 (sc. 7, blok 13, K4)

**Klatka:** `E01_SC07_UJ8-14_start.png`, 1920×1080 RGB, SHA-256 `515c31f21a0fb222a86f60be69380c1bcc404f936ab0e46ff49edb769c2d5e89` (sprawdzone sha256sum). Wycinki są w `/tmp/claude-0/s/401935945138/scratchpad/eval_b2/`. Mierzyłem sam, bez pomiarów z rundy 1.
**Podstawa:** checklisty §1, GEOGRAFIA, §5a z ECHO-215 i uzupełnieniem 2026-12-09, „10 błędów”; brief blok 13 i §2.4, §4.1; karta P2 §1 i UJ8-14; rejestr; DECYZJE f1a8ded (rozstaw krzeseł, K-17).

## WERDYKT: **BLOCK**. Powód: G-08/K-37, drzwi po złej stronie środka ściany południowej

## Punkt po punkcie

**Rozstaw krzeseł (G-09/G-10, według decyzji f1a8ded): OK.** Środek oparcia Very wypada w x≈642, środek oparcia Marka w x≈1307, więc odstęp środków wynosi ≈665 px. Szerokość oparcia to ≈645 px, czyli ≈0,45 m, a więc odstęp środków wynosi ≈0,46–0,5 m. Tylne słupki stykają się przy x≈930–975 (`14_chairs_mid` ×3), co oznacza wąską szczelinę. Wynik zgadza się z odczytem „ok. 0,5 m między środkami”.

**G-08 / K-37 / G-02 (B-228, B-044): FAIL.** Według karty P2 §1 drzwi są „w ścianie POŁUDNIOWEJ, nieco na zachód od środka (`widok_S`)”. W K4 kamera patrzy na południe, więc zachód jest po PRAWEJ stronie kadru. `widok_S` pokazuje drzwi na prawo od środka.
- Pomiar (`14_door_wall`): ściana tylna jest frontalna, bo belka sufitu jest pozioma. Narożnik z oknami leży w x≈545, narożnik z blatem w x≈1605, więc środek ściany wypada w x≈1075. Ościeżnica zajmuje x≈808–1085, środek drzwi wypada w x≈947.
- Wynik: drzwi przesunięte o 128 px, czyli 12% szerokości ściany, na WSCHÓD. Przy drzwiach szerokości 0,9 m (280 px) daje to ≈0,4 m. Oba narożniki i drzwi leżą w jednej płaszczyźnie, więc pomiar nie zależy od położenia kamery.
- Spełniona jest tylko druga reguła karty: drzwi „prosto na południe” od krzesła Very (punkt zbiegu x≈1020, rzut krzesła na ścianę x≈938). Obie reguły naraz wymagają krzeseł na zachód od środka sali, a tu stoją ≈0,18 m na wschód.
- Na UJ8-11 (paczka 01, nieprzyjęta) drzwi stoją za Markiem, czyli zgodnie z kartą.
- Klatka łamie rzut z karty (punkt 1 „10 błędów”). DECYZJE f1a8ded nie odpowiedziały na to pytanie FC z rundy 1.

**Pozostałe punkty, sprawdzone od nowa:**
- K-03/K-24: dokładnie 2 osoby, każda raz; nikt przy obiektywie, bez barku na pierwszym planie. OK.
- K-01/K-02 (`14_faces_vs_ref`): twarze, włosy i stroje zgodne z wzorcami; koszula Marka z kieszenią na lewej piersi, RGB (118,91,67), w UJ8-13 (129,95,67). OK.
- G-13/K-22/K-27: Vera po LEWEJ patrzy w prawo, Marek po PRAWEJ patrzy w lewo, oczy w oczy. OK.
- K-17/B-113 (`14_mouths` ×3): ujęcie bez mowy, usta są poniżej 40 px, więc według decyzji sprawdzam tylko, czy są zamknięte. Wargi złączone u obojga. OK.
- K-20/K-21 (B-065/066 n/d): bez uśmiechu, dotyku i pocałunku, napięcie spokojne. OK.
- K-05 (`14_bottom`): palców nie widać, tylko nadgarstki; brak dodatkowych kończyn. OK.
- G-03/G-04/G-05: drzwi zamknięte, zawiasy po lewej (x≈862, `14_mouths`), klamka-dźwignia po prawej skrzydła. OK.
- G-08, reszta: dwa okna z nocą po lewej, blat po prawej, stolik z lampką przy oknach (`14_left`). OK.
- K-25/K-07: na blacie jeden stos kartek, są dwie lampki. Kreda i tablica są poza kadrem (n/d). OK.
- K-13/K-29/K-35: brak czytelnego tekstu i logo. OK.
- §2.3/§2.4: noc, ciepłe lampki, brak świetlówek, paleta wyblakła; nikt się nie kłania. Format 16:9 bez pasów (K-14). OK.
- K-15/K-16: kolejno K1, K2, K4; różnica jasności 427×240: 31,6 do UJ8-11 i 30,1 do UJ8-15 (próg 20); kadr ciaśniejszy niż UJ8-11. OK.
- K-32/K-43 (ślad łaty R8): krawędź maski z raportu leży w x≈1414/y≈163 po przeskalowaniu ×1,148. Profil kolumn 1405→1423 daje 72,9→71,8, czyli bez skoku. Autokontrast (`14_wall_patch_ac`) nie pokazuje duplikatu włącznika ani konturu. OK.
- ECHO-215 pkt 1–2 / K-31 / K-44: brak pliku natywnego 1672×941 i masek (tylko SHA w `.md`), lokalności nie odtworzę. To WAIT procesowy, uzupełnia wykonawca (DECYZJE, pytanie 3).
- K-39/K-09: UJ8-11 nieprzyjęta, UJ8-15 BLOCK, więc ciągłości nie zaliczam. To nie jest powód BLOCK.
- K-19/K-34: prompt bloku 13 ma liczby, strony frame-left/right i zakazy. K-18/K-33 ocenia FC.

## Poprawka minimalna
Opcja A: przesunąć drzwi na prawo od środka ściany. Środek ościeżnicy ma wypaść w x≈1130–1180, czyli częściowo za głową i barkiem Marka, tak jak w UJ8-11. Maska obejmuje tylko ścianę tylną z ościeżnicą w x≈790–1420, y≈140–720 i omija włosy i twarze. Zachować zawiasy po lewej, klamkę po prawej i drzwi zamknięte. Tę samą korektę trzeba zrobić w UJ8-15.
Opcja B: jeśli orkiestrator uzna, że kanonem jest położenie „prosto na południe od krzesła Very”, poprawić kartę §1. Wtedy G-08 dla tej klatki będzie do ponownej oceny.

## Rejestr
Błąd mieści się w B-228 i B-044: drzwi zmieniają położenie względem rzutu. To nie jest nowa pozycja.

DEPLOY/PUSH: NIE WYKONANO
