# ZERO-INTEG-001-skrypt-rest-seedance-elevenlabs

WYZWALACZ:  ECHO-069 (2026-12-05): Podejscie 2 — lokalny skrypt Pythona na czystym REST API, zeby orkiestrowac generowanie Seedance 2.5 i ElevenLabs.
GOAL:       Istnieje zweryfikowany, przetestowany na lokalnym serwerze skrypt `narzedzia/zero_gen/` (Seedance 2.5 przez REST BytePlus ModelArk i ElevenLabs tekst na mowe) z domyslnym DRY-RUN, limitem kosztu i runbookiem dla wlasciciela.
KONIEC:     PRAWDA gdy scenariusze S-I1..S-I7 z `autobot/SCENARIUSZE.md` (sekcja "Temat ZERO-INTEG-001-skrypt-rest-seedance-elevenlabs") przechodza.

WEJSCIA: `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md` (sek. 8(b), 9; zatwierdzony), `zestawienie_api_mcp.md`, `docs/research/ZERO-RESEARCH-002-*/seedance.md`, `autobot/DECYZJE.md` (ECHO-027, -030, -031, -048, -062, -066, -069); siec: oficjalna dokumentacja ElevenLabs (elevenlabs.io, api.elevenlabs.io) i BytePlus (docs.byteplus.com) tylko do odczytu, z data i URL.

ZADANIE: Utworz skrypty i runbook wg S-I1..S-I7. Specyfikacja wejsciowa (JSON) opisuje: id klipu, scene, prompt EN, czas, proporcje, rozdzielczosc, referencje (obrazy, audio, wideo: sciezki lub URL), klatke startowa i koncowa, flage generate_audio, wariant stylu (REALISTYCZNY/ANIME wg ECHO-059), seed oraz liste kwestii audio (id, voice_id, tekst, model, ustawienia, plik wyjsciowy). Testy tylko na lokalnym serwerze udajacym API. Pisz pliki etapami.

REGULA PRZECIW SAMOOSZUKIWANIU:
 - Zakaz twierdzen z pamieci o API: tylko zatwierdzone badania (docs/research) i oficjalna dokumentacja z URL i data albo NIEPOTWIERDZONE; zakaz nowych faktow kanonu (G2, G3); zakaz sekretow; zakaz kont, kluczy i realnych wywolan API; zakaz edycji poza allowlista; zywe pliki (DECYZJE.md, SCENARIUSZE.md, REJESTR_TEMATOW.md) cytuj po identyfikatorach, bez hashy.

PROCEDURA NAPRAWCZA PRZY FAIL: Evaluator numeruje zarzuty; Operator odpowiada PRZYJMUJE/ODRZUCAM z dowodem; po werdykcie NAPRAW poprawia tylko wskazane miejsca.

ALLOWLISTA:
  - `narzedzia/zero_gen/zero_gen.py`
  - `narzedzia/zero_gen/seedance_client.py`
  - `narzedzia/zero_gen/elevenlabs_client.py`
  - `narzedzia/zero_gen/budget_guard.py`
  - `narzedzia/zero_gen/spec_schema.md`
  - `narzedzia/zero_gen/tests/test_mock.py`
  - `narzedzia/zero_gen/README.md`
  - `docs/produkcja/integracja/RUNBOOK_wlasciciel.md`
ZAKAZANE BEZWZGLEDNIE: `scenariusze/`, `autobot/`, `docs/analiza/`, `docs/research/`, pozostale pliki `docs/produkcja/`, pliki wejsciowe, polecenia git zmieniajace stan (poza Integration), sekrety, konta, klucze, realne wywolania API i generowanie.

MIEJSCE PRACY: `narzedzia/zero_gen/`, `docs/produkcja/integracja/`
BAZA:          HEAD galezi roboczej
OBIEG:         Operator -> Evaluator (10 punktow) -> Obrona -> Final Control (per zarzut) -> Integration
RUNDA: rundy 1-3 z 3, Sonnet 5.5 (ECHO-042).
