# RAPORT GEN SC8 (ECHO-322, wariant A, Operator)

Status: 16 z 16 klipów, każdy za pierwszym podejściem. Klipy niezatwierdzone do czasu Evaluatora i FC.

## Krok 1: „Co?” Tomka
Nowy plik `media/elevenlabs_nowe/E01/E01-S06-005_v2.mp3` (obok innych nagrań sceny 8; stare bez zmian). Ten sam głos, tekst ze znacznikiem emocji i ustawienia (stability 0,5, similarity 0,75) co „Co?” ze sceny 3. Koszt: 15 kredytów ElevenLabs (nagłówek odpowiedzi), log `E01-S06-005_v2_koszt_log.json`, skrypt `gen_S06-005_v2.py`.
Pomiar: długość pliku 0,91 s, mowa netto 0,39 s (0,04-0,43 s; cel był 0,5 s, okno UJ9-09 to 0,63 s), surowo −31,9 LUFS. Plik surowy jak inne nagrania; do −20,5 LUFS dociąga go miks (wymiana w osi poza zleceniem).

## Krok 2: klipy (480p, bez dźwięku z generatora, kolejno po jednym)
Kolejność: UJ9-08, 03, 07, 13, 14, potem pozostałe 11. Każde wywołanie z `--limit-usd` równym kosztowi klipu plus 0,03-0,05. Koszt = tokeny × 7 USD/mln.

| ID | czas (s) | koszt USD |
|---|---|---|
| UJ9-01 | 4,04 | 0,272 |
| UJ9-02 | 8,04 | 0,541 |
| UJ9-03 | 7,04 | 0,474 |
| UJ9-04 | 5,04 | 0,339 |
| UJ9-05 | 9,04 | 0,608 |
| UJ9-06 | 11,04 | 0,743 |
| UJ9-07 | 6,04 | 0,406 |
| UJ9-08 | 5,04 | 0,339 |
| UJ9-09 | 4,04 | 0,272 |
| UJ9-10 | 8,04 | 0,541 |
| UJ9-11/12 | 7,04 | 0,474 |
| UJ9-13 | 6,04 | 0,406 |
| UJ9-14 | 6,04 | 0,406 |
| UJ9-15 | 4,04 | 0,272 |
| UJ9-16 | 4,04 | 0,272 |
| UJ9-17 | 4,04 | 0,272 |

Suma wideo: 6,64 USD (98 s zamówione; wg stawki 6,615 USD). Pięć ryzykownych (UJ9-03, 07, 08, 13, 14): 2,03 USD. Audio: 15 kredytów. Limit 7,50 USD dotrzymany.

ffprobe: wszystkie klipy 854x480, wyłącznie strumień wideo (brak audio), czasy zgodne z zamówionymi (+0,04 s kontenera). Rozmiary 1,0-2,7 MB.

## Błędy i uwagi
- Pierwsze wywołanie UJ9-08 poszło z dodatkowym, ignorowanym przez skrypt przełącznikiem `--help`, więc wystartowało zanim zrobiłem osobny dry-run (dry-run bez `--generuj` uruchomiłem zaraz po; kod 0). Polecenie i limit 0,40 USD były zgodne ze zleceniem; żadnego klipu nie powtarzano.
- Pliki `*.task.json` (odpowiedzi generatora z podpisanym, czasowym adresem pobrania) zostały poza commitem; tokeny i koszty są w tabeli.
- `autobot/DECYZJE.md` (plik wspólny) nie edytowany; koszt tylko tutaj.
- Bez blokad i odmów środowiska.
