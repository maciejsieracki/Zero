# ZERO-RESEARCH-009-seedance-elevenlabs-krok-po-kroku

WYZWALACZ:  ECHO-066 (2026-12-05): wlasciciel dostarczyl opis trzech sciezek polaczenia Seedance 2.5 z ElevenLabs i zlecil instrukcje krok po kroku (Seedance 2.5 + Lip Sync w ElevenLabs).
GOAL:       Istnieje zweryfikowana instrukcja `docs/research/ZERO-RESEARCH-009-seedance-elevenlabs-krok-po-kroku/instrukcja.md`: krok po kroku cztery sciezki laczenia Seedance 2.5 z ElevenLabs (w tym Lip Sync), z wejsciami, wyjsciami, limitami, kosztami i polskim jezykiem, z weryfikacja twierdzen wlasciciela w zrodlach pierwotnych, pytaniem ABC o sciezke i bez rankingu.
KONIEC:     PRAWDA gdy scenariusze S-R37..S-R41 z `autobot/SCENARIUSZE.md` przechodza (sekcja "Temat ZERO-RESEARCH-009-seedance-elevenlabs-krok-po-kroku"). Zadna zmiana poza allowlista.

WEJSCIA: `autobot/DECYZJE.md` (ECHO-027, -036, -046, -047, -048, -059, -062, -066: cytaty i odczyty); zatwierdzone badania `docs/research/ZERO-RESEARCH-001..008-*` (tylko odczyt; zwlaszcza dzwiek, polski, API/MCP, Seedance w zestawieniu zbiorczym); siec: WebSearch (tryb "extended" dla niszowych faktow) i WebFetch na stronach dostepnych bez logowania (dokumentacja i blog ElevenLabs, dokumentacja ByteDance/BytePlus/Seedance, strony posrednikow).
Twierdzenia wlasciciela do sprawdzenia (zrodla rzedu 4, nie fakty): (1) ElevenLabs zintegrowalo Seedance 2.5 (w tym Flash i Video Edit) w ElevenCreative/Flows i API; (2) Seedance 2.5 przyjmuje do 10 plikow audio, 30 obrazow i 10 klipow jako referencje; (3) wgrane audio sluzy jako referencja brzmienia/rytmu, a model nadal syntetyzuje sciezke, przy jezyku spoza wspieranych mozliwe znieksztalcenia; (4) platformy posredniczace wpinaja API ElevenLabs; (5) zalecana droga dla polskiej dykcji: wideo z Seedance, potem ElevenLabs Lip Sync ze sciezka glosowa ElevenLabs; (6) funkcja "Chimera" w ElevenCreative utrzymuje spojny glos postaci.

ZADANIE: utworz plik `docs/research/ZERO-RESEARCH-009-seedance-elevenlabs-krok-po-kroku/instrukcja.md` (po polsku; nazwy techniczne bez diakrytykow). Struktura: 1. naglowek (data 2026-12-05, zakres, legenda rzedow zrodel i oznaczen POTWIERDZONE/NIEPOTWIERDZONE/SPRZECZNE/BRAK DANYCH); 2. weryfikacja twierdzen wlasciciela (tabela: twierdzenie, wynik, zrodlo pierwotne, cytat); 3. sciezki A-D z numerowanymi krokami (konto i plan, wejscia, ustawienia, generowanie, eksport; formaty, limity, koszty/kredyty); 4. polski, lip-sync i os ms/24 fps; 5. co plik sceny musi dostarczyc dla kazdej sciezki (styl A/B z ECHO-059) i pytanie ABC o sciezke; 6. sprzecznosci i luki; 7. zrodla (URL, data, rodzaj, wersja produktu, rzad, status odczytu). Plik pisz etapami. Zakaz rankingu i wyboru narzedzia (ECHO-027).

REGULA PRZECIW SAMOOSZUKIWANIU:
 - Zakaz twierdzen z pamieci; kazde twierdzenie z URL i data; niezalezne strony zablokowane w sesji = odczyt posredni (oznacz), nie zmyslaj tresci.
 - Zakaz zakladania kont i kluczy, wywolan API, generowania wideo/audio, instalacji; zakaz sekretow.
 - Zakaz edycji plikow poza allowlista i RESEARCH-001..008.

PROCEDURA NAPRAWCZA PRZY FAIL: Evaluator numeruje zarzuty; Operator odpowiada PRZYJMUJE/ODRZUCAM z dowodem; po werdykcie NAPRAW poprawia tylko wskazane miejsca.

ALLOWLISTA:
  - `docs/research/ZERO-RESEARCH-009-seedance-elevenlabs-krok-po-kroku/instrukcja.md` (nowy plik)
ZAKAZANE BEZWZGLEDNIE: `scenariusze/`, `autobot/`, `docs/analiza/`, `docs/produkcja/`, `docs/audiobook/`, `docs/proces/`, `docs/przeglad-2026-11-27/`, `docs/rozbieznosci/`, `docs/research/ZERO-RESEARCH-001..008-*` (tylko odczyt), polecenia git zmieniajace stan (poza rola Integration), sekrety, konta, klucze, API.

MIEJSCE PRACY: `docs/research/ZERO-RESEARCH-009-seedance-elevenlabs-krok-po-kroku/`
BAZA:          HEAD galezi roboczej
OBIEG:         Operator -> Evaluator (10 punktow) -> Obrona -> Final Control (per zarzut) -> Integration
RUNDA: rundy 1-3 z 3, Sonnet 5.5 (ECHO-042).
