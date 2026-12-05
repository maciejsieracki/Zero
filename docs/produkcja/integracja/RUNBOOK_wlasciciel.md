# Runbook wlasciciela: pierwszy test Seedance 2.5 i ElevenLabs (ZERO-INTEG-001)

Dla kogo: dla Ciebie, bez zadnej wczesniejszej wiedzy technicznej. Kazdy krok mozna
wykonac po kolei. Tam, gdzie w **poleceniu** widzisz `<TWOJ_KLUCZ>`, `<SCIEZKA_DO_REPOZYTORIUM>`
lub podobny znacznik w nawiasach ostrych, wstawiasz swoja wartosc (bez nawiasow). Plik
specyfikacji z kroku 6 zapisujesz dokladnie tak, jak podano (bez nawiasow ostrych). **Nigdy nie wklejaj prawdziwych
kluczy do czatu, do plikow w repozytorium ani do maila.** Jak przekazac klucze bezpiecznie:
krok 9.

Obrazy referencyjne postaci i miejsc (polecenia `obraz` i `podglad`, Seedream 5.5): **Czesc II** na koncu
tego pliku (kroki 12 do 16).

Stan na 2026-12-05. Nazwy przyciskow w konsolach BytePlus i ElevenLabs moga sie zmienic;
tam, gdzie nie udalo sie ich potwierdzic w dokumentacji, jest adnotacja NIEPOTWIERDZONE.
Narzedzie nie zostalo jeszcze uruchomione na prawdziwych kontach: ten runbook prowadzi do
pierwszego, kontrolowanego testu.

## Co to robi i ile to kosztuje

Skrypt `zero_gen.py` (folder `narzedzia/zero_gen`) wysyla do **Seedance 2.5** (BytePlus
ModelArk) polecenie wygenerowania klipu wideo oraz do **ElevenLabs** polecenie
wygenerowania glosu z tekstu. Domyslnie robi tylko **probe na sucho (DRY-RUN)**: pokazuje,
co by wyslal i ile by to kosztowalo, bez internetu i bez zadnych kosztow. Prawdziwe
wywolanie wymaga dwoch swiadomych ustawien: `--execute` oraz `--budget-usd N` (limit w
dolarach; skrypt sam sie zatrzyma, jesli szacunek jest wyzszy).

Orientacyjne koszty pierwszego testu (cennik z 2026-12-05, szacunek skryptu):

| Co | Szacunek |
|---|---|
| Kwestia glosowa, ok. 30 znakow (ElevenLabs `eleven_v4`, 0,08 USD za 1000 znakow) | ok. 0,002 USD |
| Klip 5 s, 480p (tryb `draft`, 16:9, Seedance 2.5) | ok. 0,51 USD |
| Klip 5 s, 720p (tryb `final`) | ok. 1,16 USD |
| Prog aktywacji Seedance 2.5 na BytePlus (saldo, nie wydatek) | 30 USD |

Koszt faktyczny klipu to liczba tokenow z odpowiedzi API pomnozona przez stawke; skrypt
zapisuje go w pliku metadanych obok wyniku. Porownaj ten wynik z konsola BytePlus: to
pierwsze potwierdzenie, ze szacunek jest zgodny z rachunkiem.

## Pytanie ABC (potrzebna Twoja decyzja)

**Gdzie ma sie odbyc pierwszy test na prawdziwych kontach?**

* **A. Na Twoim komputerze.** Klucze trzymasz u siebie (zmienne srodowiskowe), wyniki
  ladaja na Twoim dysku, nic nie przechodzi przez czat. Wymaga zainstalowania Pythona.
* **B. W sesji chmurowej (u mnie).** Klucze podajesz przez bezpieczny formularz
  poswiadczen (krok 9), nie instalujesz niczego; wyniki odbierasz z sesji. Wymaga zgody
  sieci do `ark.ap-southeast.bytepluses.com` i `api.elevenlabs.io`.
* **C. Najpierw tylko probe na sucho na Twoim komputerze** (kroki 1 do 6, zero kosztu),
  a platny test pozniej, w miejscu wybranym po tej probie.

Moja rekomendacja: **C, potem A.** Skrypt dziala tak samo w obu miejscach, wiec wybor nie
zmienia samego narzedzia. Odpisz litera A, B lub C. Kroki 1 do 6 sa takie same dla A i C.

## Krok 1. Konto BytePlus (Seedance)

1. Wejdz na https://console.byteplus.com i wybierz zalozenie konta ("Register an account").
   Zaloz konto i zaloguj sie.
2. Poczatkowa weryfikacja i metoda platnosci: dokumentacja mowi o "verified to use Pay by
   Credits", ale zakres tej weryfikacji jest **NIEPOTWIERDZONY**. Jesli konsola poprosi o
   dane firmy, karte albo dokument, wykonaj to, co ona podaje.

## Krok 2. Doladowanie salda i aktywacja Seedance 2.5

Wg strony BytePlus (https://docs.byteplus.com/en/docs/modelark/seedance-model-activation-usage-and-refund,
odczyt 2026-12-05): aby aktywowac modele Seedance, trzeba spelnic **jeden** z warunkow:
saldo konta "Pay by Credits" co najmniej **30 USD**, albo AI Savings Plan co najmniej 30
USD, albo pakiet zasobow Seedance co najmniej 30 USD. **Kredytow, planu i pakietu nie mozna
wycofac ani anulowac, a zwrotow brak.** Dlatego wplac dokladnie tyle, ile chcesz
przeznaczyc na test, i swiadomie.

1. W konsoli doladuj saldo do co najmniej 30 USD (najprostsza droga, saldo kredytowe).
2. Otworz strone **Model activation** (aktywacja modeli) w konsoli ModelArk i aktywuj
   model **Seedance 2.5** (identyfikator w skrypcie: `dreamina-seedance-2-5-260628`).
3. Jesli identyfikator na liscie modeli w konsoli jest inny (np. nowsza data), zapisz go:
   w kroku 8 ustawisz go zmienna `ZERO_GEN_SEEDANCE_MODEL`.

## Krok 3. Klucz API BytePlus

1. W konsoli ModelArk otworz strone **API Keys** i wybierz **Create API Key**.
2. Skopiuj klucz **od razu** i zapisz go w menedzerze hasel. Klucz jest Twoim haslem do
   wydawania pieniedzy: nie wysylaj go nikomu i nie zapisuj w pliku projektu.
3. Ten klucz bedzie wartoscia zmiennej `ARK_API_KEY`.

## Krok 4. Konto i klucz ElevenLabs

1. Wejdz na https://elevenlabs.io, zaloz konto i zaloguj sie.
2. Wybierz plan pozwalajacy na dostep do API (aktualne limity: https://elevenlabs.io/pricing/api;
   kwestia, czy darmowy plan obejmuje model `eleven_v4`, jest **NIEPOTWIERDZONA**).
3. W ustawieniach konta znajdz sekcje kluczy API ("API Keys") i utworz klucz (nazwa menu:
   **NIEPOTWIERDZONE**, moze sie roznic). Skopiuj go do menedzera hasel.
4. Ten klucz bedzie wartoscia zmiennej `ELEVENLABS_API_KEY`.
5. Wybierz glos i skopiuj jego **voice_id** z biblioteki glosow (to ciag liter i cyfr,
   np. dlugi identyfikator przy glosie). Wartosc wstawisz w kroku 7 w miejsce `TESTOWY_ID_GLOSU`
   (to atrapa z pliku z kroku 6; na sucho dziala, a do platnego kroku 10 musi byc prawdziwa).
   Wybor glosu pod polski i postac to osobna decyzja produkcyjna.

## Krok 5. Instalacja Pythona (wersja 3.10 lub nowsza)

**Windows:**

1. Pobierz instalator z https://www.python.org/downloads/ i uruchom go.
2. Na pierwszym ekranie zaznacz **"Add python.exe to PATH"**, potem "Install Now".
3. Otworz **PowerShell** (menu Start, wpisz "PowerShell") i sprawdz:
   `python --version`. Ma pokazac 3.10 lub wiecej. (Jesli komenda `python` nie dziala,
   uzyj `py -3 --version` i w dalszych krokach wszedzie zamiast `python3` pisz `py -3`.)

**macOS / Linux:** otworz Terminal i sprawdz `python3 --version`. Jesli brak lub wersja
nizsza niz 3.10, zainstaluj z https://www.python.org/downloads/ albo menedzerem pakietow
systemu. Opcjonalnie, tylko do funkcji `zloz` i do audio innego niz MP3/WAV: zainstaluj
ffmpeg (https://ffmpeg.org/download.html). **Do kroku 6 i do pierwszego testu ffmpeg nie
jest potrzebny.**

Zadnych bibliotek Pythona nie instalujesz (skrypt uzywa tylko biblioteki standardowej).

## Krok 6. Test bez kosztu (DRY-RUN i testy automatyczne)

Wejdz w terminalu do folderu repozytorium Zero (tam, gdzie widzisz folder `narzedzia`).

Windows (PowerShell), macOS i Linux (zamien `python` na `python3` poza Windows):

```
cd <SCIEZKA_DO_REPOZYTORIUM>\Zero\narzedzia\zero_gen
python -I -m unittest discover -s tests -v
```

Oczekiwany wynik na koncu: `OK` (testy uzywaja lokalnego serwera udajacego oba API, nie
laczy sie z prawdziwymi uslugami i nie potrzebuje kluczy; kilka testow moze byc pominietych
z napisem "skipped", jesli nie masz ffmpeg: to nie blad).

Teraz stworz **folder roboczy poza repozytorium** i plik specyfikacji testu:

* Windows: `mkdir C:\zero_test` ; macOS i Linux: `mkdir ~/zero_test`

W tym folderze zapisz plik `pierwszy_test.json` (edytor tekstu, kodowanie UTF-8) z trescia:

```json
{
  "version": 1,
  "project": "TEST",
  "lines": [
    {"id": "TEST-L1", "voice_id": "TESTOWY_ID_GLOSU",
     "text": "Kwestia testowa numer jeden.",
     "settings": {"stability": 0.5, "similarity_boost": 0.75}, "language_code": "pl"}
  ],
  "clips": [
    {"id": "TEST-UJ1",
     "prompt_en": "Wide static shot of an empty street at dawn, soft light, no people.",
     "duration_s": 5, "generate_audio": false}
  ]
}
```

(`TESTOWY_ID_GLOSU` to atrapa, wystarczajaca do proby na sucho w tym kroku: nic nie
laczy sie z ElevenLabs. Prawdziwy identyfikator glosu wstawisz w kroku 7, **przed** krokiem
10. Zapisz plik doslownie tak, jak powyzej: nie zmieniaj atrapy na tekst w nawiasach
ostrych `< >`, bo skrypt ich nie przyjmuje.)

(Neutralny kadr bez ludzi: Seedance 2.5 nie przyjmuje bezposrednio obrazow z prawdziwymi
twarzami, wiec pierwszy test ich nie uzywa.)

Uruchom probe na sucho (zero kosztu, brak internetu, nic nie zapisuje):

```
python -I zero_gen.py kosztorys C:\zero_test\pierwszy_test.json
python -I zero_gen.py klip C:\zero_test\pierwszy_test.json --id TEST-UJ1
python -I zero_gen.py tts C:\zero_test\pierwszy_test.json --id TEST-L1
```

(na macOS i Linux sciezka `~/zero_test/pierwszy_test.json`). Oczekiwany wynik: napis
`DRY-RUN`, wypisane zapytanie z kluczami zastapionymi `***` i szacowany koszt (klip 5 s
w trybie draft ok. 0,51 USD). **Jesli to widzisz, narzedzie dziala i niczego jeszcze nie
kosztowalo.** Jesli cos sie nie zgadza: skopiuj wydruk (nie zawiera kluczy) i odeslij.

## Krok 7. Ustawienie kluczy (zmienne srodowiskowe)

Klucze podajesz tylko przez zmienne srodowiskowe. Wartosci wpisz w nawiasach zamiast
`<TWOJ_KLUCZ>` (bez nawiasow ostrych).

**Windows PowerShell** (obowiazuje do zamkniecia okna; polecane do testu):

```
$env:ARK_API_KEY = "<TWOJ_KLUCZ_BYTEPLUS>"
$env:ELEVENLABS_API_KEY = "<TWOJ_KLUCZ_ELEVENLABS>"
```

Jesli identyfikator modelu w konsoli jest inny niz domyslny:
`$env:ZERO_GEN_SEEDANCE_MODEL = "<ID_MODELU_Z_KONSOLI>"`.

**macOS / Linux (Terminal, do zamkniecia okna):**

```
export ARK_API_KEY='<TWOJ_KLUCZ_BYTEPLUS>'
export ELEVENLABS_API_KEY='<TWOJ_KLUCZ_ELEVENLABS>'
```

Nie zapisuj kluczy w pliku `.json`, skryptach ani w repozytorium. Nie ustawiaj ich na
stale, dopoki nie masz powodu (na Windows trwale robi to polecenie `setx`, ale wtedy klucz
zostaje w systemie).

W pliku `pierwszy_test.json` zastap `TESTOWY_ID_GLOSU` prawdziwym voice_id z kroku 4.5
(wartosc w cudzyslowach, bez nawiasow; to nie sekret, ale jest potrzebny do wywolania w
kroku 10).

## Krok 8. Sprawdzenie modeli (odczyt, zero kosztu)

```
python -I zero_gen.py modele --execute
```

Pokaze modele z konfiguracji oraz (jesli uslugi odpowiedza) liste modeli ElevenLabs z
polskim. Odpowiedz BytePlus na liste modeli jest **NIEPOTWIERDZONA** (dokumentacja nie
opisuje takiego wywolania dla klucza API); brak odpowiedzi nie jest bledem. Sprawdz, czy
`eleven_v4` jest na liscie ElevenLabs. Jesli nie, ustaw
`ZERO_GEN_ELEVENLABS_MODEL` na model z listy z obsluga polskiego.

## Krok 9. Jak podac mi klucze bezpiecznie (opcja B albo gdy ja uruchamiam test)

**Nie wklejaj kluczy do czatu.** Prosze mnie o podanie klucza: sesja otworzy
**bezpieczny formularz poswiadczen**. Wpisujesz klucz tylko w tym formularzu; jest
zapisywany po stronie srodowiska i podstawiany przez proxy sieciowe, a ja jego wartosci
nigdy nie widze. W takim wariancie skrypt dostaje atrape klucza w zmiennej, a proxy
podmienia ja na prawdziwy w locie: skrypt dziala bez zmian. Gdyby klucz kiedykolwiek
trafil do czatu lub pliku, **uniewaznij go w konsoli i utworz nowy**.

## Krok 10. Pierwszy test platny: glos (ok. 0,002 USD)

```
python -I zero_gen.py tts C:\zero_test\pierwszy_test.json --id TEST-L1 --execute --budget-usd 0.10 --out C:\zero_test\wyniki
```

Oczekiwany wynik na ekranie: linia zaczynajaca sie od `[OK] TEST-L1 -> ` i sciezka pliku
`C:\zero_test\wyniki\tts\TEST-L1.mp3` z dlugoscia w sekundach w nawiasie, a na koncu
`Razem faktyczny koszt tej sesji: ... USD`. Obok pliku MP3 powstaje `TEST-L1.meta.json`
(zawiera m.in. model, dlugosc w sekundach, koszt szacowany i faktyczny). Slad zdarzen jest
tez w pliku `zero_gen.log.jsonl` w katalogu wynikow (tam, a nie na ekranie, zapisane jest
zdarzenie `tts_gotowe`; to plik dla mnie, nie musisz go otwierac).
Odsluchaj plik. Jesli polski jest zly: to wynik dla produkcji, nie blad skryptu.

## Krok 11. Pierwszy klip 5 s (ok. 0,51 USD w trybie draft)

Najpierw zawsze wersja `draft` (480p, najtansza), `--budget-usd 1` to **sufit**, nie
oczekiwany koszt:

```
python -I zero_gen.py klip C:\zero_test\pierwszy_test.json --id TEST-UJ1 --jakosc draft --execute --budget-usd 1 --out C:\zero_test\wyniki
```

Co sie dzieje: skrypt tworzy zadanie, co kilka sekund sprawdza status (`queued`, potem
`running`, na koncu `succeeded`) i pobiera wynik. Klip 5 s zwykle trwa od kilkudziesieciu
sekund do kilku minut. Mozna przerwac czekanie (Ctrl+C); zadanie dalej istnieje, a
ponowne uruchomienie tego samego polecenia **wznowi** je, zamiast tworzyc drugie (i
placic dwa razy).

Jesli `seed` w specyfikacji zglasza ostrzezenie NIEPOTWIERDZONE, a API odrzuci pole, dodaj
`--bez-seed` (w tym tescie `seed` nie jest uzyty).

Po sukcesie:

* `C:\zero_test\wyniki\klip\TEST-UJ1\TEST-UJ1.mp4` (klip),
* `TEST-UJ1_last.jpg` (ostatnia klatka, do lancuchowania kolejnych klipow),
* `TEST-UJ1.meta.json` (task id, model, `actual_usd`, liczba tokenow).

Porownaj `actual_usd` z saldem w konsoli BytePlus. Jesli sie zgadza, tryb `final` (720p, ok.
1,16 USD za 5 s) uruchamiasz analogicznie z `--jakosc final` i wyzszym limitem
(np. `--budget-usd 2`).

**Wazne: adres wyniku (`video_url`) jest wazny tylko 24 godziny.** Pobranie dzieje sie
automatycznie, ale jesli uzyles `--no-wait`, pobierz w tym czasie poleceniem `pobierz`
(`python -I zero_gen.py pobierz <spec> --id TEST-UJ1 --execute`). Po 24 h skrypt zglosi,
ze wynik wygasl (kod 4), i trzeba generowac od nowa (z kosztem).

## Gdzie sa wyniki i slady

W katalogu podanym w `--out` (u Ciebie `C:\zero_test\wyniki`; bez `--out`: folder
`zero_gen_out` w biezacym katalogu, a skrypt odrzuci katalog wewnatrz repozytorium git):

```
tts\<id>.mp3 i .meta.json
klip\<id>\<id>.mp4, <id>_last.jpg, <id>.meta.json
zero_gen.log.jsonl   (dziennik: czas, polecenie, id zadania, parametry bez kluczy, koszt)
```

Wyniki nie trafiaja do repozytorium. Ponowne uruchomienie tej samej specyfikacji pomija
juz gotowe pozycje (`POMINIETO`); wymus `--force` tylko swiadomie, bo kosztuje.

## Gdy cos pojdzie nie tak

| Objaw | Co zrobic |
|---|---|
| `odmowa: ... --budget-usd` (kod 2) | Dodaj `--budget-usd N` razem z `--execute`. |
| Brak klucza (kod 2) | Ustaw zmienne z kroku 7 w TYM samym oknie terminala. |
| `przekracza limit` (kod 3) | Szacunek jest wyzszy niz limit: zwieksz limit swiadomie albo zmniejsz klip. |
| HTTP 401 | Zly lub wygasniety klucz; utworz nowy w konsoli. Klucz nie jest wypisywany. |
| HTTP 400/403 przy tworzeniu zadania | Model nie aktywowany (krok 2), zly identyfikator modelu albo parametr niezgodny; komunikat API jest wypisany. |
| `BLOKADA` | Poprzednie wyslanie zerwalo sie bez potwierdzenia: sprawdz liste zadan w konsoli BytePlus; jesli zadania nie ma, powtorz z `--force`. |
| `wygasl` (kod 4) | Wynik starszy niz 24 h lub niedostepny; generuj ponownie. |
| `przekroczono limit czasu` (kod 6) | Zadanie nadal moze trwac; uruchom to samo polecenie ponownie (wznowi). |
| Odmowa tresci (status `failed`, kod 5) | Zmien prompt. Czy nieudane zadanie jest rozliczane, sprawdz w konsoli BytePlus (NIEPOTWIERDZONE). |

## Znane ograniczenie: prawdziwe twarze

Seedance 2.5 **nie przyjmuje bezposrednio obrazow ani wideo z prawdziwymi twarzami**
(zrodlo: ZERO-RESEARCH-003). Dotyczy to obrazow referencyjnych aktorow. Obejscia opisane w
dokumentacji BytePlus: postacie wygenerowane na tym samym koncie, gotowe "digital
characters" albo zasoby `asset://`, w tym osoby zweryfikowane i autoryzowane. Pierwszy
test omija temat (kadr bez ludzi); skrypt nie wykrywa twarzy samodzielnie.

## Czego ten test nie rozstrzyga

* Czy `seed` dziala w Seedance 2.5 (NIEPOTWIERDZONE, rozbieznosc zrodel).
* Jakosc polskiego glosu `eleven_v4` i dopasowanie ust (Lip Sync) oraz referencje audio:
  **po RESEARCH-009**, nie zaimplementowane.
* Stalosc cen (ceny z 2026-12-05) i dokladny rachunek: porownaj z konsolami po tescie.

Po tescie odeslij: wynik `meta.json` obu plikow (bez kluczy, plik ich nie zawiera) oraz
odpowiedz A, B lub C na pytanie ABC z poczatku.

## Czesc II. Obrazy referencyjne postaci i miejsc (polecenia `obraz` i `podglad`, ZERO-INTEG-002)

Ta czesc dotyczy innego zadania niz kroki 1 do 11: generowania **obrazow referencyjnych**
(postacie z listy R01, miejsca z listy R02) w modelu **Seedream 5.5** (BytePlus ModelArk,
identyfikator `dola-seedream-5-5-261028`). Kroki 1 do 3 (konto BytePlus, klucz API) i krok 5
(Python) sa wspolne; **Seedance ani ElevenLabs nie sa tu potrzebne**, a aktywacja Seedance 2.5
(prog 30 USD z kroku 2) nie dotyczy obrazow. Czy model Seedream 5.5 trzeba osobno aktywowac w
konsoli, mowi komunikat `ModelNotOpen` (patrz tabela ponizej); sposob aktywacji jest
**NIEPOTWIERDZONY** w tym runbooku: wejdz w konsoli ModelArk na strone **Model activation** i
poszukaj modelu o tej nazwie.

**Uczciwa informacja o stanie rzeczy:** polecenia `obraz` i `podglad` byly sprawdzone wylacznie na
lokalnym serwerze udajacym API. Zadne prawdziwe wywolanie nie zostalo wykonane. Pierwsze
prawdziwe wywolanie wykonasz Ty, dlatego zaczynamy od probki 2 obrazow za kilka centow.

### Ile to kosztuje (szacunek, ceny NIEPOTWIERDZONE)

Cena za jeden obraz Seedream 5.5 **nie zostala potwierdzona** w dokumentacji (podany jest tylko
wzor rozliczenia). Skrypt liczy zalozenie z decyzji ECHO-075: 0,02 do 0,035 USD za obraz
wyjsciowy plus 0,008 USD za kazdy obraz wejsciowy (referencje). Limit kosztu jest sprawdzany
wzgledem wartosci **gornej**. Szacunki skryptu z 2026-12-05:

| Lista zadan | Liczba zadan | Szacunek |
|---|---|---|
| R01 (postacie) | 124, z czego 4 zablokowane (Q-10) i pomijane: 120 | ok. 3,18 do 4,98 USD |
| R02 (miejsca) | 62 | ok. 1,64 do 2,57 USD |

Propozycja limitu calej serii: **15 USD** (to tylko propozycja, decyzja nalezy do Ciebie; limit
jest sufitem, a nie przewidywanym kosztem). Rzeczywisty koszt sprawdz w konsoli BytePlus po
probce i **popraw ceny**, jesli sie roznia (patrz "Poprawa cen" nizej).

### Krok 12. Przygotowanie (jednorazowo)

1. Masz juz konto i klucz BytePlus (kroki 1 i 3) oraz Pythona (krok 5). Nie masz? Wroc do tych
   krokow.
2. Wejdz w terminalu do **korzenia repozytorium Zero** (folder, w ktorym widzisz `narzedzia`,
   `docs` i `media`).
3. Ustaw klucz BytePlus **tylko w tym oknie terminala** (nie zapisuj go w pliku ani w czacie).
   Wartosc wpisz zamiast `<TWOJ_KLUCZ_BYTEPLUS>`, bez nawiasow ostrych.

   **Windows PowerShell:**

   ```
   $env:ARK_API_KEY = "<TWOJ_KLUCZ_BYTEPLUS>"
   ```

   **macOS / Linux:**

   ```
   export ARK_API_KEY='<TWOJ_KLUCZ_BYTEPLUS>'
   ```

4. Sprawdz, czy Python dziala: `python --version` (Windows) lub `python3 --version`
   (macOS i Linux). Dalej zamiast `python` pisz `python3`, jesli tak jest u Ciebie.

### Krok 13. Probe na sucho (zero kosztu, bez internetu)

To polecenie **niczego nie wysyla i niczego nie zapisuje**; nie potrzebuje nawet klucza. Pokazuje,
ile zadan jest na liscie, w jakiej kolejnosci beda wykonane, ile obrazow wejsciowych ma kazde i
ile to bedzie kosztowac.

**Windows PowerShell:**

```
python narzedzia\zero_gen\zero_gen.py obraz --spec docs\produkcja\referencje\R02_miejsca_E01_sc1-10_anime_spec.json
```

**macOS / Linux:**

```
python3 narzedzia/zero_gen/zero_gen.py obraz --spec docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json
```

Oczekiwany wynik: napis `DRY-RUN`, lista zadan w kolejnosci wykonania (**obraz glowny miejsca
lub postaci jest zawsze przed obrazami pochodnymi**, ktore dostaja go jako obraz wejsciowy),
rozmiary, liczba obrazow wejsciowych, status (do wygenerowania lub pominiete) i szacowany koszt
(zakres od-do). To samo zrob z listami R01: zamien nazwe pliku na
`R01_postacie_E01_anime_spec.json`. Jesli widzisz komunikat zaczynajacy sie od `odmowa` albo
`BLAD`, nic sie nie stalo; skopiuj wydruk (nie zawiera kluczy) i odeslij.

### Krok 14. Probka: 2 obrazy za kilka centow

Najpierw tylko **dwa pierwsze zadania** z limitem **1 USD** (sufit, nie koszt: realnie najwyzej ok.
0,08 USD wg zalozenia). Dwa pierwsze zadania to obraz glowny i jeden obraz pochodny,
wiec sprawdzisz od razu, czy przekazywanie obrazu wejsciowego dziala.

**Windows PowerShell:**

```
python narzedzia\zero_gen\zero_gen.py obraz --spec docs\produkcja\referencje\R02_miejsca_E01_sc1-10_anime_spec.json --limit 2 --execute --budget-usd 1
```

**macOS / Linux:**

```
python3 narzedzia/zero_gen/zero_gen.py obraz --spec docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json --limit 2 --execute --budget-usd 1
```

Oba warunki (`--execute` i `--budget-usd`) sa obowiazkowe razem; bez jednego skrypt odmawia
**zanim cokolwiek wysle**. Oczekiwany wynik: dwie linie `[OK] <id> -> <sciezka>` i na koncu
podsumowanie z kosztem. Obrazy laduja w `media\referencje\...` (patrz "Gdzie sa obrazy").
**Otworz oba pliki i obejrzyj je.** Potem otworz konsole BytePlus i porownaj rzeczywisty
koszt z szacunkiem skryptu. Jesli ceny sa inne, popraw je (nizej) **przed** uruchomieniem serii.

Powtorzenie tego samego polecenia **nie kosztuje drugi raz**: gotowe obrazy sa pomijane
(`POMINIETO`), bo skrypt zapisuje obok kazdego obrazu plik `.meta.json` z odciskiem zadania.

### Krok 15. Cala seria

Gdy probka Ci odpowiada: uruchom reszte listy z limitem calej serii (tu propozycja 15 USD;
Ty decydujesz o kwocie). Gotowe obrazy z kroku 14 zostana pominiete.

**Windows PowerShell:**

```
python narzedzia\zero_gen\zero_gen.py obraz --spec docs\produkcja\referencje\R02_miejsca_E01_sc1-10_anime_spec.json --execute --budget-usd 15
python narzedzia\zero_gen\zero_gen.py obraz --spec docs\produkcja\referencje\R01_postacie_E01_anime_spec.json --execute --budget-usd 15
```

**macOS / Linux:**

```
python3 narzedzia/zero_gen/zero_gen.py obraz --spec docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json --execute --budget-usd 15
python3 narzedzia/zero_gen/zero_gen.py obraz --spec docs/produkcja/referencje/R01_postacie_E01_anime_spec.json --execute --budget-usd 15
```

Co warto wiedziec:

* Limit dotyczy **jednego uruchomienia** polecenia. Dwa polecenia powyzej to dwa osobne limity
  (lacznie do 30 USD); jesli chcesz miec jeden sufit, uzyj mniejszej kwoty przy kazdym.
* Jesli szacunek jest wyzszy niz limit, skrypt **nic nie wysyla** i konczy sie kodem 3. Mozesz
  zwiekszyc limit albo dodac `--czesciowo` (wtedy generuje kolejne zadania az do wyczerpania
  limitu, a reszte dokonczysz kolejnym uruchomieniem).
* Przerwanie (Ctrl+C) niczego nie psuje: ponowne uruchomienie tego samego polecenia dokonczy
  tylko brakujace obrazy.
* Chcesz tylko wybrane obrazy: `--only ID1,ID2` (obraz referencyjny spoza listy musi juz istniec).
* Przy liscie R01 przeczytaj dodatkowo "Zadania zablokowane (Q-10)" nizej.

### Krok 16. Podglady i plansze do akceptacji (`podglad`, lokalnie, bez kosztu)

Obrazy z generatora sa duze. Polecenie `podglad` robi z nich zmniejszone JPEG (dluzszy bok do
1280 px, bez powiekszania) i **po jednej planszy zbiorczej na kazda osobe i kazde miejsce**
(wszystkie obrazy jednej osoby lub miejsca w jednym pliku), zebys mogl obejrzec komplet naraz.
Wymaga programu **ffmpeg**; nie laczy sie z internetem i nic nie kosztuje.

**Instalacja ffmpeg (jednorazowo).** Sprawdz, czy masz: `ffmpeg -version`. Jesli komenda nie
istnieje, pobierz program ze strony https://ffmpeg.org/download.html i postepuj wg instrukcji
dla swojego systemu albo uzyj menedzera pakietow systemu (konkretne polecenie instalacji
zalezy od systemu i jest **NIEPOTWIERDZONE** w tym runbooku). Na Windows po rozpakowaniu
trzeba dodac folder z `ffmpeg.exe` do zmiennej PATH; zamknij i otworz PowerShell ponownie.
Bez ffmpeg skrypt wypisze komunikat i niczego nie utworzy.

**Windows PowerShell:**

```
python narzedzia\zero_gen\zero_gen.py podglad --spec docs\produkcja\referencje\R02_miejsca_E01_sc1-10_anime_spec.json
```

**macOS / Linux:**

```
python3 narzedzia/zero_gen/zero_gen.py podglad --spec docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.json
```

Powtorz z `R01_postacie_E01_anime_spec.json`. Dodaj `--dry-run`, jesli chcesz zobaczyc sam plan.

Wyniki: zmniejszone obrazy w `media\referencje\podglad\...`, plansze w
`media\referencje\podglad\plansze\<nazwa osoby lub miejsca>.jpg`. Obok kazdej planszy lezy
plik `.txt` z kolejnoscia kafelkow (od lewej do prawej, z gory na dol), zebys wiedzial, ktory
kafelek to ktory obraz. Otworz plansze zwyklym podgladem obrazow i zaakceptuj lub zglos uwagi.

### Gdzie sa obrazy i slady

| Co | Gdzie (wzgledem korzenia repozytorium) |
|---|---|
| Obrazy (wynik) | `media/referencje/<podkatalog z listy zadan>/<id>.jpg` |
| Opis kazdego obrazu (model, rozmiar, zuzycie, odcisk zadania, czas) | obok obrazu: `<id>.meta.json` |
| Zmniejszone podglady | `media/referencje/podglad/...` |
| Plansze zbiorcze | `media/referencje/podglad/plansze/<osoba lub miejsce>.jpg` i `.txt` |
| Dziennik (czas, polecenie, parametry bez kluczy) | `media/referencje/zero_gen.log.jsonl` |
| Poprzednia wersja po `--force` | `<id>.jpg.prev` i `<id>.meta.json.prev` |

Domyslny folder `media/referencje` w repozytorium jest dozwolony **tylko dla polecenia
`obraz`**: obrazy referencyjne sa wynikiem, ktory akceptujesz i ktory ma trafic do repozytorium.
Pozostale polecenia (klipy, glos) odrzucaja katalog w repozytorium, bo wideo i audio sa duze.
Jesli chcesz inny folder, podaj `--out-root <FOLDER>`; folder w repozytorium inny niz
`media/referencje` wymaga dodatkowo `--allow-repo-out`. **Skrypt niczego nie dodaje do
repozytorium** (zadnego `git add` ani `commit`); ewentualne zatwierdzenie plikow to osobna
decyzja.

### Co jesli obraz Ci sie nie podoba albo zmieniasz opis

* **Chcesz wygenerowac jeden obraz ponownie** (kosztuje): `--only <id> --force`. Poprzedni plik
  zostaje jako `.prev`. Obrazy pochodne tego obrazu zostana wtedy **wygenerowane od nowa** przy
  kolejnym uruchomieniu bez `--only` (dostaja nowy obraz wejsciowy), co tez kosztuje; dry-run
  pokaze to przed wydaniem pieniedzy.
* **Podmieniasz obraz recznie** (np. wlasny, zaakceptowany plik pod ta sama nazwa): pochodne
  uznaja go za zmiane obrazu wejsciowego i tez zostana wygenerowane od nowa. Jesli tego nie
  chcesz, nie uruchamiaj `obraz` bez `--only`.
* **Zmieniasz tekst opisu (prompt) w pliku JSON**: odcisk zadania sie zmienia, wiec to zadanie
  (i jego pochodne) powstanie od nowa. Zmiana niczego innego nie jest zauwazana.
* **Plik obrazu istnieje, ale nie powstal w tym narzedziu** (brak `.meta.json`, np. Twoje
  wczesniejsze probki): skrypt go **nie nadpisze** i ostrzeze. Nadpisanie to swiadome `--force`.

### Zadania zablokowane (Q-10)

Lista R01 ma **4 zadania z polem `blokada` (Q-10)**. Skrypt **domyslnie ich nie generuje** (ani
ich pochodnych) i pokazuje je w dry-runie. To pytanie produkcyjne jest otwarte i **wymaga Twojej
decyzji** (przed jej podjeciem nie generuj tych obrazow). Jesli zdecydujesz sie je wygenerowac,
podaj ich id swiadomie: `--odblokuj ID1,ID2`. Zadania oznaczone w liscie jako opcjonalne mozesz
pominac przez `--bez-opcjonalnych` (razem z ich pochodnymi).

### Poprawa cen po probce

Jesli rzeczywista cena obrazu z konsoli BytePlus rozni sie od zalozenia, **nie zmieniaj kodu**:
utworz plik konfiguracji JSON poza repozytorium, np. `C:\zero_test\konfiguracja.json` (macOS i
Linux: `~/zero_test/konfiguracja.json`):

```json
{"price_override": {"seedream": {"usd_per_output_image_max": 0.05, "usd_per_input_image": 0.01}}}
```

(wartosci tu to tylko przyklad ksztaltu, wpisz swoje) i dodaj do polecenia `obraz` opcje
`--config <sciezka_do_tego_pliku>`. Plik nie moze zawierac kluczy.

### Stare probki sa naprawde plikami PNG

Wczesniejsze probki w `media/test_styl_anime/` maja rozszerzenie `.jpg`, ale w srodku sa to
pliki **PNG**: Seedream 5.5 domyslnie zwraca PNG, jesli nie poprosi sie o inny format (zrodlo:
https://docs.byteplus.com/en/docs/modelark/image-generation-api, odczyt 2026-12-05). Nowe
polecenie `obraz` prosi o JPEG i **odrzuca** odpowiedz, ktora JPEG nie jest, wiec obrazy z
`media/referencje` maja zgodny format. Skrypt nie zmienia starych probek. Jesli program do obrazow
ostrzega o niezgodnym rozszerzeniu starej probki, to nie blad skryptu, tylko ta rozbieznosc.

### Gdy cos pojdzie nie tak (obrazy)

| Objaw | Co zrobic |
|---|---|
| `odmowa: ... --budget-usd` (kod 2) | Dodaj `--budget-usd N` razem z `--execute`. |
| Brak klucza `ARK_API_KEY` (kod 2) | Ustaw zmienna z kroku 12 w TYM samym oknie terminala (nie dotyczy dry-runu). |
| `przekracza limit` (kod 3), nic nie wyslano | Szacunek jest wyzszy niz limit: zwieksz limit swiadomie albo dodaj `--czesciowo`, albo zmniejsz liczbe zadan (`--only`, `--limit`). |
| HTTP 401, `AuthenticationError` | Klucz jest zly, wygasl lub nie zostal ustawiony. Utworz nowy w konsoli (krok 3), ustaw ponownie. Klucz nie jest wypisywany. Przebieg zatrzymuje sie na pierwszym takim bledzie. |
| HTTP 404, `ModelNotOpen` | Model Seedream 5.5 nie jest aktywowany na Twoim koncie albo identyfikator jest inny. Aktywuj go w konsoli ModelArk (**Model activation**; dokladne nazwy przyciskow NIEPOTWIERDZONE) i sprawdz identyfikator; jesli jest inny, podaj go przez `--model <ID>` albo zmienna `ZERO_GEN_SEEDREAM_MODEL`. |
| HTTP 429 | Zbyt wiele zapytan lub limit konta. Skrypt sam ponawia do 4 razy z przerwami. Jesli to nie pomaga: odczekaj kilka minut i uruchom to samo polecenie; gotowe obrazy sa pomijane. |
| Odmowa tresci (`SensitiveContentDetected`) | Filtr BytePlus odrzucil jeden prompt lub obraz wejsciowy. Skrypt pomija to zadanie i jego pochodne i **idzie dalej**. Zmien opis w liscie zadan (to Twoja decyzja produkcyjna) i uruchom ponownie. Czy odrzucone zadanie jest rozliczane, jest NIEPOTWIERDZONE (dokumentacja mowi, ze obrazy niewygenerowane nie sa rozliczane). |
| Trzy bledy zadan z rzedu | Skrypt przerywa przebieg, zeby nie palic limitu. Przeczytaj komunikat bledu, napraw przyczyne i uruchom ponownie. |
| `ffmpeg` nie znaleziony (podglad) | Zainstaluj ffmpeg (krok 16). Obrazy sa nietkniete. |
| Komunikat o sciezce lub dowiazaniu (kod 2) | Skrypt odrzucil niebezpieczna sciezke (np. `..`, sciezka bezwzgledna w liscie zadan, katalog poza dozwolonym). Nic nie zapisal. Popraw `out_path` lub `--out-root`. |
| Plik wyniku bez `.meta.json` | Skrypt nie nadpisuje obcych plikow. Przenies go albo uzyj `--force`. |
