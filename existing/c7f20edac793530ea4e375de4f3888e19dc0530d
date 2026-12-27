# E01 — dogrania audio, runda 1 (ZERO-E01-AUDIO-015)

Data: 2026-12-07. Podstawa: ECHO-202 (zgoda na audio), ECHO-203 (zakres sc. 7 i 8, limit 600), ECHO-204 (dogrywać
brakujące i wadliwe od razu, w tym Q25; limit sesji 3000). Bez wideo i grafiki.

## 1. Jak nagrano

- Głos, model i ustawienia jak w dotychczasowych nagraniach tych scen (seria ECHO-104, `media/elevenlabs_nowe/spec_tts_E01_brakujace.json`):
  `POST /v1/text-to-speech/{voice_id}`, `eleven_v4`, `language_code=pl`, stability 0,5, similarity_boost 0,75, `mp3_44100_128`.
  Głosy: Marta = Alicja `ldzFb…`, dyżurna = Ania `F4S1Q…`, Vera = Luiza `C8ZVS…`, Dąbrowski = Matt `jGk1s…`,
  Aga = Kinga `hq1SD…`, Karolina = Natalia `AwWFx…`, Paweł = Jarosław `ihTsq…`, Lekarz z Berlina = Liam `4uhvF…`.
  Źródła są zgodne (spec, `E01_elevenlabs_instrukcja.md` sek. 2.6, README nagrania Marty ECHO-112, OCENA UJECIA-014 R2.2b).
  Historia właściciela (`indeks.json`) ma te same głosy, model i stability (inny endpoint: Flows/dialog). Wszystkie sąsiednie
  kwestie w tych scenach pochodzą z serii ECHO-104, więc obowiązuje jej konfiguracja.
- Tekst: pole TEKST DO WKLEJENIA (`E01_elevenlabs_kwestie.txt`). S06-006 z „Z Piotrem też.” (ECHO-111) i wymową „Ares cztery”, „Esa” (WY-02).
  S07-005: „wu-ha-o” (WY-01).
- **Odstępstwo:** przy kontekście `previous_text`/`next_text` (jak w ECHO-104) generator ucinał końcówkę w 8 z 14 prób.
  Bez kontekstu: 0 ucięć na 13 prób. Głos, model i ustawienia się nie zmieniły. Wybór próby: kolumna „Próby”.
- Kontrola na GOTOWYM pliku: pomiar (mono 48 kHz, ramki 10 ms, mowa = ≥3 ramki > −35 dBFS) i STT `scribe_v1`.
- Skrypt: `media/elevenlabs_nowe/E01/gen_dogrania_sc7_sc8_r1.py`. Log: `media/elevenlabs_nowe/E01/DOGRANIA_sc7_sc8_r1_koszt_log.json`.
  Pliki: `E01-<ID>_v2.mp3` (wybrana próba) i `E01-<ID>_v2_probaN.mp3` (wszystkie próby). Stare pliki zostały bez zmian.

## 2. Wyniki

Mowa stara/nowa w sekundach; przy Q25 zamiast starej długości podano cel z inwentarza, bo stary plik miał cudzy głos.

| ID | Postać | Próby (wybrana) | Mowa stara → nowa [s] | Różnica | Ost. 10 ms [dBFS] | Cisza na końcu [s] | Treść (STT) |
|---|---|---|---|---|---|---|---|
| S06-006 | Marta | 1 (1) | 4,57 → 5,88 | +1,31 | −51,7 | 0,04 | OK, pełna z „Z Piotrem też.” |
| S06-003 | Marta | 1 (1) | 0,39 → 0,43 | +0,04 | −58,5 | 0,08 | OK |
| S06-001 | dyżurna | 3 (2) | 3,47 → 3,67 | +0,20 | −83,7 | 0,06 | **„pilny”/„pilne” niejednoznaczne** (STT raz tak, raz tak; stary plik: „pilny”) |
| S06-002 | Marta | 1 (1) | 1,23 → 1,21 | −0,02 | −63,7 | 0,07 | OK |
| P2-005 | Dąbrowski | 1 (1) | 1,80 → 1,84 | +0,04 | −76,5 | 0,06 | OK |
| P2-008 | Vera | 3 (3, bez kontekstu) | 1,99 → 2,46 | +0,47 | −79,9 | 0,19 | OK |
| P2-012 | Dąbrowski | 3 (3, bez kontekstu) | 2,85 → 2,96 | +0,11 | −83,1 | 0,25 | słowa OK; **STT: „Wiera”** (oczekiwana wymowa „Wera”) |
| P2-013 | Vera | 2 (2, bez kontekstu) | 2,69 → 2,77 | +0,08 | −83,2 | 0,21 | OK |
| P2-006 | Vera | 3 (3, bez kontekstu) | cel 0,40 → 0,37 | — | −73,2 | 0,16 | OK (próba 2: „Co? Co?” odrzucona) |
| P3-003 | Aga (19) | 2 (2, bez kontekstu) | cel 0,70 → 0,93 | — | −83,0 | 0,23 | OK |
| P3-004 | Vera | 2 (2, bez kontekstu) | cel 0,40 → 0,49 | — | −69,8 | 0,12 | OK |
| S07-002 | Aga | 1 (1, bez kontekstu) | cel 0,40 → 1,05 | — | −83,4 | 0,26 | OK |
| S09-005 | Marta | 1 (1, bez kontekstu) | cel 1,50 → 1,04 | — | −72,4 | 0,24 | OK |
| S09-008 | Karolina | 1 (1, bez kontekstu) | cel 0,50 → 0,85 | — | −56,5 | 0,10 | OK |
| S12-005 | Paweł | 3 (z 2, przycięta) | cel 0,60 → 0,54 | — | −89,6 | 0,20 | OK; próby 1 i 2: „Co? Co?”, próba 3 ucięta. Plik `_v2` = próba 2 przycięta w ciszy po pierwszym „Co?” (zanik do −80 dBFS przy 0,87 s, cięcie przy 1,00 s) |
| S07-005 | Lekarz | 1 (1, bez kontekstu) | 5,33 → 5,41 | +0,08 | −73,5 | 0,11 | OK; „wu-ha-o”: przewężenie i szum przed samogłoską, potem przerwa „h” (3,19–3,29 s) i „a”, „o” — do odsłuchu WY-03 |

- Wszystkie 16 plików `_v2` mają ostatnie 10 ms < −50 dBFS, wcześniej zanik bez skoku > 21 dB na ramkę i brak ucięcia na początku.
- A-04 (cisza ≥ 0,1 s na końcu) nie jest spełnione w 5 plikach (0,04–0,08 s). Wybrzmienie jest pełne, a ciszę można dołożyć w montażu bez szkody.
- Okna ust w kartach trzeba przeliczyć dla S06-006 (+1,31 s; UJ9-10 przy starcie 1,50 s kończy mowę przy 7,38 s, więc klip 8 s się mieści), P2-008 (+0,47 s) i wszystkich kwestii Q25.

## 3. Kredyty

- Według nagłówków `character-cost`: 803. Według licznika konta: 49 569 → 50 387 = **818** (przyjęte).
- Zakres pierwotny (ECHO-203: S06-006, -003, -001, P2-012, -008, -005, ze sprawdzaniem STT): 466 ≤ 600.
- Cała sesja: 818 ≤ 3000. Liczba prób TTS: 29.

## 4. Pominięte (zależą od otwartej decyzji)

- P2-016: język Very (decyzja 7, wariant norweski). [ECHO-318: zamknięte — po polsku, bez napisów; nagranie PL zostaje.]
- P3-015 „Tak.” i P3-022 „Co?” (Q25): gabinet K14–K25, w scenariuszu było „po norwesku”. [ECHO-319: zamknięte — gabinet po polsku, bez napisów; scenariusz zmieniony, nagrania PL zgodne.]
- P2-015 i P2-017: mała Aga (głos i język). [ECHO-318: język zamknięty — po polsku.]
- S06-005 Tomek: decyzja 4; nagranie istnieje, więc to nie jest brak.
- P2-005 i P2-012 nagrano głosem Matt, jak pozostałe kwestie P2. Jeśli decyzja 8 zmieni głos Dąbrowskiego, trzeba je nagrać ponownie.

## 5. Kryterium binarne

Wymagania: nowy plik z pełnym tekstem, końcówka < −50 dBFS, właściwy głos, kredyty ≤ 600 / ≤ 3000.
**FAŁSZ (ściśle).** Końcówki, głosy i kredyty spełniają wymagania we wszystkich 16 plikach. W S06-001 STT nie rozstrzyga
„pilny”/„pilne” mimo trzech wykorzystanych prób, więc treści nie można uznać za potwierdzoną bez odsłuchu.
Dodatkowo do odsłuchu: wymowa „Vera” w P2-012 i „wu-ha-o” w S07-005 (WY-03).
