# PLAN PRZEBUDOWY SCENY 8 v2 (ECHO-390), do weryfikacji właściciela

Status: v2 po EVAL_PLAN v1 (poprawki: kierunek kamer K1/K2, referencja słuchawki, pytanie o wstawanie), niezatwierdzone. 0 USD, nic nie generowano, spec i bramki bez zmian. Film bazowy: `montaz/E01_SCENA08_v8_lokalny_z_dzwiekiem.mp4` (78,04 s). Odczyt do sprostowania jednym zdaniem: „Vera” czytam jako Martę, „od L2” jako „od ok. 4. sekundy”.

## 1. Co się zmienia
- Wypada wstawka dyspozytorki (v8 3,71–7,67 s, S06-001) oraz cały marsz do pustego stanowiska i zawinięte w L biurko (v8 7,67–43,58 s).
- Obowiązuje układ z klatek 0–3 s: pięć równoległych rzędów biurek przodem do telebimu, Marta w rzędzie 4, miejsce S2. Rzut: `pokoje/POKOJ_SALA_sc8_v2.md` (.svg, .png).
- Po planie ogólnym dzwoni aparat na biurku Marty, ona odbiera, nigdzie nie idzie.
- Zostają: 0–3,71 s, 43,58–59,92 s (rozmowa), 69,71–78,04 s. Nowe: dzwonek i rozmowa (N1–N5), zakończenie (N6–N7).
- Nowy film trwa ok. 66,2 s (było 78,04 s).

## 2. Tabela ujęć w kolejności filmu (czasy w NOWYM filmie)

| id | czas | co widać | kwestia (nagranie) | status | pierwsza klatka (reguła kontynuacji) | klip / klatki |
|---|---|---|---|---|---|---|
| UJ9-01 | 0–3,71 | plan ogólny K0, Marta w rzędzie 4, Tomek przy mapie | brak | ZOSTAJE (0–3 s; ogon do 3,71 s to ten sam klip) | nie dotyczy | 0 |
| N1 | 3,71–8,21 | K0: dzwoni aparat na biurku Marty, ściąga słuchawki nauszne, unosi słuchawkę | brak; dzwonek (nowy efekt) | NOWE | ostatnia klatka UJ9-01 (klip kl. 95, film 3,667 s), SHA `c943eb473a0c8dbc8736f8999caa0122f3762c2dd660960a56428cca29994958` | 5 s, 0,34 |
| N2 | 8,21–13,21 | K1 (kamera od zachodu, na wschód): plan średni, Marta w profilu w lewo, słuchawka przy uchu, okna ZA nią | S06-002 „Kowalska, słucham.” usta 9,70–10,93 (było 17,62–18,88) | NOWE | zmiana widoku (K0 na północ → K1 na wschód, spójnie z 70–78 s): klatka G2 | 5 s, 0,34 + G2 |
| N3 | 13,21–19,21 | K2 (na wschód): zbliżenie twarzy, tło okna, rozmyte | S06-003 „Kiedy?” ok. 14,7–15,2 (było 27,76–28,20) | NOWE | zmiana widoku: G3 | 6 s, 0,41 + G3 |
| N4 | 19,21–25,21 | K1 (na wschód): odkłada słuchawkę na widełki | S06-004 „Rozumiem. Przekażę dalej.” ok. 20,7–22,7 (było 33,45–35,45) | NOWE | zmiana widoku: G4 | 6 s, 0,41 + G4 |
| N5 | 25,21–31,71 | K0 szeroki: Marta wstaje przy swoim krześle (wymóg zostających kadrów, pyt. 4), Tomek idzie przejściem środkowym, staje ok. 1 m z lewej | brak | NOWE | zmiana widoku: G5 (+ koniec G5k, tryb klatek) | 7 s, 0,47 + 2 klatki |
| UJ9-09…UJ9-11/12 | 31,71–48,04 | zbliżenia Tomek/Marta, Marta stoi | S06-005 „Co?”, S06-006 Marta, S06-007 Tomek; „Tak.” z S06-008 zaczyna się 0,6 s przed końcem bloku | ZOSTAJE (v8 43,58–59,92) | nie dotyczy | 0 |
| N6 | 48,04–51,83 | K3 średni szeroki, Marta stoi | S06-008 „Tak. Pewnie zakłócenia.”, przesunięte o +1,0 s (usta ok. 48,5–48,9 i 49,4–50,4) | NOWE | zmiana widoku (Tomek→Marta): G6; wzorzec tła = ostatnia klatka 59 s (klip UJ9-11-12 kl. 124, SHA `588b95f38fafcf9a9ed07224d21c82343e6c42a3734e02f708f00f8b02caf0c6`) | 4 s, 0,27 + G6 |
| N7 | 51,83–57,83 | K3: odwraca się, siada, dłonie na klawiaturze, cisza | brak; skrzyp krzesła w 54,8–55,8 | NOWE | ostatnia klatka N6 (SHA po klipie) | 6 s, 0,41 |
| UJ9-15, 16, 17 | 57,83–66,17 | zbliżenia Marty, insert szafy | brak | ZOSTAJE (v8 69,71–78,04) | nie dotyczy | 0 |

Kolumna „klip / klatki” = sekundy generacji i koszt jednej rundy klipu w USD (Flash 480p, 0,0675 USD/s).

## 3. Dialog i dźwięk
- Kwestie w v8 4–43 s: S06-001 dyspozytorka (wypada), S06-002, S06-003, S06-004 Marty. W 60–69 s: tylko S06-008.
- Bez wstawki dialog jest kompletny: kolejne kwestie nigdzie nie odwołują się do „pilnego na wewnętrznym”, a rozmowa Marty z rozmówcą jest jednostronna i zaczyna się od dzwonka. Wypada tylko informacja z S06-001 (zastępuje ją dzwonek).
- Lokalnie, 0 USD: przesunięcia ścieżki mowy (S06-002…007 o ok. −8 do −13 s, S06-008 o −10,9 s), efekty odbioru i odłożenia słuchawki, nowy dzwonek (w repozytorium go nie ma), muzyka przesunięta z S06-001 na początek N1.

## 4. Tła w zostających ujęciach
- 43,6–59,9 s: tło rozmyte, rzędy równoległe z telefonami na ciągłym blacie, brak L. Zgodne. Marta w tych ujęciach STOI, więc N5 musi kończyć się jej stojącą, Tomek z lewej.
- 69,7–78 s: kamera patrzy na wschód (okna za Martą, profil w lewo); tło rozmyte, aparat w rogu, brak L. Zgodne. Marta bez słuchawek nausznych, więc w N1 je zdejmuje (na klatce 3,67 s je ma).
- Klatka 43,4 s (v8) jest zawinięta w L, ale należy do wycinanego fragmentu.

## 5. Koszt (kwoty do zgody właściciela, nic nie wywołano)
- Referencja słuchawki: główna R8 (`S6-stanowisko_ref_v6`, aparat biurkowy); `UJ7-05_start_v4` (komórka) tylko do twarzy i kurtki, prompt zakazuje komórki.
- Klipy: 39 s = 2,63 USD za rundę; 2 rundy 5,27; 3 rundy 7,90.
- Klatki: 7 obrazów (G2–G6, G5k, R-ST) po ok. 0,05, do 3 rund = 1,05; ściana W4 (B2) +0,15.
- Łącznie limit ok. 9,1 USD, typowo ok. 4,5 USD.
- Wariant 0 USD dla N6: skrócony stary UJ9-13 do ok. 62 s (tło zgodne, ryzyko: operator przy sąsiednim biurku).

## 6. Pytania do właściciela
1. Który aparat jest telefonem Marty: stojący na jej biurku po lewej od klawiatury (klatka 3,67 s, x 458–492, y 342–355) czy ten przy prawej parze monitorów? Plan przyjmuje pierwszy.
2. Przyciąć UJ9-01 do 3,0 s czy zostawić do 3,71 s?
3. Zgoda na S06-008 przesunięte o +1,0 s?
4. „Nigdzie nie idzie” = Marta po rozmowie wstaje, ale zostaje przy swoim krześle (bo w zostających kadrach 44–59 s stoi)? Alternatywa: Tomek podchodzi do siedzącej Marty, wymaga nowych zbliżeń.
