# zero_gen: sterowanie Seedance 2.5, Seedream 5.5 i ElevenLabs z linii polecen

Skrypt (Python 3.10+, wylacznie biblioteka standardowa, zero instalacji) wywoluje:

* **Seedance 2.5** przez REST BytePlus ModelArk (zadanie asynchroniczne: utworzenie,
  odpytywanie, pobranie wideo i ostatniej klatki),
* **ElevenLabs** tekst na mowe (kwestie audio, domyslnie MP3),
* **Seedream 5.5** (obrazy referencyjne postaci i miejsc, polecenia `obraz` i `podglad`,
  ZERO-INTEG-002; opis w sekcji "Obrazy referencyjne" nizej).

Dziala identycznie na komputerze wlasciciela i w sesji chmurowej (w chmurze proxy
podmienia wartosci kluczy; skrypt wysyla wartosc zmiennej bez zmian).

Zakres: ZERO-INTEG-001 (Seedance, ElevenLabs) i ZERO-INTEG-002 (obrazy). Poza zakresem: E03, Planify, generowanie klipow produkcyjnych,
ranking narzedzi. **Domyslnie DRY-RUN: bez sieci, bez zapisu plikow, bez kosztu.**

Instrukcja dla wlasciciela krok po kroku (konta, klucze, pierwszy klip):
`docs/produkcja/integracja/RUNBOOK_wlasciciel.md`. Schemat specyfikacji: `spec_schema.md`.

## Pliki

| Plik | Rola |
|---|---|
| `zero_gen.py` | Wejscie (CLI), polecenia, log JSONL, metadane, montaz ffmpeg |
| `seedance_client.py` | REST ModelArk, budowa zapytan, warstwa HTTP, ponowienia |
| `seedream_client.py` | REST ModelArk dla obrazow (Seedream 5.5): zapytanie, odpowiedz `b64_json`, kontrola JPEG, komunikaty bledow po polsku |
| `elevenlabs_client.py` | REST ElevenLabs, pomiar dlugosci audio (MP3/WAV bez bibliotek) |
| `budget_guard.py` | Ceny, kosztorys, straznik limitu `--budget-usd` |
| `spec_schema.md` | Opis pliku specyfikacji |
| `tests/test_mock.py` | Testy na lokalnym serwerze HTTP udajacym oba API (Seedance, ElevenLabs) |
| `tests/test_obraz.py` | Testy `obraz` i `podglad` na lokalnym serwerze udajacym `/images/generations` |

## Polecenia

```
python3 zero_gen.py <polecenie> spec.json [opcje]
```

| Polecenie | Dzialanie | Siec |
|---|---|---|
| `kosztorys` | Szacunek kosztu calej specyfikacji (draft i final) | nigdy |
| `tts` | Kwestie ElevenLabs do `<out>/tts/` | tylko z `--execute` |
| `klip` | Seedance: zadanie, polling, pobranie `.mp4` i ostatniej klatki | tylko z `--execute` |
| `status` | Stan zadania (`--id` z metadanych albo `--task-id`) | tylko z `--execute` |
| `pobierz` | Pobranie wyniku zakonczonego zadania (adres wazny 24 h) | tylko z `--execute` |
| `anuluj` | Anulowanie zadania w kolejce (`queued`); `--usun-rekord` usuwa rekord | tylko z `--execute` |
| `modele` | Pokazuje modele z konfiguracji; z `--execute` pyta API o liste | tylko z `--execute` |
| `zloz` | Montaz lokalny ffmpeg (klipy plus kwestie), opcjonalny | nigdy |
| `obraz` | Seedream 5.5: obrazy referencyjne z listy zadan (graf `reference_ids`); **inna skladnia**, patrz nizej | tylko z `--execute` |
| `podglad` | ffmpeg: zmniejszone JPEG i plansze zbiorcze do akceptacji (lokalnie) | nigdy |

Polecenia `obraz` i `podglad` maja wlasne opcje (`--spec`, `--out-root`, `--only`, ...) i nie
uzywaja `--out`/`--id`; patrz sekcja "Obrazy referencyjne". Pozostale polecenia dzialaja bez zmian.

Wspolne opcje: `--out KAT` (domyslnie `$ZERO_GEN_OUT` albo `./zero_gen_out`; katalog
wewnatrz repozytorium git jest odrzucany, chyba ze `--allow-in-repo`), `--config PLIK`,
`--id ID[,ID]` (powtarzalne), `--all`, `--execute`, `--budget-usd N`, `--force`.
Opcje `klip`: `--jakosc draft|final` (draft = 480p, tanio; final = 720p lub wiecej),
`--styl REALISTYCZNY|ANIME`, `--bez-seed`, `--no-wait`, `--poll-interval S`, `--timeout S`.

### Zasady bezpieczenstwa i kosztu

1. **DRY-RUN domyslnie**: wypisuje zapytanie (wartosci kluczy zastapione `***`) i szacowany
   koszt; nie laczy sie z siecia i nic nie zapisuje.
2. **Realne wywolanie platne** (`tts`, `klip`) wymaga jednoczesnie `--execute` oraz
   `--budget-usd N` oraz `--id` albo `--all`. Przy `--execute` bez limitu skrypt konczy sie
   kodem 2 przed jakimkolwiek polaczeniem.
3. **Limit kosztu**: przed pierwszym wywolaniem suma szacunkow wszystkich wybranych pozycji
   jest porownywana z limitem (przekroczenie: kod 3, nic nie wysylane). Dodatkowo kazda
   pozycja jest sprawdzana tuz przed wyslaniem, a po wyniku ksiegowany jest koszt faktyczny
   (`completion_tokens` x stawka); nieudane zadanie zwraca rezerwacje szacunku. **Kontrola
   po wyniku**: gdy koszt faktyczny podniesie sume sesji ponad limit (dostawca rozlicza wg
   zuzycia, a nie wg szacunku), skrypt wypisuje `[UWAGA] ... PRZEKRACZA limit`, zapisuje
   zdarzenie `budzet_przekroczony_po_wyniku` w logu, zachowuje wynik, nie rozpoczyna kolejnych
   pozycji i konczy sie kodem 3 (wydanych pieniedzy nie da sie cofnac, ale automat dostaje
   sygnal). Pozycja z
   nieznana cena (NIEPOTWIERDZONE) jest blokowana, dopoki konfiguracja nie poda
   `price_override`.
4. **Klucze tylko ze zmiennych srodowiskowych** `ARK_API_KEY` i `ELEVENLABS_API_KEY`;
   nigdy z plikow, nigdy do logow, metadanych ani wydruku (wszystkie wyjscia przechodza
   przez maskowanie). Do adresow pobierania (`video_url`) klucz nie jest wysylany, a
   zapytania z kluczem nie podazaja za przekierowaniami.
5. **Adresy bazowe** nadpisywalne `ARK_BASE_URL` i `ELEVENLABS_BASE_URL`; dozwolony jest
   tylko `https` (wyjatek: adres petli zwrotnej 127.0.0.1/localhost, uzywany w testach).
6. **Polecenia tylko do odczytu** (`status`, `pobierz`, `anuluj`, `modele`) wymagaja
   `--execute`, ale nie `--budget-usd` (nie tworza kosztu). To moja interpretacja zapisu
   "realne wywolanie wymaga `--execute` i `--budget-usd`": jesli ma byc inaczej, zmiana to
   jedna linia w `safety_gate` (zob. "Decyzje do potwierdzenia").
7. **Ponowienia**: 429 i 5xx z wykladniczym opoznieniem (zgodnie z `Retry-After`), do 4
   ponowien. **Platny POST nie jest ponawiany po niejednoznacznym bledzie sieci** (zerwane
   polaczenie po wyslaniu): zadanie mogloby juz istniec. Skrypt zapisuje stan "nieznany",
   blokuje kolejne uruchomienie tej pozycji (BLOKADA) i prosi o sprawdzenie konsoli
   BytePlus; `--force` zdejmuje blokade swiadomie.
8. **Idempotencja**: ten sam `spec_hash` (wszystko, co wplywa na wynik) = `POMINIETO`. Przerwane
   czekanie (`--timeout`, `--no-wait`, Ctrl+C) nie tworzy drugiego zadania: kolejne
   uruchomienie wznawia odpytywanie istniejacego (`wznawiam`). To samo dotyczy zadania, ktore
   zakonczylo sie `succeeded` (oplacone), ale pobranie wideo sie nie udalo (np. HTTP 5xx po
   ponowieniach): ponowienie tego samego polecenia **pobiera wynik tego zadania** (`POBRANIE`),
   nie tworzy nowego platnego; nowe zadanie powstaje tylko z `--force`.
9. **Adres wyniku wazny 24 h**: po tym czasie (liczone z odpowiedzi API) albo przy HTTP
   403/404 pobierania skrypt konczy kodem 4 i podaje, ze wynik wygasl (trzeba wygenerowac
   ponownie, co kosztuje).

### Kody wyjscia

`0` OK, `1` blad (uzycie, specyfikacja z zlym polem lub typem, API; zly typ pola daje komunikat
`BLAD`, nie traceback; `ZERO_GEN_DEBUG=1` dodaje szczegoly techniczne), `2` odmowa bezpieczenstwa (brak `--budget-usd`,
brak klucza, zly adres bazowy, katalog w repozytorium), `3` przekroczony limit kosztu lub
nieznana cena albo koszt faktyczny po wyniku ponad limitem, `4` wynik wygasl (24 h), `5` zadanie zakonczone bledem (`failed`), `6` limit
czasu oczekiwania.

### Wyniki, log i metadane

```
<out>/tts/<id>.mp3 (+ <id>.meta.json)
<out>/klip/<id>/<id>.mp4, <id>_last.jpg, <id>.meta.json
<out>/montaz/<id>.mp4 (+ .meta.json; wlasna nazwa: compose[].output_file = sama nazwa .mp4)
<out>/zero_gen.log.jsonl      jedno zdarzenie na linie: czas, polecenie, id, parametry
                              (bez kluczy), koszt szacowany i faktyczny
```

Metadane zawieraja m.in. `task_id`, model, parametry, `spec_hash`, seed, status, tokeny,
`estimated_usd`, `actual_usd`. Nazwy plikow wynikowych pochodza z `id` w specyfikacji; `output_file` (kwestie i montaz) to sama nazwa pliku, bez katalogow:
zapis zawsze zostaje w `--out`.

## Obrazy referencyjne: `obraz` i `podglad` (ZERO-INTEG-002)

Polecenie `obraz` generuje obrazy referencyjne (postacie, miejsca) w **Seedream 5.5**
(BytePlus ModelArk, model `dola-seedream-5-5-261028`) z listy zadan JSON, np.
`docs/produkcja/referencje/R01_postacie_E01_anime_spec.json` i
`R02_miejsca_E01_sc1-10_anime_spec.json`. Polecenie `podglad` robi z gotowych obrazow
zmniejszone JPEG i plansze zbiorcze, zeby wlasciciel mogl obejrzec komplet w jednym obrazie.

### Krok po kroku

Z korzenia repozytorium (Python 3.10+; `ffmpeg` tylko dla `podglad`):

```
# 1. Test bez kosztu i bez sieci: lista zadan, kolejnosc, szacunek kosztu
python3 narzedzia/zero_gen/zero_gen.py obraz --spec docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json

# 2. Klucz tylko w zmiennej srodowiskowej (nigdy w pliku ani w czacie)
#    macOS/Linux: export ARK_API_KEY="..."      Windows PowerShell: $env:ARK_API_KEY = "..."

# 3. Proba na 2 obrazach (obraz glowny + jeden widok) z limitem kosztu 1 USD
python3 narzedzia/zero_gen/zero_gen.py obraz --spec docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json \
        --limit 2 --execute --budget-usd 1

# 4. Reszta serii (gotowe obrazy sa pomijane); limit calej serii ustala wlasciciel (propozycja 15 USD)
python3 narzedzia/zero_gen/zero_gen.py obraz --spec docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json \
        --execute --budget-usd 15

# 5. Podglady i plansze do akceptacji (lokalnie, bez kosztu)
python3 narzedzia/zero_gen/zero_gen.py podglad --spec docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json
```

Wyniki: `media/referencje/<podkatalog>/<id>.jpg`, obok `<id>.meta.json`; podglady w
`media/referencje/podglad/...`, plansze w `media/referencje/podglad/plansze/<osoba lub miejsce>.jpg`
(plus `.txt` z kolejnoscia kafelkow: od lewej do prawej, z gory na dol); log w
`media/referencje/zero_gen.log.jsonl`.

### Opcje `obraz`

| Opcja | Znaczenie |
|---|---|
| `--spec PLIK` | lista zadan: tablica JSON albo obiekt z polem `zadania` (opis pol: `spec_schema.md`, sekcja 7) |
| `--out-root KAT` | katalog wynikow; domyslnie `<repo>/media/referencje`. `out_path` ze specyfikacji laduje wzgledem niego (przedrostek `media/referencje/` jest zdejmowany) |
| `--only ID[,ID]` | tylko te zadania (powtarzalne); obraz referencyjny spoza `--only` musi juz istniec |
| `--limit N` | najwyzej N obrazow w tym przebiegu (kolejne uruchomienie kontynuuje) |
| `--model ID` | model (domyslnie `seedream_model` z konfiguracji = `dola-seedream-5-5-261028`) |
| `--execute` + `--budget-usd N` | realny przebieg (inaczej DRY-RUN); oba obowiazkowe razem |
| `--force` | wygeneruj ponownie mimo tego samego hasha (poprzedni wynik trafia do `.prev`) |
| `--czesciowo` | zamiast odmowy z gory (szacunek ponad limit) generuj kolejne zadania az do wyczerpania limitu |
| `--odblokuj ID[,ID]` | swiadome generowanie zadan z niepustym polem `blokada` (domyslnie pomijane razem z pochodnymi) |
| `--bez-opcjonalnych` | pomin zadania z `opcjonalne: true` (i ich pochodne) |
| `--allow-repo-out` | zezwol na `--out-root` w repozytorium git inny niz `media/referencje` |
| `--config PLIK`, `--all` | konfiguracja JSON; `--all` bez efektu (bez `--only` generowane sa wszystkie zadania) |

`podglad`: `--spec`, `--out-root`, `--only`, `--dry-run` (sam plan), `--force` (odtworz mimo
aktualnych); `--execute` jest przyjmowane, ale zbedne (operacja lokalna).

### Jak dziala graf referencji i kolejnosc

* Zadanie moze miec `reference_ids` (lista id wczesniejszych zadan). Skrypt sortuje zadania
  topologicznie (przy rownych szansach kolejnosc z pliku), wiec **obraz glowny powstaje
  przed pochodnymi**; obraz wejsciowy to **plik wyniku** zadania z `reference_ids`, zakodowany
  do `data:image/jpeg;base64,...`. Kilka referencji: tablica w kolejnosci `reference_ids`.
* Cykl, zdublowane `id`, brakujace `reference_id`, zdublowany `out_path`, zla sciezka albo
  wiecej referencji niz limit: **kod 2, komunikat po polsku, przed jakimkolwiek polaczeniem**.
* **Limit liczby obrazow wejsciowych: 10 na zadanie** dla Seedream 5.5 (dokumentacja
  https://docs.byteplus.com/en/docs/modelark/image-generation-api, odczyt 2026-12-05). Dla
  innego modelu (`--model`) limit jest NIEPOTWIERDZONY i przyjeto 10.

### Idempotencja i niewaznosc pochodnych

Hash zadania = SHA-256 z: model, prompt, `size`, format wyjsciowy i **hashe tresci plikow
referencji** (w kolejnosci `reference_ids`); zapisany w `<id>.meta.json` jako `spec_hash`.

* wynik istnieje, jest poprawnym JPEG i hash sie zgadza: **POMINIETO** (zero kosztu);
* zmiana promptu, `size` albo modelu: zadanie powstaje od nowa;
* zmiana pliku referencji (nowe generowanie albo reczna podmiana zaakceptowanego obrazu):
  **wszystkie zadania pochodne powstaja od nowa** (ich hash obejmuje hash pliku referencji);
  przy `--only` pochodne spoza listy sa zglaszane jako NIEAKTUALNE;
* plik istnieje, ale **bez** `.meta.json` (nie powstal w tym narzedziu): nie jest nadpisywany
  (ostrzezenie); `--force` nadpisuje, poprzedni plik trafia do `.prev`;
* `--force` zachowuje poprzedni wynik i metadane jako `<id>.jpg.prev` i `<id>.meta.json.prev`.

### Zasady bezpieczenstwa i kosztu dla `obraz`

1. **DRY-RUN domyslnie**: lista zadan w kolejnosci wykonania, rozmiary, liczba obrazow
   wejsciowych, status (do wygenerowania / pominiete), szacunek kosztu, zapytanie z kluczem
   `***`; zero polaczen i zero zapisu (klucz nie jest wtedy potrzebny).
2. **Realny przebieg**: `--execute` **i** `--budget-usd N` oraz `ARK_API_KEY` (kod 2 bez
   ktoregokolwiek, przed polaczeniem). Szacunek zadan do wygenerowania ponad limit: kod 3 i nic
   nie wyslano (`--czesciowo` zmienia to na generowanie do wyczerpania limitu). Dodatkowo
   straznik sprawdza limit **przed kazdym zadaniem** (`BudgetGuard.before_item`) i zatrzymuje
   przebieg kodem 3.
3. **Koszt**: ceny jednostkowe obrazow sa **NIEPOTWIERDZONE** (zalozenie ECHO-075: 0,02-0,035
   USD za obraz wyjsciowy + 0,008 USD za kazdy obraz wejsciowy; stale w `budget_guard.py`,
   nadpisywalne `price_override.seedream` w konfiguracji). Limit liczy wartosc **gorna**;
   z dokumentacji potwierdzony jest tylko wzor rozliczenia i to, ze obrazy niewygenerowane
   (np. odrzucone przez moderacje) nie sa rozliczane. Orientacyjnie (wg tego zalozenia):
   R01 ok. 3,18-4,98 USD (120 z 124 zadan; 4 zablokowane), R02 ok. 1,64-2,57 USD (62 zadania).
4. **Klucz tylko z ENV** (`ARK_API_KEY`), nigdy w wyjsciu, logu ani metadanych; adresy URL z
   odpowiedzi **nigdy nie sa pobierane** (host bywa blokowany przez proxy), tylko `b64_json`.
5. **Sciezki**: `id` i kazdy segment `out_path` wg `SAFE_ID` (litery, cyfry, `.`, `_`, `-`);
   odrzucane sa sciezki bezwzgledne (tez `C:\`), `..`, `.`, puste segmenty, ukosnik odwrotny,
   rozszerzenie inne niz `.jpg`, katalog `podglad/` (zarezerwowany) i nazwy rozniace sie
   tylko wielkoscia liter. `--out-root` bez `..`. Kazdy zapis (wynik, `.part`, `.prev`, metadane,
   log) przechodzi obrone realpath (`ensure_inside`/`inside_out`): dowiazanie symboliczne
   wskazujace poza `--out-root`, rowniez podstawione w trakcie pracy, konczy sie kodem 2.
6. **Dlaczego `media/referencje` w repozytorium jest dozwolone tylko jawnie**: pozostale
   polecenia (`tts`, `klip`, `zloz`) odrzucaja katalog wynikow w repozytorium git, bo wideo i
   audio sa duze i nie maja trafiac do historii. Obrazy referencyjne sa wynikiem, ktory
   wlasciciel akceptuje i ktory ma byc w repozytorium (ECHO-075), wiec `obraz` dopuszcza
   dokladnie jeden katalog repozytorium (stala `media/referencje`, razem z podkatalogami).
   Kazdy inny katalog w repozytorium wymaga flagi `--allow-repo-out` (kod 2 bez niej). Plik
   `zero_gen.log.jsonl` trafia do `--out-root`.
7. **Kontrola wyniku**: zapis `<id>.jpg` tylko po kontroli magic bytes JPEG (`FF D8 FF`) i
   niezerowego rozmiaru; PNG, pusta odpowiedz albo uszkodzony base64 nie sa zapisywane
   (zadanie oznaczone jako blad, mogl byc rozliczone: ponow tylko to id z `--force`). Zapis przez
   `.part` i zmiane nazwy, po zapisie ponowna kontrola.
8. **Bledy API po polsku**: 401 (`AuthenticationError`, przerywa przebieg), `ModelNotOpen`
   (HTTP 404, model nieaktywowany w koncie, przerywa), konto zalegle / limit (przerywa), 403
   (przerywa), filtr tresci `*SensitiveContentDetected` (zadanie pominiete, nierozliczane,
   przebieg trwa; pochodne tego zadania sa pomijane), 429 i 5xx (do 4 ponowien z
   wykladniczym opoznieniem i `Retry-After`), blad sieci po wyslaniu (bez ponowienia: stan
   nieznany, mogl byc rozliczony). Trzy bledy zadan z rzedu przerywaja przebieg.
9. **Log JSONL** (`obraz_przebieg_start`, `obraz_start`, `obraz_gotowe`, `obraz_blad`,
   `obraz_pominiety`, `ponowienie`, `budzet_przerwano`, `obraz_przebieg_koniec`): parametry
   bez kluczy, obrazy wejsciowe skrocone do znacznika.

### Zapytanie API i odstepstwo od `gen.py`

Cialo zgodne ze wzorem `media/test_styl_anime/gen.py` i dokumentacja: `model`, `prompt`,
`size`, `response_format: "b64_json"`, `watermark: false`, `image` (jeden obraz = tekst
`data:image/jpeg;base64,...`, kilka = tablica) oraz **`output_format: "jpeg"`**. To ostatnie
pole jest odstepstwem od `gen.py`: dokumentacja podaje, ze dla Dola-Seedream-5.5 domyslny
format to **png** (https://docs.byteplus.com/en/docs/modelark/image-generation-api, odczyt
2026-12-05). Potwierdza to stan repozytorium: pliki `media/test_styl_anime/*.jpg` powstale ze
`gen.py` zaczynaja sie od sygnatury PNG (`89 50 4E 47`), mimo rozszerzenia `.jpg`. Skrypt
wysyla `output_format: "jpeg"` i odrzuca odpowiedz, ktora nie jest JPEG. Odpowiedz:
`data[0].b64_json`; `usage` (w tym `output_tokens`) trafia do `.meta.json` jako `usage` i
`usage_output_tokens`.

### NIEPOTWIERDZONE (obrazy)

* **Ceny** obrazow wyjsciowych i wejsciowych (patrz punkt 3).
* **Limit rozmiaru ciala zapytania** przy wielu obrazach wejsciowych (dokumentacja podaje tylko
  30 MB na pojedynczy obraz; skrypt to sprawdza). Przy 3 referencjach po ok. 5 MB ciezar
  zapytania to kilkanascie MB.
* **Proporcje rozmiaru**: dokumentacja podaje zakres lacznej liczby pikseli [1280x720,
  2880x2880]; skrypt tylko ostrzega, gdy rozmiar wychodzi poza ten zakres (`1728x2304` i
  `2560x1440` mieszcza sie).
* **Wplyw kolejnosci wielu referencji na wynik**: skrypt zachowuje kolejnosc `reference_ids`;
  jak model ja interpretuje, wykaze dopiero pierwszy test.
* **Zachowanie filtrow tresci** wobec wizerunkow dzieci (RESEARCH-004 niewykonany): zadania z
  polem `blokada` nie sa generowane bez `--odblokuj`.
* **Realne wywolania**: `obraz` nie byl uruchomiony na zywym API (temat zabrania kont, kluczy i
  realnego generowania); poprawnosc pokazano na lokalnym serwerze zgodnym z dokumentacja.

## Konfiguracja

Plik JSON (opcja `--config` albo `$ZERO_GEN_CONFIG`; brak pliku = wartosci domyslne).
Plik odrzuca pola wygladajace na sekrety. Pola: `ark_base_url`, `elevenlabs_base_url`,
`seedance_model`, `seedream_model` (domyslnie `dola-seedream-5-5-261028`), `elevenlabs_model`, `poll_interval_s` (10), `timeout_s` (3600),
`http_timeout_s` (60), `max_retries` (4), `backoff_base_s` (1), `default_resolution`
(720p), `default_ratio` (16:9), `price_override` (np. `{"seedance": {"usd_per_mtok": 10.7}}` albo
`{"seedream": {"usd_per_output_image_max": 0.05, "usd_per_input_image": 0.01}}`),
`char_limits` (np. `{"eleven_v4": 100000}`).

Zmienne srodowiskowe: `ARK_API_KEY`, `ELEVENLABS_API_KEY` (klucze), `ARK_BASE_URL`,
`ELEVENLABS_BASE_URL`, `ZERO_GEN_SEEDANCE_MODEL`, `ZERO_GEN_SEEDREAM_MODEL`,
`ZERO_GEN_ELEVENLABS_MODEL`, `ZERO_GEN_CONFIG`, `ZERO_GEN_OUT`, `ZERO_GEN_REPO_ROOT`
(tylko testy: wskazuje korzen repozytorium dla domyslnego `--out-root` polecenia `obraz`).

**Identyfikator modelu Seedance nie jest zaszyty na stale**: pochodzi z konfiguracji
(domyslnie `dreamina-seedance-2-5-260628`, ZERO-RESEARCH-003, odczyt 2026-11-27).
Polecenie `modele` pokazuje obowiazujacy identyfikator; z `--execute` odpytuje takze
`GET /models` (best effort, dokumentacja BytePlus nie opisuje takiego endpointu dla klucza
API, wiec wynik jest NIEPOTWIERDZONY). Jesli identyfikator sie zmieni, popraw
`ZERO_GEN_SEEDANCE_MODEL`. Seedance 2.5 wymaga aktywacji modelu w koncie BytePlus
(zob. runbook).

## Zrodla parametrow i cen (odczyt 2026-12-05)

Zadne dane nie pochodza z pamieci. Dokumentacje odczytano z poziomu sesji (siec tylko do
odczytu: elevenlabs.io, api.elevenlabs.io, docs.byteplus.com).

| Co | Zrodlo |
|---|---|
| Endpoint, content z rolami, resolution, ratio, duration, generate_audio, return_last_frame, seed, tryby, wymiary | https://docs.byteplus.com/en/docs/modelark/create-video-generation-task-api |
| Pobranie zadania, statusy, `video_url` 24 h, `usage.completion_tokens` | https://docs.byteplus.com/en/docs/modelark/get-video-generation-task-api |
| Anulowanie i usuwanie zadania | https://docs.byteplus.com/en/docs/modelark/cancel-or-delete-video-generation-tasks-api |
| Seedance 2.5: tryby klatek (ratio adaptive), limity referencji | https://docs.byteplus.com/en/docs/modelark/seedance-2-5 |
| Modele, formaty, czas klipu | https://docs.byteplus.com/en/docs/modelark/model-list |
| Cennik wideo (USD za 1 mln tokenow); dla obrazow tylko wzor rozliczenia | https://docs.byteplus.com/en/docs/modelark/model-pricing |
| Obrazy: endpoint `images/generations`, `image` (data URL, do 10 referencji w Seedream 5.5), `output_format` (5.5: domyslnie png), `response_format`, `usage` | https://docs.byteplus.com/en/docs/modelark/image-generation-api |
| Seedream 5.5: rozmiary, referencje, limity | https://docs.byteplus.com/en/docs/modelark/seedream-5-5 |
| Kody bledow (`ModelNotOpen` 404, `AuthenticationError` 401, limity 429) | https://docs.byteplus.com/en/docs/modelark/error-codes |
| Aktywacja modelu, prog 30 USD | https://docs.byteplus.com/en/docs/modelark/seedance-model-activation-usage-and-refund |
| ElevenLabs tekst na mowe (endpoint, `xi-api-key`, `output_format`, `voice_settings`) | https://elevenlabs.io/docs/api-reference/text-to-speech/convert |
| Modele ElevenLabs | https://elevenlabs.io/docs/overview/models |
| Eleven v4 (ograniczenia ustawien, znaczniki audio) | https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4 |
| Lista modeli API | https://elevenlabs.io/docs/api-reference/models/list |
| Cennik API ElevenLabs (USD za 1000 znakow) | https://elevenlabs.io/pricing/api |

Zgodnosc z zatwierdzonym ZERO-RESEARCH-003 (`seedance.md`, sekcja 8(b)): endpoint,
model, role `first_frame`/`last_frame`/`reference_image`/`reference_audio`, `resolution`,
`ratio`, `duration`, `generate_audio`, `return_last_frame`, polling i pobranie w 24 h.
Odchylenia i niejasnosci wypisano nizej.

### Decyzja: model ElevenLabs `eleven_v4` (2026-12-05)

Wg strony modeli (https://elevenlabs.io/docs/overview/models, odczyt 2026-12-05)
najnowszym modelem wielojezycznym jest `eleven_v4` (90+ jezykow, w tym polski `pl`).
Starsze: `eleven_v3`, `eleven_multilingual_v2`, `eleven_flash_v2_5`. Dla `eleven_v4`
dokumentacja przewiduje tylko ustawienia `stability` i `similarity_boost`; `style` i
`speed` skrypt pomija z ostrzezeniem. Model mozna zmienic w konfiguracji lub w kwestii
(`model`). Dostepnosc `eleven_v4` na koncie wlasciciela i jakosc polskiego glosu
potwierdzi dopiero pierwszy test (`modele --execute`).

## NIEPOTWIERDZONE (jawna lista)

1. **`seed` w Seedance 2.5**: ZERO-RESEARCH-003 uznaje `seed` za obslugiwany, a zywa
   dokumentacja z 2026-12-05 wymienia go tylko dla 1.0-pro. Skrypt wysyla `seed`, gdy jest
   w specyfikacji, z ostrzezeniem; `--bez-seed` go pomija.
2. **Limit znakow `eleven_v4`**: strona modeli 100 000, FAQ cennika 10 000. Przyjeto 10 000
   (bezpieczniej); nadpisanie `char_limits`.
3. **Ceny**: wiersze cennika odczytane 2026-12-05; stawki platne moga sie zmienic.
   Modele spoza tabeli: Seedance bez szacunku (blokada `--execute` bez `price_override`),
   ElevenLabs po najwyzszej znanej stawce. Wejscie z wideo referencyjnym: minimalna liczba
   tokenow moze podniesc koszt ponad szacunek (oznaczone). Dlugosc `-1` (wybor modelu):
   szacunek przy 30 s.
4. **Lista modeli przez klucz API BytePlus**: brak udokumentowanego endpointu; `modele
   --execute` wywoluje `GET /models` na probe, wynik NIEPOTWIERDZONY.
5. **Pomiar kosztu faktycznego**: formula `completion_tokens` x stawka zgodna z cennikiem;
   rzeczywiste obciazenie konta potwierdzi pierwszy platny test (porownaj z konsola).
6. **`omni_reference_task_type`**: pole przekazywane bez interpretacji (z dokumentacji).
7. **Zachowanie z polskim tekstem i glosem**: poza zakresem skryptu; ocenia je test
   ludzki (RESEARCH-009).
8. **Realne wywolania**: skrypt NIE byl uruchomiony na zywym API (w tym temacie nie
   wolno bylo uzywac kont ani kluczy). Poprawnosc udowodniono testami na lokalnym serwerze
   zgodnym z odczytana dokumentacja, a nie z odpowiedziami prawdziwego API. Pierwszy test
   na zywo moze ujawnic roznice (np. kody bledow, pola odpowiedzi).

### "Po RESEARCH-009" (nie zaimplementowane z pamieci)

* **Lip Sync** (dopasowanie ust do audio): brak. Skrypt tylko dobiera czas klipu do dlugosci
  kwestii (`duration_s.from_lines`) i pozwala je zlozyc lokalnie (`zloz`).
* **Referencje audio** (`references.audio`, rola `reference_audio`): pole jest przekazywane
  wg dokumentacji, ale jego efekt i najlepsze praktyki beda opisane po RESEARCH-009.
* Brak rankingu narzedzi.

## Pytanie ABC otwarte (wymaga decyzji wlasciciela)

**Gdzie ma odbyc sie pierwszy test na zywym API?**

* **A.** Na komputerze wlasciciela (klucze w zmiennych srodowiskowych lokalnie; wyniki na
  jego dysku; Python 3.10+ do zainstalowania; pelna kontrola i brak przekazywania kluczy).
* **B.** W sesji chmurowej (klucze przez bezpieczny formularz poswiadczen; proxy podmienia
  wartosci; brak instalacji u wlasciciela; wyniki trzeba stamtad odebrac; wymaga zgody sieci
  do `ark.ap-southeast.bytepluses.com` i `api.elevenlabs.io`).
* **C.** Najpierw sam DRY-RUN i kosztorys u wlasciciela, a test platny pozniej w wybranym
  miejscu (zero kosztu, nie rozstrzyga niepotwierdzonych punktow).

Rekomendacja: **A** dla pierwszego platnego klipu (najprostsze rozliczenie i klucze poza
czatem), po dry-runie z punktu C. Skrypt dziala tak samo w obu miejscach.

## Decyzje do potwierdzenia

* Czy polecenia tylko do odczytu maja wymagac `--budget-usd` (obecnie: nie)?
* Czy `eleven_v4` ma zostac domyslnym modelem, czy wolisz `eleven_multilingual_v2`
  (starszy model, ustawienia `style` i `speed` dostepne)?

## Testy

Z katalogu `narzedzia/zero_gen` (komplet: `test_mock.py` dla INTEG-001 i `test_obraz.py` dla INTEG-002):

```
cd narzedzia/zero_gen && python3 -I -m unittest discover -s tests -v
```

`tests/test_obraz.py` (lokalny serwer `/images/generations` na 127.0.0.1, zero kluczy i sieci) pokrywa:
kolejnosc topologiczna, lancuch trzech poziomow, wiele referencji, cykl / brakujace
`reference_id` / zdublowane `id` i `out_path` (kod 2 bez polaczenia), DRY-RUN bez sieci, brak
`--budget-usd` i klucza, limit kosztu (z gory i przed kazdym zadaniem), ataki sciezkowe
(`..`, sciezki bezwzgledne, dowiazania symboliczne, rowniez podstawione w trakcie), katalog w
repozytorium (jawnie dozwolony tylko `media/referencje`), ksztalt zapytania, `usage` w
metadanych, idempotencje, `--force`, niewaznosc pochodnych, kontrole JPEG (PNG, pusty, zly
base64), bledy 401 / 429 / 5xx / `ModelNotOpen` / filtr tresci / zerwane polaczenie, log bez
sekretow, specyfikacje R01 i R02 (tylko odczyt), `podglad` na obrazach syntetycznych (ffmpeg).

Testy uruchamiaja lokalny serwer HTTP na 127.0.0.1 (oba API), bez realnych polaczen i bez
kluczy (w testach uzywane sa znaczniki testowe). Pokrycie: DRY-RUN bez sieci i bez
zapisu; `--execute` bez `--budget-usd`; przekroczenie limitu przed wywolaniem; brak
klucza; pelny klip (queued, running, succeeded) z pobraniem bez naglowka `Authorization`;
status `failed`; limit czasu i wznowienie; anulowanie (kolejka tak, `running` nie);
ponowienia 429 i 5xx z wykladniczym opoznieniem; brak ponawiania platnego POST po zerwaniu
polaczenia; wygasniecie 24 h (znacznik czasu i HTTP 403); idempotencja i `--force`;
lancuch klatek `@clip:`; dopasowanie czasu do audio; kosztorys wg przykladow z cennika;
pomiar MP3 (rowniez porownanie z `ffprobe`); montaz ffmpeg; brak sekretow w plikach i
wynikach; zle typy pol specyfikacji i proba wyjscia `output_file` poza `--out` (czytelny blad,
brak zapisu); zgodnosc opisu wyniku w runbooku z faktycznym wydrukiem. Testy zalezne od ffmpeg/ffprobe sa pomijane z komunikatem, gdy ich brak.

## Ograniczenia

* Brak dzielenia dlugich kwestii na klipy i brak podzialu scen: robi to uzytkownik w
  specyfikacji.
* Lokalne wideo jako referencja nie jest dozwolone (tylko URL lub `asset://`).
* Obrazy lokalne sa przesylane jako base64 (limity rozmiaru wg dokumentacji BytePlus).
* `obraz` generuje po jednym obrazie na zadanie (bez generowania sekwencyjnego, wyszukiwania w
  sieci ani streamingu: dla Seedream 5.5 nieobslugiwane wg dokumentacji z 2026-12-05); nie
  ocenia jakosci obrazow ani zgodnosci z opisem (akceptacja to praca wlasciciela na planszach).
* Prawdziwe twarze w referencjach: Seedance 2.5 ich bezposrednio nie przyjmuje (zrodlo:
  ZERO-RESEARCH-003); skrypt tego nie wykrywa.
* Callback (`callback_url`) i endpoint listy zadan nie sa uzywane (tylko polling).
* ffmpeg jest opcjonalny (`zloz` i `podglad`); ffprobe tylko dla formatow audio innych niz
  MP3/WAV.
