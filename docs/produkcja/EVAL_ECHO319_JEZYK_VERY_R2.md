# EVAL ECHO-319, runda 2: język Very i Agi

**Werdykt: PWN** (jedna poprawka lokalna, bez nowej rundy merytorycznej).

## Grep i diff (przed lekturą protokołu)
- Scenariusz, UJ11/UJ15, KARTY P3/P4, instrukcja ElevenLabs, A03/A04/A07: ślady poza sc. 1 i sc. 7 są oznaczone („było”, ZAMKNIĘTE, ODPADA) albo dotyczą sc. 7 (ECHO-318).
- Diff HEAD~1..HEAD: tylko zamierzone zmiany (usunięcie wariantów NO, adnotacji, statusy). Nowych faktów brak. Kopie `_jezyk4` zgodne z HEAD~1.
- RD-K10 spójne z ECHO-147/318/319; liczniki 11+1+49=61, 3+5+41=49.
- Wyjątek sc. 1 („Nå er alt over.”, ECHO-109) nietknięty.

## Usterka (aktywna instrukcja, nie historia)
`docs/produkcja/audio/E01_elevenlabs_kwestie.txt`, nagłówki symboli, nadal każą generować po norwesku:
- G-VERA-P3 (l. 168, 171): „norweski do córki”, „W gabinecie po norwesku”.
- G-VERA-P4 (l. 175-176): „norweski (SC L900)”, prompt „Native Norwegian”.
- G-AGA-19 (l. 216-219): „norweski w scenie pakowania”, „switches quietly to Norwegian”.
Instrukcja `.md` ma te same miejsca poprawione, więc pliki się rozjeżdżają. Dodatkowo l. 161-164 (sc. 7, Vera P2) bez adnotacji ECHO-318; poza zakresem, do uporządkowania razem.

## „Moje.” (E01-P4-001)
Spec: tekst „Moje.”, `pl`, mp3 0,68 s; brak STT i odsłuchu. Protokół oznacza to poprawnie jako „do odsłuchu właściciela”. Inwentarz (l. 148) ma jeszcze „BRAK”; zgodne ze stanem, wymaga aktualizacji po odsłuchu.

## Kontrole
`macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: kod 0.

## Wymagane
Poprawić 3 nagłówki symboli w `kwestie.txt` (jak w instrukcji), zachować kopię `_jezyk5`.
