# Protokół ECHO-319: język Very (norweski tylko w sc. 1)

Polecenie właściciela: norweski tylko w pierwszej scenie w laboratorium (szept „Nå er alt over.”, bez napisów, ECHO-109); wszędzie indziej Vera i Aga po polsku, bez napisów. Scena 7 poza zakresem (ECHO-318, inny operator).

## Zmienione pliki (kopie oryginałów: `_kopie_przed_ECHO319/*_jezyk2.*` obok pliku)
- `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`: nota językowa (SC:77-81, ta sama liczba linii), sc. 10 (Aga, Vera, bez adnotacji „po norwesku”), sc. 13 („Moje.”, bez napisu).
- `docs/produkcja/ujecia/UJ11_blok_p3.md`, `UJ15_blok_p4.md`: kwestie K14-K16, K01, tabele języka, RZ/Q zamknięte.
- `docs/produkcja/wideo/KARTY_UJEC_P3.md` (sprawa otwarta zamknięta), `KARTY_UJEC_P4.md` (jw.; bez napisu „Moje.”).
- `docs/produkcja/audio/E01_elevenlabs_instrukcja.md`: tylko fragmenty sc. 10 i 13 (kwestie, RG-03, RG-06, tabela plików P3-014..025, P4-001).
- `docs/produkcja/pakiet/`: A01 (ZS-05, RK-18, RK-19), A03 (RZ-12, Vera, Aga), A04 (RG-02, -03, -06, RO-05, RO-07, Q3), A07 (GD-10), rejestr RD-K10 (status ZAMKNIĘTA).

## Zgodność z nagraniami
Kontrola STT (`E01_SCENA10_stt_v1.json`): kwestie P3-014..025 zgodne słowo po słowie ze scenariuszem; P3-014 ma intonację pytającą (karta chce stwierdzenia, uwaga bez zmian). P3-015 i P3-022 nagrane po polsku (ECHO-231). E01-P4-001 „Moje.” istnieje jako plik; zgodność tekstu z JSON, język po polsku wg audytu ECHO-319; odsłuch szeptu nadal do potwierdzenia przez właściciela.

## Pozostawione
Cytaty historyczne („było: …”) zostają. Sc. 1 i sc. 7 nietknięte. Bez kosztów, bez nowych faktów.

## Kontrole
`macierz_zaleznosci.py check`: DIFF RAZEM = 0; `skan_zestawu.py`: kod 0.
