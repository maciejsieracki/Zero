# OCENA klatek startowych T−10, runda 1 (Evaluator, ZERO-E01-T10-KLATKI-009)

Data: 2026-12-07. Rola: niezależny Evaluator (ECHO-181). Raportu Operatora, plików .meta.json, logów kosztów ani skryptów nie czytałem.
Lista kontrolna zbudowana samodzielnie z: `docs/produkcja/ujecia/UJ06_wstawka_t10.md` (sek. 3A–3C, 3.5, RZ-09, RZ-10), scenariusz E01 (WSTAWKA MEDIALNA T−10, przed sceną 4), `autobot/DECYZJE.md` (ECHO-111, 123, 157, 181), referencje `PREZENTERKA_35_40_*` i `M08_STUDIO_TV_INFORMACYJNE_*`.
Metoda: oglądanie obrazów pełnych i wycinków 2–3× (PIL), różnica pikseli v1/v2 dla T10-04, profile jasności, `git log --follow`. Koszt: 0 USD.

## STATUS: FAIL (tylko T10-04_start_v2.jpg; T10-01..03 i plansza bez błędów blokujących)

## Tabela

| Punkt | T10-01_start | T10-02_start | T10-03_start | T10-04_start_v2 |
|---|---|---|---|---|
| Kadr wg karty | plan szeroki, statyczny, centralnie: OK (uwaga U1) | plan średni, wzrok w kamerę: OK | zbliżenie twarzy, wyraz neutralny: OK | plan średni z drugiej kamery, wzrok w prawo kadru, ręce na kartkach (start „odwraca stronę”): OK |
| Jedna osoba | OK | OK | OK | OK |
| Prezenterka = referencja (rude-kasztanowe włosy do ramion, przedziałek, oczy oliwkowe, ciemna bordowo-brązowa bluzka) | OK | OK | OK | OK |
| Spójność postaci między klatkami | OK (kolczyki-sztyfty we wszystkich 4, brak w referencji — spójne, nie błąd) | OK | OK | OK |
| Studio = M08 (ściana wideo z niebieskimi płaszczyznami, biało-granatowe biurko, kratownice, 3 lampy) | OK | OK (uwaga U2) | OK | OK |
| Marki, logo, pseudo-tekst (blat, tło, ściana, panele, kartki) | brak; kartki tylko szare linie | brak; panele boczne rozmyte, nieczytelne | brak | brak (czerwony akcent laptopa zniknął razem z laptopem) |
| Dłonie | 2×5 palców, poprawne | poprawne | nie w kadrze | poprawne |
| Styl anime | OK | OK | OK | OK |
| Ślady łatania | n/d | n/d | n/d | **BŁĄD** — patrz niżej |
| Pliki/git | dodany raz, bez zmian treści | j.w. | j.w. | nowy plik `_v2`; v1 przeniesiony `R100` do `odrzucone/` (git mv, nie skasowany) |

Plansza `T10_klatki_FINAL_do_akceptacji.jpg`: duże białe podpisy na czarnym pasku, nazwy plików i wersje zgodne — OK. Stara plansza `T10_klatki_do_akceptacji.jpg` nienadpisana (1 commit).

## Błąd blokujący (FAIL)

**Plik:** `media/wstawkaT10/klatki/T10-04_start_v2.jpg`.
Na blacie, tuż nad stosem kartek, w miejscu przedniej krawędzi usuniętej klawiatury laptopa została rozmyta szara smuga (ok. x 600–745, y 693–712 w pikselach 1708×960; jasność spada z ok. 246 do 204, a obok blat ma równe ok. 232). Linia jest miękka, a reszta obrazu ma ostre kontury anime, więc wyraźnie widać, że to ślad łatki. Smugę widać w skali 1:1.
**Co poprawić:** lokalnie, bez płatnej generacji: zamalować ten pas gradientem blatu z pikseli tuż nad nim (y ok. 680–690) i zapisać jako `T10-04_start_v3.jpg`. Poza tym pasem piksele mają zostać identyczne. `_v2` przenieść przez git mv do `odrzucone/`. Przebudować planszę FINAL.

## Uwagi (nieblokujące, do wiadomości właściciela)

- **U1:** karta UJ6-01 (za BEAT, rząd 4) wymienia „kamerę telewizyjną w tle”. W T10-01 jej nie ma. Scenariusz (rząd 1) jej nie wymaga. Logo kanału celowo pominięto (RZ-10, Q-05 otwarte). Decyzja należy do właściciela.
- **U2:** w T10-02 panele boczne to podświetlone, rozmyte ekrany, a w T10-01 i T10-04 te same miejsca są ciemne. Między ujęciami jest cięcie, różnica jest drobna.
- Pasek WHO i podpisy dochodzą w montażu (karta 3.5). Ich brak w obrazie nie jest błędem.

---

## Runda 2 (commit fad378d, ocena 2026-12-07)

Raportu Operatora, meta.json ani skryptów nie czytałem. Dowody to obrazy i moje własne pomiary.

### STATUS: PASS-WITH-NOTES

| Punkt | Wynik |
|---|---|
| Smuga z v2 (x 600–745, y 693–712) | **Usunięta.** Profil jasności w poprzek pasa (kolumny x 620/670/720/740, y 680–720) jest równy, 240–248. Dawny spadek do ok. 204 zniknął. Ciemne pojedyncze piksele zostały tylko na ostrej krawędzi kartek (y ok. 705–718), tak jak w v1 i v2. Na wycinkach 1:1 i 3× smugi nie widać. |
| Nowy ślad po zamalowaniu | Brak. Nie ma płaskiej plamy, krawędzi maski ani zmiany odcienia blatu. Kartki i dłonie są nienaruszone. Na lewym końcu górnej krawędzi kartki zostaje drobny ogonek linii (ok. x 687, y 703). Wygląda jak krawędź kartki i nie przeszkadza. |
| Identyczność poza obszarem | Zmienione piksele względem v2 mieszczą się w prostokącie x 598–748, y 690–719 (2458 px). Poza nim obraz jest identyczny z v2 co do piksela. |
| v2 w `odrzucone/` | OK, git mv (R100). v3 to nowy plik pod nową nazwą. |
| T10-01..03 | Bez zmian: jeden commit 6de6e17, brak różnic do HEAD. |
| Plansza FINAL | v3 na pozycji 4, duże białe podpisy na czarnym pasku, OK. |

### Uwaga (proces)

Plik `T10_klatki_FINAL_do_akceptacji.jpg` zmienił treść pod tą samą nazwą (427424 → 429746 B). Poprzednia wersja jest zachowana jako `odrzucone/T10_klatki_FINAL_do_akceptacji_v1.jpg`, więc nic nie przepadło. Formalnie jest to jednak nadpisanie. Na przyszłość lepiej nadawać planszy nową nazwę `_vN`.
