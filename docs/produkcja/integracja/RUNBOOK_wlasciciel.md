# Runbook wlasciciela: pierwszy test Seedance 2.5 i ElevenLabs (ZERO-INTEG-001)

Dla kogo: dla Ciebie, bez zadnej wczesniejszej wiedzy technicznej. Kazdy krok mozna
wykonac po kolei. Tam, gdzie w **poleceniu** widzisz `<TWOJ_KLUCZ>`, `<SCIEZKA_DO_REPOZYTORIUM>`
lub podobny znacznik w nawiasach ostrych, wstawiasz swoja wartosc (bez nawiasow). Plik
specyfikacji z kroku 6 zapisujesz dokladnie tak, jak podano (bez nawiasow ostrych). **Nigdy nie wklejaj prawdziwych
kluczy do czatu, do plikow w repozytorium ani do maila.** Jak przekazac klucze bezpiecznie:
krok 9.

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
