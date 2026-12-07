# OCENA — ZERO-E01-PROCES-013 (rejestr błędów i checklisty), runda 1

Evaluator niezależny (adwokat diabła). Data: 2026-12-07. Oceniany commit: `a790533`.
Pliki: `docs/produkcja/REJESTR_BLEDOW_E01.md`, `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`,
`docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md` (§10),
`docs/produkcja/wideo/INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§20).

## Werdykt: **PASS-WITH-NOTES**

Rejestr i checklisty obejmują wszystkie błędy zgłoszone przez właściciela w ECHO-150…201 i błędy z ocen scen 5, 6, T−10,
referencji sali, miksu i części. Każdy nowy wpis ma regułę, test z progiem i narzędziem oraz źródło, które istnieje
w repo. Są cztery usterki spójności i dwie luki w treści. Żadna nie blokuje, ale Operator powinien je poprawić
w rundzie 2 (koszt 0, te same pliki).

## 1. Pokrycie ECHO-150…201 (sprawdzone samodzielnie)

Przeczytałem każde ECHO 150–201 i wypisałem uwagi właściciela o błędach. Każda ma wpis:
150/151/152 → B-152, B-176, B-180; 155 → B-034…049; 156 → B-185, B-217; 157 → B-220; 158 → B-187, B-189;
159/166/169 → B-219; 160/164/167/170 → B-182; 161/163 → B-221; 162 → B-222; 165/173 → B-200; 172 → B-209;
175/177 → B-190…B-192; 176 → B-208; 178 → B-205; 179 → B-218; 180 → B-197…B-199; 182 → B-183; 183 → B-196;
184 → B-200, B-201, B-209, B-216; 185/188 → B-202; 189 → B-207; 190 → B-193, B-206; 193 → B-201, B-207;
194 → B-210, B-212; 195 → B-211, B-213; 197 → B-215; 198/200 → B-226; 199 → B-202…B-204.

Sprawdziłem też listę Operatora „bez uwagi o błędzie” (152, 153, 154, 168, 171, 174, 181, 186, 187, 191, 192, 196, 201).
Nie ma tam pominiętej uwagi właściciela o błędzie. Pasek WHO (186) jest w B-210, wybór dżingla (192) w B-206,
a rampa dżingla (193) w B-201. Są dwa zastrzeżenia (pkt N5 i N6 niżej):
- **Uśmiech prezenterki (Q31):** `OCENA_wideo_T10_v1.md` K3(b) ocenił go jako błąd („uśmiech razi”), ale właściciel go zostawił
  (ECHO-193 i 196, Q31 = A). Rejestr nie zapisuje tego wyjątku. Nowy agent może go znowu zgłosić jako FAIL albo zlecić płatną poprawkę.
- **ECHO-201:** reguła „zdjęcia przez API GPT, płatnie tylko wideo” nie jest punktem kontrolnym. K-33 sprawdza tylko test na
  jednym obrazie i koszt.

## 2. Próbka wpisów B-182…B-226 (20 wpisów)

Sprawdziłem źródło i test w 20 wpisach: B-182, 183, 185, 187, 190, 191, 194, 195, 196, 197, 201, 202, 203, 204, 206, 209, 211, 214, 223 i 226.
Wszystkie pliki źródłowe istnieją, a liczby się zgadzają. Przykłady:
- 0,878× i ok. 3 Hz (`OCENA_wideo_T10_v1.md` K3a);
- 0,55 s ust bez dźwięku (`OCENA_wideo_scena6_v1.md` K2);
- przerwy 1,30 / 1,05–1,12 s (tamże, K3);
- −11 dB i 20 ms (`OCENA_wideo_T10_v3.md`);
- 16,4 / 17,7 / 27,3 / 33,8 LU oraz −28,0 / −20,6 LUFS (`POMIAR_poziomow_E01_sc0-6.md`);
- −1,09 / −1,88 dBTP (`OCENA_czesci_E01_v2.md`);
- klatka 363 = 85 ms (tamże);
- +40 px i −6 px (`OCENA_referencji_sali_pelnej_runda1.md`);
- −560 / −690 ms (`KONTROLA_czasow_T10.md`);
- `zloz_audio_scen.py` (Uwaga 3).

Wszystkie testy są mierzalne i mają próg oraz narzędzie: ffmpeg/ebur128, SSIM, numpy, wycinek ×N z liczeniem albo regresja.
Nie znalazłem testu, który byłby ogólnikiem.

## 3. Wartości liczbowe vs decyzje — zgodne

| Wartość | Zgodna decyzja |
|---|---|
| Mowa −20,5 LUFS ±1 | ECHO-199 |
| Muzyka −18,8 / −23,2 dB względem pliku | ECHO-184 |
| TP ≤ −1 dBTP, bez limitera | ECHO-199 |
| Odpowiedź w dialogu ≤ 1,0 s | ECHO-172, 176 |
| Rozbieżność czasów ≤ 40 ms | ECHO-180 |
| WHO = „wu-ha-o” | ECHO-189 |
| Części ok. 4 min, pełna jakość, bez limitu 25 MB, ≤ 90 MB w repo | ECHO-198, 200 |
| Generowanie przez API GPT (sekcja 5a, §10) | ECHO-201 (patrz N6) |

Zastrzeżenie: patrz N3 (scena 1).

## 4. Spójność B ↔ checklista (własny skrypt w Pythonie)

- Rejestr ma 226 wpisów B-001…B-226, bez luk i bez duplikatów. Każdy B ma co najmniej jeden istniejący punkt kontrolny.
  Każdy B wymieniony w checkliście istnieje w rejestrze. Wszystkie ID z „10 najczęstszych” istnieją.
- `git diff a790533~1 a790533`: usunięto tylko 6 wierszy. Każdy wrócił jako wersja rozszerzona: B-135 i A-16 z oznaczeniem
  „ZASTĄPIONY”, wiersz „Razem”, zdanie o pokryciu 181 → 226 oraz wiersze pokrycia B-135, B-152, B-155 i B-180 z dodanymi punktami.
  Nie usunięto żadnego dawnego wpisu.

## 5. Allowlista i sekrety

Commit zmienia dokładnie 4 pliki z allowlisty: 322 dodane wiersze, 8 zmienionych. Nie znalazłem sekretów, kluczy ani tokenów.

## 6. Czytelność dla nowego agenta

Sekcje 5a–5h i „10 najczęstszych błędów E01” mają treść wprost: progi, wzorce liczbowe i odsyłacze. Nie ma odwołań
„jak wcześniej” bez treści. Jedyne „jak K-19” odsyła do istniejącego punktu.

## Uwagi do poprawy (runda 2, Operator, koszt 0)

- **N1 (błąd w tabeli pokrycia checklisty):** w wierszach B-196, B-197, B-204 i B-215 trzecia kolumna zawiera źródła
  zamiast punktów kontrolnych. Poprawnie: B-196 → W-31; B-197 → W-32, T-06; B-204 → A-23; B-215 → T-08.
  Zdanie „sprawdzone skryptem: 226/226” jest dla tej tabeli nieprawdziwe.
- **N2 (rejestr nie odsyła do wszystkich punktów, które go wskazują):** w kolumnie „Punkty checklist” trzeba dopisać:
  - K-34 do B-182, B-183, B-185, B-186 i B-187;
  - K-35 do B-187 i B-216;
  - K-33 do B-189 i B-190;
  - A-26 do B-203 i B-204;
  - KK-02 do B-152 i B-180;
  - D-05 do B-155.

  Te same punkty trzeba dopisać w tabeli pokrycia.
- **N3 (wyjątek sceny 1):** ECHO-199 i `POMIAR_poziomow_E01_sc0-6.md` (tab. 5) mówią, że muzyka w scenie 1 jest celowo „na granicy
  słyszalności” (pełna ok. −29,5 dB, szept). Nie ma tego w B-200, A-19 ani §20. Według A-19 scena 1 wyszłaby FAIL
  (ok. −17 dB od wzorca), a B-200 ma status „rozwiązane (sc. 1–6…)”. Trzeba dopisać wyjątek dla sceny 1 i czołówki (sc. 0).
- **N4 (drobne):** A-16 wymienia B-202 tylko w nocie „ZASTĄPIONY”. Można to zostawić, ale warto zapisać jawnie.
- **N5 (Q31):** dopisać wyjątek do A-07/K-20 albo KK: „uśmiech prezenterki w T−10 UJ6-02 zaakceptowany (Q31 = A, ECHO-193/196),
  nie zgłaszać i nie poprawiać”.
- **N6 (ECHO-201):** dopisać do K-33 lub PR-04: „zdjęcia (klatki, referencje) tylko przez API GPT; płatnie zlecane wyłącznie
  wideo, za zgodą z podanym kosztem; płatna generacja obrazu u innego dostawcy = FAIL”. ECHO-202 (audio) powstało
  po commicie, więc go nie wymagam.

---

## Runda 2 (commit `1881b44`) — werdykt: **PASS**

Sprawdziłem poprawki własnym skryptem spójności, tym samym co w rundzie 1, oraz grepem.
Nie opierałem się na wyniku skryptu Operatora.

- **Liczby:** rejestr ma 226 wpisów B-001…B-226, bez luk i bez duplikatów. Checklista ma 154 punkty. Tabela pokrycia ma 226 wierszy.
- **Niezgodności: 0.** Każdy punkt checklisty, który wskazuje B, ma ten punkt w kolumnie „Punkty checklist” rejestru,
  i odwrotnie. Tabela pokrycia jest równa tej kolumnie wiersz po wierszu.
- **N1 — poprawione.** W tabeli pokrycia są teraz punkty: B-196 → W-31, B-197 → W-32 i T-06, B-204 → A-23 i A-26, B-215 → T-08.
- **N2 — poprawione.** Brakujące odsyłacze są dopisane w rejestrze:
  - K-34 przy B-182, 183, 185, 186 i 187;
  - K-35 przy B-187 i B-216;
  - K-33 przy B-189 i B-190;
  - A-26 przy B-203 i B-204;
  - KK-02 przy B-152 i B-180;
  - D-05 przy B-155.
- **N3 — poprawione.** Dodano A-27 z wyjątkami: scena 1 ok. −29,5 dB pod szeptem, scena 0 bez wzorca. A-19 odsyła do A-27.
  Status B-200 to teraz „sc. 2–6, T−10” z opisem wyjątków. Ten sam dopisek jest w §20.
- **N4 — poprawione.** A-16 wymienia B-202 jawnie, a B-202 odsyła do A-16.
- **N5 — poprawione.** Dodano KK-04: uśmiech prezenterki w T−10 UJ6-02 zostaje (Q31 = A, ECHO-193/196). Przy B-193 jest nota „Nie błąd”.
  Ten sam dopisek jest w §10 i §20.
- **N6 — poprawione.** Dodano PR-06: zdjęcia tylko przez API GPT, płatnie tylko wideo za zgodą (ECHO-201). Uwzględnia też ECHO-202:
  audio dozwolone po PROCES-013 i UJECIA-014, wideo i grafika wstrzymane. Przy B-218 i B-219 dopisano PR-06.
- **Zakres zmian w rejestrze:** porównałem wiersze kolumna po kolumnie. Zmieniły się tylko kolumny „Punkty checklist” i „Status”
  (B-193, B-200) oraz „Źródło” (B-219). Żaden wpis nie został usunięty.
- **Allowlista:** commit zmienia dokładnie 4 pliki z allowlisty. Nie ma sekretów. Niezacommitowanych kart UJ* nie ruszałem.
