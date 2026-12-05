# ZERO-PAKIET-026-instrukcja-elevenlabs-e01

WYZWALACZ:  ECHO-067 (2026-12-05): wlasciciel zlecil konkretna instrukcje generowania audio w ElevenLabs dla E01, ze wszystkimi kwestiami i jego poprawkami, zeby generowac audio przed wideo; ECHO-036 (ms), ECHO-046 (synchro tekstow), ECHO-047 (warstwa wykonania), ECHO-062 (glosy przez ElevenLabs), ECHO-068 (caly kontekst sytuacji i roli w instrukcji glosu), ECHO-048 (Seedance 2.5).
GOAL:       Istnieja dwa zweryfikowane pliki: `docs/produkcja/audio/E01_elevenlabs_instrukcja.md` (kroki operacyjne ElevenLabs, glosy postaci, ustawienia, nazewnictwo, kontrola, tabela zbiorcza) i `docs/produkcja/audio/E01_elevenlabs_kwestie.txt` (wszystkie wypowiedzi E01 jako gotowe do wklejenia bloki z warstwa wykonania i czasem w ms), zgodne ze scenariuszem E01 (tekst doslownie), decyzjami ECHO-050..065 tam, gdzie dotykaja E01, i z oficjalna dokumentacja ElevenLabs.
KONIEC:     PRAWDA gdy scenariusze S-V1..S-V7 z `autobot/SCENARIUSZE.md` (sekcja "Temat ZERO-PAKIET-026-instrukcja-elevenlabs-e01") przechodza oraz S-D1..S-D3 i S-D5 z sekcji pakietu w czesci dotyczacej spojnosci i zakresu. Zadna zmiana poza allowlista.

WEJSCIA (tylko odczyt; hierarchia: scenariusz E01 rank 1 > decyzje ECHO > pliki UJ i pakiet):
 - `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`, `MANIFEST.sha256`;
 - `autobot/DECYZJE.md`: ECHO-027, -030, -031, -036, -046, -047, -048, -050..067 (cytaty i odczyty);
 - `docs/produkcja/ujecia/UJ02..UJ23` (kwestie, czasy; UJ07, UJ09, UJ15, UJ19 sa w toku rund: tekst kwestii bierz ze scenariusza, a czasy z UJ z adnotacja) oraz `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` (Scena 1: os w ms);
 - `docs/produkcja/pakiet/A03_biblia_postaci.md`, `A04_arkusze_glosow.md`, `A07_biblia_dzwieku.md` (zatwierdzone), `E01_rejestr_decyzji_kanonicznych.md` (w toku, tylko odczyt);
 - `docs/audiobook/ZERO-AUDIO-001-e01-audiobook/` (jesli zawiera podzial kwestii i postaci: tylko jako odniesienie);
 - badania `docs/research/ZERO-RESEARCH-002-*` (audio i polski), `-005-*`; materialy w /tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/ (przed odczytem `find -size 0`) i /root/.claude/uploads/3337db06-529b-5b00-81d6-a0a7013a451d/ (07_podtekst_dialogowy, noty techniczne i reżyserskie);
 - siec: WebSearch/WebFetch wylacznie do oficjalnej dokumentacji ElevenLabs (modele, znaczniki emocji i pauz, ustawienia glosu, Voice Design, formaty eksportu, limity, polski) — z data i URL; nie zaklada kont, nie wywoluje API.

ZADANIE: (1) `E01_elevenlabs_kwestie.txt`: lista wszystkich wypowiedzi E01 w kolejnosci scen; kazdy blok: ID, scena i numer linii scenariusza, postac, glos (symbol z .md), tekst doslowny PL, "tekst do wklejenia" (z ewentualnymi znacznikami ElevenLabs, jawnie oddzielony), KONTEKST (scena, miejsce i moment T, kto slyszy i z jakiej odleglosci, kwestia poprzednia i nastepna, relacja rozmowcow, rola i funkcja postaci, co postac wie i czego nie wie, intencja i stawka, stan fizyczny i emocjonalny, czy ukrywa uczucia, rejestr i formalnosc, srodowisko akustyczne i kanal; ECHO-068) oraz warstwa wykonania (wymowa, tempo i pauzy, akcent, tembr, emocja i podtekst, sytuacja), docelowy czas w ms (zrodlo lub WYLICZENIE), pole ZMIANA KANONICZNA (ECHO albo "bez zmian"), nazwa pliku wyjsciowego. (2) `E01_elevenlabs_instrukcja.md`: naglowek (ID, data 2026-12-05, zakres, zrodla z hashami, legenda), zasady stale, glosy postaci (opis Voice Design, kryteria wyboru z biblioteki, akcent), kroki operacyjne ElevenLabs (S-V5), tabela zbiorcza kwestii (ID, postac, linia, czas ms, plik), kontrola jakosci (checklista), sekcja "Zmiany z Twoich decyzji w E01" (ktore ECHO dotykaja E01 i jak), pytania ABC dla wlasciciela (konto i plan, wybor glosow, kolejnosc generowania), luki i "Co jeszcze dolozyc". Pisz pliki etapami (scena po scenie); plik .txt moze byc dlugi.

REGULA PRZECIW SAMOOSZUKIWANIU:
 - Zakaz zmiany tekstu kanonicznego i dopisywania faktow (G2, G3); elementy od rezysera = PROPOZYCJA; sprzecznosci zrodel z dwoma cytatami, nierozstrzygane.
 - Zakaz twierdzen o ElevenLabs z pamieci: tylko oficjalna dokumentacja z URL i data albo NIEPOTWIERDZONE; tylko najnowsze wersje modeli (ECHO-030/031); zakaz twierdzen o Seedance spoza zatwierdzonych badan.
 - Zakaz rankingu glosow i narzedzi (ECHO-027), zakaz wyboru konkretnego glosu z biblioteki za wlasciciela.
 - Zakaz kont, kluczy, wywolan API, generowania audio i wideo, instalacji; zakaz sekretow; zakaz edycji poza allowlista.
 - NIE wpisuj hashy plikow zywych (DECYZJE.md, SCENARIUSZE.md, REJESTR_TEMATOW.md, plikow w rundach); cytuj je po identyfikatorach; hashe plikow stalych (scenariusz, MANIFEST, raporty ANALIZA-003: raport 785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e, tabela 2126bfb0cc8a01916201121b6548ffdc69e3710ec964a233aa4cd0b5c846e8c3) przelicz tuz przed oddaniem.

PROCEDURA NAPRAWCZA PRZY FAIL: Evaluator numeruje zarzuty (miejsce, punkt listy, reprodukcja); Operator (w obronie) odpowiada PRZYJMUJE/ODRZUCAM z dowodem; po werdykcie NAPRAW poprawia tylko wskazane miejsca.

ALLOWLISTA:
  - `docs/produkcja/audio/E01_elevenlabs_instrukcja.md` (nowy plik)
  - `docs/produkcja/audio/E01_elevenlabs_kwestie.txt` (nowy plik)
ZAKAZANE BEZWZGLEDNIE: `scenariusze/`, `autobot/`, `docs/analiza/`, `docs/research/*`, `docs/audiobook/`, `docs/proces/`, `docs/przeglad-2026-11-27/`, `docs/rozbieznosci/`, inne pliki `docs/produkcja/` (tylko odczyt), pliki wejsciowe, polecenia git zmieniajace stan (poza rola Integration), sekrety, konta, klucze, API.

MIEJSCE PRACY: `docs/produkcja/audio/`
BAZA:          HEAD galezi roboczej
OBIEG:         Operator -> Evaluator (10 punktow) -> Obrona -> Final Control (per zarzut) -> Integration
RUNDA: rundy 1-5 z 5 (pakiet, ECHO-048 15A: PASS z uwagami dla zarzutow czysto kosmetycznych po rundzie 3), Sonnet 5.5 (ECHO-042).
