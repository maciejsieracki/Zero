# zero_gen: schemat pliku specyfikacji (version 1)

Jeden plik JSON (UTF-8) opisuje kwestie audio (`lines`), klipy wideo (`clips`) i montaz
lokalny (`compose`). Skrypt `zero_gen.py` czyta go przy kazdym poleceniu. Nieznane pole w
sekcjach `clips`, `lines`, `compose`, `defaults` oraz na najwyzszym poziomie jest BLEDEM
(literowka typu `seeed` nie moze po cichu zmienic kosztu). Pola zaczynajace sie od `_`
(np. `_uwagi`) sa ignorowane. Nazwy ID (`id`) wybiera uzytkownik; skrypt uzywa ich do nazw
plikow wynikowych, wiec warto stosowac ID z planow produkcyjnych (np. identyfikatory kwestii
i ujec). Przyklad ponizej uzywa wylacznie neutralnych identyfikatorow `TEST-*`.

Zrodla parametrow: BytePlus ModelArk (create/get/cancel task, model-list, pricing; odczyt
2026-12-05, adresy w `README.md`) oraz ElevenLabs (text-to-speech convert, models; odczyt
2026-12-05). Pole oznaczone [NP] ma zachowanie NIEPOTWIERDZONE (patrz `README.md`).

## 1. Najwyzszy poziom

| Pole | Typ | Opis |
|---|---|---|
| `version` | int | Wymagane `1` (domyslnie 1). |
| `project` | tekst | Dowolna etykieta, zapisywana w metadanych. |
| `defaults` | obiekt | Wartosci domyslne dla `clips` i `lines` (dowolne pole klipu lub kwestii, patrz nizej). Pole zapisane przy pozycji ma pierwszenstwo. |
| `lines` | lista | Kwestie ElevenLabs (polecenie `tts`). |
| `clips` | lista | Klipy Seedance (polecenie `klip`). |
| `compose` | lista | Montaz lokalny ffmpeg (polecenie `zloz`). |
| `comment` | tekst | Ignorowane. |

## 2. `lines[]` (ElevenLabs, polecenie `tts`)

| Pole | Wymagane | Opis |
|---|---|---|
| `id` | tak | Unikalne; ta sama regula znakow co `id` klipu (litery, cyfry, `.`, `_`, `-`; bez ukosnikow i spacji). Plik wynikowy: `<out>/tts/<id>.mp3` (rozszerzenie wg `output_format`). |
| `voice_id` | tak | Identyfikator glosu z konta ElevenLabs (poza zakresem: skrypt go nie wybiera). |
| `text` | tak | Tekst kwestii (niepusty). Limit znakow zalezy od modelu (np. 10000 dla `eleven_v4`, wartosc konserwatywna, zob. `README.md`; mozna nadpisac w konfiguracji `char_limits`). |
| `model` | nie | Domyslnie model z konfiguracji (`eleven_v4`). |
| `settings` | nie | `voice_settings`: `stability`, `similarity_boost`, `style`, `speed`, `use_speaker_boost`. Dla `eleven_v4` wysylane sa tylko `stability` i `similarity_boost`; pozostale sa pomijane z ostrzezeniem (dokumentacja v4). |
| `language_code` | nie | Np. `pl` (kod jezyka dla modelu). |
| `seed` | nie | Calkowita 0 do 4294967295 (powtarzalnosc best effort). |
| `previous_text`, `next_text` | nie | Kontekst dla ciaglosci intonacji. |
| `apply_text_normalization` | nie | `auto`, `on` lub `off`. |
| `output_format` | nie | Domyslnie `mp3_44100_128`. Pomiar dlugosci bez bibliotek dziala dla MP3 i WAV; inne formaty wymagaja `ffprobe`. |
| `output_file` | nie | Wlasna nazwa pliku, sama nazwa (litery, cyfry, `.`, `_`, `-`): bez ukosnikow, `..` i sciezek bezwzglednych. Plik zawsze trafia do `<out>/tts/`; inna wartosc to blad (kod 1) przed jakimkolwiek zapisem. |
| `scene`, `comment` | nie | Etykiety informacyjne. |

Koszt: znaki x stawka za 1000 znakow modelu (tabela w `budget_guard.py`, zrodlo i data tam
zapisane). Model spoza tabeli: stawka najwyzsza znana i oznaczenie NIEPOTWIERDZONE; z
`--execute` taka pozycja wymaga `price_override` w konfiguracji.

## 3. `clips[]` (Seedance, polecenie `klip`)

| Pole | Wymagane | Opis |
|---|---|---|
| `id` | tak | Unikalne; tylko litery, cyfry, `.`, `_`, `-` (pierwszy znak: litera lub cyfra; bez ukosnikow i spacji), bo tworzy nazwy plikow. Wyniki w `<out>/klip/<id>/`: `<id>.mp4`, `<id>_last.jpg`, `<id>.meta.json`. |
| `prompt_en` | tak | Tekst (po angielsku) albo obiekt wariantow stylu `{"REALISTYCZNY": "...", "ANIME": "..."}`. Wariant wybiera `--styl` albo pole `style` klipu. Obiekt bez wyboru stylu to blad. |
| `duration_s` | nie | Patrz 3.1. Brak pola = `-1` (auto: dlugosc wybiera model, 4-30 s); kosztorys i limit liczone wtedy na 30 s (konserwatywnie). Dla klipu 5 s wpisz `"duration_s": 5`. |
| `ratio` | nie | `16:9`, `9:16`, `4:3`, `3:4`, `1:1`, `21:9` lub `adaptive`. Domyslnie z konfiguracji (`16:9`). |
| `resolution` | nie | `480p`, `720p`, `1080p`, `4k` (wg modelu). Patrz 3.2. |
| `generate_audio` | nie | `true` (domyslnie) albo `false`. Wartosc jest wysylana jawnie. |
| `first_frame` | nie | Obraz pierwszej klatki: URL `https://`, `asset://ID`, plik lokalny (przesylany jako base64) albo `@clip:<id_klipu>` (ostatnia klatka wczesniej wygenerowanego klipu). |
| `last_frame` | nie | Ostatnia klatka; wymaga `first_frame`. |
| `references` | nie | Obiekt `{images:[], video:[], audio:[]}`; patrz 3.3. |
| `seed` | nie | Calkowita; patrz 3.4 (NIEPOTWIERDZONE dla serii 2.5). |
| `return_last_frame` | nie | Domyslnie `true` (potrzebne do lancuchowania klipow). |
| `watermark` | nie | Prawda lub falsz, wysylane jak podano. |
| `output_format` | nie | `mp4` lub `mov` (wg dokumentacji modelu). |
| `omni_reference_task_type` | nie | Przekazywane bez zmian, jesli podane (pole dokumentacji ModelArk). [NP] |
| `execution_expires_after` | nie | Czas oczekiwania zadania w kolejce, sekundy (z dokumentacji ModelArk). |
| `model` | nie | Nadpisuje model z konfiguracji dla tego klipu. |
| `style` | nie | `REALISTYCZNY` lub `ANIME`. |
| `scene`, `comment` | nie | Etykiety informacyjne. |

### 3.1 Czas klipu i dopasowanie do audio (`duration_s`)

* Liczba calkowita 4 do 30 (sekundy) dla serii 2.5 i 4 do 15 dla serii 2.0; poza zakresem
  modelu skrypt zglasza blad.
* Brak pola `duration_s` oznacza to samo co `-1` (skrypt wysyla `duration: -1`), a NIE 5 s.
* `-1`: dlugosc wybiera model. Do kosztorysu zakladane jest 30 s (konserwatywnie), a limit
  kosztu jest sprawdzany na tej wartosci.
* Obiekt `{"from_lines": ["ID1", "ID2"], "gap_s": 0.4, "pad_s": 0.5}`: dlugosc klipu
  liczona z dlugosci audio kwestii. Wzor: suma dlugosci kwestii + `gap_s` miedzy kolejnymi
  kwestiami + `pad_s` zapasu na koncu, zaokraglona w gore do pelnej sekundy. Domyslnie
  `gap_s` = 0.4 i `pad_s` = 0.5.
  * Wynik krotszy niz minimum modelu (4 s): klip ma 4 s (reszta bez mowy), z notatka.
  * Wynik dluzszy niz 30 s: BLAD z komunikatem (skrypt nie dzieli kwestii sam; podziel
    kwestie na kilka klipow).
  * Z `--execute` dlugosc audio musi byc POMIAREM prawdziwego pliku z `tts`
    (`<out>/tts/<id>.mp3`); bez pliku: blad "najpierw uruchom tts". W DRY-RUN i w
    `kosztorys` uzywane jest szacunek z liczby znakow, oznaczony `[WYLICZENIE]`.
  * MP3 jest mierzony bez bibliotek (suma ramek, uwzglednia znaczniki ID3), WAV przez
    modul `wave`; inne formaty przez `ffprobe` (gdy go brak, komunikat z instrukcja).
* Skrypt NIE implementuje synchronizacji ust (Lip Sync) ani wiazania mowy z klipem poza
  powyzszym doborem czasu: "po RESEARCH-009" (patrz `README.md`).

### 3.2 Jakosc: `--jakosc draft` i `--jakosc final`

* `draft` (domyslnie): zawsze 480p, najtaniej, do sprawdzania kadru i ruchu.
* `final`: rozdzielczosc ze specyfikacji, ale nie nizsza niz 720p (gdy specyfikacja podaje
  480p lub nic, uzywane jest 720p; gdy podaje 1080p lub 4k, to ona).
* Model, ktory nie obsluguje wybranej rozdzielczosci (np. `flash` nie ma 1080p), daje blad
  przed jakimkolwiek wywolaniem.
* Przy trybie klatek (`first_frame`/`last_frame`) w serii 2.5 `ratio` jest wymuszane na
  `adaptive` (dokumentacja), z notatka w wydruku.

### 3.3 Referencje (`references`) i tryby

Tryby sa wzajemnie wykluczajace sie (dokumentacja ModelArk):

1. tekst do wideo (bez obrazow),
2. pierwsza klatka (`first_frame`) albo pierwsza i ostatnia (`first_frame` + `last_frame`),
3. referencje (`references`).

Polaczenie trybow 2 i 3 to blad. `last_frame` bez `first_frame` to blad.

* `references.images`: lista URL, `asset://ID` lub plikow lokalnych (base64); rola
  `reference_image`.
* `references.video`: lista URL, `asset://ID` albo obiektow `{"url": "...", "duration_s": N}`;
  rola `reference_video`. Wideo lokalne NIE jest dozwolone (tylko URL lub `asset://`).
  Podanie `duration_s` poprawia kosztorys (wejscie wideo zmienia stawke i dolicza sekundy
  wejscia); bez niego szacunek jest oznaczony NIEPOTWIERDZONE.
* `references.audio`: lista URL, `asset://ID` lub plikow lokalnych; rola `reference_audio`.
  Dlugosc kazdego pliku musi miescic sie w 2-30 s (skrypt mierzy plik lokalny). [NP]:
  pole jest przekazywane zgodnie z dokumentacja, ale jego efekt (np. wiernosc glosu) i
  zachowanie przy mowie po polsku nie zostaly zweryfikowane w praktyce: "po RESEARCH-009".
* Limity liczby referencji wg modelu (tabela `SEEDANCE_REF_LIMITS`); przekroczenie to blad.
* Prawdziwe twarze: Seedance 2.5 nie przyjmuje obrazow ani wideo z prawdziwymi twarzami
  bezposrednio (zrodlo: ZERO-RESEARCH-003). Skrypt tego nie wykrywa; odpowiedzialnosc po
  stronie uzytkownika (obejscie: `asset://`).

### 3.4 `seed`

Dokumentacja ModelArk z 2026-12-05 wymienia `seed` jako obslugiwany tylko dla modelu 1.0-pro,
podczas gdy ZERO-RESEARCH-003 zapisuje go jako obslugiwany. Skrypt wysyla `seed`, gdy jest
w specyfikacji, ale zawsze wypisuje ostrzezenie (NIEPOTWIERDZONE). Flaga `--bez-seed`
pomija pole w zapytaniu. Gdyby API odrzucilo `seed` (HTTP 400), uzyj `--bez-seed`.

## 4. `compose[]` (montaz lokalny, polecenie `zloz`)

Wymaga `ffmpeg` i `ffprobe` w PATH (tylko dla `--execute`; DRY-RUN wypisuje plan). Nie uzywa
sieci ani kosztu API.

| Pole | Opis |
|---|---|
| `id` | Unikalne; wynik `<out>/montaz/<id>.mp4` oraz `<id>.meta.json`. |
| `clips` | Niepusta lista ID klipow w kolejnosci montazu (musza miec pobrane `.mp4`). |
| `lines` | Lista naloz: `{"line": "ID", "clip": "ID_KLIPU", "offset_s": 0.1, "volume": 1.0}` (czas liczony od poczatku klipu) albo `{"line": "ID", "start_s": 2.0}` (czas od poczatku montazu). |
| `clip_audio` | `mute` (domyslnie) albo `keep` (zachowaj dzwiek klipow; klip bez dzwieku dostaje cisze). |
| `size` | `"1280x720"`; domyslnie rozmiar pierwszego klipu. |
| `fps` | Domyslnie 24. |
| `output_file` | Opcjonalne. Sama nazwa pliku `.mp4` (litery, cyfry, `.`, `_`, `-`; bez ukosnikow, `..` i sciezek bezwzglednych). Plik zawsze trafia do `<out>/montaz/`; inna wartosc to blad (kod 1) przed jakimkolwiek zapisem. Domyslnie `<id>.mp4`. |
| `comment` | Opcjonalne, ignorowane. |

Typy pol montazu sa sprawdzane przy wczytaniu specyfikacji: `clips` to lista tekstow, `lines` to lista
obiektow z tekstowym `line`, `start_s`/`offset_s`/`volume` to liczby (`volume` >= 0), `fps` to liczba
calkowita 1-240, `size` ma postac `SZEROKOSCxWYSOKOSC`. Zly typ to komunikat `BLAD` i kod 1, nie traceback.

Brak pliku klipu lub kwestii: lista brakujacych wejsc i blad (kod 1). Wynik z tym samym
hashem wejsc jest pomijany.

## 5. Przyklad (neutralny, tylko do testow)

```json
{
  "version": 1,
  "project": "TEST",
  "defaults": {"ratio": "16:9", "resolution": "720p"},
  "lines": [
    {"id": "TEST-L1", "voice_id": "<ID_GLOSU_Z_ELEVENLABS>",
     "text": "Kwestia testowa numer jeden.",
     "settings": {"stability": 0.5, "similarity_boost": 0.75}, "language_code": "pl"}
  ],
  "clips": [
    {"id": "TEST-UJ1", "prompt_en": "Wide static shot of an empty street at dawn.",
     "duration_s": 5, "generate_audio": false},
    {"id": "TEST-UJ2", "prompt_en": {"REALISTYCZNY": "Empty corridor, realistic style.",
                                      "ANIME": "Empty corridor, anime style."},
     "duration_s": {"from_lines": ["TEST-L1"], "pad_s": 0.5}, "style": "REALISTYCZNY",
     "generate_audio": false}
  ],
  "compose": [
    {"id": "TEST-M1", "clips": ["TEST-UJ1", "TEST-UJ2"], "clip_audio": "mute",
     "lines": [{"line": "TEST-L1", "clip": "TEST-UJ2", "offset_s": 0.1}]}
  ]
}
```

## 6. Metadane i hash

Obok kazdego wyniku powstaje `*.meta.json`: id zadania (`task_id`) albo identyfikator zapytania dostawcy (`provider_request_id`, ElevenLabs), model,
parametry zapytania (bez kluczy), `spec_hash` (SHA-256 z parametrow wplywajacych na wynik),
seed (jesli byl), status, tokeny i koszt szacowany oraz faktyczny. Ten sam `spec_hash` =
pozycja jest pomijana (`POMINIETO`), chyba ze podano `--force`. Zmiana tekstu, modelu,
glosu, parametrow lub rozdzielczosci zmienia hash i wymusza ponowne wygenerowanie.
Poprzedni wynik przy `--force` jest zachowywany jako `*.prev`.
