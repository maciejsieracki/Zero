# Analiza zewnętrznego skilla „Seedance 2.5” (2026-12-12)

## Werdykt zastosowania
Dotyczy nas częściowo: ta sama rodzina modeli (Seedance 2.5) i role API w stylu ModelArk (`first_frame`/`last_frame`), zgodne z naszym wywołaniem BytePlus przez proxy. Nie zna naszych ustaleń (Flash 480p bez dźwięku, ElevenLabs, start od ostatniej klatki z SHA, 3 rundy, 650 słów, wiek dziecka bez liczby), limity API podaje jako niezweryfikowane. Bierzemy wybrane treści, bez instalacji i skryptów.

## Co przejąć
1. Mapa referencji: rola API, jeden „właściciel” wymiaru, wykluczenia (modes.md w. 3).
2. Koniec zamierzony vs obserwowany; następne ujęcie dziedziczy obserwowany (zero-continuity.md w. 11).
3. Takty w ciągłych całkowitych sekundach, ze stanem końcowym (direction.md w. 11).
4. Cykl zadania: ID zapisane od razu, po timeoucie sprawdzenie stanu zamiast ponownego wysłania (api.md w. 14). Nasz generator zapisuje zadanie dopiero po zakończeniu: luka kosztowa.
5. „Jedna zmiana na rundę”, QA szwów i regresji (qa.md).
6. Szablon ledgera sceny z kolumną „obserwowany koniec/SHA”.

## Konflikty i pytania ABC
Technicznie (ECHO-245): zostają 3 rundy (paczka: 5), PASS/PWN/FAIL, ≤650 słów, wiek bez liczby, bez identyfikatorów modeli. Walidator paczki nie zastępuje bramek ECHO-263/388 (porównuje opis, nie SHA klatki).

**P1. Jak przyjąć ten materiał?**
- A: wybrane zasady do naszych skilli. Za: jedno źródło prawdy; brak sprzeczności. Przeciw: praca redakcyjna; część wiedzy przepada.
- B: osobny skill obok naszych. Za: pełna wiedza; szybko. Przeciw: dwa skille konkurują; sprzeczne domyślne.
- C: nic. Za: zero ryzyka; zero pracy. Przeciw: luka zostaje; brak ledgera.
- Rekomendacja: A. Z A łatwo przejść do B; wycofanie skilla trudniej.

**P2. Dźwięk: paczka zakłada mowę z modelu, my głosy nagrane osobno.**
- A: zostaje nasz sposób. Za: kontrola polskich głosów i poziomów; sprawdzone w scenach 7–9. Przeciw: ręczne dopasowanie ust; koszt nagrań.
- B: test mowy z modelu na jednym ujęciu. Za: może lepszy synchron; mniej montażu. Przeciw: koszt; polszczyzna niepewna.
- C: z modelu tylko efekty. Za: tanie efekty; zgodne z wcześniejszą zgodą. Przeciw: miks dwóch źródeł; niechciana muzyka.
- Rekomendacja: A. Test B łatwo dodać; wycofanie po przemontowaniu trudne.

**P3. Poprawki: start od ostatniej dobrej klatki czy przedłużanie gotowego klipu?**
- A: tylko ostatnia klatka. Za: ma bramkę w kodzie; tania. Przeciw: łańcuch kumuluje szum; szarpnięcie na szwie.
- B: jedna próba przedłużenia. Za: płynny szew; mniej przeskoków. Przeciw: tryb i cena niepotwierdzone; nowa bramka.
- C: przedłużanie domyślnie. Za: najpłynniej; mniej klatek. Przeciw: zmienia regułę właściciela; koszt bez pomiaru.
- Rekomendacja: A, B po potwierdzeniu trybu. Dodać B łatwo; odejść od reguły wpisanej w bramki trudno.

## Ryzyka z numerami linii
- scripts/fetch_upstream.sh w. 6–8: `git clone` trzech zewnętrznych repo bez przypięcia commitu; w. 4–5 tworzy katalog w bieżącym folderze (z korzenia: w repo). Nie uruchamiać.
- README.md w. 5: instalacja do katalogów skilli (szeroki opis, SKILL.md w. 3); README w. 7–8, SKILL.md w. 14, routes.md w. 13: skrypty z katalogu paczki bez `-I`; tests/test_validate.py w. 3: katalog paczki na początku `sys.path`.
- sources.md w. 3, 24: zewnętrzne domeny; w. 13 i zero-continuity.md w. 3: konto i gałąź naszego repo; nie kopiować.
- api.md w. 6, 8, modes.md w. 3: limity ze źródeł społecznościowych (złe parametry płatne).
- templates/provider.json w. 4, shot.json w. 27: pole identyfikatora modelu.
- TEST_RESULTS.txt nieweryfikowany. validate*.py statycznie: bez sieci, zapisu, exec; kluczy i wstrzykniętych poleceń brak.

## Plan włączenia
Nie przejmujemy: skryptów, testów, instalacji, tras marketingowych, trybów niepotwierdzonych, liczb z api.md. Temat `ZERO-PROCES-NNN-seedance25-wlaczenie` (Operator → EVAL → FC) i nowe ECHO z odpowiedziami P1–P3:
1. zero-budowanie-scenariuszy §3 i §10: mapa referencji, koniec obserwowany.
2. zero-budowanie-filmow §3: punkty QA, „jedna zmiana”.
3. Temat techniczny: generator zapisuje ID przed odpytywaniem.
4. Szablon ledgera we wspólnym katalogu E01, zasilający rejestr kontynuacji.
Reguł nie zmieniam bez odpowiedzi właściciela.
