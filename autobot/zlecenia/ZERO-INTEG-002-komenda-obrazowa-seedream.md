# ZERO-INTEG-002-komenda-obrazowa-seedream

WYZWALACZ:  ECHO-075/-077 (2026-12-05): komplet obrazow referencyjnych postaci i miejsc E01 (styl anime) ma byc generowany przez API; skrypt `narzedzia/zero_gen/` (INTEG-001, PASS) obsluguje dzis tylko Seedance i ElevenLabs.
GOAL:       Skrypt `narzedzia/zero_gen/` ma polecenie `obraz` (BytePlus ModelArk, Seedream 5.5, model `dola-seedream-5-5-261028`), ktore z listy zadan JSON (`R01_postacie_E01_anime_spec.json`, `R02_miejsca_E01_sc1-10_anime_spec.json`) generuje obrazy w kolejnosci grafu referencji (obraz glowny najpierw, pochodne z obrazem wejsciowym), z domyslnym DRY-RUN, limitem kosztu, idempotencja i podgladami do akceptacji; przetestowane na lokalnym serwerze.
KONIEC:     PRAWDA gdy scenariusze S-I8..S-I12 z `autobot/SCENARIUSZE.md` (sekcja "Temat ZERO-INTEG-002-komenda-obrazowa-seedream") przechodza.

WEJSCIA (tylko odczyt): `narzedzia/zero_gen/` (INTEG-001, caly kod i testy), `docs/produkcja/referencje/R01_*.json` i `R02_*.json` oraz ich opisy `.md` (jesli juz istnieja; format pol ustala zlecenie ZERO-REF-001: `id`, `osoba`/`miejsce`, `rola`, `prompt_en`, `size`, `reference_ids`, `out_path`, `status_zrodla`; jesli plikow brak, uzyj przykladowej specyfikacji w testach), `media/test_styl_anime/gen.py` (dzialajacy wzor wywolania: POST `https://ark.ap-southeast.bytepluses.com/api/v3/images/generations`, cialo `{model, prompt, size, response_format: "b64_json", watermark: false, image: "data:image/jpeg;base64,..."}`, odpowiedz `data[0].b64_json` i `usage.output_tokens`; adresy URL z odpowiedzi sa na hoscie blokowanym przez proxy, wiec b64_json jest obowiazkowe), `autobot/DECYZJE.md` (ECHO-048, -069, -071, -074, -075, -077). Siec: tylko oficjalna dokumentacja BytePlus do odczytu (z URL i data); ZADNYCH prawdziwych wywolan generowania.

ZADANIE: (1) Nowe polecenie `obraz`: `--spec <json>` (lista zadan), `--out-root` (domyslnie `media/referencje`), `--only <id,...>`, `--limit N`, `--execute` + `--budget-usd` (jak istniejace polecenia), `--model` z domyslna wartoscia z konfiguracji. Zadania wykonywane w kolejnosci topologicznej wg `reference_ids`; obraz wejsciowy = plik wyniku wczesniejszego zadania zakodowany do data URL (JPEG); dla wielu referencji zachowaj kolejnosc z `reference_ids` i opisz limit liczby obrazow wejsciowych wg dokumentacji (inaczej NIEPOTWIERDZONE). (2) DRY-RUN domyslnie: lista zadan, kolejnosc, rozmiary, liczba obrazow wejsciowych, szacowany koszt (zalozenie NIEPOTWIERDZONE: 0,02-0,035 USD za obraz wyjsciowy plus 0,008 USD za obraz wejsciowy; stala konfigurowalna), bez polaczenia sieciowego. (3) Realny przebieg tylko z `--execute` i `--budget-usd`; budget_guard sprawdza przed kazdym zadaniem i zatrzymuje przebieg przy przekroczeniu; po kazdym obrazie zapis `<id>.jpg` z kontrola magic bytes i niezerowego rozmiaru, `<id>.meta.json` (hash promptu i referencji, model, size, `usage`, czas) i wpis do logu JSONL; bledy 4xx/5xx bez wycieku kluczy; zwykle `ModelNotOpen` itp. z komunikatem po polsku. (4) Idempotencja: zadanie z istniejacym wynikiem i tym samym hashem (prompt + referencje + size + model) jest pomijane; `--force` generuje ponownie; zmiana referencji uniewaznia zadania pochodne (hash obejmuje hashe referencji). (5) Bezpieczenstwo sciezek: `out_path` ze specyfikacji i `--out-root` walidowane tak jak w INTEG-001 (SAFE_ID, ensure_inside, realpath, dowiazania), przy czym dla polecenia `obraz` katalog w repozytorium `media/referencje` jest DOZWOLONY wylacznie jawnie (stala lub flaga `--allow-repo-out`; wyjasnij w README, dlaczego inne polecenia go odrzucaja); odrzucaj sciezki bezwzgledne, `..`, separatory w id. (6) Polecenie `podglad`: przez ffmpeg (jesli dostepny; inaczej komunikat) tworzy zmniejszone JPEG (dluzszy bok 1280 px) do podkatalogu `podglad/` oraz jedna plansze zbiorcza na osobe/miejsce (kafelki, np. filtr tile/xstack), zeby wlasciciel mogl obejrzec komplet w jednym obrazie; bez zewnetrznych bibliotek. (7) Klucze tylko z ENV (nazwa jak w istniejacych poleceniach BytePlus); w sesji chmurowej proxy podmienia atrapy. (8) Testy na lokalnym serwerze udajacym `/images/generations` (poprawna odpowiedz z b64_json i `usage`, 401, 429 z ponowieniem, `ModelNotOpen`, uszkodzony base64, przekroczenie budzetu, graf z cyklem, brakujacy `reference_id`, idempotencja, niewaznosc pochodnych, ataki sciezkowe); pelny zestaw testow ma byc zielony (w tym stare 100). (9) README, `spec_schema.md` i `RUNBOOK_wlasciciel.md` rozszerz o polecenie `obraz`/`podglad`; krok po kroku, bez zalozen o wiedzy; nie zmieniaj zachowania poprzednich polecen.

REGULA PRZECIW SAMOOSZUKIWANIU:
 - Zakaz twierdzen z pamieci o API: tylko zatwierdzone badania, dzialajacy wzor `media/test_styl_anime/gen.py` (odczyt) i oficjalna dokumentacja z URL i data albo NIEPOTWIERDZONE; zakaz sekretow, kont, kluczy; zakaz realnych wywolan generowania i sieci poza dokumentacja; zakaz edycji poza allowlista; zywe pliki cytuj po identyfikatorach, bez hashy.

PROCEDURA NAPRAWCZA PRZY FAIL: Evaluator numeruje zarzuty; Operator odpowiada PRZYJMUJE/ODRZUCAM z dowodem; po werdykcie NAPRAW poprawia tylko wskazane miejsca.

ALLOWLISTA:
  - `narzedzia/zero_gen/zero_gen.py`
  - `narzedzia/zero_gen/seedream_client.py` (nowy plik)
  - `narzedzia/zero_gen/budget_guard.py`
  - `narzedzia/zero_gen/spec_schema.md`
  - `narzedzia/zero_gen/tests/test_mock.py`
  - `narzedzia/zero_gen/tests/test_obraz.py` (nowy plik)
  - `narzedzia/zero_gen/README.md`
  - `docs/produkcja/integracja/RUNBOOK_wlasciciel.md`
ZAKAZANE BEZWZGLEDNIE: `scenariusze/`, `autobot/`, `docs/analiza/`, `docs/research/`, `docs/produkcja/referencje/` (tylko odczyt), `media/`, pozostale pliki, polecenia git zmieniajace stan (poza Integration), sekrety, realne generowanie.

MIEJSCE PRACY: `narzedzia/zero_gen/`, `docs/produkcja/integracja/`
BAZA:          HEAD galezi roboczej
OBIEG:         Operator -> Evaluator (10 punktow) -> Obrona -> Final Control (per zarzut) -> Integration
RUNDA: rundy 1-3 z 3, Sonnet 5.5 (ECHO-042).
