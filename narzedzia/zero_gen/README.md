# zero_gen: sterowanie Seedance 2.5 i ElevenLabs z linii polecen

Skrypt (Python 3.10+, wylacznie biblioteka standardowa, zero instalacji) wywoluje:

* **Seedance 2.5** przez REST BytePlus ModelArk (zadanie asynchroniczne: utworzenie,
  odpytywanie, pobranie wideo i ostatniej klatki),
* **ElevenLabs** tekst na mowe (kwestie audio, domyslnie MP3).

Dziala identycznie na komputerze wlasciciela i w sesji chmurowej (w chmurze proxy
podmienia wartosci kluczy; skrypt wysyla wartosc zmiennej bez zmian).

Zakres: ZERO-INTEG-001. Poza zakresem: E03, Planify, generowanie klipow produkcyjnych,
ranking narzedzi. **Domyslnie DRY-RUN: bez sieci, bez zapisu plikow, bez kosztu.**

Instrukcja dla wlasciciela krok po kroku (konta, klucze, pierwszy klip):
`docs/produkcja/integracja/RUNBOOK_wlasciciel.md`. Schemat specyfikacji: `spec_schema.md`.

## Pliki

| Plik | Rola |
|---|---|
| `zero_gen.py` | Wejscie (CLI), polecenia, log JSONL, metadane, montaz ffmpeg |
| `seedance_client.py` | REST ModelArk, budowa zapytan, warstwa HTTP, ponowienia |
| `elevenlabs_client.py` | REST ElevenLabs, pomiar dlugosci audio (MP3/WAV bez bibliotek) |
| `budget_guard.py` | Ceny, kosztorys, straznik limitu `--budget-usd` |
| `spec_schema.md` | Opis pliku specyfikacji |
| `tests/test_mock.py` | Testy na lokalnym serwerze HTTP udajacym oba API |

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

## Konfiguracja

Plik JSON (opcja `--config` albo `$ZERO_GEN_CONFIG`; brak pliku = wartosci domyslne).
Plik odrzuca pola wygladajace na sekrety. Pola: `ark_base_url`, `elevenlabs_base_url`,
`seedance_model`, `elevenlabs_model`, `poll_interval_s` (10), `timeout_s` (3600),
`http_timeout_s` (60), `max_retries` (4), `backoff_base_s` (1), `default_resolution`
(720p), `default_ratio` (16:9), `price_override` (np. `{"usd_per_mtok": 10.7}`),
`char_limits` (np. `{"eleven_v4": 100000}`).

Zmienne srodowiskowe: `ARK_API_KEY`, `ELEVENLABS_API_KEY` (klucze), `ARK_BASE_URL`,
`ELEVENLABS_BASE_URL`, `ZERO_GEN_SEEDANCE_MODEL`, `ZERO_GEN_ELEVENLABS_MODEL`,
`ZERO_GEN_CONFIG`, `ZERO_GEN_OUT`.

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
| Cennik wideo (USD za 1 mln tokenow) | https://docs.byteplus.com/en/docs/modelark/model-pricing |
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

Z katalogu `narzedzia/zero_gen`:

```
cd narzedzia/zero_gen && python3 -I -m unittest discover -s tests -v
```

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
* Prawdziwe twarze w referencjach: Seedance 2.5 ich bezposrednio nie przyjmuje (zrodlo:
  ZERO-RESEARCH-003); skrypt tego nie wykrywa.
* Callback (`callback_url`) i endpoint listy zadan nie sa uzywane (tylko polling).
* ffmpeg jest opcjonalny (tylko `zloz`); ffprobe tylko dla formatow audio innych niz
  MP3/WAV.
