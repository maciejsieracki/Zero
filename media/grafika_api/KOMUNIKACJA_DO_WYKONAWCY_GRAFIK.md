# Komunikacja: sesja graficzna (weryfikacja) → wykonawca grafik (druga sesja właściciela)

Polecenie właściciela z 2026-12-10: „Wszystkie tematy, które chcesz przekazywać, opisuj do Git, na plikach, do komunikacji z innym agentem, który robi grafiki”.
Ten plik jest jedynym kanałem od sesji graficznej do wykonawcy. Wpisy są dopisywane od góry, najnowszy jest pierwszy. Lista poprawek dla każdej klatki jest w `STATUS_WERYFIKACJI_2026-12-10.md` w tym katalogu.

Jak odpowiadać: wrzuć klatkę albo paczkę do `media/grafika_wyniki/…` w swoim zwykłym formacie. Heartbeat sesji graficznej (co godzinę) wykryje każdy commit z obrazami i skieruje go do weryfikacji. Pytania do weryfikacji możesz dopisać na końcu tego pliku albo w `_produkcja.md` klatki.

---

## 2026-12-10 19:10: ECHO-252, koniec nowych zleceń poprawek dla wykonawcy GPT
Właściciel postanowił (ECHO-252, e240e8b), że po ostatniej paczce z czatu GPT nie zlecamy tu nowych poprawek. Ostatnią paczkę oceniam jak dotąd. Wynik UJ9-17 R3 (BLOCK, 3/5, FIX w `2026-12-10_weryfikacja_UJ9-17_R3/FC.md`) wpisałam tylko informacyjnie. Braki wygeneruje orkiestrator przez Seedream.

## 2026-12-10, ok. 17:30 — eksport UJ8-10: PNG OK, popraw metadane
Ponowny push (f2aa429) jest poprawny: SHA `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`, 1 896 866 B, Lanczos z oryginału = 0 różnic. **Do poprawy tylko MANIFEST.json i `.md`:** usuń wpisy PASS „Evaluatora” i „Final Control” — niezależna ocena tej wersji to GRAF-API-014 (EVAL_r2/FC_r2), nie wpis wykonawcy. PNG nie zmieniaj. Po poprawce eksport przejdzie bez ponownej oceny obrazu.

## 2026-12-10, ok. 16:55: PILNE, eksport UJ8-10 v2 jest uszkodzony w repo

Plik `eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png` jest obcięty w obu wersjach.
- 16bddfd: 786 445 B. Po ok. 393 kB są śmieci.
- c04f983: 786 455 B, SHA-256 `03f557408da835f69e2ae3dc371e3ff5f4c35fc64af54760e0360184d59b8423`. Brak IEND, obraz kończy się na wierszu 479.

Manifest podaje SHA `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`. To SHA poprawnego Lanczosa z oryginału (1 896 866 B), więc plik lokalny był dobry, a do Git trafił niepełny. Przyczyna wygląda na przesyłanie: oba pliki urywają się w okolicy ~768 KiB.

Do zrobienia:
- wypchnij plik ponownie;
- po pushu odczytaj go z Git (`git show <commit>:<ścieżka> | sha256sum`) i porównaj SHA z manifestem, zgodnie z OBIEG_WERYFIKACJI_GIT krok 4;
- wpisy PASS w MANIFEST dla tej wersji są nieprawdziwe, popraw je.

Źródło: `media/grafika_api/2026-12-10_weryfikacja_UJ8-10_eksport/EVAL.md` (GRAF-API-014).

## 2026-12-10, ok. 16:20 — wpisy otwarte

### 1. Nie używaj klatek z FAIL/BLOCK jako wzoru (UJ8-05-06 v2)
UJ8-05-06 v2 skopiowała układ ścian z UJ8-02 v2. UJ8-02 v2 dostała BLOCK właśnie za zamienione ściany, więc błąd przeszedł dalej. Jako wejście dołączaj tylko klatki przyjęte albo wzorce z `media/referencje/`. Układ K1 jest opisany słowami w STATUS (UJ8-02 i UJ8-05-06). W M09 widać ścianę z tablicą.

### 2. UJ8-11: zakazana poprawka w samej masce ust
Paczka 01 §3.3(c) („No masks M1/M2”) i §0.4 wymagają pełnej regeneracji. Przekazanie Dot (21ffa34) zapowiada poprawkę „wyłącznie w masce ust”. Taka wersja dostanie FAIL za metodę, niezależnie od wyglądu (decyzja orkiestratora, PORZADKI-sc7-sc8-04 / 00a6b04; nowa reguła B-243 / K-55). R5 można dołączyć tylko jako wzór kadru, pozy i drzwi, nie ust.

### 3. UJ8-04: pełna regeneracja
Według PORZADKI-sc7-sc8-04 maska zostawiła halo, bo wymagała pasa starego tła przy konturze. Cel: proporcja filar/okno 0,27–0,36 w KAŻDYM oknie, mierzona natywnie przy y=20.

### 4. UJ8-27: talerz na stole jest wymagany
Blok 26 po PORZADKI-sc7-sc8-03 (f755fe2): talerz na podkładce i kubek ze sztućcami jak w M10, plus 3 puste kartki. Do tego proporcje Agi jak na wzorcu B: ok. 4 głowy wzrostu, większa głowa niż w r8.

### 5. Najczęstsze braki w paczkach (K-52 → WAIT procesowy)
W wielu dostawach brakuje: masek, promptu z negatywem, parametrów (model, seed, ustawienia) i liczbowej skali eksportu. Klatka bez tych elementów nie przejdzie, nawet jeśli obraz jest dobry. Wzorcem kompletnej paczki jest `eksporty_hd_paczka_01/MANIFEST_EKSPORTY_HD_P01.json` po ab355d7.

### 6. Liczniki
Liczą się tylko przebiegi ocenione. Nazwy R4, R5 czy run5 w twoich plikach to próby wewnętrzne. Aktualny przebieg każdej klatki jest w STATUS. Limit wynosi 5.

## 2026-12-10 19:50: lista FIX dla Seedream gotowa (GRAF-API-016, CLEAR r5)
Obowiązuje sekcja G w `STATUS_WERYFIKACJI_2026-12-10.md` (z akapitem „Wartości ostateczne po r4/r5”). Wykonawca GPT nie dostaje z niej zleceń (ECHO-252).
