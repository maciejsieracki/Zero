# KANON_ZMIANY_E01_E02 — tabela zmian kanonicznych E01/E02

- **ID tematu:** ZERO-KANON-001-tabela-zmian-kanonicznych
- **Data:** 2026-12-05
- **Rola / runda:** Operator, runda 3 z 3 (ECHO-042); poprawki po werdykcie NAPRAW (Final Control) wydanym po rundzie 2 — patrz „Rejestr poprawek (runda 3)” na końcu pliku (poprawki po rundzie 1: „Rejestr poprawek (runda 2)”)
- **GOAL:** Istnieje zweryfikowany plik `docs/produkcja/kanon/KANON_ZMIANY_E01_E02.md`: wiazaca tabela zmian kanonicznych E01/E02 wynikajacych z decyzji ECHO-050..058 i ECHO-060 (pyt. 1-9 i 11): dla kazdej decyzji lista miejsc w scenariuszach i plikach produkcyjnych (plik, linia, cytat), minimalne nowe brzmienie oznaczone PROPOZYCJA ZMIANY, mapa wplywu na pliki produkcyjne, sprawdzenie konfliktow miedzy decyzjami; scenariusze nie sa zmieniane.
- **Zakres:** wiążąca tabela zmian kanonicznych E01 i E02 wynikających z decyzji ECHO-050..058 i ECHO-060 (odpowiedzi 1A, 2A, 3B, 4A, 5A, 6A, 7A, 8A, 9A, 11A; pyt. 10 = ECHO-059 i pyt. 12 = ECHO-061 nie są zmianami kanonu). Dla każdej decyzji: treść, miejsca w scenariuszach i plikach produkcyjnych (plik, linia, cytat), minimalne nowe brzmienie jako PROPOZYCJA ZMIANY, wpływ na pliki produkcyjne i na źródłowe raporty `docs/analiza/` (tylko odczyt) z licznikami, uwagi o E03. Kolejność wdrożenia uwzględnia ECHO-070 (nie jest to zmiana kanonu, brak osobnej sekcji decyzji). **Scenariusze nie są zmieniane**; narzędzie docelowe Seedance 2.5 (ECHO-048), bez rankingu narzędzi (ECHO-027).
- **Hierarchia źródeł:** decyzje ECHO-050..058, -060 (oraz ECHO-070 dla kolejności wdrożenia) > scenariusze `_rev` > raporty analizy i dokumenty produkcyjne. Numery linii dotyczą stanu plików z hashami poniżej.

### Legenda

| Znacznik | Znaczenie |
|---|---|
| PROPOZYCJA ZMIANY | minimalne nowe brzmienie wynikające z decyzji; brzmienia pochodzą z DECYZJE i raportów analizy; nie jest kanonem do czasu wdrożenia (G2, G3) |
| BRAK DANYCH | źródła nie podają wartości; nie zgaduję |
| DO_DECYZJI | sprzeczność lub luka, którą rozstrzyga wyłącznie właściciel |
| WYLICZENIE | wynik rachunku z wartości źródeł (podany sposób obliczenia) |
| WYPEŁNIENIE | element spoza scenariusza, powiązany ze sceną, bez nowych faktów kanonu (ECHO-061) |
| BEZ ZMIANY | miejsce sprawdzone, zgodne z decyzją |

**Zasady cytowania (S-K2).** Kolumna „Cytat aktualny” zawiera DOSŁOWNY fragment wskazanej linii wskazanego pliku, do 25 słów, z zachowaniem wszystkich znaków i odstępów (także wielokrotnych spacji) źródła; „…” na początku lub końcu cytatu oznacza ucięcie (fragment bez „…” jest ciągłym podciągiem linii i wyszukuje się go `grep -F`). Cytaty ze `scenariusze/` są bez żadnej normalizacji. Cytaty z plików produkcyjnych są brane w obrębie jednej komórki tabeli źródła, więc nie zawierają znaku „|”; tylko jeśli komórka ma mniej niż 5 słów, cytat obejmuje sąsiednie komórki i wtedy znak „|” źródła jest zapisany jako „¦” (jedyna normalizacja w całym pliku: ¦ = |, wymuszona składnią tabel markdown).

### Metoda liczenia (S-K5)

Liczniki dotyczą plików produkcyjnych: `docs/produkcja/ujecia/UJ*.md` (UJ02–UJ23), `docs/produkcja/pakiet/*.md` (A01–A07 i `E01_rejestr_decyzji_kanonicznych.md`), `docs/produkcja/ZERO-PROD-002-scena1-kling/*.md`. Dodatkowo (runda 3; kryterium S-K5 wymienia `docs/analiza/`) liczone są raporty `docs/analiza/*/*.md` (6 plików: ANALIZA-001 raport i tabela_scen, ANALIZA-002 raport i tabela_scen, ANALIZA-003 raport i tabela_rozbieznosci) jako **źródła tylko do odczytu**: cytują stan sprzed decyzji i nie są zmieniane ani tym plikiem, ani tematem KANON-002; w tabelach (c) i w Aneksie A wiersze z prefiksem „analiza/” są podawane osobno i mają osobne sumy (RAZEM pliki produkcyjne, RAZEM docs/analiza, RAZEM ogółem). Plik `docs/produkcja/kanon/` (ten plik) jest wyłączony z liczenia. Pozostałe katalogi `docs/` (research, audiobook, proces, przegląd, rozbieżności, `docs/produkcja/audio`, `docs/produkcja/integracja`) są poza zakresem zlecenia i nie są liczone. Każda decyzja podaje wzorce W1…Wn: „python” = wzorzec dla tekstu po normalizacji znaków polskich (ł→l, usunięcie ogonków i akcentów; wielkość liter bez znaczenia), „grep” = rozwinięcie tego samego wzorca do uruchomienia wprost na plikach. Linie = liczba linii z co najmniej jednym trafieniem; wystąpienia = liczba nienakładających się trafień. Obie metody dają identyczne liczby (zweryfikowane przy generowaniu pliku dla każdego wzorca i każdego pliku, także dla 6 plików `docs/analiza/`: 270 kontroli wzorzec × plik, 0 rozbieżności). Uruchomienie z katalogu głównego repozytorium (`licz(r"WZORZEC_PYTHON")` wypisuje: plik, linie, wystąpienia):

```
python3 - <<'EOF'
import re, glob, unicodedata
def norm(s):
    s = s.replace('ł', 'l').replace('Ł', 'L')
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c))
files = sorted(glob.glob('docs/produkcja/ujecia/UJ*.md') + glob.glob('docs/produkcja/pakiet/*.md') + glob.glob('docs/produkcja/ZERO-PROD-002-scena1-kling/*.md') + glob.glob('docs/analiza/*/*.md'))
def licz(wzorzec):
    rx = re.compile(wzorzec, re.I)
    for f in files:
        l = o = 0
        for t in open(f, encoding='utf-8'):
            m = list(rx.finditer(norm(t)))
            if m: l += 1; o += len(m)
        if l: print(f, l, o)
licz(r"Katarzyn")
EOF
```

Bez rozróżniania pozycji: ta sama linia może należeć do kilku decyzji, a kolumna „Wystąpienia razem” sumuje trafienia wszystkich wzorców danej decyzji (trafienie dwóch wzorców w tym samym miejscu liczy się dwa razy). Aneks A podaje dodatkowo liczniki pojedynczych słów kluczowych z kryterium S-K5 („Katarzyn”, „Wolsk”, „jasne wlosy”, „T+8”, „T-1”, „mezczyzn”).

### Źródła i hashe SHA-256 (policzone przy generowaniu pliku)

| Plik | SHA-256 |
|---|---|
| `autobot/DECYZJE.md` | `bdadd2d2bf71fd4ed4e217a8622357ed77941ebbca4eac4903ba9547d747c8d3` |
| `autobot/SCENARIUSZE.md` | `dbc21ac5c1a5fdc94785bd263d16b0850fdcfd82404374198034e9c28d142208` |
| `autobot/zlecenia/ZERO-KANON-001-tabela-zmian-kanonicznych.md` | `40158614c62bc73c95e970994130788b28343b9b17e0dc8f307b5940cedb0890` |
| `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` |
| `scenariusze/ZERO_mini_serial_E02_EWA_rev.md` | `1166c23dd0652dc76607167d9452263f036777a3ec0dbe1f35035c5610b4b093` |
| `scenariusze/ZERO_mini_serial_E03_ARES_rev.md (tylko odczyt, G7)` | `24315de717144266667f843d43a6d74ce2ca19e54f0832db7731427b3512e5a8` |
| `scenariusze/MANIFEST.sha256` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` |
| `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` |
| `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` |
| `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md` | `8bc020602acf7676af78f7c4baace96ee0054a08cf710962383c2b6aca596fcd` |
| `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md` | `209481c8ec979f72c35bd42866c888daad7ae1de0eb7ac3a327bc6dd7d626ee0` |
| `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | `785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e` |
| `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | `2126bfb0cc8a01916201121b6548ffdc69e3710ec964a233aa4cd0b5c846e8c3` |

Hash `autobot/DECYZJE.md` obejmuje wpisy do ECHO-070 włącznie (kolejność wdrożenia: DECYZJE L76). Pliki UJ15, UJ19, UJ20, UJ07, UJ09 i `E01_rejestr_decyzji_kanonicznych.md` mogą być w rundach: hashe są policzone przy generowaniu, a kontrole w pliku opierają się na cytatach (plik, linia), nie na tych hashach.

Zgodność hashy E01, E02, E03 z `scenariusze/MANIFEST.sha256`: **TAK**.

Pliki produkcyjne cytowane w tabelach (tylko odczyt; niektóre są w rundzie, patrz „Kolejność wdrożenia"):

| Plik | SHA-256 |
|---|---|
| `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` |
| `docs/produkcja/pakiet/A01_biblia_serialu.md` | `c336c7ed79a7731e9f8872db5982fc0625e73a2649f1069453ffd427ea29d684` |
| `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` | `f57dced6e5e58282ddcbcfb19db2de2950eb85c84c3d86e413176dd4018abe22` |
| `docs/produkcja/pakiet/A03_biblia_postaci.md` | `9de7b2e2e280847aa57acc84f78643dbfc68521fe77147ea55190b9b1904facd` |
| `docs/produkcja/pakiet/A04_arkusze_glosow.md` | `e578137810cc94a684e59f5e05c905c5424a20d8906f8460ac6f8a6571873adb` |
| `docs/produkcja/pakiet/A05_biblia_lokacji.md` | `3e88aaa3d29c3f3aab7df11f04860f7608a77d5153bdc60539b684f24eb21528` |
| `docs/produkcja/pakiet/A06_biblia_rekwizytow_i_ciaglosci.md` | `8836302868865d3e5c3cd2937797f43504bbcfd272dc8c8379d48d88f82fd0a8` |
| `docs/produkcja/pakiet/A07_biblia_dzwieku.md` | `689b08f0643f79e7bb8becd726364ce72468f22d49a6037af05e17eaa60e60fd` |
| `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` | `8f932bc02d9824c8c5eb8f3ede9cf4df324a18656c302312e94b3dab58e1b676` |
| `docs/produkcja/ujecia/UJ02_scena2.md` | `bd11ed2f9eb826d15ae7e0ff8e27a3647f3e108ab5f8ac85a52a11ac8a7c7a92` |
| `docs/produkcja/ujecia/UJ05_scena4.md` | `3dd3e4ab788933398eedd5b3253c6b6fb8e0a84832506519f8b75ef8c8c9338a` |
| `docs/produkcja/ujecia/UJ07_scena5.md` | `65cb002f54c59aae306e76068369686d78816d148f6df871bc676901fa7fc1ac` |
| `docs/produkcja/ujecia/UJ08_blok_p2.md` | `e96001d2cb1a3aaaa8ff9b50140809ca1a0253e4bc7a77ff849db19efc6f4b18` |
| `docs/produkcja/ujecia/UJ10_wstawka_t7.md` | `2f191d416ca0b4197fa4fba87bd1d02e32ccc1df99a9100050a8d038d6da63df` |
| `docs/produkcja/ujecia/UJ11_blok_p3.md` | `b6937c9f1179947e7f8f0c7d4fdf72481de3179a853b01a24655a7815ceefed6` |
| `docs/produkcja/ujecia/UJ12_scena7.md` | `731a06ec431403e82e201286f0c06b3da439804a0b3f6d2c82288c8ed0f04693` |
| `docs/produkcja/ujecia/UJ13_scena8.md` | `7512e87d1f0aa2389aa21ed032bc4cac7010ddbfa6608065d84c6f32c0a51f05` |
| `docs/produkcja/ujecia/UJ14_wstawka_t5.md` | `420bd12563ccce635bb25a2c9faf2bb2fa4546145af6b74964812bb428971cea` |
| `docs/produkcja/ujecia/UJ15_blok_p4.md` | `6109557b9d3f2477473d395829e5a14b2205111f1244b2e4d8738318318856be` |
| `docs/produkcja/ujecia/UJ16_scena9.md` | `a6269236b1b96bf98fdf34c37b03516443e9763b77a70f0a9aa543409b47e479` |
| `docs/produkcja/ujecia/UJ17_scena10.md` | `29745ccb32cd5c6c4ab69ae253cae0b9da7bd12bfbe27d6930329e2bb69ea4fb` |
| `docs/produkcja/ujecia/UJ18_scena11.md` | `4fe439c57636c2720e6794d7d3cecf7db1769741da301d04132badf9e927f659` |
| `docs/produkcja/ujecia/UJ19_scena12.md` | `a5c1cd45415ba9f993cbedaaec209e231aa839a1e6aa427792f2034addfee676` |
| `docs/produkcja/ujecia/UJ20_scena13.md` | `6811727f760ce8a78c683f69f3492070f994b4a5be92a8bc9d1ee2c1589cab45` |
| `docs/produkcja/ujecia/UJ21_wstawka_t1.md` | `f2ca97f6e866e2a1733add1fc1e53fdfcdfa106bbff70135f53dd088900566be` |
| `docs/produkcja/ujecia/UJ22_scena14_zero_day.md` | `8a3261c2d14f867092cfa93f3aba5c36b9b47a9d9e6709dc1b8244bbca7bcd6b` |
| `docs/produkcja/ujecia/UJ23_scena15.md` | `8b2aba728afe2b6666c5dd3f6b9e86774efc179190cd913833307c17d24d564f` |

### Podsumowanie

| Decyzja | Odpowiedź | Miejsca zmian w scenariuszach | Pliki produkcyjne (pliki / linie / wystąpienia) | docs/analiza, tylko odczyt (pliki / linie / wystąpienia) |
|---|---|---|---|---|
| ECHO-050 | 1A | 2 | 9 / 18 / 26 | 4 / 9 / 11 |
| ECHO-051 | 2A | 6 | 12 / 40 / 50 | 4 / 24 / 33 |
| ECHO-052 | 3B | 7 | 4 / 27 / 53 | 2 / 22 / 36 |
| ECHO-053 | 4A | 3 | 14 / 79 / 102 | 3 / 13 / 16 |
| ECHO-054 | 5A | 16 | 1 / 2 / 3 | 2 / 7 / 7 |
| ECHO-055 | 6A | 1 | 3 / 9 / 13 | 3 / 39 / 46 |
| ECHO-056 | 7A | 10 | 2 / 5 / 7 | 1 / 13 / 14 |
| ECHO-057 | 8A | 6 | 0 / 0 / 0 | 2 / 14 / 16 |
| ECHO-058 | 9A | 2 | 3 / 20 / 52 | 4 / 28 / 52 |
| ECHO-060 | 11A | 0 | 9 / 32 / 57 | 2 / 7 / 15 |
| **RAZEM** | | **53** | **57 (sumy na decyzje) / 232 / 363** | **27 (sumy na decyzje) / 176 / 246** |

Liczniki produkcyjne i z `docs/analiza/` liczone grepem wzorców danej decyzji po normalizacji znaków diakrytycznych (osobno: pliki produkcyjne, osobno raporty analizy; „RAZEM ogółem” = suma obu w tabelach (c)); ta sama linia może należeć do kilku decyzji, więc suma nie jest liczbą unikalnych linii. Raporty `docs/analiza/` są źródłami tylko do odczytu i nie podlegają zmianom.

---

## ECHO-050 — Aga w E02 sc. 3 rozpoznaje oboje rodziców (pyt. 1 = A)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L56):**

> ECHO-050 | 2026-12-05 | **Pyt. 1 = A: Aga w E02 sc. 3 rozpoznaje oboje rodzicow.** Cytat: "1a". Zmieniamy zapis "widz jeszcze nie wie"; spojne z obsada i ironia. **ODCZYT ORKIESTRATORA — do sprostowania jednym zdaniem, jesli intencja byla inna:** wiedza Agi w sc. 3 E02 = rozpoznaje Vere i drugiego rodzica; miejsca do zmiany wskazuje temat ZERO-KANON-001 (tabela zmian), nie wpisuje nowych faktow ponad ta decyzje.

**(b) Miejsca zmian**

**Tabela zmian w scenariuszach**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 45 | Widz jeszcze tego nie wie. | PROPOZYCJA ZMIANY: usunąć zdanie (wiersz) z obsady Very; wiedza widza o Verze jako matce Agi wynika z E01 (ECHO-020, DECYZJE L26), wiedza Agi w sc. 3 z ECHO-050 | ECHO-050: „Zmieniamy zapis „widz jeszcze nie wie”" |
| E02 | 410 | "V. Strand. Kim jest?" | PROPOZYCJA ZMIANY: „V. Strand. Mama. Tata to opublikował?" (brzmienie z ANALIZA-002 E02-01, wariant 1, jako PROPOZYCJA analizy) | ECHO-050: Aga rozpoznaje Verę (przypis „V. Strand") i drugiego rodzica (autor publikacji: Marek Dąbrowski, L399) |

**Miejsca sprawdzone, bez zmiany**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 399 | Autor: prof. Marek Dąbrowski, Uniwersytet Warszawski. | BEZ ZMIANY (kontrola zgodności): nazwisko autora zostaje; rozpoznanie ojca wyraża nowa notatka z wiersza „V. Strand…" | ECHO-050 dotyczy wiedzy Agi, nie treści publikacji |
| E02 | 406 | Małym drukiem: "Dane wstępne: V. Strand (materiały niepublikowane)." | BEZ ZMIANY (kontrola zgodności): przypis zostaje jako bodziec rozpoznania | jw. |
| E02 | 27 | Aga wie że matka żyje i jest w drodze. Nie wie co zrobiła. | BEZ ZMIANY (kontrola zgodności): ironia dramatyczna bez zmiany: Aga wie, kim jest matka; nie wie, co zrobiła | zgodne z ECHO-050 (rozpoznanie ≠ wiedza o winie) |
| E02 | 44 | Przybywa na farmę jako nieznajoma. Matka Agi. | BEZ ZMIANY (kontrola zgodności): „nieznajoma" odnosi się do reszty bohaterek farmy, nie do Agi | brak sprzeczności z ECHO-050 |
| E01 | 16 | Widz nie wie jeszcze, że Aga jest córką Very. | BEZ ZMIANY (kontrola zgodności): nota E01 opisuje początek odcinka; zapis w scenariuszach wg ECHO-020 odroczony do osobnego tematu | poza zakresem ECHO-050 (patrz Konflikty K4) |
| E01 | 41 | Widz tego jeszcze nie wie. | BEZ ZMIANY (kontrola zgodności): zapis obsady E01 (Aga, „Córka Very"); wdrożenie ECHO-020 w E01 to osobny zapis (K4); ECHO-050 dotyczy E02 sc. 3 | poza zakresem ECHO-050 (patrz Konflikty K4) |

**(c) Wpływ na pliki produkcyjne**

**Miejsca w plikach produkcyjnych**

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: Widz jeszcze tego nie wie
W1 grep  : Wid[zźż] j[eę][sś][zźż][cć][zźż][eę] t[eę]g[oó] [nń]i[eę] wi[eę]
W2 python: Nie wie jeszcze o matce
W2 grep  : [nń]i[eę] wi[eę] j[eę][sś][zźż][cć][zźż][eę] [oó] m[aą]t[cć][eę]
W3 python: DEC L26.{0,60}Widz wie od E01
W3 grep  : D[eę][cć] [lł]26.{0,60}Wid[zźż] wi[eę] [oó]d [eę]01
W4 python: Widz tego jeszcze nie wie|Widz nie wie jeszcze
W4 grep  : Wid[zźż] t[eę]g[oó] j[eę][sś][zźż][cć][zźż][eę] [nń]i[eę] wi[eę]|Wid[zźż] [nń]i[eę] wi[eę] j[eę][sś][zźż][cć][zźż][eę]
```

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 302 | `SC2 L45` `Widz jeszcze tego nie wie.` (o tym, że Vera jest matką Agi) | PROPOZYCJA ZMIANY: wpis „Wiedza widza" przepisać wg ECHO-050/-020: Aga w sc. 3 E02 rozpoznaje oboje rodziców; usunąć „Widz jeszcze tego nie wie" jako stan obowiązujący | ECHO-050: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A01_biblia_serialu.md | 385 | `SC L39` `34 lata. Doktor chorób zakaźnych, Szpital Bielański.`; `SC L40` `Żona Pawła. Matka dwóch córek. Córka Very.`; `SC L41` `Widz tego jeszcze nie wie.` | BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A01_biblia_serialu.md | 538 | `SC L16` `Widz nie wie jeszcze, że Aga jest córką Very.` oraz `SC L41` `Widz tego jeszcze nie wie.` | BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A02_przewodnik_wizualny.md | 860 | «Widz nie wie jeszcze, że Aga jest córką Very.» (SC L16); «Podobna do Very — ale widz tego jeszcze nie powinien wiedzieć.» (CHAR L64) | BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 298 | - **Wersja A (SC, materialy):** `SC L16` `Widz nie wie jeszcze, że Aga jest córką Very.`; `A02 L64` `Nie podkreślamy podobieństwa fizycznego.` | BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 299 | - **Wersja B (decyzja wlasciciela):** `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` (ECHO-020, 2026-11-27) | PROPOZYCJA ZMIANY: przy wpisie o ECHO-020 dopisać ECHO-050 (kolejność: ECHO-020 → ECHO-050); sam wpis ECHO-020 zostaje | ECHO-050: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A04_arkusze_glosow.md | 193 | `SC L41` `Widz tego jeszcze nie wie.` oraz `ARCH-02 L64` `Nie podkreślamy podobieństwa fizycznego.` | BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 618 | `SC L16`: «Widz nie wie jeszcze, że Aga jest córką Very.»; `SC L41`: «Widz tego jeszcze nie wie.» (rzad 1); tez `BS8 L70`: «Kontak "Aga" … | BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 100 | `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` (odpowiedz "2a") | PROPOZYCJA ZMIANY: przy wpisie o ECHO-020 dopisać ECHO-050 (kolejność: ECHO-020 → ECHO-050); sam wpis ECHO-020 zostaje | ECHO-050: zgodność pliku z decyzją; trafia: W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 324 | ROZSTRZYGNIETA (ECHO-020): `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` | PROPOZYCJA ZMIANY: przy wpisie o ECHO-020 dopisać ECHO-050 (kolejność: ECHO-020 → ECHO-050); sam wpis ECHO-020 zostaje | ECHO-050: zgodność pliku z decyzją; trafia: W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 336 | … L41` `Widz tego jeszcze nie wie.` ; `DEC L26` `Widz wie od E01, ze Vera jest matka Agi` (DEC L26, ECHO-020). Sceny pokazuja relacje wprost: … | PROPOZYCJA ZMIANY: przy wpisie o ECHO-020 dopisać ECHO-050 (kolejność: ECHO-020 → ECHO-050); sam wpis ECHO-020 zostaje ; BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W3, W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1435 | `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` | PROPOZYCJA ZMIANY: przy wpisie o ECHO-020 dopisać ECHO-050 (kolejność: ECHO-020 → ECHO-050); sam wpis ECHO-020 zostaje ; BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W3, W4 |
| ujecia/UJ11_blok_p3.md | 47 | … Aga mowi do Very "Mamo" (SCEN L640, L661); zapis "Widz tego jeszcze nie wie" (SCEN L41) i w POST L68 jest z nim sprzeczny (RZ-16). | BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ11_blok_p3.md | 712 | SCEN L41 `Widz tego jeszcze nie wie.`; POST L68 | BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ12_scena7.md | 205 | … po raz pierwszy wie, że wirus jest sztuczny. Nie wie jeszcze o matce."), [POST] L64-L68 (Aga). Wpisu w [POD] dla Sceny 7 nie ma (sprawdzone: … | BEZ ZMIANY (kontrola zgodności): dotyczy Agi w E01 sc. 7 (T-7), przed sc. 3 E02 (T+5) | ECHO-050: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ12_scena7.md | 213 | … L106); to mowienie do siebie, nie do Lekarza; bez aluzji do Very ([BEAT] L106 "Nie wie jeszcze o matce"; Q-13); [SCEN] L784, L786-L787; [BEAT] L71-L73 | BEZ ZMIANY (kontrola zgodności): dotyczy Agi w E01 sc. 7 (T-7), przed sc. 3 E02 (T+5) | ECHO-050: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ12_scena7.md | 428 | … nie wie jeszcze, że Aga jest córką Very.` i L803 `Coś, czego widz jeszcze nie potrafi nazwać.`; [BEAT] L106 `Nie wie jeszcze o matce.` (Aga) | BEZ ZMIANY (kontrola zgodności): dotyczy Agi w E01 sc. 7 (T-7), przed sc. 3 E02 (T+5) ; BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W2, W4 |
| ujecia/UJ13_scena8.md | 459 | [SCEN] L16 `Widz nie wie jeszcze, że Aga jest córką Very.`; [BEAT] L70 `(widz nie wie jeszcze że to córka)` | BEZ ZMIANY (kontrola zgodności): cytat zapisu E01 (L16 / L41), wdrożenie ECHO-020 w E01 = osobny zapis (K4); poza zakresem ECHO-050 (E02 sc. 3) | ECHO-050: zgodność pliku z decyzją; trafia: W4 |

Liczniki (kolumny W1…W4 = linie / wystąpienia dla każdego wzorca osobno; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień wszystkich wzorców):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | W2 (l/w) | W3 (l/w) | W4 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 1/1 | 0/0 | 0/0 | 2/3 | 3 | 4 |
| pakiet/A02_przewodnik_wizualny.md | 0/0 | 0/0 | 0/0 | 1/1 | 1 | 1 |
| pakiet/A03_biblia_postaci.md | 0/0 | 0/0 | 1/1 | 1/1 | 2 | 2 |
| pakiet/A04_arkusze_glosow.md | 0/0 | 0/0 | 0/0 | 1/1 | 1 | 1 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 0/0 | 0/0 | 0/0 | 1/3 | 1 | 3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 0/0 | 0/0 | 4/4 | 2/3 | 4 | 7 |
| ujecia/UJ11_blok_p3.md | 0/0 | 0/0 | 0/0 | 2/2 | 2 | 2 |
| ujecia/UJ12_scena7.md | 0/0 | 3/3 | 0/0 | 1/1 | 3 | 4 |
| ujecia/UJ13_scena8.md | 0/0 | 0/0 | 0/0 | 1/2 | 1 | 2 |
| **RAZEM pliki produkcyjne (liczba plików: 9)** | **1/1** | **3/3** | **5/5** | **12/17** | **18** | **26** |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 0/0 | 0/0 | 0/0 | 3/3 | 3 | 3 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 4/4 | 0/0 | 0/0 | 0/0 | 4 | 4 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 0/0 | 0/0 | 0/0 | 1/2 | 1 | 2 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 0/0 | 0/0 | 0/0 | 1/2 | 1 | 2 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 4)** | **4/4** | **0/0** | **0/0** | **5/7** | **9** | **11** |
| **RAZEM ogółem (liczba plików: 13)** | **5/5** | **3/3** | **5/5** | **17/24** | **27** | **37** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem co najmniej jednego wzorca W1…W4 (kontrola: `grep -n -iE` wzorcem grep z bloku wyżej):

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 57, 58, 374 | 3 | 3 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 32, 71, 369, 849 | 4 | 4 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 546 | 1 | 2 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 58 | 1 | 2 |

**(d) Uwagi**

- Pliki produkcyjne obejmują E01; E02 nie ma jeszcze ujęć (UJ23 jest ostatnie w E01), więc wpływ jest głównie dokumentacyjny.
- E03: brak wymogu zgodności dla tej decyzji w zakresie tej tabeli; scena wyznania (E03 L33: „Aga już prawie wie") — patrz Konflikty K4 i „Co jeszcze dołożyć" (beat śmierci ojca, ANALIZA-002 E02-38, nie jest objęty ECHO-050).

## ECHO-051 — Jedna oś czasu Very i Agi (pyt. 2 = A)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L57):**

> ECHO-051 | 2026-12-05 | **Pyt. 2 = A: jedna os czasu Very i Agi.** Cytat: "2a". P2 Vera 35 lat, P3 Vera 49 lat, podany rok; poprawic napisy w E01 i E02. **ODCZYT ORKIESTRATORA — do sprostowania jednym zdaniem, jesli intencja byla inna:** rok bezwzgledny zalezy od otwartej decyzji o roku terazniejszosci (nie rozstrzygnieta): temat KANON-001 podaje os jako wzor wzgledny (T - n lat) i rok tylko tam, gdzie wynika ze zrodel; w pozostalych miejscach zapisuje BRAK DANYCH z odsylaniem do pytania o rok terazniejszosci, nie zgaduje.

**WYLICZENIE osi (z wartości scenariuszy; rok bezwzględny = BRAK DANYCH):** teraźniejszość = R; Vera 64 (E01 L37, E02 L43), Aga 34 (E01 L39, E02 L37), Dąbrowski 70 (E01 L45). Vera urodziła Agę w wieku 30 lat (64 − 34 = 30; zapis `ADR L25` cytowany w rejestrze RD-H04).

| Blok | Vera (źródło) | Aga | Dąbrowski | Napis w scenariuszu | Odległość od R (WYLICZENIE) | Rok |
|---|---|---|---|---|---|---|
| P1 | 24 (E01 L183) | nie urodzona | 30 (E01 L204) | „40 LAT WCZEŚNIEJ" [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] (L186) | R−40 (64−24) | BRAK DANYCH (zależy od R) |
| P2 | 35 (E01 L429) | 5 = 35−30; scenariusz „może 4-5 lat" (L511) | 41 = 30+11 (WYLICZENIE; w scenariuszu BRAK DANYCH) | „OK. 11 LAT PO PRZYJEŹDZIE" (L431) | R−29 (64−35) | BRAK DANYCH |
| P3 | 49 (E01 L613) | 19 (L636) | 55 = 30+25 (WYLICZENIE) | „OK. 25 LAT PO PRZYJEŹDZIE" (L615) | R−15 (64−49) | BRAK DANYCH |
| P4 | 52 (E01 L867) | 22 = 52−30 (WYLICZENIE) | 58 = 70−12 (WYLICZENIE) | „DWA LATA PO WYJEŹDZIE Z WARSZAWY" (L869) | R−12 (64−52); wyjazd z Warszawy R−14 | BRAK DANYCH |

Rok teraźniejszości jest otwartą decyzją (RD-K12 w `E01_rejestr_decyzji_kanonicznych.md`; ANALIZA-001 D-12: „Rok teraźniejszości (epoka bloków P)"). Zgodnie z odczytem ECHO-051 rok podajemy tylko tam, gdzie wynika ze źródeł; żadne źródło nie podaje roku bezwzględnego, więc wszędzie: wzór względny R−n oraz BRAK DANYCH.

**(b) Miejsca zmian**

**Tabela zmian w scenariuszach**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E01 | 423 | BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE | PROPOZYCJA ZMIANY: BLOK PRZESZŁOŚCI (2) -- WARSZAWA, OK. 11 LAT PO PRZYJEŹDZIE | nagłówek bloku („kilka lat") jest mniej precyzyjny niż napis L431 („OK. 11 LAT") i wiek Very 35; jedna oś |
| E01 | 186 | Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ." [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] | PROPOZYCJA ZMIANY: napis zostaje; po decyzji o roku teraźniejszości dopisać rok = R−40 (do tego czasu: BRAK DANYCH, bez roku) | ECHO-051: „podany rok" tylko jeśli wynika ze źródeł (odczyt orkiestratora) |
| E01 | 431 | Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." | PROPOZYCJA ZMIANY: napis zostaje; po decyzji o roku dopisać rok = R−29 (Vera 35); do tego czasu BRAK DANYCH | P2 Vera 35 (ECHO-051) |
| E01 | 615 | Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." | PROPOZYCJA ZMIANY: napis zostaje; po decyzji o roku dopisać rok = R−15 (Vera 49); do tego czasu BRAK DANYCH | P3 Vera 49 (ECHO-051) |
| E01 | 869 | Napis: "OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY." | PROPOZYCJA ZMIANY: napis zostaje; po decyzji o roku dopisać rok = R−12 (Vera 52); do tego czasu BRAK DANYCH | jedna oś: P4 Vera 52 = 12 lat przed teraźniejszością |
| E02 | 400 | Data: osiemnaście lat temu. | PROPOZYCJA ZMIANY: Data: dwanaście lat temu. (ANALIZA-002 E02-14, wariant 1) | oś ECHO-051: Vera czyta skradzioną publikację jako 52-latka (E01 P4), teraz ma 64 lata: 64−52 = 12 (WYLICZENIE); „18" pochodzi najpewniej z sumy 5+13 (E01 L885-886) |

**Miejsca sprawdzone, bez zmiany**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E01 | 429 | (VERA MA OKOŁO 35 LAT) | BEZ ZMIANY (kontrola zgodności): wiek P2 zgodny z ECHO-051 | bez zmiany |
| E01 | 613 | (VERA MA OKOŁO 49 LAT) | BEZ ZMIANY (kontrola zgodności): wiek P3 zgodny z ECHO-051 | bez zmiany |
| E01 | 511 | Z pokoju: AGA (mała, może 4-5 lat) wybiega do kuchni. | BEZ ZMIANY (kontrola zgodności): Aga ok. 5 lat przy Verze 35 = zgodne z osią | WYLICZENIE 35−30 = 5 |
| E01 | 636 | Vera siedzi przy stole. Aga (19 lat) właśnie wróciła -- | BEZ ZMIANY (kontrola zgodności): Aga 19 przy Verze 49 = zgodne z osią | WYLICZENIE 49−30 = 19 |
| E01 | 885 | To są jej wyniki. Jej metodologia. Jej pięć lat pracy | BEZ ZMIANY (kontrola zgodności): liczba lat pracy (5 + 13 przed wyjazdem), nie odległość od teraźniejszości; E01 bez zmian | ANALIZA-002 E02-14: „18" w E02 jest prawdopodobnie jej skutkiem |
| E01 | 37 | Prof. Vera Strand          64 lata. Norweska wirusolog. Mówi po polsku z akcentem. | BEZ ZMIANY (kontrola zgodności): 64 lata zgodne z osią | baza osi |
| E02 | 43 | Prof. Vera Strand           64 lata. Norweska wirusolog. Mówi po polsku z akcentem. | BEZ ZMIANY (kontrola zgodności): 64 lata zgodne z osią | baza osi |

**(c) Wpływ na pliki produkcyjne**

**Miejsca w plikach produkcyjnych**

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: CZTERY LATA POZNIEJ
W1 grep  : [cć][zźż]T[eę]RY [lł][aą]T[aą] P[oó][zźż][nń]I[eę]J
W2 python: OSIEMNASCIE LAT PO PRZYJ
W2 grep  : [oó][sś]I[eę]M[nń][aą][sś][cć]I[eę] [lł][aą]T P[oó] PR[zźż]YJ
W3 python: Vera 28|Vera 46|P2 \(Vera 28|P3 \(Vera 46|\| 28 lat \||\| 46 lat \||`28 lat`|`46 lat`
W3 grep  : V[eę]r[aą] 28|V[eę]r[aą] 46|P2 \(V[eę]r[aą] 28|P3 \(V[eę]r[aą] 46|\| 28 [lł][aą]t \||\| 46 [lł][aą]t \||`28 [lł][aą]t`|`46 [lł][aą]t`
W4 python: KILKA LAT PO PRZYJ
W4 grep  : KI[lł]K[aą] [lł][aą]T P[oó] PR[zźż]YJ
W5 python: trzynascie lat przed tym
W5 grep  : tr[zźż]y[nń][aą][sś][cć]i[eę] [lł][aą]t pr[zźż][eę]d tym
W6 python: osiemnascie lat temu|18 lat temu
W6 grep  : [oó][sś]i[eę]m[nń][aą][sś][cć]i[eę] [lł][aą]t t[eę]mu|18 [lł][aą]t t[eę]mu
```

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 287 | `SC L423` `BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE` | PROPOZYCJA ZMIANY: nagłówek bloku P2: „OK. 11 LAT PO PRZYJEŹDZIE" (spójność z napisem L431) | ECHO-051: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A01_biblia_serialu.md | 347 | `ARCH-01 L38` `- P2 (Vera 28 lat) — wywołany przez scenę 5: Marta mówi o Piotrze → scena o Verze i Marku razem` (stary wiek; … | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) | ECHO-051: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A01_biblia_serialu.md | 348 | `ARCH-01 L39` `- P3 (Vera 46 lat) — wywołany przez scenę 8: Vera patrzy na publikację Marka → cofamy się do odkrycia zdrady` (stary wiek; … | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) | ECHO-051: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A01_biblia_serialu.md | 365 | … lat pracy` i `SC L886` `przed wyjazdem i trzynaście lat przed tym.` (5 + 13 = 18 lat) wobec `SC L615` `OK. 25 LAT PO … | BEZ ZMIANY (kontrola zgodności): liczba lat pracy Very (5 + 13), nie odległość od R; E01 bez zmiany | ECHO-051: zgodność pliku z decyzją; trafia: W5 |
| pakiet/A01_biblia_serialu.md | 543 | `U06 L63` `Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."`; `U06 L85` `Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."` | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną ; PROPOZYCJA ZMIANY: napis P3 wg scenariusza „WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." (R−15); „OSIEMNAŚCIE LAT" zastąpione | ECHO-051: zgodność pliku z decyzją; trafia: W1, W2 |
| pakiet/A01_biblia_serialu.md | 544 | `ARCH-08 L86` `28 lat` (P2); `ARCH-08 L87` `46 lat` (P3) | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) | ECHO-051: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A01_biblia_serialu.md | 567 | `SC L885` `To są jej wyniki. Jej metodologia. Jej pięć lat pracy` i `SC L886` `przed wyjazdem i trzynaście lat przed tym.` (18 lat) | BEZ ZMIANY (kontrola zgodności): liczba lat pracy Very (5 + 13), nie odległość od R; E01 bez zmiany | ECHO-051: zgodność pliku z decyzją; trafia: W5 |
| pakiet/A02_przewodnik_wizualny.md | 843 | «Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."» (PRZ L63); «Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."» (PRZ L85) | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną ; PROPOZYCJA ZMIANY: napis P3 wg scenariusza „WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." (R−15); „OSIEMNAŚCIE LAT" zastąpione | ECHO-051: zgodność pliku z decyzją; trafia: W1, W2 |
| pakiet/A03_biblia_postaci.md | 266 | - **Wersja A:** `A08 L86` `¦ P2 ¦ 28 lat ¦ ~36 lat temu ¦`; `A08 L87` `¦ P3 ¦ 46 lat ¦ ~18 lat … | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) ; PROPOZYCJA ZMIANY: E02 sc. 3: „dwanaście lat temu" | ECHO-051: zgodność pliku z decyzją; trafia: W3, W6 |
| pakiet/A04_arkusze_glosow.md | 191 | `ARCH-08 L86` `28 lat` (Vera P2) oraz `ARCH-08 L93` `P2 (34 lata)` (Dąbrowski) | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) | ECHO-051: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 613 | `U06 L63`: «Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."» | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną | ECHO-051: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 614 | `U06 L85`: «Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."» | PROPOZYCJA ZMIANY: napis P3 wg scenariusza „WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." (R−15); „OSIEMNAŚCIE LAT" zastąpione | ECHO-051: zgodność pliku z decyzją; trafia: W2 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 705 | … lat pracy` + `SC L886` `przed wyjazdem i trzynaście lat przed tym.` ; `SC L867` `(VERA MA OKOŁO 52 LATA)` ; `SC L869` `Napis: "OSLO. … | BEZ ZMIANY (kontrola zgodności): liczba lat pracy Very (5 + 13), nie odległość od R; E01 bez zmiany ; PROPOZYCJA ZMIANY: E02 sc. 3: „dwanaście lat temu" | ECHO-051: zgodność pliku z decyzją; trafia: W5, W6 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1438 | `U06 L63` `Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."` | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną | ECHO-051: zgodność pliku z decyzją; trafia: W1 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1439 | `U06 L85` `Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."` | PROPOZYCJA ZMIANY: napis P3 wg scenariusza „WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." (R−15); „OSIEMNAŚCIE LAT" zastąpione | ECHO-051: zgodność pliku z decyzją; trafia: W2 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1440 | `N01 L38` `Vera 28 lat` oraz `N01 L39` `Vera 46 lat` | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) | ECHO-051: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ07_scena5.md | 390 | … do monitorów.` ... `BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE` / `SCENA P2  [CZAS: ok. 4 min]` / `INT. LABORATORIUM UW / MIESZKANIE … | PROPOZYCJA ZMIANY: nagłówek bloku P2: „OK. 11 LAT PO PRZYJEŹDZIE" (spójność z napisem L431) | ECHO-051: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ07_scena5.md | 391 | … Marek przy tablicy." Uzasadnienie narracyjne: "Marta myśli o bliskiej osobie → cięcie do Very która też kiedyś miała bliską osobę." `Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."` | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną | ECHO-051: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ07_scena5.md | 441 | [PRZ] L63 `Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."` | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną | ECHO-051: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ07_scena5.md | 478 | … PRZYJEŹDZIE." (napis w pliku P2, nie w UJ07); B) obowiazuje PRZ L63: "WARSZAWA. CZTERY LATA PÓŹNIEJ." (zmiana kanonu napisu); C) inny napis wskazany przez wlasciciela. | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną | ECHO-051: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ08_blok_p2.md | 77 | Naglowek bloku: `BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE` (miejsce i czas bloku; wszystko miedzy liniami `---`) | PROPOZYCJA ZMIANY: nagłówek bloku P2: „OK. 11 LAT PO PRZYJEŹDZIE" (spójność z napisem L431) | ECHO-051: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ08_blok_p2.md | 169 | [SCEN] naglowek bloku "BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE" (L423), naglowek sceny "INT. LABORATORIUM UW / MIESZKANIE -- PRZESZŁOŚĆ" i "(VERA MA … | PROPOZYCJA ZMIANY: nagłówek bloku P2: „OK. 11 LAT PO PRZYJEŹDZIE" (spójność z napisem L431) | ECHO-051: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ08_blok_p2.md | 463 | `---` / `BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE` / `---`; typ przejscia nie jest wskazany | PROPOZYCJA ZMIANY: nagłówek bloku P2: „OK. 11 LAT PO PRZYJEŹDZIE" (spójność z napisem L431) | ECHO-051: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ08_blok_p2.md | 464 | … P2` `DISSOLVE` "Marta po rozmowie z Karoliną (wspomina Piotra, patrzy przed siebie) → Laboratorium UW, Vera i Marek przy tablicy."; "Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."" | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną | ECHO-051: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ08_blok_p2.md | 486 | naglowek bloku: "WARSZAWA, KILKA LAT PO PRZYJEŹDZIE" | PROPOZYCJA ZMIANY: nagłówek bloku P2: „OK. 11 LAT PO PRZYJEŹDZIE" (spójność z napisem L431) | ECHO-051: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ08_blok_p2.md | 490 | ¦ PRZ L63 ¦ "WARSZAWA. CZTERY LATA PÓŹNIEJ." ¦ | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną | ECHO-051: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ08_blok_p2.md | 534 | PRZ L63 "WARSZAWA. CZTERY LATA PÓŹNIEJ."; SCEN L423 "KILKA LAT PO PRZYJEŹDZIE"; SCEN L435 "kilkanaście lat" | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną ; PROPOZYCJA ZMIANY: nagłówek bloku P2: „OK. 11 LAT PO PRZYJEŹDZIE" (spójność z napisem L431) | ECHO-051: zgodność pliku z decyzją; trafia: W1, W4 |
| ujecia/UJ08_blok_p2.md | 537 | NOTA L38 "P2 (Vera 28 lat)"; NTECH L86 "28 lat", "Włosy może krótsze" | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) | ECHO-051: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ08_blok_p2.md | 573 | PRZ L63 "CZTERY LATA PÓŹNIEJ" | PROPOZYCJA ZMIANY: napis P2 wg scenariusza „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (R−29); „CZTERY LATA PÓŹNIEJ" (wersja archiwalna PRZ) uznać za zastąpioną | ECHO-051: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ08_blok_p2.md | 575 | Dabrowski 34, Vera 28 (NTECH; sprzeczne z SCEN L429) | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) | ECHO-051: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ10_wstawka_t7.md | 293 | … T-7 → SCENA P3` `DISSOLVE` "Ekran telefonu Karoliny (wiadomość od Michała) → korytarz UW (Vera widzi Marka z doktorantką)." "Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."" | PROPOZYCJA ZMIANY: napis P3 wg scenariusza „WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." (R−15); „OSIEMNAŚCIE LAT" zastąpione | ECHO-051: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ10_wstawka_t7.md | 343 | PRZ L85 `Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."` | PROPOZYCJA ZMIANY: napis P3 wg scenariusza „WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." (R−15); „OSIEMNAŚCIE LAT" zastąpione | ECHO-051: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ11_blok_p3.md | 626 | … oznaczenia w SCEN; (2) PRZ podaje napis "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE." wobec SCEN L615 (RZ-02, sek. 5.3); (3) PRZ: "korytarz UW", SCEN L612: "KORYTARZ … | PROPOZYCJA ZMIANY: napis P3 wg scenariusza „WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." (R−15); „OSIEMNAŚCIE LAT" zastąpione | ECHO-051: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ11_blok_p3.md | 645 | "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE." | PROPOZYCJA ZMIANY: napis P3 wg scenariusza „WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." (R−15); „OSIEMNAŚCIE LAT" zastąpione | ECHO-051: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ11_blok_p3.md | 698 | PRZ L85 `Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."` (AN3 R-04) | PROPOZYCJA ZMIANY: napis P3 wg scenariusza „WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE." (R−15); „OSIEMNAŚCIE LAT" zastąpione | ECHO-051: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ11_blok_p3.md | 699 | NOTA L39 `P3 (Vera 46 lat)` (AN3 R-05); NTECH L87 (tabela "Vera w czterech epokach", wiersz P3) `46 lat`, `Ciemniejsze włosy, może pierwsze siwe. Ubranie … | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) | ECHO-051: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ13_scena8.md | 463 | [NOTA] L39-L40 `P3 (Vera 46 lat) — wywołany przez scenę 8` / `P4 (Vera 52 lata) — wywołany przez scenę 8` | PROPOZYCJA ZMIANY: wiek Very: P2 = ok. 35, P3 = ok. 49 (wartości 28 i 46 z archiwalnej noty zastąpione) | ECHO-051: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ15_blok_p4.md | 120 | "To są jej wyniki. Jej metodologia. Jej pięć lat pracy / przed wyjazdem i trzynaście lat przed tym." (opis dla widza i aktorki, nie kwestia) | BEZ ZMIANY (kontrola zgodności): liczba lat pracy Very (5 + 13), nie odległość od R; E01 bez zmiany | ECHO-051: zgodność pliku z decyzją; trafia: W5 |
| ujecia/UJ15_blok_p4.md | 257 | … wyniki. Jej metodologia. Jej pięć lat pracy przed wyjazdem i trzynaście lat przed tym." (SCEN L885-L886): rozpoznanie wlasnej pracy bez reakcji na zewnatrz (SCEN L882) | BEZ ZMIANY (kontrola zgodności): liczba lat pracy Very (5 + 13), nie odległość od R; E01 bez zmiany | ECHO-051: zgodność pliku z decyzją; trafia: W5 |
| ujecia/UJ15_blok_p4.md | 504 | SCEN L885-L886: `Jej pięć lat pracy` / `przed wyjazdem i trzynaście lat przed tym.` (5 + 13 = 18) | BEZ ZMIANY (kontrola zgodności): liczba lat pracy Very (5 + 13), nie odległość od R; E01 bez zmiany | ECHO-051: zgodność pliku z decyzją; trafia: W5 |

Liczniki (kolumny W1…W6 = linie / wystąpienia dla każdego wzorca osobno; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień wszystkich wzorców):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | W2 (l/w) | W3 (l/w) | W4 (l/w) | W5 (l/w) | W6 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 1/1 | 1/1 | 3/4 | 1/1 | 2/2 | 0/0 | 7 | 9 |
| pakiet/A02_przewodnik_wizualny.md | 1/1 | 1/1 | 0/0 | 0/0 | 0/0 | 0/0 | 1 | 2 |
| pakiet/A03_biblia_postaci.md | 0/0 | 0/0 | 1/3 | 0/0 | 0/0 | 1/1 | 1 | 4 |
| pakiet/A04_arkusze_glosow.md | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 | 0/0 | 1 | 1 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 1/1 | 1/1 | 0/0 | 0/0 | 0/0 | 0/0 | 2 | 2 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1/1 | 1/1 | 1/2 | 0/0 | 1/1 | 1/1 | 4 | 6 |
| ujecia/UJ07_scena5.md | 3/3 | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 | 4 | 4 |
| ujecia/UJ08_blok_p2.md | 4/4 | 0/0 | 2/2 | 5/5 | 0/0 | 0/0 | 10 | 11 |
| ujecia/UJ10_wstawka_t7.md | 0/0 | 2/2 | 0/0 | 0/0 | 0/0 | 0/0 | 2 | 2 |
| ujecia/UJ11_blok_p3.md | 0/0 | 3/3 | 1/2 | 0/0 | 0/0 | 0/0 | 4 | 5 |
| ujecia/UJ13_scena8.md | 0/0 | 0/0 | 1/1 | 0/0 | 0/0 | 0/0 | 1 | 1 |
| ujecia/UJ15_blok_p4.md | 0/0 | 0/0 | 0/0 | 0/0 | 3/3 | 0/0 | 3 | 3 |
| **RAZEM pliki produkcyjne (liczba plików: 12)** | **11/11** | **9/9** | **10/15** | **7/7** | **6/6** | **2/2** | **40** | **50** |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 0/0 | 0/0 | 0/0 | 0/0 | 4/4 | 1/2 | 5 | 6 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 0/0 | 0/0 | 0/0 | 0/0 | 1/1 | 6/7 | 6 | 8 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 1/1 | 1/1 | 3/6 | 0/0 | 2/2 | 1/1 | 7 | 11 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 1/1 | 1/1 | 3/4 | 0/0 | 1/1 | 1/1 | 6 | 8 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 4)** | **2/2** | **2/2** | **6/10** | **0/0** | **8/8** | **9/11** | **24** | **33** |
| **RAZEM ogółem (liczba plików: 16)** | **13/13** | **11/11** | **16/25** | **7/7** | **14/14** | **11/13** | **64** | **83** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem co najmniej jednego wzorca W1…W6 (kontrola: `grep -n -iE` wzorcem grep z bloku wyżej):

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 155, 156, 382, 428, 766 | 5 | 6 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 39, 140, 141, 381, 447, 830 | 6 | 8 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 231, 238, 245, 616, 651, 665, 885 | 7 | 11 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 13, 14, 15, 68, 73, 75 | 6 | 8 |

**(d) Uwagi**

- Napisy bloków P w scenariuszu są względne (do przyjazdu / do wyjazdu / do teraźniejszości). „Podany rok" (ECHO-051) wymaga decyzji o roku teraźniejszości R; do tego czasu rok = BRAK DANYCH, a napisy zostają względne.
- Skutek poza scenariuszem: UJ08, UJ07, UJ10, UJ11, UJ13, UJ15 i pakiet (A01, A03, A04, A06, rejestr) cytują zarówno wartości scenariusza (35/49), jak i wartości archiwalne (28/46, „CZTERY LATA PÓŹNIEJ", „OSIEMNAŚCIE LAT PO PRZYJEŹDZIE"): ECHO-051 zamyka te rozbieżności na korzyść scenariusza.
- E03: brak wskazań wieku Very w E03 w zakresie tej tabeli (E03 nie był analizowany, G7); zgodność E03 do sprawdzenia przez właściciela.

## ECHO-052 — Wolska = Anna, 51 lat; funkcja p.o. premiera od T+2 (pyt. 3 = B)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L58):**

> ECHO-052 | 2026-12-05 | **Pyt. 3 = B: Wolska = Anna, 51 lat (zgodnie z E03).** Cytat: "3b". E02 trzeba zmienic (imie, wiek, funkcja); E01 bez zmian, o ile nie wystepuje imie. **ODCZYT ORKIESTRATORA — do sprostowania jednym zdaniem, jesli intencja byla inna:** to wybor INNY niz moja rekomendacja (A, Katarzyna ok. 58). Wykonuje sie wylacznie to, co wybrales: w E02 Katarzyna ok. 58 -> Anna 51; funkcja (p.o. premiera od T+2) wg E03, o ile E03 ja okresla; jesli E03 jej nie okresla, funkcja z E02 zostaje bez zmian.

**(b) Miejsca zmian** — trzy elementy decyzji: imię (Katarzyna → Anna), wiek (~58 → 51), funkcja (p.o. premiera od T+2 wg E03, ponieważ E03 ją określa: E03 L915-L916 „Tu Anna Wolska, pełniąca obowiązki premiera Rzeczypospolitej Polskiej"). Sprzeczność wewnątrz E03 (L13 i L889 „wicepremier" vs L915 „pełniąca obowiązki premiera") zapisana w Konfliktach jako K8 (DO_DECYZJI).

**Tabela zmian w scenariuszach**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 42 | Wicepremier Katarzyna Wolska  ~58 lat. Dawna minister finansów. Twarda. | PROPOZYCJA ZMIANY: Wicepremier, od T+2 p.o. premiera, Anna Wolska  51 lat. Dawna minister finansów. Twarda. (imię i wiek wg E03 L13; funkcja wg ECHO-052 „p.o. premiera od T+2" i E03 L915; sformułowanie „Wicepremier, od T+2 p.o. premiera" z ANALIZA-002 E02-17; opis „Dawna minister finansów. Twarda." bez zmiany) | ECHO-052: w E02 zmienić imię, wiek i funkcję; trzy elementy w jednym wierszu obsady; wybór „wicepremier" vs „p.o. premiera" w obsadzie: K8 |
| E02 | 111 | T PLUS 2: Sala konferencyjna. Wicepremier KATARZYNA WOLSKA | PROPOZYCJA ZMIANY: T PLUS 2: Sala konferencyjna. P.o. premiera ANNA WOLSKA | ECHO-052 (imię i funkcja od T+2); L111 jest nagłówkiem T+2, a objęcie władzy pada dopiero w L117 „Przejmuję pełnię władzy wykonawczej." — czy etykieta p.o. premiera obowiązuje od L111 czy od L117: DO_DECYZJI (K8) |
| E02 | 115 | WICEPREMIER WOLSKA | PROPOZYCJA ZMIANY: P.O. PREMIERA WOLSKA | ECHO-052 (funkcja od T+2); etykieta mówcy pierwszej kwestii T+2; granica L111/L117: K8 |
| E02 | 120 | WICEPREMIER WOLSKA | PROPOZYCJA ZMIANY: P.O. PREMIERA WOLSKA | ECHO-052 (funkcja od T+2); etykieta mówcy drugiej kwestii T+2 (po L117 „Przejmuję pełnię władzy wykonawczej.") |
| E02 | 421 | Pani doktor. Dzwonię z Gabinetu Wicepremiera. | PROPOZYCJA ZMIANY: Dzwonię z Gabinetu p.o. premiera. | ECHO-052 (funkcja od T+2); L421 jest w T+5; ANALIZA-002 E02-17: niespójne komunikaty po T+2 |
| E02 | 895 | Wicepremier Wolska -- BRIEFING 3. | PROPOZYCJA ZMIANY: P.o. premiera Wolska -- BRIEFING 3. | ECHO-052 (funkcja od T+2); L895 jest w T+10 (ANALIZA-002 E02-17) |
| E02 | 1319 | Odczytuję komunikat wicepremier Wolskiej z godziny | PROPOZYCJA ZMIANY: Odczytuję komunikat p.o. premiera Wolskiej z godziny | ECHO-052 (funkcja od T+2); L1319 jest w T+11 (ANALIZA-002 E02-17) |

**Miejsca sprawdzone / do decyzji**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E03 | 13 | **ANNA WOLSKA** — wicepremier, 51 lat. Prowadzi odbudowę kraju. | BEZ ZMIANY (kontrola zgodności): źródło imienia i wieku (Anna, 51 lat); funkcja w tym wierszu to „wicepremier" — w E03 L915 ta sama postać jest „pełniącą obowiązki premiera": K8 (DO_DECYZJI) | ECHO-052: imię i wiek wg E03; funkcja wg E03 (określona w L915; sprzeczność z L13 → K8) |
| E03 | 915 | Commander Ford. Tu Anna Wolska, pełniąca obowiązki | BEZ ZMIANY (kontrola zgodności): źródło funkcji: E03 L915-L916 „Tu Anna Wolska, pełniąca obowiązki / premiera Rzeczypospolitej Polskiej." (E03 funkcję p.o. premiera OKREŚLA) | ECHO-052: „funkcja (p.o. premiera od T+2) wg E03, o ile E03 ją określa" — określa |
| E03 | 923 | Pani Premier. Jesteśmy. Rozumiemy, co się stało. | BEZ ZMIANY (kontrola zgodności): tytuł „Pani Premier" wobec Wolskiej zgodny z p.o. premiera | ECHO-052 |
| E03 | 1242 | WRACAJĄ. PREMIER WOLSKA: TO SZANSA DLA CAŁEJ LUDZKOŚCI." | BEZ ZMIANY (kontrola zgodności): tytuł „PREMIER WOLSKA" na pasku wiadomości zgodny z p.o. premiera | ECHO-052 |
| E03 | 889 | Przekazuję do wicepremier Wolskiej. | DO_DECYZJI: E03 L889 „wicepremier Wolskiej" wobec E03 L915 „pełniąca obowiązki premiera" (K8) | ECHO-052: E03 używa obu określeń funkcji |
| E01 | 1151 | Za plecami premiera -- kobieta. Wicepremier Wolska. | BEZ ZMIANY (kontrola zgodności): E01 nie zawiera imienia Wolskiej; funkcja „Wicepremier" dotyczy wstawki T-1 (przed T+2), zgodna z „p.o. premiera od T+2"; bez zmian | ECHO-052: „E01 bez zmian, o ile nie występuje imię" (para 3B × E01: Konflikty) |
| E02 | 811 | Pani Premier. Jedenaście elektrowni offline. | BEZ ZMIANY (kontrola zgodności): tytuł „Pani Premier" zostaje; 7 wystąpień w E02: L811, L1128, L1136, L1144, L1356, L1366, L1376 (ANALIZA-002 E02-17) — zgodne z p.o. premiera od T+2 | ECHO-052 |
| E02 | 165 | GENERAŁ ANNA SOWA (szefowa sztabu, pięćdziesiąt lat, rzeczowa) | DO_DECYZJI: nowe imię generał Sowy — BRAK DANYCH (ANALIZA-002 D-03 wariant B: „+ zmiana gen. Sowy"; ECHO-052 jej nie zmienia) | kolizja imion: Anna Wolska (E02 po zmianie), Anna Sowa (E02), Anna Ford (E03 L17); patrz Konflikty K5 |
| E02 | 321 | Trzecia kobieta -- ANIA, administracja, nie inżynier -- przy monitorach | DO_DECYZJI: imię „Ania" (E02 L321) obok trzech „Anna" (Wolska, Sowa, Ford); wątek ANALIZA-002 E02-16 / D-13 (Ela z E01 czy Ania) — ECHO-052 go nie rozstrzyga | ECHO-052 dotyczy tylko Wolskiej |

**(c) Wpływ na pliki produkcyjne**

**Miejsca w plikach produkcyjnych**

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: Katarzyn
W1 grep  : K[aą]t[aą]r[zźż]y[nń]
W2 python: Wolsk[^|]{0,60}(48|58) lat|(48|58) lat[^|]{0,40}Wolsk
W2 grep  : W[oó][lł][sś]k[^|]{0,60}(48|58) [lł][aą]t|(48|58) [lł][aą]t[^|]{0,40}W[oó][lł][sś]k
W3 python: Katarzyna ~58|ok\. (48|58) lat
W3 grep  : K[aą]t[aą]r[zźż]y[nń][aą] ~58|[oó]k\. (48|58) [lł][aą]t
W4 python: wicepremier
W4 grep  : wi[cć][eę]pr[eę]mi[eę]r
```

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 301 | … Aga (34; córki Hania 4 l. i Zosia 2 l.), wicepremier Katarzyna Wolska (~58), Vera (64), Zofia (~55), Helena (~50), Basia (~45), kobieta z elektrowni | PROPOZYCJA ZMIANY: imię Wolskiej: „Anna" (E02 L42/L111 po zmianie) ; PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W1, W4 |
| pakiet/A01_biblia_serialu.md | 395 | `SC2 L42` `Wicepremier Katarzyna Wolska  ~58 lat.` (E02); spór o imię i wiek: `PLAN L62` — decyzja PLAN D4 otwarta | PROPOZYCJA ZMIANY: imię Wolskiej: „Anna" (E02 L42/L111 po zmianie) ; PROPOZYCJA ZMIANY: wiek Wolskiej: 51 (zamiast ok. 48 / ok. 58) ; PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W1, W2, W4 |
| pakiet/A01_biblia_serialu.md | 432 | ¦ RL-16 ¦ premier — wicepremier ¦ Premier — Wolska ¦ `SC L1151` `Za plecami premiera -- kobieta. Wicepremier Wolska.` ¦ kanon SC ¦ | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 174 | ¦ CH-19 ¦ Wicepremier Wolska ¦ nie ¦ wstawka T-1 ¦ `SC L1151-L1153` ¦ | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 315 | ### RZ-14 — Wiek wicepremier Wolskiej (NISKA) | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 316 | - **Wersja A:** `BW1 L14` `Wicepremier Wolska (kobieta, ok. 48 lat)` | PROPOZYCJA ZMIANY: wiek Wolskiej: 51 (zamiast ok. 48 / ok. 58) ; PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W2, W3, W4 |
| pakiet/A03_biblia_postaci.md | 317 | - **Wersja B:** `PLAN L120` `Wolska** — Katarzyna ~58, wicepremier` | PROPOZYCJA ZMIANY: imię Wolskiej: „Anna" (E02 L42/L111 po zmianie) ; PROPOZYCJA ZMIANY: wiek Wolskiej: 51 (zamiast ok. 48 / ok. 58) ; PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W1, W3, W4 |
| pakiet/A03_biblia_postaci.md | 318 | … **Rzad 1:** `SC L1151` `Za plecami premiera -- kobieta. Wicepremier Wolska.` (bez wieku); `SC L1153` `Kamera ani razu nie trafia na jej twarz z bliska.` | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 606 | w E01 brak referencji twarzy (nie generowac zblizenia); imie "Katarzyna" i wiek: decyzja D4 otwarta (PLAN) | PROPOZYCJA ZMIANY: imię Wolskiej: „Anna" (E02 L42/L111 po zmianie) ; PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W1, W4 |
| pakiet/A03_biblia_postaci.md | 1054 | Wicepremier Wolska (T-1; bez zblizenia twarzy) (CH-19) | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 1321 | **Q-12 (wiek Wolskiej; D4).** Ile lat ma wicepremier Wolska? | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 189 | Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)? | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 268 | Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)? | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 682 | #### RD-K24 — Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)? | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 688 | Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)? | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 689 | … ani wiek (AN1 E01-44: wiek z beatow NIEZBADANY). Niespojnosc dotyczy E02 i E03 (poza zakresem): PL sek. 4B: "Katarzyna ~58" (E02) vs "Anna, 51" (E03). | PROPOZYCJA ZMIANY: imię Wolskiej: „Anna" (E02 L42/L111 po zmianie) ; PROPOZYCJA ZMIANY: wiek Wolskiej: 51 (zamiast ok. 48 / ok. 58) ; PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W1, W3, W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 690 | A (PROPOZYCJA). Katarzyna, ok. 58 lat (jak w E02). Plusy: (1) unika trzech postaci o imieniu Anna (Wolska, Sowa, Ford; PL sek. 4B); (2) w … | PROPOZYCJA ZMIANY: imię Wolskiej: „Anna" (E02 L42/L111 po zmianie) ; PROPOZYCJA ZMIANY: wiek Wolskiej: 51 (zamiast ok. 48 / ok. 58) | ECHO-052: zgodność pliku z decyzją; trafia: W1, W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1484 | RD-K24 (E01 pokazuje "Wicepremier Wolska") | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1537 | Katarzyna, ok. 58 lat (jak w E02) | PROPOZYCJA ZMIANY: imię Wolskiej: „Anna" (E02 L42/L111 po zmianie) ; PROPOZYCJA ZMIANY: wiek Wolskiej: 51 (zamiast ok. 48 / ok. 58) ; PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W1, W3, W4 |
| ujecia/UJ21_wstawka_t1.md | 10 | … odcinka: scenariusz daje trzy wejscia obrazu (prezenterka, premier, Wicepremier Wolska), jedna wypowiedz (dwa zdania premiera, drugie urwane) i jedna informacje o swiecie (kilka kanalow wylaczylo … | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ21_wstawka_t1.md | 22 | … w SCEN bez imienia i wieku; BEAT L14: ok. 48 lat, ciemna marynarka (rzad 4); wiek i imie w innych zrodlach: RZ-07. Zadna z trzech … | PROPOZYCJA ZMIANY: wiek Wolskiej: 51 (zamiast ok. 48 / ok. 58) ; PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W3, W4 |
| ujecia/UJ21_wstawka_t1.md | 129 | `Za plecami premiera -- kobieta. Wicepremier Wolska.` | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ21_wstawka_t1.md | 160 | [SCEN] `Za plecami premiera -- kobieta. Wicepremier Wolska.` / `Obserwuje go. Wie, co będzie. Czeka.` / `Kamera ani razu nie trafia na jej twarz z … | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ21_wstawka_t1.md | 354 | SCEN L1154 `Ale stoi tam. Patrzy.` (ostatnia linia wstawki; mowa o Wolskiej); ROZP L1348 `12–16s: Za plecami premiera — Wicepremier Wolska.` | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ21_wstawka_t1.md | 357 | SCEN2 L42 `Wicepremier Katarzyna Wolska  ~58 lat. Dawna minister finansów. Twarda.`; HAND L73-L75 (w E02 `Katarzyna Wolska, ~58 l.`, w E03 `Anna Wolska, 51 l.`); … | PROPOZYCJA ZMIANY: imię Wolskiej: „Anna" (E02 L42/L111 po zmianie) ; PROPOZYCJA ZMIANY: wiek Wolskiej: 51 (zamiast ok. 48 / ok. 58) ; PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W1, W2, W3, W4 |
| ujecia/UJ21_wstawka_t1.md | 362 | SCEN2 L115-L116 (Wolska, E02, T PLUS 2) `WICEPREMIER WOLSKA` / `Ogłaszam stan wyjątkowy na terenie całego kraju.` | PROPOZYCJA ZMIANY: funkcja Wolskiej w opisie E02: „Wicepremier, od T+2 p.o. premiera" (ECHO-052; E03 L915); funkcja „wicepremier" w odniesieniu do E01 (T-1, przed T+2) bez zmiany | ECHO-052: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ21_wstawka_t1.md | 388 | - **Q-07 (wiek i imie Wolskiej, RZ-07).** A) ok. 48 lat (BEAT L14); B) ok. 58 lat (SCEN2 L42); C) wlasciciel ustala wiek i imie … | PROPOZYCJA ZMIANY: wiek Wolskiej: 51 (zamiast ok. 48 / ok. 58) | ECHO-052: zgodność pliku z decyzją; trafia: W2, W3 |

Liczniki (kolumny W1…W4 = linie / wystąpienia dla każdego wzorca osobno; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień wszystkich wzorców):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | W2 (l/w) | W3 (l/w) | W4 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 2/2 | 1/1 | 0/0 | 3/7 | 3 | 10 |
| pakiet/A03_biblia_postaci.md | 2/2 | 1/1 | 2/2 | 8/8 | 8 | 13 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 3/3 | 0/0 | 3/3 | 7/7 | 8 | 13 |
| ujecia/UJ21_wstawka_t1.md | 1/2 | 2/3 | 3/4 | 7/8 | 8 | 17 |
| **RAZEM pliki produkcyjne (liczba plików: 4)** | **8/9** | **4/5** | **8/9** | **25/30** | **27** | **53** |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 0/0 | 0/0 | 0/0 | 4/4 | 4 | 4 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 10/12 | 3/3 | 2/2 | 12/15 | 18 | 32 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 2)** | **10/12** | **3/3** | **2/2** | **16/19** | **22** | **36** |
| **RAZEM ogółem (liczba plików: 6)** | **18/21** | **7/8** | **10/11** | **41/49** | **49** | **89** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem co najmniej jednego wzorca W1…W4 (kontrola: `grep -n -iE` wzorcem grep z bloku wyżej):

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 248, 392, 427, 454 | 4 | 4 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 39, 87, 95, 148, 149, 150, 208, 219, 220, 222, 382, 384, 446, 496, 544, 566, 876, 885 | 18 | 32 |

**(d) Uwagi**

- E03 wymaga zgodności (pyt. 3). Źródło imienia i wieku: E03 L13 „ANNA WOLSKA — wicepremier, 51 lat. Prowadzi odbudowę kraju."; E03 L293 „WOLSKA stoi przy mapie. Wyraźnie starsza niż w E02 -- nie datą, ale spojrzeniem." pozostaje zgodne (51 lat w E02 po zmianie i w E03).
- Funkcja: E03 OKREŚLA funkcję p.o. premiera — E03 L915-L916 „Commander Ford. Tu Anna Wolska, pełniąca obowiązki / premiera Rzeczypospolitej Polskiej.", L923 „Pani Premier.", L1242 „PREMIER WOLSKA" (kontrola: `grep -n -i "obowiązki" scenariusze/ZERO_mini_serial_E03_ARES_rev.md` → L915). Dlatego trzeci element ECHO-052 (funkcja) wchodzi do tabeli jako zmiana E02 (wiersze L42, L111, L115, L120, L421, L895, L1319); jednocześnie E03 L13 i L889 nazywają ją „wicepremier" — sprzeczność wewnątrz E03 zapisana jako K8 (DO_DECYZJI), nie rozstrzygnięta.
- Ekspozycja produkcyjna: UJ21 (wstawka T-1) ma otwarte pytanie Q-07 o imię i wiek Wolskiej (A: 48, B: 58, C: właściciel); ECHO-052 zamyka je wartością 51 / Anna. W E01 funkcja „Wicepremier" (L1151, wstawka T-1) zostaje.
- Kolizja imion „Anna" (Wolska, Sowa, Ford) i „Ania": patrz Konflikty K5.

## ECHO-053 — Paweł umiera T0 04:14; nagłówki sc. 12-13; ujęcie Dąbrowskiego z Verą (pyt. 4 = A)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L59):**

> ECHO-053 | 2026-12-05 | **Pyt. 4 = A: Pawel umiera T0 04:14, Dabrowski z ujeciem z Vera.** Cytat: "4a". Nota i E03 zgodne; przesuniecie naglowkow sc. 12-13; dodajemy ujecie Dabrowskiego z Vera. **ODCZYT ORKIESTRATORA — do sprostowania jednym zdaniem, jesli intencja byla inna:** ujecie Dabrowskiego z Vera jest nowym elementem spoza scenariusza: powstaje jako WYPELNIENIE (ECHO-061) powiazane ze scena, z opisem w tabeli zmian.

**(b) Miejsca zmian**

**Tabela zmian w scenariuszach**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E01 | 1050 | T MINUS 2 DNI | PROPOZYCJA ZMIANY: T MINUS 1 DZIEŃ (sc. 12, OIT, noc — noc poprzedzająca T0) | ECHO-053: przesunięcie nagłówków sc. 12-13 tak, by zgon o 04:14 wypadł w T0 (ANALIZA-001 E01-16, wariant 2) |
| E01 | 1108 | T MINUS 1 DZIEŃ | PROPOZYCJA ZMIANY: T ZERO (sc. 13, korytarz, świt T0) | jw.: zgon „o czwartej czternaście" (L1119) = świt T0, zgodne z notą L27 („Aga przy zwłokach Pawła") |
| E01 | 1222 | Patrzy na własne dłonie. | PROPOZYCJA ZMIANY: WYPEŁNIENIE (ECHO-053, ECHO-061): w montażu sc. 14 jedno ujęcie bez dialogu: Vera w hotelu widzi na ekranie nekrolog z nazwiskiem Dąbrowskiego, po czym patrzy na własne dłonie (ANALIZA-001 E01-12, wariant 1). Forma obrazu (nekrolog / lista zmarłych): DO_DECYZJI przy pisaniu pliku sceny | ECHO-053: „dodajemy ujęcie Dąbrowskiego z Verą"; element spoza scenariusza = WYPEŁNIENIE wg odczytu ECHO-053; nie dopisuje faktów ponad zapis E01 L46-47 (umiera w Zero Day) |

**Miejsca sprawdzone, bez zmiany / do decyzji**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E01 | 1119 | O czwartej czternaście. | BEZ ZMIANY (kontrola zgodności): godzina 04:14 zostaje; zmienia się tylko dzień (T0) | ECHO-053 |
| E01 | 27 | teczką i zdjęciem Piotra. Aga przy zwłokach Pawła. | BEZ ZMIANY (kontrola zgodności): nota zgodna po zmianie (zgon w T0) | ECHO-053: „Nota i E03 zgodne" |
| E01 | 47 | i umiera poza kadrem w Zero Day. | BEZ ZMIANY (kontrola zgodności): Dąbrowski nadal nie pojawia się w teraźniejszości; ujęcie z Verą pokazuje nekrolog, nie osobę | zgodne z zapisem obsady |
| E02 | 38 | Żona Pawła Bryka -- który umarł w E01, o 04:14. | BEZ ZMIANY (kontrola zgodności): zgodne | ECHO-053 |
| E03 | 1401 | Mój mąż. Umarł o czwartej rano. W pierwszym dniu. | BEZ ZMIANY (kontrola zgodności): po zmianie zgodne: T0 = „pierwszy dzień" | ECHO-053: „E03 zgodne" |
| E01 | 1140 | WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ  [CZAS: ok. 0,75 min] | DO_DECYZJI: wstawka T-1 (L1140) stoi po sc. 13, która po zmianie jest T0; kolejność nie jest chronologiczna (patrz Konflikty K1) | ECHO-053 nie rozstrzyga miejsca ani nagłówka wstawki |

**(c) Wpływ na pliki produkcyjne**

**Miejsca w plikach produkcyjnych**

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: T MINUS 2 DNI
W1 grep  : T MI[nń]U[sś] 2 D[nń]I
W2 python: T MINUS 1 DZIE
W2 grep  : T MI[nń]U[sś] 1 D[zźż]I[eę]
W3 python: czwartej czternas|04:14
W3 grep  : [cć][zźż]w[aą]rt[eę]j [cć][zźż]t[eę]r[nń][aą][sś]|04:14
W4 python: smierc o 04:14 w T-1|zgon Pawla|Smierci Pawla nie pokazujemy|dzien smierci Pawla|Dzien smierci Pawla
W4 grep  : [sś]mi[eę]r[cć] [oó] 04:14 w T-1|[zźż]g[oó][nń] P[aą]w[lł][aą]|[sś]mi[eę]r[cć]i P[aą]w[lł][aą] [nń]i[eę] p[oó]k[aą][zźż]uj[eę]my|d[zźż]i[eę][nń] [sś]mi[eę]r[cć]i P[aą]w[lł][aą]|D[zźż]i[eę][nń] [sś]mi[eę]r[cć]i P[aą]w[lł][aą]
```

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 191 | … on-screen. Ostatni kadr Pawła to splecione dłonie z Agą. Cięcie do korytarza po. Monitor milknie jako sound bridge między scenami.`; `SC L1119` `O czwartej czternaście.` | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 ; PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W3, W4 |
| pakiet/A01_biblia_serialu.md | 253 | T MINUS 2 DNI, noc | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A01_biblia_serialu.md | 254 | T MINUS 1 DZIEŃ, świt | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A01_biblia_serialu.md | 255 | … ¦ Wstawka T-1 ¦ L1140 ¦ 0,75 ¦ T MINUS 1 DZIEŃ ¦ studio (SC nie podaje nagłówka lokacji) ¦ M ¦ prezenterka, premier, Wolska … | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A01_biblia_serialu.md | 334 | `SC L1050` `T MINUS 2 DNI` | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A01_biblia_serialu.md | 335 | `SC L1108` `T MINUS 1 DZIEŃ` | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 ; PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W2, W3, W4 |
| pakiet/A01_biblia_serialu.md | 336 | `SC L1140` `WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ  [CZAS: ok. 0,75 min]` | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A01_biblia_serialu.md | 563 | `SC L1108` `T MINUS 1 DZIEŃ` i `SC L1119` `O czwartej czternaście.` | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 ; PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W2, W3, W4 |
| pakiet/A01_biblia_serialu.md | 692 | S13, po `SC L1119` `O czwartej czternaście.` (nie przed — nie zdradzać odpowiedzi na `SC L1116` `O której?`) | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A01_biblia_serialu.md | 858 | … z PSE, obecność Piotra, los Michała, śmierć Dąbrowskiego, dzień śmierci Pawła, tolerancja czasu, baza Sceny 1) mają warianty w `AN3` sekcja 5 (Q1, Q2, Q3, … | PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A02_przewodnik_wizualny.md | 225 | … ¦ Sc. 12 OIT, noc ¦ W2 ¦ T MINUS 2 DNI ¦ 2 / 2 ¦ T ¦ zblizenie monitora, sredni przy lozku, insert … | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A02_przewodnik_wizualny.md | 226 | T MINUS 1 DZIEN, «ŚWIT» (SC L1107) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A02_przewodnik_wizualny.md | 227 | … 21 ¦ T-1 studio, premier ¦ W3 ¦ T MINUS 1 DZIEN ¦ 2 / 2 ¦ T ¦ kadr telewizyjny, konferencja ¦ ROZP L1334-L1352; … | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A02_przewodnik_wizualny.md | 633 | naglowek «T MINUS 2 DNI» (SC L1050): w obrazie BRAK DANYCH | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A02_przewodnik_wizualny.md | 634 | naglowek «T MINUS 1 DZIEŃ» (SC L1108): w obrazie BRAK DANYCH | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A03_biblia_postaci.md | 572 | … z grupa studentow), 7 (przez szybe na korytarzu, zywy), 12 (OIT, noc); smierc poza kadrem miedzy sc. 12 a 13 (`SC L1119` `O czwartej czternaście.`) | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A04_arkusze_glosow.md | 374 | S12, `SC L1050` `T MINUS 2 DNI` | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A04_arkusze_glosow.md | 375 | S13, `SC L1108` `T MINUS 1 DZIEŃ` | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W2, W3 |
| pakiet/A05_biblia_lokacji.md | 177 | «INT. SZPITAL BIELAŃSKI, OIT -- NOC» (SC L1049); «T MINUS 2 DNI» (SC L1050) | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A05_biblia_lokacji.md | 178 | «INT. SZPITAL BIELAŃSKI, KORYTARZ -- ŚWIT» (SC L1107); «T MINUS 1 DZIEŃ» (SC L1108) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A05_biblia_lokacji.md | 179 | «WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ  [CZAS: ok. 0,75 min]» (SC L1140) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A05_biblia_lokacji.md | 394 | «Nieruchoma, ciepła mimo kontekstu.» (OPIS L98), «Kamera przy łóżku, nie ponad nim.» (OPIS L98); smierci Pawla nie pokazujemy (NTECH L75; A01 ZS-10) | PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 366 | … z dialogiem («za osiem minut», `SC L105`; «O czwartej czternaście.», `SC L1119`); (5) kadr z zegarem po `SC L1119` ujawnia odpowiedz przed kwestia — A01 … | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 378 | ¦ «O czwartej czternaście.» ¦ dialog, S13 ¦ L1119 ¦ brak rekwizytu zegara ¦ | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 544 | S13 po «O czwartej czternaście.» (`SC L1119`), nie przed | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 562 | zegar po «O czwartej czternaście.» | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 582 | smierci Pawla nie pokazujemy (`U06 L148`; `N08 L75`) | PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 644 | Czy dopuszczamy zegar w S13 po «O czwartej czternaście.» (IW-25, RS-5)? | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A07_biblia_dzwieku.md | 116 | **Dzwiek niesie to, czego obraz nie pokazuje.** Smierci Pawla nie pokazujemy; monitor milknie jako most miedzy scenami | PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A07_biblia_dzwieku.md | 581 | S13 po `SC L1119` `O czwartej czternaście.` (nie przed) | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 171 | W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 241 | W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 393 | #### RD-K06 — W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 399 | W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 400 | … `Aga przy zwłokach Pawła` (nota); `SC L1108` `T MINUS 1 DZIEŃ` ; `SC L1119` `O czwartej czternaście.` ; `SC L43` `Umrze w tym odcinku.`. AN1 … | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W2, W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 402 | B (PROPOZYCJA). T0 o 04:14: naglowki sc. 12-13 przesuniete, montaz Zero Day zaczyna sie od Agi (AN1 wariant 2). Plusy: (1) nota i E03 zgodne … | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1233 | … MINUS 10 DNI`, `SC L1140` `WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ`. Seedance 2.5 przyjmuje jedno ratio na zadanie (`R3S L67` `w 2.5 dla I2V/extend/edit … | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1510 | W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ18_scena11.md | 472 | … `INT. SZPITAL BIELAŃSKI, OIT -- NOC` i `T MINUS 2 DNI` ([SCEN] L1049-L1050), pierwszy obraz `Paweł na łóżku. Monitor. Gorączka wysoka.` ([SCEN] L1052); dzwiek sceny: … | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ19_scena12.md | 19 | `INT. SZPITAL BIELAŃSKI, OIT -- NOC` (SCEN L1049); znacznik czasu `T MINUS 2 DNI` (SCEN L1050); czy znacznik jest napisem ekranowym: BRAK DANYCH (LK-09) | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ19_scena12.md | 95 | znacznik osi czasu w naglowku sceny (SCEN L1050 `T MINUS 2 DNI`) | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ19_scena12.md | 120 | `SCENA 12  [CZAS: ok. 5 min]` / `INT. SZPITAL BIELAŃSKI, OIT -- NOC` / `T MINUS 2 DNI` | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ19_scena12.md | 134 | … napisow (SCEN L1052 `Monitor.`); w ujeciach plik nie wpisuje zadnych cyfr ani zegara (LK-05). Czy `T MINUS 2 DNI` jest napisem ekranowym: BRAK DANYCH (LK-09). | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ19_scena12.md | 297 | … glosu, bez gestu podkreslajacego; napiecie widoczne w oczach, oddechu i szczece Agi (PROPOZYCJA, wynika z tonu sceny). Smierci Pawla nie pokazujemy ([TECH] L75; [PRZ] L148). | PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ19_scena12.md | 468 | … instynkty.` ... `SCENA 12  [CZAS: ok. 5 min]` / `INT. SZPITAL BIELAŃSKI, OIT -- NOC` / `T MINUS 2 DNI` (typ przejscia nie jest wskazany) | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ19_scena12.md | 473 | wariant 2 przesuwa naglowki Sceny 12-13 (smierc o 04:14 w T0); wtedy `T MINUS 2 DNI` w tej sekwencji trzeba przeliczyc (RZ-13, Q-15) | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W1, W3 |
| ujecia/UJ19_scena12.md | 481 | … `INT. SZPITAL BIELAŃSKI, KORYTARZ -- ŚWIT` / `T MINUS 1 DZIEŃ` / `Aga siedzi na krześle przy ścianie. Oczy suche.` (typ przejscia nie jest wskazany) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ19_scena12.md | 483 | `JOANNA (cicho) / O której?` / `AGA / O czwartej czternaście.`: smierc Pawla pada poza kadrem miedzy sekwencjami; scenariusz nie podaje, kiedy dokladnie (LK-12) | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ19_scena12.md | 542 | `T MINUS 2 DNI` (SCEN L1050); `T MINUS 1 DZIEŃ` (SCEN L1108); `O czwartej czternaście.` (SCEN L1119) | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) ; PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W1, W2, W3 |
| ujecia/UJ19_scena12.md | 559 | czy `T MINUS 2 DNI` jest napisem na ekranie | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) | ECHO-053: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ19_scena12.md | 562 | … wzgledem konca sekwencji (SCEN L1119 podaje tylko godzine w rozmowie (`O czwartej czternaście.`) w Scenie 13); NOC w Scenie 12 vs `ŚWIT` w Scenie 13 | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ19_scena12.md | 585 | bez zmian: `T MINUS 2 DNI`, `T MINUS 1 DZIEŃ`, smierc o 04:14 w T-1 | PROPOZYCJA ZMIANY: sc. 12: „T MINUS 1 DZIEŃ" (noc przed T0) ; PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 ; PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W1, W2, W3, W4 |
| ujecia/UJ20_scena13.md | 18 | SCENA 13, odcinek E01 ADAM (SCEN L1106-L1137); w kolejnosci scenariusza po SCENIE 12 (SCEN L1048-L1103), przed WSTAWKA MEDIALNA -- T MINUS 1 DZIEN (SCEN L1140) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 19 | `INT. SZPITAL BIELAŃSKI, KORYTARZ -- ŚWIT` (SCEN L1107); znacznik czasu akcji `T MINUS 1 DZIEŃ` (SCEN L1108); czy znacznik jest napisem ekranowym: BRAK DANYCH (LK-09) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 89 | znacznik osi czasu w naglowku sceny (SCEN L1108 `T MINUS 1 DZIEŃ`) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 90 | … (Zero Day), T-1 = dzien przed nim (`T MINUS 1 DZIEŃ`); uzyte w opisie rozbieznosci RZ-04, pytania Q-12, sek. 5.1 (AN1 E01-16) oraz w nazwach … | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 121 | `SCENA 13  [CZAS: ok. 2 min]` / `INT. SZPITAL BIELAŃSKI, KORYTARZ -- ŚWIT` / `T MINUS 1 DZIEŃ` | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 133 | … na ekranie, tablicy ani rekwizycie z napisem. Czy `T MINUS 1 DZIEŃ` jest napisem ekranowym: BRAK DANYCH (LK-09); plik nie wpisuje zadnego napisu do ujec. | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 140 | ¦ K02 ¦ L1118-L1119 ¦ Aga ¦ `O czwartej czternaście.` ¦ UJ20-04 ¦ | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ20_scena13.md | 184 | AGA: PL "O czwartej czternaście." / EN PROPOZYCJA: "At four fourteen."; okno mowy 11,5-13,2 s | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ20_scena13.md | 217 | wejscie 0,5 s; Aga: "O czwartej czternaście." (PL i EN do 13,2 s); cisza | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ20_scena13.md | 248 | … podkreslajacego; napiecie widoczne w oczach, oddechu i szczece Agi (PROPOZYCJA, wynika z [POD] L131: `gdzieś w oczach, w oddechu`). Smierci Pawla nie pokazujemy ([TECH] L75). | PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ20_scena13.md | 380 | … `INT. SZPITAL BIELAŃSKI, KORYTARZ -- ŚWIT` / `T MINUS 1 DZIEŃ` / `Aga siedzi na krześle przy ścianie. Oczy suche.` (typ przejscia nie jest wskazany) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 385 | … przesuwa smierc o 04:14 do T0, a SCENA 13 stalaby sie switem T0; wtedy `T MINUS 1 DZIEŃ` w tej sekwencji trzeba przeliczyc (RZ-04, Q-12) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W2, W3 |
| ujecia/UJ20_scena13.md | 389 | ### 5.2 Wyjscie: SCENA 13 -> WSTAWKA MEDIALNA -- T MINUS 1 DZIEN (kolejnosc wg SCEN i PRZ) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 393 | … / `Nie odwraca się.` ... `WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ  [CZAS: ok. 0,75 min]` / `Kilka kanałów wyłączyło się bez wyjaśnienia. Zostały trzy.` … | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 440 | `T MINUS 1 DZIEŃ` (SCEN L1108); `O czwartej czternaście.` (SCEN L1119) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W2, W3 |
| ujecia/UJ20_scena13.md | 444 | `## SCENA 13 — INT. SZPITAL BIELAŃSKI, KORYTARZ — ŚWIT, T MINUS 1 DZIEŃ` (ROZP L1281); `SCENA 13  [CZAS: ok. 2 min]` (SCEN L1106) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 462 | … smierci do tej sekwencji i kiedy dokladnie zaczyna sie `ŚWIT` wzgledem 04:14; `Cięcie w chwilę po śmierci Pawła` (PRZ L148) wobec `od północy` (SCEN L1124) | BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 | ECHO-053: zgodność pliku z decyzją; trafia: W3 |
| ujecia/UJ20_scena13.md | 463 | czy `T MINUS 1 DZIEŃ` jest napisem na ekranie | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ20_scena13.md | 485 | bez zmian: `T MINUS 1 DZIEŃ`, smierc o 04:14 w T-1 | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) ; BEZ ZMIANY (kontrola zgodności): godzina zgonu 04:14 zostaje; zmienia się dzień na T0 ; PROPOZYCJA ZMIANY: dzień zgonu = T0 (nie T-1) | ECHO-053: zgodność pliku z decyzją; trafia: W2, W3, W4 |
| ujecia/UJ21_wstawka_t1.md | 21 | … (RZ-03). Stacja i miasto: BRAK DANYCH. Znacznik czasu `T MINUS 1 DZIEŃ` (SCEN L1140); pora dnia: BRAK DANYCH (Scena 13 jest o switcie, SCEN L1107) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ21_wstawka_t1.md | 91 | T-1, T MINUS 1 DZIEN, T-10, T-5, T-7 | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ21_wstawka_t1.md | 123 | `WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ  [CZAS: ok. 0,75 min]` | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ21_wstawka_t1.md | 351 | SCEN L1140 `WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ  [CZAS: ok. 0,75 min]`; ROZP L1358 `**PRZYJĘTY CZAS WSTAWKI MEDIALNEJ 4: 45s**` | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ22_scena14_zero_day.md | 89 | T ZERO, T MINUS 1 DZIEN, T PLUS 8 | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ22_scena14_zero_day.md | 469 | … tamtej sekwencji (sek. 8). Os czasu: wstawka ma T MINUS 1 DZIEN (SCEN L1140), a SCENA 14 T ZERO (SCEN L1158): skok o jeden dzien … | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ23_scena15.md | 86 | … osi czasu w naglowku sceny (SCEN L1228 `T PLUS 8`); T MINUS = dni przed zdarzeniem Zero Day (np. SCEN L1108 `T MINUS 1 DZIEŃ`) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ23_scena15.md | 438 | `T MINUS 1 DZIEŃ` (SCEN L1108); `Format „T PLUS 8 DNI”.` (AN1 L296); `T PLUS 9` (SCEN2 L54) | PROPOZYCJA ZMIANY: sc. 13: „T ZERO" (świt T0); wstawka T-1 — DO_DECYZJI (K1) | ECHO-053: zgodność pliku z decyzją; trafia: W2 |

Liczniki (kolumny W1…W4 = linie / wystąpienia dla każdego wzorca osobno; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień wszystkich wzorców):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | W2 (l/w) | W3 (l/w) | W4 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 2/2 | 5/5 | 4/4 | 4/4 | 10 | 15 |
| pakiet/A02_przewodnik_wizualny.md | 2/2 | 3/3 | 0/0 | 0/0 | 5 | 5 |
| pakiet/A03_biblia_postaci.md | 0/0 | 0/0 | 1/1 | 0/0 | 1 | 1 |
| pakiet/A04_arkusze_glosow.md | 1/1 | 1/1 | 1/1 | 0/0 | 2 | 3 |
| pakiet/A05_biblia_lokacji.md | 1/1 | 2/2 | 0/0 | 1/1 | 4 | 4 |
| pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 0/0 | 0/0 | 5/5 | 1/1 | 6 | 6 |
| pakiet/A07_biblia_dzwieku.md | 0/0 | 0/0 | 1/1 | 1/1 | 2 | 2 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 0/0 | 2/3 | 7/8 | 0/0 | 8 | 11 |
| ujecia/UJ18_scena11.md | 1/1 | 0/0 | 0/0 | 0/0 | 1 | 1 |
| ujecia/UJ19_scena12.md | 9/9 | 3/3 | 5/7 | 2/2 | 13 | 21 |
| ujecia/UJ20_scena13.md | 0/0 | 14/14 | 7/9 | 2/2 | 19 | 25 |
| ujecia/UJ21_wstawka_t1.md | 0/0 | 4/4 | 0/0 | 0/0 | 4 | 4 |
| ujecia/UJ22_scena14_zero_day.md | 0/0 | 2/2 | 0/0 | 0/0 | 2 | 2 |
| ujecia/UJ23_scena15.md | 0/0 | 2/2 | 0/0 | 0/0 | 2 | 2 |
| **RAZEM pliki produkcyjne (liczba plików: 14)** | **16/16** | **38/39** | **31/36** | **11/11** | **79** | **102** |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 1/1 | 1/1 | 9/10 | 2/2 | 11 | 14 |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md | 0/0 | 0/0 | 1/1 | 0/0 | 1 | 1 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 0/0 | 0/0 | 1/1 | 0/0 | 1 | 1 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 3)** | **1/1** | **1/1** | **11/12** | **2/2** | **13** | **16** |
| **RAZEM ogółem (liczba plików: 17)** | **17/17** | **39/40** | **42/48** | **13/13** | **92** | **118** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem co najmniej jednego wzorca W1…W4 (kontrola: `grep -n -iE` wzorcem grep z bloku wyżej):

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 42, 234, 235, 389, 453, 468, 497, 566, 695, 731, 804 | 11 | 14 |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md | 28 | 1 | 1 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 730 | 1 | 1 |

**(d) Uwagi**

- E03 (pyt. 4): E03 L1401 „Mój mąż. Umarł o czwartej rano. W pierwszym dniu." jest zgodne z T0 po zmianie; zgodność formalna do potwierdzenia przez właściciela (E03 poza zakresem, G7).
- Pliki produkcyjne UJ19 i UJ20 (sc. 12 i 13) są cytowane jako „mogą być w rundzie": ich pytania Q-15 / Q-12 („bez zmian: T-1" vs „wariant 2: T0") zamyka ECHO-053 na korzyść wariantu 2; edycja dopiero po zamknięciu rundy.
- Nowe ujęcie Dąbrowskiego z Verą wydłuża montaż sc. 14 o czas ujęcia: BRAK DANYCH (ANALIZA-001 nie podaje czasu tego ujęcia).

## ECHO-054 — Przebudowa montaży 1 i 7 w E02 (pyt. 5 = A)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L60):**

> ECHO-054 | 2026-12-05 | **Pyt. 5 = A: przebudowa montazy 1 i 7 w E02.** Cytat: "5a". Chronologia czysta: komunikat T+2 po naradzie T+3 w kolejnosci logicznej; napis "T+8 dni" uzgodniony.

**(b) Miejsca zmian (wariant ANALIZA-002 E02-03 w. 1+2 i E02-08 w. 1, zgodnie z D-08 A)**

**Tabela zmian w scenariuszach**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 100 | T PLUS 1 DO T PLUS 8 | PROPOZYCJA ZMIANY: T PLUS 1 DO T PLUS 2 | chronologia czysta: montaż 1 kończy się przed naradą z sc. 1A (T+3) |
| E02 | 121 | Apeluję do wszystkich obywatelek o spokój | PROPOZYCJA ZMIANY: drugą kwestię Wolskiej (od „Apeluję…" do „Damy radę.") przenieść za scenę 1A, bez zmiany słów; w montażu 1 zostaje ogłoszenie stanu wyjątkowego | ECHO-054: komunikat po naradzie; narada (L270 „Co mówimy społeczeństwu?") odzyskuje stawkę (E02-03) |
| E02 | 302 | Za godzinę jestem na antenie. | PROPOZYCJA ZMIANY: po scenie 1A krótki beat: Wolska odczytuje komunikat (kwestie z montażu 1) | realizacja zapowiedzi L302 (E02-03 wariant 2) |
| E02 | 134 | T PLUS 3: Sklep spożywczy. Kolejka do kasy -- wyłącznie kobiety. Dłuższa niż zwykle. Kilka wózków po brzegi. Ktoś kłóci się przy ostatnim opakowaniu kawy. | PROPOZYCJA ZMIANY: beat T+3 przenieść do montażu 5A (kolejność chronologiczna) | E02-03 wariant 1 |
| E02 | 138 | T PLUS 4: Blok mieszkalny. Na drzwiach kartka: | PROPOZYCJA ZMIANY: beat T+4 przenieść do montażu 5A | jw. |
| E02 | 142 | T PLUS 5: Szpital. Drzwi zamknięte. Kartka: | PROPOZYCJA ZMIANY: beat T+5 przenieść do montażu 5A | jw. |
| E02 | 145 | T PLUS 6: Wieczór. Karolina w salonie -- telefon przy uchu. | PROPOZYCJA ZMIANY: beat T+6 przenieść do montażu 5A | jw. |
| E02 | 150 | T PLUS 8: Wschodnia Warszawa, blok. Kobieta na balkonie. | PROPOZYCJA ZMIANY: beat T+8 przenieść do montażu 5A | jw. |
| E02 | 594 | T PLUS 7 DO T PLUS 8 | PROPOZYCJA ZMIANY: T PLUS 3 DO T PLUS 8 (nagłówek montażu 5A po dołączeniu beatów T+3–T+6 z montażu 1; beaty T+7–T+8 już tu są); kolejność beatów wewnątrz 5A: DO_DECYZJI (K3) | konsekwencja przeniesienia beatów T+3–T+8 do montażu 5A (ANALIZA-002 E02-03 wariant 1); nagłówek 5A obejmuje dziś tylko T+7–T+8 |
| E02 | 154 | Napis biały na czarnym: T PLUS 8 DNI | PROPOZYCJA ZMIANY: napis zostaje w brzmieniu „T PLUS 8 DNI" (bez zmiany tekstu) i przechodzi razem z beatem T+8 (L150) do montażu 5A jako napis zamykający ten montaż; wariantu „T PLUS 3 DNI" (ANALIZA-002 E02-03 wariant 1) NIE stosuję — ECHO-054 mówi „napis T+8 dni uzgodniony"; miejsce napisu względem beatu „T PLUS 8, ŚWIT" w 5A i względem prologu T+9: DO_DECYZJI (K3) | ECHO-054: „napis „T+8 dni" uzgodniony"; napis liczy dni od T0 do beatu T+8, więc podąża za tym beatem; spójne z bezwarunkową zmianą L100 i przeniesieniem beatów T+3–T+8 (wiersze L134–L150) |
| E02 | 865 | T PLUS 9 DO T PLUS 11 | PROPOZYCJA ZMIANY: T PLUS 9 DO T PLUS 10 (montaż 7 uciąć na T+10 po południu, briefing 3); beaty T+10 wieczór i T+11 przenieść za scenę 6C jako krótki montaż „po wyłączeniu" | E02-08 wariant 1: montaż 7 nakłada się na 6A, 7A, 6B, 6C i ujawnia wynik 6C przed sceną |
| E02 | 913 | T PLUS 11, ŚWIT: | PROPOZYCJA ZMIANY: beat przenieść za scenę 6C (montaż „po wyłączeniu") | E02-08 wariant 1 |
| E02 | 931 | Centrum PSE -- za oknem świt. | PROPOZYCJA ZMIANY: usunąć wiersz (duplikat beatu wyjścia z sc. 6C) | E02-08 wariant 1 (usunięcie L931–L933) |
| E02 | 933 | Marta zostaje sama przy wygasłej konsoli. | PROPOZYCJA ZMIANY: usunąć wiersz | jw.; ten sam beat jest w sc. 6C |
| E02 | 895 | Wicepremier Wolska -- BRIEFING 3. | PROPOZYCJA ZMIANY: sprawdzić numerację briefingów po przeniesieniu komunikatu (BRIEFING 3, BRIEFING 4) | E02-03 „Skutki": numeracja wystąpień |
| E02 | 2052 | Scena 1    Aftermath montaż + komunikat Wolskiej (T+1-8)   ok. 3,0 min | PROPOZYCJA ZMIANY: tabela czasów: wiersz sc. 1 do przeliczenia (montaż T+1–2; komunikat jako osobny beat po 1A); nowy czas: BRAK DANYCH | E02-03 „Skutki": czas sc. 1 maleje o ok. 1 min (PROPOZYCJA analizy) |

**Miejsca sprawdzone, bez zmiany / do decyzji**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 111 | T PLUS 2: Sala konferencyjna. Wicepremier KATARZYNA WOLSKA | BEZ ZMIANY (kontrola zgodności): beat T+2 (ogłoszenie stanu wyjątkowego) zostaje w montażu 1 | E02-03 |
| E02 | 159 | INT. SALA KONFERENCYJNA, KANCELARIA PREMIERA -- T PLUS 3 | BEZ ZMIANY (kontrola zgodności): narada T+3 bez zmiany | E02-03 |
| E02 | 270 | Co mówimy społeczeństwu? | BEZ ZMIANY (kontrola zgodności): pytanie narady zostaje | E02-03 |
| E02 | 2085 | WOLSKA: Widzimy ją cztery razy -- coraz mniej otoczona ludźmi, | BEZ ZMIANY (kontrola zgodności): nota o liczbie występów Wolskiej do przeliczenia po przebudowie (DO_DECYZJI: liczba po przeniesieniu komunikatu) | E02-03 „Skutki": nota L2085 |

**(c) Wpływ na pliki produkcyjne**

Pliki produkcyjne (UJ, pakiet A01–A07, rejestr) obejmują E01; montaże 1 i 7 E02 nie mają jeszcze ujęć ani wpisów. Wzorce: „montaż 1 / montaż 7 E02", „T PLUS 1 DO T PLUS 8".

**Miejsca w plikach produkcyjnych**

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: T PLUS 1 DO T PLUS 8|T PLUS 9 DO T PLUS 11|monta[zż] 7|Aftermath
W1 grep  : T P[lł]U[sś] 1 D[oó] T P[lł]U[sś] 8|T P[lł]U[sś] 9 D[oó] T P[lł]U[sś] 11|m[oó][nń]t[aą][zż] 7|[aą]ft[eę]rm[aą]th
```

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 297 | `SC2 L100` `T PLUS 1 DO T PLUS 8`; `SC2 L54` `T PLUS 9` | PROPOZYCJA ZMIANY: wpis o montażach E02 uzgodnić z ECHO-054 | ECHO-054: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A01_biblia_serialu.md | 299 | brak muzyki dramatycznej przez pierwsze dziesięć minut po prologu; montaż aftermath bez muzyki | PROPOZYCJA ZMIANY: wpis o montażach E02 uzgodnić z ECHO-054 | ECHO-054: zgodność pliku z decyzją; trafia: W1 |

Liczniki (kolumny W1…W1 = linie / wystąpienia dla każdego wzorca osobno; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień wszystkich wzorców):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 2/3 | 2 | 3 |
| **RAZEM pliki produkcyjne (liczba plików: 1)** | **2/3** | **2** | **3** |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 6/6 | 6 | 6 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 1/1 | 1 | 1 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 2)** | **7/7** | **7** | **7** |
| **RAZEM ogółem (liczba plików: 3)** | **9/10** | **9** | **10** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem co najmniej jednego wzorca W1…W1 (kontrola: `grep -n -iE` wzorcem grep z bloku wyżej):

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 34, 87, 115, 117, 804, 881 | 6 | 6 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 39 | 1 | 1 |

**(d) Uwagi**

- Odczyt ECHO-054 zawiera sprzeczność wewnętrzną: „komunikat T+2 po naradzie T+3". Komunikat jest oznaczony T+2 (E02 L111), narada T+3 (E02 L159); czysta chronologia wymaga, by komunikat (kwestie z L119–L128) padł po naradzie. Zapis w tabeli realizuje intencję „chronologia czysta"; etykieta dnia komunikatu po przeniesieniu = DO_DECYZJI (K2).
- Spójność wierszy: zmiana L100 (T PLUS 1 DO T PLUS 2) i przeniesienie beatów T+3–T+8 do montażu 5A (L134–L150) są bezwarunkowe i wzajemnie zgodne; napis „T PLUS 8 DNI" (L154) zostaje w brzmieniu zgodnie z ECHO-054 i przechodzi z beatem T+8 do 5A. Odrzucone warianty z ANALIZA-002: „T PLUS 3 DNI" (zmienia napis uzgodniony w ECHO-054) oraz pozostawienie beatów T+3–T+8 w montażu 1 (sprzeczne z „komunikat po naradzie").
- E03: brak wymogu zgodności (montaże E02).
- Wariant przebudowy (ANALIZA-002 D-08 A: montaż 1 do T+2 + komunikat po 1A; montaż 7 podzielony) wzięty z raportu, nie z dopisanej wiedzy.

## ECHO-055 — Prolog E02 = T+9 ze zdaniem o zgubionym kursie (pyt. 6 = A)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L61):**

> ECHO-055 | 2026-12-05 | **Pyt. 6 = A: prolog E02 = T+9 ze zdaniem o zgubionym kursie.** Cytat: "a" (szosty element w ciagu "5a, a, 7a"). **ODCZYT ORKIESTRATORA — do sprostowania jednym zdaniem, jesli intencja byla inna:** odpowiedz "a" bez numeru czytam jako 6A (pozycja miedzy 5a i 7a); jesli chodzilo o co innego, popraw jednym zdaniem.

**(b) Miejsca zmian**

**Tabela zmian w scenariuszach**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 56 | Reżysersko: ciągłość z ostatnim kadrem odcinka pierwszego. Statek | PROPOZYCJA ZMIANY: na końcu akapitu reżyserskiego dopisać jedno zdanie, że statek zgubił kurs (autopilot zgubił kurs w nocy); sens z ANALIZA-002 E02-04 wariant 3, dokładne brzmienie zdania: BRAK DANYCH | ECHO-055: prolog T+9 „ze zdaniem o zgubionym kursie"; łączy E01 („idzie kursem") z E02 („dryfuje") |

**Miejsca sprawdzone, bez zmiany**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 54 | T PLUS 9 | BEZ ZMIANY (kontrola zgodności): nagłówek prologu zostaje T+9 | ECHO-055 |
| E02 | 70 | Z mgły wyłania się dziób gazowca. Ten sam statek. Dryfuje bokiem do | BEZ ZMIANY (kontrola zgodności): dryf zostaje (wyjaśniony nowym zdaniem) | E02-04 wariant 3 |
| E02 | 886 | Świnoujście. Terminal LNG -- dzień po uderzeniu. | BEZ ZMIANY (kontrola zgodności): T+10 zostaje spójne z prologiem T+9 | E02-04: „zachowuje L886" |
| E01 | 1228 | T PLUS 8 | BEZ ZMIANY (kontrola zgodności): E01 sc. 15 (T+8) bez zmiany | wariant 3 zmienia tylko E02 |
| E01 | 1249 | kurs ustawiony, prędkość stała, autopilot trzyma linię. Na monitorze | BEZ ZMIANY (kontrola zgodności): E01: statek na autopilocie, idzie kursem | dopisane zdanie w E02 wyjaśnia różnicę |
| E01 | 1255 | horyzoncie. Tam, daleko, majaczą światła terminalu. Statek widmo idzie | BEZ ZMIANY (kontrola zgodności): E01 L1255 bez zmiany | jw. |

**(c) Wpływ na pliki produkcyjne**

**Miejsca w plikach produkcyjnych**

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: T PLUS 9|T\+9|T PLUS 8 DNI
W1 grep  : T P[lł]U[sś] 9|T\+9|T P[lł]U[sś] 8 D[nń]I
W2 python: SCEN2 L5[0-9]
W2 grep  : [sś][cć][eę][nń]2 [lł]5[0-9]
```

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 297 | `SC2 L100` `T PLUS 1 DO T PLUS 8`; `SC2 L54` `T PLUS 9` | BEZ ZMIANY (kontrola zgodności): E01 sc. 15 = T+8; prolog E02 = T+9 (różnica jednego dnia opisana w UJ23 RZ-10 / AN1) — kontrola | ECHO-055: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A01_biblia_serialu.md | 572 | Ruch statku w E01 a prolog E02; T+8 a T+9 | BEZ ZMIANY (kontrola zgodności): E01 sc. 15 = T+8; prolog E02 = T+9 (różnica jednego dnia opisana w UJ23 RZ-10 / AN1) — kontrola | ECHO-055: zgodność pliku z decyzją; trafia: W1 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 530 | … SC L1196 w razie potrzeby) i format "T PLUS 8 DNI". Plusy: (1) zgodne z obrazem "jakby przysnal"; (2) zachowuje autopilot i trase. Minusy: (1) … | BEZ ZMIANY (kontrola zgodności): E01 sc. 15 = T+8; prolog E02 = T+9 (różnica jednego dnia opisana w UJ23 RZ-10 / AN1) — kontrola | ECHO-055: zgodność pliku z decyzją; trafia: W1 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1535 | Ostatnie zgony na pokladzie niedawno (dopuszczenie zgonow po T0, zmiana SC L1196 w razie potrzeby) i format "T PLUS 8 DNI" | BEZ ZMIANY (kontrola zgodności): E01 sc. 15 = T+8; prolog E02 = T+9 (różnica jednego dnia opisana w UJ23 RZ-10 / AN1) — kontrola | ECHO-055: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ23_scena15.md | 437 | `gazoport (Świnoujście)` (HAND L102); `EXT. ŚWINOUJŚCIE / TERMINAL LNG (GAZOPORT) -- ŚWIT` (SCEN2 L53) | BEZ ZMIANY (kontrola zgodności): odwołanie do prologu E02 (L54-L59) — kontrola po dopisaniu zdania | ECHO-055: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ23_scena15.md | 438 | `T MINUS 1 DZIEŃ` (SCEN L1108); `Format „T PLUS 8 DNI”.` (AN1 L296); `T PLUS 9` (SCEN2 L54) | BEZ ZMIANY (kontrola zgodności): E01 sc. 15 = T+8; prolog E02 = T+9 (różnica jednego dnia opisana w UJ23 RZ-10 / AN1) — kontrola ; BEZ ZMIANY (kontrola zgodności): odwołanie do prologu E02 (L54-L59) — kontrola po dopisaniu zdania | ECHO-055: zgodność pliku z decyzją; trafia: W1, W2 |
| ujecia/UJ23_scena15.md | 472 | napis `T PLUS 8` lub `T PLUS 8 DNI` (AN1 L296) na poczatku sekwencji | BEZ ZMIANY (kontrola zgodności): E01 sc. 15 = T+8; prolog E02 = T+9 (różnica jednego dnia opisana w UJ23 RZ-10 / AN1) — kontrola | ECHO-055: zgodność pliku z decyzją; trafia: W1 |
| ujecia/UJ23_scena15.md | 473 | `ŚWINOUJŚCIE -- GAZOPORT` z diakrytykami (jak SCEN2 L53); zmiana tekstu scenariusza wymaga decyzji (G2) | BEZ ZMIANY (kontrola zgodności): odwołanie do prologu E02 (L54-L59) — kontrola po dopisaniu zdania | ECHO-055: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ23_scena15.md | 497 | prolog E02 (SCEN2 L52-L72): ciaglosc tego samego statku (RZ-02, RZ-09, RZ-10, Q-12) | BEZ ZMIANY (kontrola zgodności): odwołanie do prologu E02 (L54-L59) — kontrola po dopisaniu zdania | ECHO-055: zgodność pliku z decyzją; trafia: W2 |

Liczniki (kolumny W1…W2 = linie / wystąpienia dla każdego wzorca osobno; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień wszystkich wzorców):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | W2 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 2/4 | 0/0 | 2 | 4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 2/2 | 0/0 | 2 | 2 |
| ujecia/UJ23_scena15.md | 2/3 | 4/4 | 5 | 7 |
| **RAZEM pliki produkcyjne (liczba plików: 3)** | **6/9** | **4/4** | **9** | **13** |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 2/3 | 0/0 | 2 | 3 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 29/34 | 0/0 | 29 | 34 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 8/9 | 0/0 | 8 | 9 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 3)** | **39/46** | **0/0** | **39** | **46** |
| **RAZEM ogółem (liczba plików: 6)** | **45/55** | **4/4** | **48** | **59** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem co najmniej jednego wzorca W1…W2 (kontrola: `grep -n -iE` wzorcem grep z bloku wyżej):

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 296, 493 | 2 | 3 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 33, 37, 44, 87, 101, 102, 103, 117, 119, 132, 198, 200, 204, 205, 212, 370, 371, 376, 472, 477, 583, 592, 593, 594, 596, 647, 669, 675, 878 | 29 | 34 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 9, 10, 18, 19, 20, 21, 22, 39 | 8 | 9 |

**(d) Uwagi**

- Styk z ECHO-054: napis „T PLUS 8 DNI" (L154; po przebudowie w montażu 5A, wiersz L154 wg ECHO-054) stoi w pliku PO prologu T+9 (L54) — widz zobaczy najpierw T+9, potem „8 DNI" (K3, DO_DECYZJI).
- E03: brak wymogu zgodności.

## ECHO-056 — Zasada „bez mężczyzn" w E02 absolutna (pyt. 7 = A)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L62):**

> ECHO-056 | 2026-12-05 | **Pyt. 7 = A: zasada "bez mezczyzn" w E02 absolutna.** Cytat: "7a". Zaden zywy mezczyzna w kadrze ani w dzwieku; wyjatki: zmarli z E01 i zdjecia; sylwetki z kilofem do zmiany.

**(b) Miejsca zmian (punkty M01–M14 i E02-20 z ANALIZA-002; brzmienia z raportu jako PROPOZYCJE)**

**Tabela zmian w scenariuszach**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 66 | kilka sylwetek przy konsolach. Cały terminal trzyma się na tych | PROPOZYCJA ZMIANY: kilka kobiecych sylwetek przy konsolach (M02) | ECHO-056: żaden żywy mężczyzna w kadrze; płeć sylwetek nieokreślona |
| E02 | 83 | Trzy kobiety na molo giną. Sylwetki w budynku operacyjnym -- giną. | PROPOZYCJA ZMIANY: Trzy kobiety na molo giną. Kobiece sylwetki w budynku operacyjnym -- giną. (M02) | jw. |
| E02 | 620 | GŁOS W RADIU | PROPOZYCJA ZMIANY: GŁOS W RADIU (kobieta) (M04) | ECHO-056: żaden mężczyzna w dźwięku; płeć głosu nieokreślona |
| E02 | 1254 | Ktoś poza kadrem mówi coś cicho. | PROPOZYCJA ZMIANY: Asystentka poza kadrem mówi coś cicho. (M05) | jw. |
| E02 | 1535 | Za oknem: porzucone auto na poboczu. Ktoś dostosował | PROPOZYCJA ZMIANY: bez kierowcy w kadrze (M07); brzmienie linii: BRAK DANYCH | kierowca nieokreślony |
| E02 | 1522 | Inni wynoszą rzeczy. Bez pośpiechu, bez paniki. | PROPOZYCJA ZMIANY: Inne wynoszą rzeczy. Bez pośpiechu, bez paniki. (M06) | rodzaj gramatyczny sugeruje mężczyzn |
| E02 | 1949 | Gdzieś z tyłu ktoś zaczyna śpiewać -- niski głos, stara pieśń, | PROPOZYCJA ZMIANY: niski kobiecy głos (M08) | ECHO-056: żaden mężczyzna w dźwięku |
| E02 | 2025 | Łopata. Ostrze sztyletu. Kilof zarzucony na ramię. Trzonek kopaczki. | PROPOZYCJA ZMIANY: jedna lampa wyłuskuje kobiecą dłoń lub warkocz, widz wie, że to kobiety (ANALIZA-002 E02-M10, wariant 1); wiersz z narzędziami zostaje | ECHO-056: „sylwetki z kilofem do zmiany"; didaskalia mówią „Kobiety", reżyseria każe nie pokazywać twarzy |
| E02 | 177 | MINISTER INFRASTRUKTURY | PROPOZYCJA ZMIANY: MINISTRA INFRASTRUKTURY (E02-20; to samo dla pozostałych etykiet „MINISTER" — grep poniżej); zakres (czy ECHO-056 obejmuje etykiety rodzaju): DO_DECYZJI | etykieta rodzaju męskiego może sugerować mężczyznę przy stole |
| E02 | 161 | Okrągły stół. Osiem kobiet -- ministrowie, szefowe służb, | PROPOZYCJA ZMIANY: Osiem kobiet -- ministry, szefowe służb, (E02-20) | jw. |

**Miejsca sprawdzone, bez zmiany**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 71 | wiatru, powoli, nieuchronnie. Na pokładzie nieruchome cienie martwej | BEZ ZMIANY (kontrola zgodności): martwa załoga z E01 = wyjątek „zmarli z E01"; zostaje (opcjonalnie dystans/ujęcie z daleka jak w E02-M01 wariant 3) | ECHO-056 wyjątek 1 |
| E02 | 369 | przyklejone do krawędzi monitora: Paweł i dwie małe dziewczynki, | BEZ ZMIANY (kontrola zgodności): zdjęcie zmarłego Pawła = wyjątek „zdjęcia" | ECHO-056 wyjątek 2 |
| E02 | 1970 | Karolina mała przy torcie urodzinowym, Marta i Piotrek | BEZ ZMIANY (kontrola zgodności): zdjęcie Piotra = wyjątek „zdjęcia" | ECHO-056 wyjątek 2 (M09) |
| E02 | 1246 | Za nią -- tylko jedna kobieta z notatkami. | BEZ ZMIANY (kontrola zgodności): bez zmiany; uwaga do promptu: ekipa telewizyjna all-female (M13) | brak mężczyzn w tekście |
| E02 | 364 | jednej z tablic: "Tomasz Kamiński, W-wa, 14.03 -- pacjent zero". | BEZ ZMIANY (kontrola zgodności): napis na tablicy, nie postać; bez zdjęcia pacjenta (M14) | napis ≠ żywy mężczyzna; ryzyko: zdjęcie na tablicy |

**(c) Wpływ na pliki produkcyjne**

**Miejsca w plikach produkcyjnych**

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: bez mezczyzn
W1 grep  : b[eę][zźż] m[eę][zźż][cć][zźż]y[zźż][nń]
W2 python: zywy mezczyzn|zywych mezczyzn
W2 grep  : [zźż]ywy m[eę][zźż][cć][zźż]y[zźż][nń]|[zźż]ywy[cć]h m[eę][zźż][cć][zźż]y[zźż][nń]
```

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 70 | fragmenty o zasadzie „bez mężczyzn” (informacja o serialu) | PROPOZYCJA ZMIANY: zasadę E02 zapisać jednoznacznie wg ECHO-056 (żaden żywy mężczyzna w kadrze ani w dźwięku; wyjątki: zmarli z E01, zdjęcia; sylwetki z kilofem do zmiany); status „zakres otwarty / wyjątki nierozstrzygnięte" zastąpić | ECHO-056: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A01_biblia_serialu.md | 194 | **Zasada E02 „bez mężczyzn w kadrze”** — tylko informacja o serialu (nie dotyczy E01) | PROPOZYCJA ZMIANY: zasadę E02 zapisać jednoznacznie wg ECHO-056 (żaden żywy mężczyzna w kadrze ani w dźwięku; wyjątki: zmarli z E01, zdjęcia; sylwetki z kilofem do zmiany); status „zakres otwarty / wyjątki nierozstrzygnięte" zastąpić | ECHO-056: zgodność pliku z decyzją; trafia: W1, W2 |
| pakiet/A01_biblia_serialu.md | 303 | Zasada „bez mężczyzn w kadrze” | PROPOZYCJA ZMIANY: zasadę E02 zapisać jednoznacznie wg ECHO-056 (żaden żywy mężczyzna w kadrze ani w dźwięku; wyjątki: zmarli z E01, zdjęcia; sylwetki z kilofem do zmiany); status „zakres otwarty / wyjątki nierozstrzygnięte" zastąpić | ECHO-056: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A01_biblia_serialu.md | 826 | **ZERO-PAKIET-001-Q3 — Zasada E02 „bez mężczyzn w kadrze” w tej biblii (ZS-13).** | PROPOZYCJA ZMIANY: zasadę E02 zapisać jednoznacznie wg ECHO-056 (żaden żywy mężczyzna w kadrze ani w dźwięku; wyjątki: zmarli z E01, zdjęcia; sylwetki z kilofem do zmiany); status „zakres otwarty / wyjątki nierozstrzygnięte" zastąpić | ECHO-056: zgodność pliku z decyzją; trafia: W1 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1478 | zasada "bez mezczyzn" w E02: zakres i wyjatki | PROPOZYCJA ZMIANY: zasadę E02 zapisać jednoznacznie wg ECHO-056 (żaden żywy mężczyzna w kadrze ani w dźwięku; wyjątki: zmarli z E01, zdjęcia; sylwetki z kilofem do zmiany); status „zakres otwarty / wyjątki nierozstrzygnięte" zastąpić | ECHO-056: zgodność pliku z decyzją; trafia: W1 |

Liczniki (kolumny W1…W2 = linie / wystąpienia dla każdego wzorca osobno; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień wszystkich wzorców):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | W2 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 4/5 | 1/1 | 4 | 6 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1/1 | 0/0 | 1 | 1 |
| **RAZEM pliki produkcyjne (liczba plików: 2)** | **5/6** | **1/1** | **5** | **7** |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 12/12 | 2/2 | 13 | 14 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 1)** | **12/12** | **2/2** | **13** | **14** |
| **RAZEM ogółem (liczba plików: 3)** | **17/18** | **3/3** | **18** | **21** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem co najmniej jednego wzorca W1…W2 (kontrola: `grep -n -iE` wzorcem grep z bloku wyżej):

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 40, 44, 170, 180, 271, 297, 319, 321, 536, 834, 857, 866, 879 | 13 | 14 |

**(d) Uwagi**

- Grep E02: linie z etykietą „MINISTER" (rodzaj męski): 4 (L177, L272, L278, L1001).
- Nawet po zmianach wyjątek „zmarli z E01" stosuje się wyłącznie do ciał w prologu (E01 sc. 15 pokazuje je jako mężczyzn).
- E03: zasada dotyczy E02; zgodność E03 nie jest wymagana w tej tabeli.

## ECHO-057 — Telefon satelitarny: w E02 „oddzwonię rano", przyjęcie w E03 (pyt. 8 = A)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L63):**

> ECHO-057 | 2026-12-05 | **Pyt. 8 = A: telefon satelitarny — w E02 "oddzwonie rano", przyjecie w E03.** Cytat: "8a". E03 poza zakresem (ECHO-005): odnotowuje sie tylko, ze wymaga zgodnosci.

**(b) Miejsca zmian (brzmienie z ANALIZA-002 E02-22, wariant 2)**

**Tabela zmian w scenariuszach**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 1875 | Jutro rano. | PROPOZYCJA ZMIANY: Oddzwonię rano. (blok: „Tak. / Rozumiem. / Oddzwonię rano.") | ECHO-057: w E02 „oddzwonię rano" — decyzja zapada w E03 |
| E02 | 1883 | Jutro rano jadę do Warszawy. | PROPOZYCJA ZMIANY: przeformułować na „może będę musiała" (E02-22, skutki); dokładne brzmienie: BRAK DANYCH | decyzja jeszcze nie podjęta |
| E02 | 1884 | Chcę żebyś pojechała ze mną. | PROPOZYCJA ZMIANY: przeformułować jako zamiar warunkowy („może będę musiała…"); brzmienie: BRAK DANYCH | jw. |
| E02 | 1902 | Zofia. Jutro rano muszę wyjechać. | PROPOZYCJA ZMIANY: Zofia. Jutro rano może będę musiała wyjechać. (brzmienie robocze wg „może będę musiała") | jw. |
| E02 | 1929 | Jutro rano muszę jechać. | PROPOZYCJA ZMIANY: Jutro rano może będę musiała jechać. (brzmienie robocze) | jw. |
| E02 | 2099 | AGA: Odchodzi. Wie gdzie. Nie mówi. Najkrótsze pożegnanie | PROPOZYCJA ZMIANY: nota autorska do przeformułowania: decyzja Agi otwarta do E03 (brzmienie: BRAK DANYCH) | E02-22 skutki: nota L2099-L2100 |

**Miejsca sprawdzone / do decyzji**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E02 | 1869 | Telefon satelitarny Agi dzwoni. Bierze go. | DO_DECYZJI: skąd Aga ma telefon satelitarny (ANALIZA-002 E02-21); ECHO-057 tego nie rozstrzyga | jedyny telefon satelitarny Agi w E02 |
| E03 | 238 | Doktor Aga Bryk. Choroby zakaźne, Bielański. Jestem gotowa. Dołączam. | BEZ ZMIANY (kontrola zgodności): przyjęcie wezwania w E03 — zgodne z ECHO-057 | ECHO-057: „przyjęcie w E03" |
| E03 | 242 | Tak. Ale mam warunek. Przyślijcie dwoje ludzi z wojska na tę farmę. | BEZ ZMIANY (kontrola zgodności): warunek w E03 jest skutkiem nocnego napadu (sc. 19 E02) — bez zmian | E02-22 wariant 2 |
| E03 | 233 | Szare, mokre światło. AGA stoi na podwórku z telefonem przy uchu -- jedna kreska | BEZ ZMIANY (kontrola zgodności): E03 L233: „jedna kreska zasięgu" — telefon komórkowy/satelitarny do rozstrzygnięcia (E02-21/-22 skutki) | ECHO-057: E03 poza zakresem, odnotowanie wymogu zgodności |

**(c) Wpływ na pliki produkcyjne**

**Miejsca w plikach produkcyjnych**

Brak trafień w plikach produkcyjnych dla wzorców tej decyzji (metoda liczenia: patrz „Metoda liczenia"): 0 linii, 0 wystąpień.

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: satelit|oddzwonie
W1 grep  : [sś][aą]t[eę][lł]it|[oó]dd[zźż]w[oó][nń]i[eę]
```

Liczniki (kolumna W1 = linie / wystąpienia; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|
| **RAZEM pliki produkcyjne (liczba plików: 0)** | **0/0** | **0** | **0** |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 12/14 | 12 | 14 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 2/2 | 2 | 2 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 2)** | **14/16** | **14** | **16** |
| **RAZEM ogółem (liczba plików: 2)** | **14/16** | **14** | **16** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem wzorca W1:

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 38, 154, 156, 157, 158, 160, 166, 388, 816, 831, 843, 883 | 12 | 14 |
| analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 16, 35 | 2 | 2 |

**(d) Uwagi**

- E03 wymaga zgodności (pyt. 8): E03 (sc. rano, ujęcia 8–9) przedstawia przyjęcie wezwania jak po raz pierwszy („Jestem gotowa. Dołączam."); po zmianie w E02 („Oddzwonię rano.") jest to zgodne. ECHO-057 mówi, że E03 jest poza zakresem (ECHO-005) i odnotowuje się tylko wymóg zgodności — zmian w E03 nie proponuję.
- Ścieżka: brak trafień w plikach produkcyjnych dla wzorca „satelit|oddzwonie" (zakres E01).

## ECHO-058 — E01 = 60 min z czołówką i Sceną 15; E02 po ECHO (pyt. 9 = A)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L64):**

> ECHO-058 | 2026-12-05 | **Pyt. 9 = A: E01 = 60 min z czolowka i Scena 15; E02 po ECHO.** Cytat: "9a". Jeden cel metrazu; najwyzszy koszt generowania. **ODCZYT ORKIESTRATORA — do sprostowania jednym zdaniem, jesli intencja byla inna:** 60 min to cel produkcyjny; faktyczny metraz wyniknie z plikow scen (luki: ECHO-061), nie jest gwarancja modelu.

**WYLICZENIE (grep etykiet `[CZAS: ok. X min]`):** E01 = 23 etykiet, suma 60.5 min; E02 = 29 etykiet, suma 73.5 min. Czołówka 62 s = 1.03 min (źródło: `ADR L44` „Metraż realny ~52 min + czołówka (62 s)", cytowane w `A01_biblia_serialu.md`; plik ADR poza zakresem odczytu tej tabeli). E01: 60.5 + 1.03 = 61.53 min wobec celu 60 min (różnica +1.53 min, WYLICZENIE).

**(b) Miejsca zmian**

**Tabela zmian w scenariuszach**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E01 | 3 | Format: ok. 60 minut | PROPOZYCJA ZMIANY: Format: ok. 60 minut (w tym czołówka i Scena 15) | ECHO-058: jeden cel metrażu; „60 min z czołówką i Sceną 15" |
| E02 | 3 | Format: ok. 65 minut | DO_DECYZJI: docelowy metraż E02 po przebudowie — BRAK DANYCH (ECHO-058 mówi tylko „E02 po ECHO"; ANALIZA-002 D-07: 65 / ok. 66,5 / 67) | suma etykiet E02 = 73.5 min wobec „ok. 65"; po ECHO-054/-056/-057 zmieni się czas sc. 1 i 7 |

**Miejsca sprawdzone, bez zmiany**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E01 | 1226 | SCENA 15 -- STATEK WIDMO  [CZAS: ok. 1,5 min] | BEZ ZMIANY (kontrola zgodności): Scena 15 wchodzi w 60 min; etykieta 1,5 min zostaje | ECHO-058 |
| E01 | 186 | Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ." [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] | BEZ ZMIANY (kontrola zgodności): nie dotyczy metrażu (kontrola, że napisy P nie zmieniają czasu) | ECHO-051 × ECHO-058: napisy bez wpływu na etykiety |

**(c) Wpływ na pliki produkcyjne**

**Miejsca w plikach produkcyjnych**

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: 52 min 15
W1 grep  : 52 mi[nń] 15
W2 python: (rozpiska|ARS|suma) 52:15
W2 grep  : (r[oó][zźż]pi[sś]k[aą]|[aą]R[sś]|[sś]um[aą]) 52:15
W3 python: ~52 min
W3 grep  : ~52 mi[nń]
W4 python: 52.55 min
W4 grep  : 52.55 mi[nń]
W5 python: Metraz realny
W5 grep  : M[eę]tr[aą][zźż] r[eę][aą][lł][nń]y
W6 python: ok\. 60 minut
W6 grep  : [oó]k\. 60 mi[nń]ut
W7 python: \b60,5\b
W7 grep  : \b60,5\b
W8 python: ~65 min
W8 grep  : ~65 mi[nń]
W9 python: czolowk[a-z]* \(62|czolowka 62|czolowke 62
W9 grep  : [cć][zźż][oó][lł][oó]wk[a-z]* \(62|[cć][zźż][oó][lł][oó]wk[aą] 62|[cć][zźż][oó][lł][oó]wk[eę] 62
```

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 136 | - Format i gatunek: `SC L3` `Format: ok. 60 minut`; `SC L4` `Gatunek: Sci-Fi / Dramat społeczny`. | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W6 |
| pakiet/A01_biblia_serialu.md | 258 | ¦ — ¦ **Suma** ¦ — ¦ **60,5** ¦ — ¦ — ¦ — ¦ — ¦ | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W7 |
| pakiet/A01_biblia_serialu.md | 260 | … 2 + 0,75 + 4 + 1,5 = **60,5 min** (zgodnie z `AN1T`: 60,5). Nagłówek mówi `SC L3` `Format: ok. 60 minut` — RK-15 (metraż). | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W6, W7 |
| pakiet/A01_biblia_serialu.md | 276 | ¦ **Razem** ¦ — ¦ **23** ¦ **60,5** ¦ 100% ¦ | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W7 |
| pakiet/A01_biblia_serialu.md | 278 | … + 0,75 = 3,5 (zgodne z `AN1T` i `AN1`). Udziały: 40,5 / 60,5 = 66,9%; 16,5 / 60,5 = 27,3%; 3,5 / 60,5 = 5,8%. | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W7 |
| pakiet/A01_biblia_serialu.md | 552 | … **E01 — ADAM** (~65 min)`; `ARS L1554` `52 min 15s` (`ARS` = rozpiska sekundowa, tabela 0.4; błąd rachunkowy rozpiski, `AN3 R-14`: suma jej „przyjętych” czasów … | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W1, W3, W5, W6, W7, W8, W9 |
| pakiet/A01_biblia_serialu.md | 839 | … C) 52–55 min (rozpiska i log decyzji; z czołówką lub bez). *Skutek:* liczba klipów i koszt prób (`C03_budzet_i_koszty.md`); rozpiska 52:15 jest błędem rachunkowym (`AN3 R-14`). | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W2, W4, W7 |
| pakiet/A01_biblia_serialu.md | 893 | Lista tekstów do czołówki (62 s) i plik `ZERO_czolowka.md` z archiwum | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W9 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 152 | `ADR L44` `Metraż realny ~52 min + czołówka (62 s)` | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W3, W5, W6, W9 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 198 | Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 236 | Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 832 | #### RD-P01 — Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 838 | Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 839 | … d, policzone od zera); rozpiska: `ARS L1554` `52 min 15s` (blad rachunkowy, AN3 R-14); handoff: `HO L42` `- **E01 — ADAM** (~65 min)`; log decyzji … | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W1, W2, W3, W5, W6, W7, W8, W9 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 840 | … z SC i z suma etykiet CZAS (60,5 min); (2) miesci sc. 15 i ewentualne dodatki z RD-K07 i RD-K19. Minusy: (1) wymaga redystrybucji czasu … | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W7 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 842 | … ADR (log decyzji rewizyjnych). Minusy: (1) podstawa liczbowa (ARS 52:15) to blad rachunkowy (AN3 R-14); (2) wymaga skrocenia scen lub wyciecia (zmiana tresci, G2, G3). | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W2, W4, W9 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1175 | … Plan wdrozeniowy: `PL L128` `tytuł w CapCut` (D12). Czolowka 62 s: `ADR L44` `czołówka (62 s)` (RD-P01). Ta pozycja dotyczy samego napisu "ZERO"; miejsce realizacji … | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W9 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1443 | `ARS L1554` `52 min 15s` oraz `HO L42` `~65 min` | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W1, W2, W6, W8 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1505 | Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W4, W9 |
| ujecia/UJ23_scena15.md | 22 | … ma w tabeli ROZP (22 wiersze, wiersz 22 = SCENA 14, ROZP L1542; suma tabeli `52 min 15s`, ROZP L1554; ROZP L1581 `Rozpisano 22 sekwencje`) | PROPOZYCJA ZMIANY: cel metrażu E01 = 60 min z czołówką i Sceną 15 (ECHO-058); wartości 52–55 min / ~65 min / „52:15" zastąpione jako nieobowiązujące | ECHO-058: zgodność pliku z decyzją; trafia: W1 |

Liczniki (kolumny W1…W9 = linie / wystąpienia dla każdego wzorca osobno; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień wszystkich wzorców):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | W2 (l/w) | W3 (l/w) | W4 (l/w) | W5 (l/w) | W6 (l/w) | W7 (l/w) | W8 (l/w) | W9 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pakiet/A01_biblia_serialu.md | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 | 3/3 | 6/9 | 1/1 | 2/2 | 8 | 20 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 2/3 | 3/3 | 2/2 | 6/7 | 2/2 | 3/3 | 2/2 | 2/3 | 5/6 | 11 | 31 |
| ujecia/UJ23_scena15.md | 1/1 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 1 | 1 |
| **RAZEM pliki produkcyjne (liczba plików: 3)** | **4/5** | **4/4** | **3/3** | **7/8** | **3/3** | **6/6** | **8/11** | **3/4** | **7/8** | **20** | **52** |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 0/0 | 0/0 | 1/1 | 1/1 | 0/0 | 8/8 | 12/15 | 4/4 | 1/1 | 19 | 30 |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 1/1 | 2/2 | 0/0 | 0/0 | 2 | 3 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 2/2 | 1/1 | 3/3 | 0/0 | 1/1 | 1/1 | 2/2 | 0/0 | 1/1 | 6 | 11 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 1/2 | 0/0 | 1/2 | 0/0 | 1/1 | 1/1 | 1/1 | 0/0 | 1/1 | 1 | 8 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 4)** | **3/4** | **1/1** | **5/6** | **1/1** | **2/2** | **11/11** | **17/20** | **4/4** | **3/3** | **28** | **52** |
| **RAZEM ogółem (liczba plików: 7)** | **7/9** | **5/5** | **8/9** | **8/9** | **5/5** | **17/17** | **25/31** | **7/8** | **10/11** | **48** | **104** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem co najmniej jednego wzorca W1…W9 (kontrola: `grep -n -iE` wzorcem grep z bloku wyżej):

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 24, 298, 299, 300, 301, 403, 420, 448, 469, 507, 527, 530, 541, 575, 576, 579, 581, 601, 607 | 19 | 30 |
| analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md | 5, 33 | 2 | 3 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 111, 306, 308, 309, 310, 866 | 6 | 11 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 24 | 1 | 8 |

**Trafienia sprawdzone i WYKLUCZONE z mapy wpływu (fałszywe: czas w sekundach lub timecode, nie metraż odcinka; nie dostają PROPOZYCJI ZMIANY i nie wchodzą do liczników)**

| Plik | Linia | Cytat aktualny (do 25 słów) | Powód wykluczenia z mapy wpływu |
|---|---|---|---|
| ujecia/UJ02_scena2.md | 192 | ¦ UJ2-12 ¦ 52-55 ¦ K08 konczy sie (PL ok. 52,7 s, EN ok. 54,3 s); Marta odchodzi, Tomek patrzy za nia ¦ BEAT 10; … | przedział czasu w sekundach wewnątrz ujęcia (tabela ujęć), nie metraż odcinka |
| ujecia/UJ05_scena4.md | 196 | ¦ UJ5-13 ¦ 52-55 ¦ wejscie 0,5 s; Aga mowi K09 (pierwsza czesc) ¦ SCEN L340-L342; BEAT 11 ¦ | przedział czasu w sekundach wewnątrz ujęcia, nie metraż odcinka |
| ujecia/UJ11_blok_p3.md | 157 | ¦ UJ11-13 ¦ z postaciami ¦ 52-55 ¦ 3 ¦ Zblizenie (close-up) Agi ([BEAT] 11; [ROZP] U3 16-18) ¦ Aga P-kadru, patrzy w lewo na … | przedział czasu w sekundach wewnątrz ujęcia, nie metraż odcinka |
| ujecia/UJ11_blok_p3.md | 443 | 52-55 s: Aga odzywa sie cicho (K07, 52,8-53,1 s), czeka | przedział czasu w sekundach („52-55 s”) wewnątrz ujęcia, nie metraż odcinka |
| ujecia/UJ11_blok_p3.md | 469 | 160-163 s: Vera mowi (K23, od 160,5 s); 163-166 s: ciag dalszy; 166-169 s: konczy (168,9 s); 169-170 s: cisza | zakres sekund ujęcia; wiersz nie zawiera wzorca 52-55 ani 60,5 jako metrażu |
| ujecia/UJ11_blok_p3.md | 506 | ¦ K23 ¦ VERA ¦ 17 / 21 ¦ 2,5 ¦ 6,8 / 8,4 ¦ 0,5 ¦ 160,5-168,9 ¦ 1,1 ¦ UJ11-39 ¦ | „160,5” to czas w sekundach (liczba 60,5 wewnątrz 160,5), nie suma etykiet 60,5 min |
| ujecia/UJ15_blok_p4.md | 287 | 52-55 s: stoi przy oknie, deszcz pada; 55-57 s: bez ruchu | przedział czasu w sekundach wewnątrz ujęcia, nie metraż odcinka |
| ujecia/UJ16_scena9.md | 181 | ¦ UJ16-14 ¦ z postaciami ¦ 52-55 ¦ 3 ¦ Plan szeroki salonu, kamera statyczna ([BEAT] L103 "Wide: obie kobiety w salonie. Telewizor gada. Marta … | przedział czasu w sekundach wewnątrz ujęcia, nie metraż odcinka |
| ujecia/UJ16_scena9.md | 246 | ¦ UJ16-14 ¦ 52-55 ¦ plan szeroki: TV gada, Marta slucha, Karolina z widelcem; koniec sekwencji ¦ SCEN L972; BEAT 12 ¦ | przedział czasu w sekundach wewnątrz ujęcia, nie metraż odcinka |
| ujecia/UJ19_scena12.md | 23 | 5 min = 300 s (AN1T L27; AN1 L565: 47:15-52:15 wg kolejnosci pliku); PROPOZYCJA analizy: 4 min (AN1 L650) | znacznik pozycji sceny w osi skumulowanych etykiet (timecode), nie metraż odcinka |
| ujecia/UJ19_scena12.md | 446 | 5 min (47:15-52:15); AN1 L616: ok. 50 slow dialogu w 5 minutach | znacznik pozycji sceny w osi skumulowanych etykiet (timecode), nie metraż odcinka |
| ujecia/UJ20_scena13.md | 23 | 2 min = 120 s (AN1 L566: 52:15-54:15 wg kolejnosci pliku; AN1T L28); PROPOZYCJA analizy: 2 min, bez zmian (AN1 L651) | znacznik pozycji sceny w osi skumulowanych etykiet (timecode), nie metraż odcinka |
| ujecia/UJ20_scena13.md | 357 | ¦ ANALIZA-001 (AN1T L28; AN1 L566) ¦ 120 ¦ +74 ¦ 2 min (52:15-54:15) ¦ | znacznik pozycji sceny w osi skumulowanych etykiet (timecode), nie metraż odcinka |

**(d) Uwagi**

- Suma etykiet E01 + czołówka (61.53 min) przekracza cel 60 min; redystrybucja metrażu (ANALIZA-001 d4: suma PROPOZYCJI 56,75 min + czołówka) jest osobnym zadaniem; tabela nie zmienia etykiet scen (G2). Faktyczny metraż wynika z plików scen i wypełnień (odczyt ECHO-058, ECHO-061), nie jest gwarancją modelu.
- Metraż E02: patrz Konflikty K6.

## ECHO-060 — Karolina: ciemne włosy do ramion, zielona kurtka (pyt. 11 = A)

**(a) Treść decyzji (doslownie z `autobot/DECYZJE.md` L66):**

> ECHO-060 | 2026-12-05 | **Pyt. 11 = A: Karolina — ciemne wlosy do ramion, zielona kurtka.** Cytat: "11a". Zgodne z instrukcja produkcyjna; poprawic A03 (charakterystyki mowily jasne wlosy).

**(b) Miejsca zmian**

Scenariusze: BRAK trafień opisujących włosy lub kurtkę Karoliny (grep `Karolin.*(włos|kurtk)` w E01 i E02: 0 linii), zatem zmiany w scenariuszach: 0. Zmiany dotyczą wyłącznie plików produkcyjnych (tabela niżej).

**Miejsca sprawdzone, bez zmiany**

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| E01 | 35 | Karolina Kowalska          19 lat. Córka Marty i Piotra. Studentka informatyki. | BEZ ZMIANY (kontrola zgodności): obsada nie opisuje włosów ani kurtki — BRAK DANYCH w scenariuszu; kanon wyglądu wg ECHO-060 żyje w plikach produkcyjnych | ECHO-060: „Zgodne z instrukcją produkcyjną" |

**(c) Wpływ na pliki produkcyjne**

**Miejsca w plikach produkcyjnych**

Wzorce tej decyzji (ERE bez rozróżniania wielkości liter; wzorzec „Python" jest stosowany do tekstu po normalizacji znaków polskich — metoda: sekcja „Metoda liczenia"; wzorzec „grep" jest jego rozwinięciem do uruchomienia bezpośrednio na plikach: `LC_ALL=C.UTF-8 grep -ciE "<wzorzec grep>" <plik>`, wystąpienia: `grep -oiE ... | wc -l`):

```
W1 python: Karolin[^|]{0,90}(jasn|ciemn)[a-z]* wlos
W1 grep  : K[aą]r[oó][lł]i[nń][^|]{0,90}(j[aą][sś][nń]|[cć]i[eę]m[nń])[a-z]* w[lł][oó][sś]
W2 python: jasne wlosy, (niski|bluza)|Jasne wlosy, niski
W2 grep  : j[aą][sś][nń][eę] w[lł][oó][sś]y, ([nń]i[sś]ki|b[lł]u[zźż][aą])|J[aą][sś][nń][eę] w[lł][oó][sś]y, [nń]i[sś]ki
W3 python: ciemne wlosy do ramion
W3 grep  : [cć]i[eę]m[nń][eę] w[lł][oó][sś]y d[oó] r[aą]mi[oó][nń]
W4 python: wlosy Karolin
W4 grep  : w[lł][oó][sś]y K[aą]r[oó][lł]i[nń]
```

| Plik | Linia | Cytat aktualny (do 25 słów) | Nowe brzmienie | Uzasadnienie |
|---|---|---|---|---|
| ZERO-PROD-002-scena1-kling/scena1_kling.md | 97 | **Wlosy: sprzecznosc** — `02_charakterystyki_postaci.md`: "Jasne wlosy, niski kucyk lub luzno"; FLOW: "Dark brown shoulder-length hair". SCEN milczy. Przyjeto tymczasowo FLOW (ciemnobrazowe, do ramion), bo na … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W2 |
| ZERO-PROD-002-scena1-kling/scena1_kling.md | 1003 | - **P-5 (wyglad Karoliny).** A) ciemnobrazowe wlosy do ramion (FLOW, CLIP 0); B) jasne wlosy, niski kucyk lub luzno (`02_charakterystyki_postaci.md`); C) inny opis podany przez … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| pakiet/A01_biblia_serialu.md | 546 | `ARCH-02 L24` `**Wygląd:** Jasne włosy, niski kucyk lub luźno.` | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić ; PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W2, W4 |
| pakiet/A01_biblia_serialu.md | 858 | Pytania o wygląd i fakty (włosy Karoliny, nadruk swetra, strój Marty, wygląd Very w epokach, sweter w S10 i S14, imię kolegi z PSE, obecność … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A02_przewodnik_wizualny.md | 844 | «Jasne włosy, niski kucyk lub luźno.» (CHAR L24) | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić ; PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W2, W4 |
| pakiet/A02_przewodnik_wizualny.md | 944 | wyglad postaci i decyzje kanoniczne (wlosy Karoliny, wyglad Very w epokach) | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 193 | Zlecenie: kanon wygladu Karoliny wg instrukcji (ciemne wlosy do ramion, zielona kurtka, bez obraczek) z rozbieznoscia z charakterystyk (jasne wlosy) opisana jawnie jako pytanie ABC. … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W3 |
| pakiet/A03_biblia_postaci.md | 197 | `UAF L26` `Dark brown shoulder-length`; `F1 L71` `dark brown medium-length hair`; `AHO L187` `Karolina (ciemne włosy, zielona kurtka).` | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| pakiet/A03_biblia_postaci.md | 205 | **Q-01 (wlosy Karoliny; pytanie ABC, G3).** Patrz sekcja 11. Do czasu odpowiedzi plik uzywa wartosci "ciemnobrazowe, do ramion" (WG INSTRUKCJI) w opisach referencji i promptow, … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 234 | ### RZ-01 — Wlosy Karoliny: jasne vs ciemnobrazowe do ramion (KRYTYCZNA) | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 235 | - **Wersja A (charakterystyki, beaty):** `A02 L24` `Jasne włosy, niski kucyk lub luźno.`; `BS9 L13` `jasne włosy, bluza`; `BS10 L12` `jasne włosy, bluza, spodnie` | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A03_biblia_postaci.md | 236 | - **Wersja B (instrukcja Flow, handoff, prompty):** `UAF L26` `Dark brown shoulder-length`; `AHO L187` `Karolina (ciemne włosy, zielona kurtka).`; `F1 L71` `dark brown medium-length hair` | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1 |
| pakiet/A03_biblia_postaci.md | 256 | … (bluza firmowa, marynarka, "mundur"); okularow nie maja beaty. Wlosy: `A02 L10` `ciemne włosy spięte niedbale`, `BS2 L10` `Ciemne włosy do ramion, spięte z tyłu` (zgodne). | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W3 |
| pakiet/A03_biblia_postaci.md | 330 | - **Wersja B:** `BS9 L13` `jasne włosy, bluza`; `BS10 L12` `jasne włosy, bluza, spodnie`; `BZD L13` `bluza, siedzi na podłodze pod oknem` | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W2 |
| pakiet/A03_biblia_postaci.md | 653 | - **Wlosy Karoliny (Q-01), okulary dinozaura (Q-02), plecak (Q-13)** wchodza do opisow wszystkich klipow K02-K07; po odpowiedzi wlasciciela opisy w `P002` i w tym pliku … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W4 |
| pakiet/A03_biblia_postaci.md | 1255 | **Q-01 (wlosy Karoliny; wspolne z AN3 Q1; RZ-01).** Jakie wlosy ma Karolina w calym E01? | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 561 | … informatyki.`). Materialy produkcyjne sa sprzeczne: `N02 L24` `Jasne włosy, niski kucyk lub luźno` vs `UAF L26` `Dark brown shoulder-length`; handoff: `HO L241` `ciemne włosy, zielona … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W2 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 563 | … z N02 i beatami sc. 9-10; (2) rozni Karoline od Marty (ciemne wlosy, N02 L10). Minusy: (1) sprzeczne z CLIP 0 i przyjetym tymczasowo opisem … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1441 | `N02 L24` `Jasne włosy, niski kucyk lub luźno` | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić ; PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W2, W4 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1512 | Jasne wlosy, niski kucyk lub luzno (N02) | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ10_wstawka_t7.md | 351 | SCEN nie podaje wygladu telefonu Karoliny i interfejsu komunikatora, nazwy kontaktu Michala na ekranie, wygladu dloni Karoliny; wlosy Karoliny: AN3 R-07 (jasne czy ciemnobrazowe) | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ14_wstawka_t5.md | 422 | POST L24 `**Wygląd:** Jasne włosy, niski kucyk lub luźno.` | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W2 |
| ujecia/UJ14_wstawka_t5.md | 430 | SCEN nie podaje pomieszczenia Karoliny, pory, ubioru, wygladu telefonu i interfejsu, nazwy kontaktu Michala na ekranie; wlosy Karoliny: RZ-16 | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W4 |
| ujecia/UJ16_scena9.md | 208 | Marta: ciemne wlosy, sweter, spodnie ([BEAT] L12); Karolina: jasne wlosy, bluza ([BEAT] L13; RZ-08); talerz nietkniety; grafika paska TE01 identyczna w UJ16-01 i UJ16-14; swiatlo: … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| ujecia/UJ16_scena9.md | 289 | … ujecie z wykonaniem (sek. 3A-3F). Wyglad Marty i Karoliny = ZALOZENIE wg [BEAT] L12-L13 (Marta: 38 lat, ciemne wlosy, domowe ubranie: sweter i spodnie; Karolina: … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| ujecia/UJ16_scena9.md | 477 | BEAT L13 `Karolina Kowalska (19 lat) — jasne włosy, bluza.`; POST L24 `Jasne włosy, niski kucyk lub luźno.` | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| ujecia/UJ16_scena9.md | 490 | … L12 (Marta: ciemne wlosy, sweter, spodnie), L13 (Karolina: jasne wlosy, bluza); POST L10 (Marta: bluza firmowa z nazwa firmy, ubranie robocze), L24; HAND L187; RZ-08 | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| ujecia/UJ16_scena9.md | 511 | … (Marta: 38 lat, ciemne wlosy, sweter i spodnie; Karolina: 19 lat, jasne wlosy, bluza); B) wg karty postaci wlasciciela, gdy bedzie zatwierdzona (m.in. ciemne wlosy … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić ; PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić (zamknąć pytanie o włosy Karoliny: Q-01 / RK-09 / RZ-03 / RZ-07 na korzyść ECHO-060) | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2, W4 |
| ujecia/UJ17_scena10.md | 217 | Karolina: jasne wlosy, bluza, spodnie ([BEAT] L12; RZ-05); swiatlo dzienne z okna po P ([BEAT] L15); telefon na kolanie ekranem ku gorze, ekran podswietlony (ZALOZENIE); … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| ujecia/UJ17_scena10.md | 289 | … promptu laczy ujecie z wykonaniem (sek. 3A-3F). Wyglad Karoliny = ZALOZENIE wg [BEAT] L12 (19 lat, jasne wlosy, bluza, spodnie); kolor wlosow jest sporny (RZ-05, … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| ujecia/UJ17_scena10.md | 491 | HAND L187 `Karolina (ciemne włosy, zielona kurtka).`; AN3T L17-L18 (R-07, R-08: brak planu kostiumow per scena) | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |
| ujecia/UJ17_scena10.md | 532 | - **Q-09 (wyglad i kostium Karoliny, RZ-05, LK-04).** A) wartosci z sek. 3G jako robocze (19 lat, jasne wlosy, bluza, spodnie); B) wg karty postaci … | PROPOZYCJA ZMIANY: Karolina = ciemne włosy do ramion, zielona kurtka (ECHO-060); wersje „jasne włosy, niski kucyk lub luźno / bluza" zastąpić | ECHO-060: zgodność pliku z decyzją; trafia: W1, W2 |

Liczniki (kolumny W1…W4 = linie / wystąpienia dla każdego wzorca osobno; „Linie unikalne" = suma mnogościowa linii; „Wystąpienia razem" = suma wystąpień wszystkich wzorców):

| Plik (produkcyjny; „analiza/” = docs/analiza, tylko odczyt) | W1 (l/w) | W2 (l/w) | W3 (l/w) | W4 (l/w) | Linie unikalne | Wystąpienia razem |
|---|---|---|---|---|---|---|
| ZERO-PROD-002-scena1-kling/scena1_kling.md | 1/1 | 2/2 | 0/0 | 0/0 | 2 | 3 |
| pakiet/A01_biblia_serialu.md | 0/0 | 1/1 | 0/0 | 2/2 | 2 | 3 |
| pakiet/A02_przewodnik_wizualny.md | 0/0 | 1/1 | 0/0 | 2/2 | 2 | 3 |
| pakiet/A03_biblia_postaci.md | 3/3 | 3/6 | 2/2 | 4/4 | 10 | 15 |
| pakiet/E01_rejestr_decyzji_kanonicznych.md | 1/1 | 4/4 | 0/0 | 1/1 | 4 | 6 |
| ujecia/UJ10_wstawka_t7.md | 0/0 | 0/0 | 0/0 | 1/1 | 1 | 1 |
| ujecia/UJ14_wstawka_t5.md | 0/0 | 1/1 | 0/0 | 1/1 | 2 | 2 |
| ujecia/UJ16_scena9.md | 5/7 | 5/7 | 0/0 | 1/1 | 5 | 15 |
| ujecia/UJ17_scena10.md | 4/4 | 4/5 | 0/0 | 0/0 | 4 | 9 |
| **RAZEM pliki produkcyjne (liczba plików: 9)** | **14/16** | **21/27** | **2/2** | **12/12** | **32** | **57** |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 2/2 | 2/4 | 0/0 | 2/2 | 5 | 8 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 1/2 | 2/4 | 0/0 | 1/1 | 2 | 7 |
| **RAZEM docs/analiza, tylko odczyt (liczba plików: 2)** | **3/4** | **4/8** | **0/0** | **3/3** | **7** | **15** |
| **RAZEM ogółem (liczba plików: 11)** | **17/20** | **25/35** | **2/2** | **15/15** | **39** | **72** |

**Mapa wpływu: docs/analiza (źródła tylko do odczytu; cytują stan sprzed decyzji; nie są zmieniane tym plikiem ani przez KANON-002)** — numery linii z trafieniem co najmniej jednego wzorca W1…W4 (kontrola: `grep -n -iE` wzorcem grep z bloku wyżej):

| Plik | Linie z trafieniem (numery) | Linie | Wystąpienia |
|---|---|---|---|
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 122, 257, 259, 260, 267 | 5 | 8 |
| analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 17, 18 | 2 | 7 |

**(d) Uwagi**

- A03 (biblia postaci) jest wskazany wprost przez ECHO-060: pytanie Q-01 (włosy Karoliny) i wersje A/B (RZ-01) zamknąć na korzyść wersji „ciemne włosy do ramion, zielona kurtka"; analogiczne pytania w UJ14, UJ16, UJ17 (RZ-16 / RZ-08 / RZ-05, Q-09), A01 RK-09, A02 RZ-03, rejestrze (RD-K16, RZ-07, Q-10).
- Odcień włosów (uwaga źródłowa, nie PROPOZYCJA): decyzja ECHO-060 (DECYZJE L66) mówi „ciemne wlosy do ramion, zielona kurtka”, a PROPOZYCJE ZMIANY w tabeli powtarzają dokładnie to brzmienie, bez zawężenia. Odcień „ciemnobrazowe” występuje w źródłach produkcyjnych (A03 L197: „ciemnobrazowe, do ramion, luzno, lekka naturalna fala”; A03 powołuje się na `UAF L26` „Dark brown shoulder-length”), nie w decyzji; wpisanie odcienia do kanonu wymagałoby osobnej decyzji właściciela (DO_DECYZJI, jeśli właściciel chce go w kanonie).
- ECHO-059 (styl anime): wariant anime A03 musi przyjąć ten sam wygląd (kolor i długość włosów, zielona kurtka) — osobny temat PAKIET-025; nie dotyczy scenariuszy.
- E03: brak wymogu zgodności w zakresie tej tabeli.

## Konflikty między decyzjami (S-K7)

Sprzeczności zapisane z dwoma cytatami i DO_DECYZJI; nie rozstrzygam (G3). Numeracja K1–K9. Najpierw macierz par wymaganych przez S-K7 (każda para ma wynik: konflikt K# albo „sprawdzone, brak” z dowodem), potem rejestr konfliktów, potem pozostałe sprawdzone pary.

### Macierz par wymaganych (S-K7)

| Para | Decyzje | Wynik | Dowód (cytaty z numerami linii) |
|---|---|---|---|
| 2A × 4A | ECHO-051 × ECHO-053 | sprawdzone, brak | Oś ECHO-051 liczy lata od teraźniejszości (napisy P: E01 L431 „Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE.""), ECHO-053 zmienia tylko nagłówki dni sc. 12-13 (E01 L1050 „T MINUS 2 DNI"; E01 L1108 „T MINUS 1 DZIEŃ"); wiek Very 64 (E01 L37 „Prof. Vera Strand          64 lata. Norweska wirusolog. Mówi po polsku z akcentem.") nie zależy od dnia zgonu Pawła, a Dąbrowski 70 lat (E01 L45 „Prof. Marek Dąbrowski      70 lat. Polski wirusolog, UW. Były mąż Very,") nie zmienia osi (P4: 58 = 70−12, WYLICZENIE); ujęcie z Verą (WYPEŁNIENIE) nie podaje liczb lat ani roku. |
| 2A × 5A | ECHO-051 × ECHO-054 | sprawdzone, brak | ECHO-054 przestawia beaty i etykiety dni T+ tylko w montażach 1 (L98–L156, E02 L100 „T PLUS 1 DO T PLUS 8") i 7 (L863–L936, E02 L865 „T PLUS 9 DO T PLUS 11"); jedyne miejsce E02 z osią lat Very (ECHO-051), E02 L400 „Data: osiemnaście lat temu.", leży w sc. 3 (L357–L442, E02 L358 „INT. SZPITAL BIELAŃSKI, LABORATORIUM -- T PLUS 5"), poza zakresami obu montaży; jednostki rozłączne (lata vs dni). Zmiana E02 L400 → „dwanaście lat temu” (64−52 = 12) nie zależy od etykiet T+. |
| 5A × 6A | ECHO-054 × ECHO-055 | konflikt K3 | patrz K3 (prolog T+9 przed napisem „T PLUS 8 DNI” w montażu 5A) |
| 3B × E01 | ECHO-052 × E01 | sprawdzone, brak | E01 zawiera Wolską tylko w jednym wierszu: E01 L1151 „Za plecami premiera -- kobieta. Wicepremier Wolska." (kontrola: `grep -n -i -E "wolsk|katarzyn|wicepremier" scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` → L1151); brak imienia i wieku (ECHO-052: „E01 bez zmian, o ile nie występuje imię”), a funkcja „Wicepremier” dotyczy wstawki T-1 (E01 L1140 „WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ  [CZAS: ok. 0,75 min]"), czyli przed T+2 (E02 L111 „T PLUS 2: Sala konferencyjna. Wicepremier KATARZYNA WOLSKA"), więc zgodna z „p.o. premiera od T+2”. |
| 7A × 8A | ECHO-056 × ECHO-057 | sprawdzone, brak | Zmiany 8A dotyczą kwestii Agi i Zofii w sc. 17 (L1875, L1883, L1884, L1902, L1929) i noty L2099; drugi rozmówca telefonu nie jest słyszany: E02 L1869 „Telefon satelitarny Agi dzwoni. Bierze go." → tylko kwestie AGI; w E03 rozmówczynią jest kobieta: E03 L234 „zasięgu. Po drugiej stronie urzędniczka z Rządowego Centrum Kryzysowego."; po zmianie 8A w dźwięku E02 nie pojawia się żaden żywy mężczyzna. |

### Rejestr konfliktów

| Nr | Decyzje | Cytat 1 | Cytat 2 | Status |
|---|---|---|---|---|
| K1 | ECHO-053 × układ E01 | E01 L1108 „T MINUS 1 DZIEŃ" → po ECHO-053: „T ZERO" | E01 L1140 „WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ  [CZAS: ok. 0,75 min]" (stoi bezpośrednio po sc. 13) | DO_DECYZJI: wstawka T-1 po scenie T0 łamie chronologię; miejsce lub nagłówek wstawki wskazuje właściciel (ECHO-053 tego nie rozstrzyga) |
| K2 | ECHO-054 (wewnętrzna) | DECYZJE L60: „Chronologia czysta: komunikat T+2 po naradzie T+3 w kolejnosci logicznej" | E02 L111 „T PLUS 2: Sala konferencyjna. Wicepremier KATARZYNA WOLSKA"; E02 L159 „INT. SALA KONFERENCYJNA, KANCELARIA PREMIERA -- T PLUS 3" | DO_DECYZJI: komunikat nie może jednocześnie nosić etykiety T+2 i następować po naradzie T+3; etykieta dnia komunikatu po przebudowie |
| K3 | ECHO-054 × ECHO-055 | E02 L54 „T PLUS 9" (prolog, początek pliku) | E02 L154 „Napis biały na czarnym: T PLUS 8 DNI" (po przebudowie w montażu 5A, E02 L594 „T PLUS 7 DO T PLUS 8"); ECHO-054: „napis "T+8 dni" uzgodniony" | DO_DECYZJI: napis „T PLUS 8 DNI” zostaje w brzmieniu (ECHO-054) i po przeniesieniu wypada po prologu T+9 (ECHO-055) oraz po scenach T+3–T+6; miejsce napisu i kolejność beatów w 5A (która ma już T+7 i „T PLUS 8, ŚWIT") wskazuje właściciel |
| K4 | ECHO-020 × ECHO-050 | ECHO-020 (DECYZJE L26): „Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie." | ECHO-050: „Aga w E02 sc. 3 rozpoznaje oboje rodzicow"; E02 L27 „Aga wie że matka żyje i jest w drodze. Nie wie co zrobiła." | DO_DECYZJI: czy „Aga jeszcze nie" z ECHO-020 obowiązuje do E02 sc. 3 (T+5), a od niej ECHO-050; E01 L16 „Widz nie wie jeszcze, że Aga jest córką Very." oraz E01 L41 „Widz tego jeszcze nie wie." to osobne zapisy E01 (ECHO-020, ANALIZA-001 D-01) |
| K5 | ECHO-052 × imiona | E03 L13 „**ANNA WOLSKA** — wicepremier, 51 lat. Prowadzi odbudowę kraju."; E03 L17 „**COMMANDER ANNA FORD** — dowódca Ares IV, 45 lat. Amerykanka. Spokój pod presją." | E02 L165 „GENERAŁ ANNA SOWA (szefowa sztabu, pięćdziesiąt lat, rzeczowa)"; E02 L321 „Trzecia kobieta -- ANIA, administracja, nie inżynier -- przy monitorach" | DO_DECYZJI: po ECHO-052 trzy „Anna" (Wolska, Sowa, Ford) i „Ania"; nowe imię generał Sowy i los „Ani" (ANALIZA-002 D-03, D-13) |
| K6 | ECHO-058 × ECHO-053 × ECHO-054 | E01 L3 „Format: ok. 60 minut" (suma etykiet E01 60,5 + czołówka 62 s = 61,53 min, WYLICZENIE) | E02 L3 „Format: ok. 65 minut" (suma etykiet E02 73,5 min, WYLICZENIE) | DO_DECYZJI: E01 przekracza 60 min o ok. 1,5 min i dostaje jeszcze nowe ujęcie (ECHO-053, czas BRAK DANYCH); metraż E02 po ECHO-054/-056/-057 = BRAK DANYCH |
| K7 | ECHO-060 × ECHO-059 | ECHO-060: „ciemne wlosy do ramion, zielona kurtka" | ECHO-059: A03/A05 dostają wariant anime | DO_DECYZJI (kontrola, nie sprzeczność dziś): wariant anime A03 musi przejąć wygląd z ECHO-060; osobny temat PAKIET-025 |
| K8 | ECHO-052 (funkcja) × E03 | E03 L13 „**ANNA WOLSKA** — wicepremier, 51 lat. Prowadzi odbudowę kraju."; E03 L889 „Przekazuję do wicepremier Wolskiej." | E03 L915 „Commander Ford. Tu Anna Wolska, pełniąca obowiązki" (+ L916 „premiera Rzeczypospolitej Polskiej."); E03 L1242 „WRACAJĄ. PREMIER WOLSKA: TO SZANSA DLA CAŁEJ LUDZKOŚCI."" | DO_DECYZJI: ECHO-052 każe przyjąć funkcję „wg E03”, a E03 nazywa Wolską zarówno „wicepremier” (L13, L889), jak i „pełniącą obowiązki premiera” (L915-L916, L1242); który zapis jest źródłem dla obsady E02 L42 i granica „od T+2” (L111 vs L117) wskazuje właściciel; E03 poza zakresem (ECHO-005) |
| K9 | ECHO-070 (pkt 4) × zlecenie KANON-001 | DECYZJE L76 (ECHO-070): „(4) kolejnosc: KANON-001 (w toku) -> KANON-002 -> PAKIET-026 (instrukcja audio) i dalej pliki scen; pliki UJ powstale przed zmianami dostaja po KANON-002 mape przesuniec linii” | `autobot/zlecenia/ZERO-KANON-001-tabela-zmian-kanonicznych.md` L14: „kiedy edytowac `scenariusze/`: po zamknieciu plikow produkcyjnych, z backupem G4”; `autobot/SCENARIUSZE.md` L187: „zmiana scenariuszy = osobny, pozniejszy temat, po zamknieciu plikow produkcyjnych” | DO_DECYZJI: tabela stosuje późniejszą decyzję właściciela (ECHO-070: KANON-002 przed plikami scen; pliki UJ dostają mapę przesunięć po KANON-002), ale zlecenie KANON-001 i SCENARIUSZE L187 mówią o edycji scenariuszy po zamknięciu plików produkcyjnych; potwierdzenie, że ECHO-070 uchyla ten zapis, wskazuje orkiestrator lub właściciel (G3) |

### Pozostałe pary sprawdzone bez konfliktu

ECHO-050 × 051 (rok i wiek „V. Strand" niezależne); 052 × 057 (Wolska nie wchodzi w telefon Agi); 052 × 054 (etykiety mówcy komunikatu L115/L120 zmieniane przez 052 wędrują razem z kwestią przenoszoną przez 054 — to samo brzmienie etykiety w nowym miejscu); 053 × 056 (ujęcie z Verą jest w E01, zasada 056 dotyczy E02); 055 × 056 (martwa załoga prologu = wyjątek „zmarli z E01"); 057 × 054 (zmiany 8A dotyczą sc. 17, nie montaży); 060 × scenariusze (scenariusze nie opisują wyglądu).

## Kolejność wdrożenia

Podstawa: ECHO-070 (DECYZJE L76), pkt 2 i 4: zgoda na edycję `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` i `..._E02_EWA_rev.md` zgodnie z ECHO-050..058 i ECHO-060 (G1 wyłączona tylko dla tematu KANON-002, z kopią przed zmianą wg G4 i aktualizacją MANIFEST; E03 nietknięty, ECHO-005); kolejność z decyzji: „KANON-001 (w toku) -> KANON-002 -> PAKIET-026 (instrukcja audio) i dalej pliki scen; pliki UJ powstale przed zmianami dostaja po KANON-002 mape przesuniec linii”.

1. **Decyzje właściciela do K1–K9** i otwarte pozycje z sekcji „Co jeszcze dołożyć"; do tego czasu tabela jest wiążąca tylko dla pozycji bez DO_DECYZJI.
2. **KANON-001 (ten plik) → KANON-002 (edycja scenariuszy).** KANON-002 wprowadza do dwóch scenariuszy pozycje tej tabeli (PROPOZYCJA ZMIANY albo uzasadnione odstępstwo), każde nowe brzmienie jest w raporcie `docs/produkcja/kanon/KANON_WDROZENIE_RAPORT.md` oznaczone DO PRZEGLĄDU WŁAŚCICIELA (ECHO-070 pkt 3). Zakres edycji: E01 (nagłówki sc. 12-13, nagłówek bloku P2, Format, ujęcie Dąbrowskiego z Verą jako WYPEŁNIENIE) i E02 (sc. 3, obsada, montaże 1 i 7, prolog, sc. 17, didaskalia „bez mężczyzn”).
3. **Backup (G4) przed edycją, w ramach KANON-002:** kopie obu oryginałów w `scenariusze/_kopie_przed_ECHO-070/` zgodne bajt w bajt z wersjami z HEAD (hashe zgodne ze starym MANIFEST, patrz tabela hashy wyżej), potem edycja i aktualizacja `scenariusze/MANIFEST.sha256` (hash E03 bez zmiany).
4. **Mapa przesunięć linii po KANON-002:** raport KANON-002 podaje mapę stare → nowe numery linii dla E01 i E02; numery linii scenariuszy cytowane w tej tabeli dotyczą stanu przed edycją (hashe wyżej), więc pliki UJ powstałe przed zmianami i pozostałe pliki produkcyjne przeliczają odwołania wg tej mapy (ECHO-070 pkt 4).
5. **Pliki produkcyjne po KANON-002** (poprawki wg sekcji (c) każdej decyzji): A03 (ECHO-060, ECHO-052), A01 i rejestr (ECHO-050, -051, -052, -053, -058), UJ-y (ECHO-051, -052, -053), pozostałe A02, A04, A05, A06. Zmiany w UJ19, UJ20, UJ15, UJ07, UJ09 i `E01_rejestr_decyzji_kanonicznych.md` dopiero po zamknięciu ich rund (pliki są w trakcie; ta tabela ich nie zmienia). Raporty `docs/analiza/` pozostają źródłami tylko do odczytu (cytują stan sprzed decyzji; nie są poprawiane).
6. **PAKIET-026 (instrukcja audio ElevenLabs E01)** startuje dopiero po KANON-002 (ECHO-070 pkt 1: wstrzymany do wdrożenia zmian), potem pliki scen.
7. **E03:** tylko lista wymogów zgodności (pyt. 3, 4, 8 — patrz uwagi sekcji); bez edycji E03 (G7, ECHO-005).
8. **WYPEŁNIENIA** (ECHO-061) powstają w plikach scen (ZERO-SCENA), nie w scenariuszach.
9. **Rozbieżność zapisów (K9, DO_DECYZJI):** zlecenie KANON-001 i `autobot/SCENARIUSZE.md` L187 podają edycję scenariuszy po zamknięciu plików produkcyjnych; późniejsza decyzja właściciela ECHO-070 stawia KANON-002 przed plikami scen. Powyższa kolejność stosuje ECHO-070 (decyzja właściciela > zlecenie, hierarchia źródeł); potwierdzenie wskazuje orkiestrator lub właściciel.

## Co jeszcze dołożyć

- Rok teraźniejszości R (RD-K12; ANALIZA-001 D-12): bez niego ECHO-051 nie da roku bezwzględnego (BRAK DANYCH w tabeli osi).
- Rozstrzygnięcia K1–K9 (nagłówek wstawki T-1; etykieta komunikatu; miejsce napisu „T+8 dni" w montażu 5A; zakres ECHO-020 × ECHO-050; imię gen. Sowy i „Ania"; metraż E01 i E02; funkcja Wolskiej „wicepremier” vs „p.o. premiera” wg E03; K9: potwierdzenie kolejności wdrożenia z ECHO-070 wobec zapisu zlecenia).
- Beat śmierci ojca (ANALIZA-002 E02-38, połączony z E02-01): ECHO-050 go nie obejmuje.
- Pochodzenie telefonu satelitarnego Agi (E02-21) i los telefonu w E03 (komórka czy satelita).
- Brzmienie zdania o zgubionym kursie (ECHO-055) i beatów po przebudowie montaży 1 i 7 (ECHO-054); czasy po przebudowie: BRAK DANYCH.
- Docelowy metraż E02 po ECHO (D-07) oraz numeracja po przebudowie (D-15).
- Zakres etykiet „MINISTER/MINISTRA" w ECHO-056 (czy rodzaj gramatyczny podlega zasadzie).
- Sprawdzenie zgodności E03 przez właściciela: pyt. 3 (E03 L13 i L889 „wicepremier” wobec L915-L916 „pełniąca obowiązki premiera” i L1242 „PREMIER WOLSKA” — K8), pyt. 4 (E03 L1401), pyt. 8 (E03 L233, L238, L242).
- Mapa przesunięć linii scenariuszy po KANON-002 (ECHO-070 pkt 4) dla plików UJ i pakietu; do tego czasu cytaty w tej tabeli dotyczą stanu przed edycją.
- Pozostałe pozycje ANALIZA-001 i ANALIZA-002 niewymienione w ECHO-050..058 i -060 pozostają otwarte (ECHO-045).

## Aneks A — Liczniki słów kluczowych (S-K5)

Proste słowa kluczowe z kryterium S-K5, liczone tą samą metodą co wzorce decyzji (metoda: sekcja „Metoda liczenia"; tylko pliki z trafieniami). Wiersze „analiza/…" to pliki `docs/analiza/` (źródła tylko do odczytu, runda 3); każde słowo ma sumy: produkcja, docs/analiza i ogółem. „T-1" liczy też T-10, T-12 itd. (podciąg).

**Liczniki słów kluczowych**

```
Katarzyn python: Katarzyn
Katarzyn grep  : K[aą]t[aą]r[zźż]y[nń]
Wolsk python: Wolsk
Wolsk grep  : W[oó][lł][sś]k
jasne wlosy python: jasne wlosy
jasne wlosy grep  : j[aą][sś][nń][eę] w[lł][oó][sś]y
T+8 python: T\+8
T+8 grep  : T\+8
T PLUS 8 python: T PLUS 8
T PLUS 8 grep  : T P[lł]U[sś] 8
T-1 python: T-1
T-1 grep  : T-1
T MINUS 1 python: T MINUS 1
T MINUS 1 grep  : T MI[nń]U[sś] 1
mezczyzn python: mezczyzn
mezczyzn grep  : m[eę][zźż][cć][zźż]y[zźż][nń]
```

| Słowo | Plik produkcyjny | Linie | Wystąpienia |
|---|---|---|---|
| Katarzyn | ujecia/UJ21_wstawka_t1.md | 1 | 2 |
| Katarzyn | pakiet/A01_biblia_serialu.md | 2 | 2 |
| Katarzyn | pakiet/A03_biblia_postaci.md | 2 | 2 |
| Katarzyn | pakiet/E01_rejestr_decyzji_kanonicznych.md | 3 | 3 |
| **Katarzyn RAZEM produkcja (plików: 4)** | | **8** | **9** |
| Katarzyn | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 10 | 12 |
| **Katarzyn RAZEM docs/analiza, tylko odczyt (plików: 1)** | | **10** | **12** |
| **Katarzyn RAZEM ogółem (plików: 5)** | | **18** | **21** |
| Wolsk | ujecia/UJ21_wstawka_t1.md | 42 | 65 |
| Wolsk | pakiet/A01_biblia_serialu.md | 4 | 7 |
| Wolsk | pakiet/A03_biblia_postaci.md | 13 | 15 |
| Wolsk | pakiet/A04_arkusze_glosow.md | 1 | 1 |
| Wolsk | pakiet/A05_biblia_lokacji.md | 2 | 2 |
| Wolsk | pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 4 | 4 |
| Wolsk | pakiet/E01_rejestr_decyzji_kanonicznych.md | 11 | 19 |
| **Wolsk RAZEM produkcja (plików: 7)** | | **77** | **113** |
| Wolsk | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 8 | 12 |
| Wolsk | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md | 1 | 2 |
| Wolsk | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 36 | 43 |
| Wolsk | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 6 | 6 |
| Wolsk | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 2 | 2 |
| **Wolsk RAZEM docs/analiza, tylko odczyt (plików: 5)** | | **53** | **65** |
| **Wolsk RAZEM ogółem (plików: 12)** | | **130** | **178** |
| jasne wlosy | ujecia/UJ03_blok_p1.md | 1 | 2 |
| jasne wlosy | ujecia/UJ11_blok_p3.md | 2 | 2 |
| jasne wlosy | ujecia/UJ14_wstawka_t5.md | 1 | 1 |
| jasne wlosy | ujecia/UJ15_blok_p4.md | 1 | 1 |
| jasne wlosy | ujecia/UJ16_scena9.md | 5 | 7 |
| jasne wlosy | ujecia/UJ17_scena10.md | 4 | 6 |
| jasne wlosy | ujecia/UJ18_scena11.md | 2 | 2 |
| jasne wlosy | pakiet/A01_biblia_serialu.md | 1 | 1 |
| jasne wlosy | pakiet/A02_przewodnik_wizualny.md | 1 | 1 |
| jasne wlosy | pakiet/A03_biblia_postaci.md | 7 | 11 |
| jasne wlosy | pakiet/E01_rejestr_decyzji_kanonicznych.md | 5 | 5 |
| jasne wlosy | ZERO-PROD-002-scena1-kling/scena1_kling.md | 2 | 2 |
| **jasne wlosy RAZEM produkcja (plików: 12)** | | **32** | **41** |
| jasne wlosy | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 2 | 4 |
| jasne wlosy | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 2 | 4 |
| **jasne wlosy RAZEM docs/analiza, tylko odczyt (plików: 2)** | | **4** | **8** |
| **jasne wlosy RAZEM ogółem (plików: 14)** | | **36** | **49** |
| T+8 | ujecia/UJ23_scena15.md | 1 | 1 |
| T+8 | pakiet/A01_biblia_serialu.md | 8 | 9 |
| T+8 | pakiet/A02_przewodnik_wizualny.md | 2 | 2 |
| T+8 | pakiet/A03_biblia_postaci.md | 1 | 1 |
| T+8 | pakiet/A05_biblia_lokacji.md | 1 | 1 |
| T+8 | pakiet/E01_rejestr_decyzji_kanonicznych.md | 8 | 9 |
| **T+8 RAZEM produkcja (plików: 6)** | | **21** | **23** |
| T+8 | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 9 | 9 |
| T+8 | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md | 1 | 1 |
| T+8 | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 24 | 26 |
| T+8 | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 2 | 3 |
| T+8 | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 3 | 3 |
| T+8 | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 1 | 1 |
| **T+8 RAZEM docs/analiza, tylko odczyt (plików: 6)** | | **40** | **43** |
| **T+8 RAZEM ogółem (plików: 12)** | | **61** | **66** |
| T PLUS 8 | ujecia/UJ22_scena14_zero_day.md | 3 | 3 |
| T PLUS 8 | ujecia/UJ23_scena15.md | 14 | 18 |
| T PLUS 8 | pakiet/A01_biblia_serialu.md | 6 | 6 |
| T PLUS 8 | pakiet/A02_przewodnik_wizualny.md | 2 | 2 |
| T PLUS 8 | pakiet/A05_biblia_lokacji.md | 1 | 1 |
| T PLUS 8 | pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 1 | 1 |
| T PLUS 8 | pakiet/E01_rejestr_decyzji_kanonicznych.md | 4 | 4 |
| **T PLUS 8 RAZEM produkcja (plików: 7)** | | **31** | **35** |
| T PLUS 8 | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 6 | 6 |
| T PLUS 8 | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md | 1 | 1 |
| T PLUS 8 | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 4 | 5 |
| T PLUS 8 | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 1 | 1 |
| **T PLUS 8 RAZEM docs/analiza, tylko odczyt (plików: 4)** | | **12** | **13** |
| **T PLUS 8 RAZEM ogółem (plików: 11)** | | **43** | **48** |
| T-1 | ujecia/UJ02_scena2.md | 2 | 2 |
| T-1 | ujecia/UJ05_scena4.md | 12 | 14 |
| T-1 | ujecia/UJ06_wstawka_t10.md | 23 | 26 |
| T-1 | ujecia/UJ07_scena5.md | 8 | 10 |
| T-1 | ujecia/UJ09_scena6.md | 2 | 3 |
| T-1 | ujecia/UJ10_wstawka_t7.md | 5 | 6 |
| T-1 | ujecia/UJ12_scena7.md | 1 | 1 |
| T-1 | ujecia/UJ14_wstawka_t5.md | 4 | 5 |
| T-1 | ujecia/UJ19_scena12.md | 1 | 1 |
| T-1 | ujecia/UJ20_scena13.md | 5 | 7 |
| T-1 | ujecia/UJ21_wstawka_t1.md | 24 | 33 |
| T-1 | ujecia/UJ22_scena14_zero_day.md | 9 | 10 |
| T-1 | pakiet/A01_biblia_serialu.md | 18 | 24 |
| T-1 | pakiet/A02_przewodnik_wizualny.md | 30 | 47 |
| T-1 | pakiet/A03_biblia_postaci.md | 41 | 59 |
| T-1 | pakiet/A04_arkusze_glosow.md | 2 | 2 |
| T-1 | pakiet/A05_biblia_lokacji.md | 12 | 22 |
| T-1 | pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 3 | 6 |
| T-1 | pakiet/A07_biblia_dzwieku.md | 2 | 2 |
| T-1 | pakiet/E01_rejestr_decyzji_kanonicznych.md | 38 | 58 |
| **T-1 RAZEM produkcja (plików: 20)** | | **242** | **338** |
| T-1 | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 33 | 40 |
| T-1 | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md | 5 | 9 |
| T-1 | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 2 | 2 |
| T-1 | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 23 | 31 |
| T-1 | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 4 | 7 |
| **T-1 RAZEM docs/analiza, tylko odczyt (plików: 5)** | | **67** | **89** |
| **T-1 RAZEM ogółem (plików: 25)** | | **309** | **427** |
| T MINUS 1 | ujecia/UJ04_scena3.md | 10 | 14 |
| T MINUS 1 | ujecia/UJ05_scena4.md | 6 | 6 |
| T MINUS 1 | ujecia/UJ06_wstawka_t10.md | 3 | 3 |
| T MINUS 1 | ujecia/UJ07_scena5.md | 1 | 1 |
| T MINUS 1 | ujecia/UJ13_scena8.md | 1 | 2 |
| T MINUS 1 | ujecia/UJ16_scena9.md | 2 | 2 |
| T MINUS 1 | ujecia/UJ17_scena10.md | 2 | 2 |
| T MINUS 1 | ujecia/UJ19_scena12.md | 3 | 3 |
| T MINUS 1 | ujecia/UJ20_scena13.md | 14 | 14 |
| T MINUS 1 | ujecia/UJ21_wstawka_t1.md | 4 | 4 |
| T MINUS 1 | ujecia/UJ22_scena14_zero_day.md | 2 | 2 |
| T MINUS 1 | ujecia/UJ23_scena15.md | 2 | 2 |
| T MINUS 1 | pakiet/A01_biblia_serialu.md | 13 | 15 |
| T MINUS 1 | pakiet/A02_przewodnik_wizualny.md | 8 | 8 |
| T MINUS 1 | pakiet/A03_biblia_postaci.md | 2 | 2 |
| T MINUS 1 | pakiet/A04_arkusze_glosow.md | 1 | 1 |
| T MINUS 1 | pakiet/A05_biblia_lokacji.md | 5 | 5 |
| T MINUS 1 | pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 5 | 5 |
| T MINUS 1 | pakiet/E01_rejestr_decyzji_kanonicznych.md | 9 | 15 |
| **T MINUS 1 RAZEM produkcja (plików: 19)** | | **93** | **106** |
| T MINUS 1 | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 7 | 10 |
| T MINUS 1 | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 2 | 2 |
| T MINUS 1 | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 1 | 2 |
| **T MINUS 1 RAZEM docs/analiza, tylko odczyt (plików: 3)** | | **10** | **14** |
| **T MINUS 1 RAZEM ogółem (plików: 22)** | | **103** | **120** |
| mezczyzn | ujecia/UJ05_scena4.md | 6 | 6 |
| mezczyzn | ujecia/UJ06_wstawka_t10.md | 2 | 2 |
| mezczyzn | ujecia/UJ08_blok_p2.md | 1 | 1 |
| mezczyzn | ujecia/UJ10_wstawka_t7.md | 8 | 8 |
| mezczyzn | ujecia/UJ12_scena7.md | 2 | 2 |
| mezczyzn | ujecia/UJ13_scena8.md | 4 | 4 |
| mezczyzn | ujecia/UJ14_wstawka_t5.md | 6 | 7 |
| mezczyzn | ujecia/UJ16_scena9.md | 6 | 6 |
| mezczyzn | ujecia/UJ18_scena11.md | 1 | 1 |
| mezczyzn | ujecia/UJ21_wstawka_t1.md | 1 | 1 |
| mezczyzn | ujecia/UJ22_scena14_zero_day.md | 5 | 6 |
| mezczyzn | ujecia/UJ23_scena15.md | 15 | 21 |
| mezczyzn | pakiet/A01_biblia_serialu.md | 25 | 38 |
| mezczyzn | pakiet/A02_przewodnik_wizualny.md | 3 | 3 |
| mezczyzn | pakiet/A03_biblia_postaci.md | 8 | 11 |
| mezczyzn | pakiet/A04_arkusze_glosow.md | 7 | 8 |
| mezczyzn | pakiet/A05_biblia_lokacji.md | 6 | 7 |
| mezczyzn | pakiet/A06_biblia_rekwizytow_i_ciaglosci.md | 7 | 9 |
| mezczyzn | pakiet/E01_rejestr_decyzji_kanonicznych.md | 6 | 9 |
| mezczyzn | ZERO-PROD-002-scena1-kling/scena1_kling.md | 3 | 3 |
| **mezczyzn RAZEM produkcja (plików: 20)** | | **122** | **153** |
| mezczyzn | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md | 20 | 29 |
| mezczyzn | analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md | 2 | 2 |
| mezczyzn | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md | 21 | 26 |
| mezczyzn | analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md | 1 | 1 |
| mezczyzn | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md | 6 | 6 |
| mezczyzn | analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md | 4 | 4 |
| **mezczyzn RAZEM docs/analiza, tylko odczyt (plików: 6)** | | **54** | **68** |
| **mezczyzn RAZEM ogółem (plików: 26)** | | **176** | **221** |

## Rejestr poprawek (runda 2)

| ID zarzutu | Zakres | Poprawka w tym pliku |
|---|---|---|
| E-1-1 | ECHO-052, K5/K8, „Co jeszcze dołożyć" | usunięto fałszywe twierdzenie „E03 nie określa funkcji p.o."; E03 L915-L916, L923, L1242 określają funkcję „pełniąca obowiązki premiera”; dodano wiersze zmiany funkcji w E02 (L42, L111, L115, L120, L421, L895, L1319) i sprzeczność E03 L13/L889 vs L915 jako K8 (DO_DECYZJI) |
| E-1-2 | ECHO-058 (c) | usunięto fałszywe trafienia (przedziały sekund „52-55”, „160,5”, timecody „47:15-52:15” i „52:15-54:15”); wzorce zawężone (patrz W1…W9 w sekcji ECHO-058: „52.55 min”, „60,5” tylko jako osobna liczba, „52:15” tylko po słowach rozpiska, ARS albo suma); wykluczone wiersze wypisane w osobnej tabeli z powodem; liczniki przeliczone |
| E-1-3 | wszystkie liczniki (c); ECHO-060; Aneks A | jawne wzorce W1…Wn (python i grep), liczniki per wzorzec i per plik, metoda liczenia, weryfikacja python = grep; ECHO-060 dostał wzorzec W4 `wlosy Karolin` (m.in. A03 L205, Q-01); ECHO-056 rozdzielono na `bez mezczyzn` (W1) i `zywy mezczyzn` (W2); Aneks A z licznikami słów S-K5 |
| E-1-4 | Konflikty (S-K7) | dodano macierz par wymaganych: 2A×4A, 2A×5A, 5A×6A, 3B×E01, 7A×8A, każda z wynikiem (konflikt K# albo „sprawdzone, brak” z cytatami) |
| E-1-5 | ECHO-054 (b), K3 | usunięto warianty A/B dla napisu L154; napis „T PLUS 8 DNI” zostaje w brzmieniu (ECHO-054) i przechodzi z beatem T+8 do montażu 5A; dodano zmianę nagłówka 5A (L594); K3 przeformułowane (DO_DECYZJI: miejsce napisu i kolejność beatów) |
| P1 | wszystkie cytaty | cytaty zachowują odstępy źródła (bez zwijania spacji); cytaty z plików produkcyjnych biorą okno w obrębie jednej komórki tabeli (bez „|”); jedyna normalizacja (¦ = |) zadeklarowana w legendzie |

## Rejestr poprawek (runda 3)

| ID zarzutu | Zakres | Poprawka w tym pliku |
|---|---|---|
| E-2-1 | wszystkie PROPOZYCJE ZMIANY dla Karoliny (ECHO-060, 36 wystąpień), (d) ECHO-060 | zawężone brzmienie z odcieniem brązowym zastąpiono brzmieniem decyzji „ciemne włosy do ramion” (DECYZJE L66); wzorzec `ciemnobr` w formie z polskimi znakami nie występuje już w pliku (grep = 0), a „ciemne włosy do ramion” stoi w każdej PROPOZYCJI ZMIANY dla Karoliny; odcień z A03 L197 / UAF L26 opisano jako uwagę źródłową w (d) ECHO-060, nie jako PROPOZYCJĘ |
| E-2-2 | Metoda liczenia, (c) wszystkich 10 decyzji, Podsumowanie, Aneks A | dodano `docs/analiza/*/*.md` (6 plików, źródła tylko do odczytu) do liczników i mapy wpływu: wiersze „analiza/…”, sumy „RAZEM pliki produkcyjne”, „RAZEM docs/analiza”, „RAZEM ogółem”, tabele numerów linii per decyzja, kolumna w Podsumowaniu, osobne sumy w Aneksie A (np. „Katarzyn” 10 linii / 12 wystąpień w ANALIZA-002 raport); python = grep dla wszystkich wzorców (270 kontroli, 0 rozbieżności); dodano hash `ANALIZA-003/raport.md` |
| E-2-3 | Kolejność wdrożenia, Konflikty (K9), Co jeszcze dołożyć, nagłówek | uwzględniono ECHO-070 (DECYZJE L76): KANON-001 → KANON-002 (edycja scenariuszy z kopią G4 i MANIFEST) → PAKIET-026 → pliki scen, mapa przesunięć linii dla UJ po KANON-002; rozbieżność ze zleceniem KANON-001 i SCENARIUSZE L187 zapisana jako K9 (DO_DECYZJI, nierozstrzygana) |
| P2-1 | licznik rund w `autobot/REJESTR_TEMATOW.md` | poza allowlistą i poza tym plikiem: aktualizacja należy do orkiestratora; ten plik oznacza rundę 3 z 3 w nagłówku |
| P2-2 | GOAL | nagłówek zawiera GOAL dokładnie w brzmieniu zlecenia orkiestratora rundy 3 (z „(pyt. 1-9 i 11)” i „…, sprawdzenie konfliktow miedzy decyzjami; scenariusze nie sa zmieniane.”); plik zlecenia `autobot/zlecenia/ZERO-KANON-001-tabela-zmian-kanonicznych.md` L4 ma „ — dla kazdej decyzji” zamiast „ (pyt. 1-9 i 11): dla kazdej decyzji” oraz „i sprawdzenie konfliktow” zamiast „, sprawdzenie konfliktow”; ujednolicenie zlecenia jest poza allowlistą (orkiestrator) |
