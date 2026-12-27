# ZERO • E01 ADAM • przekazanie prac

**Ostatnie zaakceptowane montaże to SC12 v9, SC13A v3, SC13B v2, SC14 R11 i SC15 v4.** Dalsza praca dotyczy wstawki T−5 i sceny 16 na OIT. Nie generować ponownie przyjętych scen. Akceptacja artystyczna nie rozciąga wcześniejszych wyników Final Control na inną wersję.

## Odtworzenie środowiska

1. Pracować w nowym, zapisywalnym katalogu. Zachować poprzednie kopie. Sprawdzić zapis i odczyt małego pliku kontrolnego w katalogu projektu. W drugim przebiegu porównać jego sumę, usunąć tylko własny plik kontrolny.
2. Dla paczki odzyskiwania przewidziano gałąź `backup/zero-recovery-oit16-01` w publicznym repozytorium `maciejsieracki/Zero`. Po potwierdzeniu dostępności pobrać tę gałąź do osobnego katalogu. Sprawdzić manifest paczki, obecność skryptu, wszystkich części oraz narzędzi Python 3 i zstd. Z katalogu zawierającego skrypt uruchomić `python3 restore.py /workspace` przy braku kolizji z istniejącymi katalogami. Przy kolizji wybrać nowy pusty katalog docelowy. Nie nadpisywać starej pracy. Sam ten dokument nie potwierdza publikacji ani próby odtworzenia paczki.
3. Dalsze ścieżki lokalne są względem `/workspace/Zero`, chyba że zapisano inaczej. Jeżeli w paczce brakuje któregoś montażu, pobrać dokładny plik z odpowiedniego commitu poniżej. Sprawdzić SHA-256 i długość obrazu oraz audio. Źródła scen 13A i 13B w dotychczasowym środowisku były także w `/workspace/scratch/` pod nazwami z tabeli.
4. Najpierw odczytać `AGENTS.md`, `autobot/P1-P5.md`, `autobot/P1-rekwizyty.md`, `autobot/P3-grafiki.md` oraz `autobot/P3-usta.md`. Stan dawnych prób z `HANDOFF.md` i `PLAN_DZIALANIA.md` jest historyczny. Zachować jedną kolejkę i istniejący rejestr `autobot/REJESTR_TEMATOW.md`. Koordynator deleguje wykonanie i osobną ocenę różnym subagentom, odbiera dowody i raportuje. Nie odtwarzać cudzej tożsamości ani zleceń w toku na podstawie samych nazw plików.
5. Odtworzenie nie uruchamia workflow, publikacji, zegara, płatnych API ani Final Control. Publiczny odczyt repozytorium nie dowodzi dostępu do GitHub Secrets, ElevenLabs ani Seedance. Nie przenosić sekretów do paczki. Dawne zgody budżetowe dotyczą tylko swoich zleceń.

## Sprawdzone źródła Git i montaże

Podstawa dokumentacji i wcześniejszych scen to commit `7bc0eb599d913b8e95a37260aec667c549f95b43`. Korzystać z `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`, `docs/produkcja/NUMERACJA_SCEN_E01.md`, `docs/produkcja/ODCINKI_01_02_MONTAZ.md` oraz `docs/produkcja/ODCINEK_03/{README.md,SCENOPIS.md,KONTROLA_UJEC.tsv}`. Wersje poniżej zweryfikowano względem sum w Git.

| Scena i czas | Gałąź i commit | Plik w repozytorium |
|---|---|---|
| 12 v9 PL • 40,458 s | `backup/zero-sc12-v9` · `487b49dd7af77cc9d6011eadefaab0c53672d801` | `film12/SC12-v9-PL.mp4` |
| 13A v3 • 57 s | `backup/zero-sc13a-v3-sc13b-v2` · `043631383e2aba2ddf93654b7069110740230043` | `film13/ZERO-13A-v3.mp4` |
| 13B v2 • 21 s | ten sam commit co 13A | `film13/ZERO-13B-v2.mp4` |
| 14 R11 • 50 s | `backup/zero-sc14-r11` · `a193face42bfd687bc066a6d1d331f6bd726526c` | `film14/SC14-UJ17-R11.mp4` |
| 15 v4 • 68 s | `backup/zero-sc15-v4` · `31d56e01469c737b6d51599a5fe2574006eb8ff5` | `film15/SC15-PSE-68s-v4.mp4` |

Sumy SHA-256 plików z tabeli

```text
8632b15942b4487900ac9b99ca99095a4e08bf5bf1cd624855d022f7c848dab3  film12/SC12-v9-PL.mp4
5ad5f4de1a6803e18128415141b89ebe7354b043f758b27b25fc2b022dcf827f  film13/ZERO-13A-v3.mp4
8c33d301b0d1914df216cec3ed78dfd85314edefc72c64bade69bfe43af60533  film13/ZERO-13B-v2.mp4
68aac377fb0c69c201f8a829faf5ab7152d2eabf1147de883138aa2ebae5b459  film14/SC14-UJ17-R11.mp4
463a174635d36414c5a7fa73617f8364853c5f3bd13fa4b0c0e9b27a673da2d5  film15/SC15-PSE-68s-v4.mp4
```

Dla 12 użyć lokalnego `sync/SC12-v9-PL.mp4`, dla 14 `SC14/montaz12/SC14-UJ17-R11.mp4`, dla 15 `SC15/seedance/v2/edit/SC15-PSE-68s-v4.mp4`. Nazwa v4 dla 15 była ponownie użyta. Decyduje pełna suma powyżej. W 12 FC dotyczył v6, po nim powstała dogrywka „No co?” i zaakceptowane wyciszenie v9. Przy nowych zmianach emocji preferowane jest ponowne nagranie właściwym głosem. Przy korekcie warg nie zmieniać policzka, oczu, nosa ani tła. W 15 użyto jednego toru polskich głosów, bez głosów generatora i laptopów. Kontrola obejmuje rytm fraz, nie każdy fonem.

Do zliczenia części 1–2 użyć raz `media/film08/ZERO-01-PL.mp4` i `ZERO-02-PL.mp4`, odpowiednio 12 015 i 13 673 klatki. Obejmują już czołówkę, T−10 oraz T−7. Z pięcioma montażami z tabeli jest 31 363 klatki przy 24 kl./s, czyli 21 min 46,792 s bez niezamkniętego T−5. Nie dodawać osobno scen zawartych w montażu zbiorczym.

## T−5 • UJ14 • po SC12, przed 13A

T−5 oznacza pięć dni przed Dniem Zero. To istniejąca wstawka informacyjna, studio M08 jak w T−10. Nie określono stacji. Nie dodawać zmyślonego logo ani paska. Najnowsza propozycja to [rozmowa z dziennikarzem](T5-ROZMOWA.md) do zatwierdzenia. Rozmówcy siedzą obok siebie, patrzą na siebie, nie obracają głów. Dotychczasowy obraz przedstawia samą epidemiolożkę.

- Odtworzyć `audyt/src/T5.flac`, `T5.json`, `T5.md` i `T5FC.md` z tego samego katalogu. Oryginał dialogowy trwa 42,25 s z ciszą na część Karoliny. Aktywna wersja słów to „bardzo wysoka”. Krótszy odsłuch `T5/ZERO-T5-studio-12s25.wav` wycina 5,00–17,25 s bez zmiany próbek. Pauzy opisuje `T5/KARTA-T5-P2-R2.md`.
- Poprzedni montaż TV to `T5/seedance/tv-r2/T5-TV-12s25.mp4` (294 klatki, jeden plan ogólny, 12,25 s). Nie mylić z `mounted.mp4`, w którym opóźniony był ruch ust. Materiały kontrolne są w `T5/TV/R4`, `T5/M08`, `T5/T10.jpg`, a referencje M08 i EPIDEMIOLOG_50 w `audyt/src`.
- Zachować `T5/P2K/T5-Karolina-19s.mp4` i `T5/P2K/T5-TV-Karolina-P2.mp4` (31,25 s, 750 klatek, SHA-256 `1e3bca825a88e5ca76e4c63187b4c82aac2f214c9c7bd768d80a9834cd363a20`), kartę `P2-K.md`, model i skrypty `k.py`, `mix.py`, `verify.py`, materiały `T5/M16`, `atlas/K8/komplet`, wzorce SC14 i efekty użyte przez skrypty. Próba P2 po korekcie czarnego etui i kciuka przeszła niezależną kontrolę. To makieta ruchu, nie obraz docelowy.
- Wariant ciągłości do decyzji pokazuje oba SMS-y w historii rozmowy, wcześniejszy szpital „Wczoraj, 09:47” i późniejszy o gorączce „Wczoraj, wieczór”. Zapobiega to konfliktowi ze SC14. W T−5 Karolina siedzi na łóżku, używa lewej ręki, dwa sygnały i ton poczty bez głosu, potem telefon na lewe udo. W SC14 siedzi na podłodze i słyszy komunikat o niedostępnym numerze.
- Następny krok to akceptacja tekstu, chronologii i inscenizacji. Następnie uzgodnić nagranie trzech pytań, zmierzyć realny czas odpowiedzi i oddechów, uzupełnić P1 o drugie krzesło i dziennikarza, przygotować nową próbę P2. Po akceptacji P2 pokazać referencje i klatki do akceptacji przed produkcją. Planowane 19 s rozmowy i 19 s Karoliny zastępują dotychczasową próbę, nie sumować obu wersji.

## SC16 • UJ19 • OIT nocą

W produkcji to dawna scena 12, lokalizacja M14, 19 ujęć. Aga i Paweł. Odtworzyć `SC16/p2/` z nagraniami `E01-S12-001` do `013` (dla 005 użyć `005_v2`), kartą `KARTY_UJEC_scena12.md`, raportem `SC16-OIT-P1-P2.pdf`, plikami `timeline.json` i `timeline-card.json` oraz paczką `SC16-OIT-montaz.zip`.

| Wariant odsłuchu | Plik WAV | Czas |
|---|---|---|
| A • krótsze przerwy | `SC16-OIT-P2.wav` | 56,083 s |
| B • pełna karta | `SC16-OIT-karta.wav` | 80,500 s |

Te same 13 kwestii. Różnica 24,417 s wynika z pauz. Plik `SC16-OIT-dialogi.wav` to osobny wyciąg dialogowy, nie trzecia wersja montażu. Kontrola A potwierdziła pełny tekst. Nie przywracać nadmiarowego „Dobrze” Agi. Paweł w 003 i 007 brzmi zdrowiej niż w innych kwestiach. Do decyzji pozostają wariant tempa i ewentualna dogrywka tych dwóch wypowiedzi. Oba warianty mają na początku 7 s na plan sali i monitor. Dźwięki monitora jeszcze nie zostały dodane.

Po wyborze osi sprawdzić makietę i komplet czterech ścian M14 oraz położenie aparatury, monitora, przewodów, dłoni i łóżka. Przygotować animowaną próbę z wybranym dialogiem i EKG. Wymagana niezależna ocena i akceptacja przed zdjęciami. Potem kolejno T−1 (UJ21, mówi premier, Wolska milczy), SC17 (UJ20, szpital po śmierci Pawła o 4.14), SC18 (UJ22, Dzień Zero, język komunikatu WHO do uzgodnienia) oraz SC19 (UJ23, gazowiec, ostatnie 6 s czerni i ciszy).
