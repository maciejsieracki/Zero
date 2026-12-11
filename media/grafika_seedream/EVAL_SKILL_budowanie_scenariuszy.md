# EVAL skilla zero-budowanie-scenariuszy (ECHO-314)

**Werdykt: PWN** (przechodzi z uwagami kosmetycznymi; nic nie blokuje użycia).

## Zweryfikowane ze źródeł (12 twierdzeń, zgodne)
- Mowa −20,5 LUFS ±1, TP ≤ −1 dBTP, bez limitera (ECHO-199, INSTRUKCJA §20).
- Muzyka −18,8 / −23,2 dB, rampy 0,5 s (POMIAR, INSTRUKCJA §20).
- Okno ust = mowa netto, −35 dBFS, 10 ms, „mouth moves only about X s”.
- Pomiar ust krok 0,1 s; start do 0,15 s; Δ ≤ 40 ms; zwolnienie obrazu do ok. 30 %.
- Generacja 4–30 s, zapas 0,5–1 s.
- Prompt ≤ 650, raport ≤ 400, limit 3 rund (WYTYCZNE, BG-522/527).
- ECHO-218/221 (generate_audio test), ECHO-223 (bez wieku), ECHO-245 (podział decyzji), ECHO-309.
- Pułapka UJ3-… i nazwy media/scena7 zgodne z NUMERACJA.
- Frontmatter z wyzwalaczami poprawny; brak sekretów i identyfikatorów modeli; wszystkie ścieżki istnieją (skrót „..._sc9_sc10_PROCES.md” rozwija się poprawnie).

## Luki operatora
- TEST-001: pliki wyników istnieją w media/test_scena1/wynik; brak wniosku w DECYZJE nie blokuje (skill mówi „domyślnie false, za zgodą”).
- SC7_WIDEO_*: nie blokuje, skill nie wymaga tych plików.

## Poprawki (kosmetyczne)
1. Numeracja sekcji pomija §10.
2. „Tło ≥ 27 LU” bez źródła w skillu; dodać odwołanie (AUDYT_PELNE_AUDIO_sc7_sc8_runda1.md, A-21).
3. Dodać wzmiankę o ECHO-314 (skill niezatwierdzony do czasu FC).
4. Dodać jeden krótki przykład promptu ruchu z oknem ust.
