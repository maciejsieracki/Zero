# RAPORT DZWIEK SC9 v1b (Operator, 0 USD, 0 kredytow)

Film NIEZATWIERDZONY (ECHO-314): wymaga Evaluatora i FC. Pliki: `montaz/E01_SCENA09_v1b_z_dzwiekiem.mp4` (6,3 MB), podglad `media/E01_ADAM_do_testow/E01_SCENA09_ADAM_podglad_v1b.mp4` (kopia), pomiary i lista zrodel `montaz/E01_SCENA09_dzwiek_v1b.json`, skrypt `montaz/zloz_dzwiek_sc9_v1b.py`.

## A) Inwentarz (wszystko ElevenLabs sound-generation, wlasnosc projektu)
- Tlo miasta za szyba: `media/scena0/tlo/tlo_A_miasto_za_szyba.mp3`, 12,0 s, -48 LUFS (UZYTE; filtr 200 Hz, gain +25,5 dB, petla tam-i-z-powrotem).
- Papier: `elevenlabs_nowe/efekty/S2_teczka_papiery.mp3` (2,2 s), `audio_scen/E01/sfx/P2_kartki_stos_stukniecie_v1.mp3` (1,5 s) (UZYTE).
- Krzeslo: `elevenlabs_nowe/efekty_S5/S5_fotel_kolka_odsuniecie_v2.mp3` (1,2 s) (UZYTE).
- Stuk: `S5_zeszyt_na_blat_v2.mp3` (0,6 s), UZYTY jako zamiennik stuku telefonu (do odsluchu).
- Nieuzyte: `tlo_B_pusty_pokoj` (-69,6 LUFS), tla gabinetu i biura (zegar, gwar).

## Miks i pomiary
Obraz = audio = 57,000 s. Strumien wideo identyczny z v1 (md5 zgodne). LUFS calosci -29,3; tlo pokoju -28,5; cisza pokoju -31,4; miasto UJ13-11 -25,4. TP -11,6 dBFS (limit -1). Cisza < -60 dB: 0 odcinkow. Efekty na klatkach z karty: 20,5; 22,7; 40,45; 43,3 s. Mowy brak, wiec ECHO-199 dla mowy nie dotyczy.

## B) Propozycja do zatwierdzenia (nie generowalem)
Zrodlo stawki: `media/audio_scen/E01/AUDIO016_koszt_log.json` (1,0 s = 11 kr; 3,0 s = 33; 20 s = 220), 11 kr/s.
| ID, czas | Prompt EN | kr |
|---|---|---|
| UJ13-01, 1,5 s | One faint laptop touchpad click in a quiet room. No voices, no music. | 11 (1 s) |
| UJ13-03, 12,5 s | Very quiet slow breath of an adult woman, nose, close, subtle. No voices, no music. | 22 (2 s) |
| UJ13-06, 24,8 s | A smartphone lifted off a wooden desk, soft small scrape. No voices, no music. | 17 (1,5 s) |
| UJ13-08, 31,3 s | One faint inhale of an adult woman, barely audible. No voices, no music. | 11 (1 s) |
Razem 61 kr. Opcjonalnie stuk telefonu o blat (UJ13-09, 40,45 s), 1 s = 11 kr: razem 72 kr.

## Pytanie techniczne: muzyka
ECHO-171 Q18 B (muzyka tak, 50 %) kontra opis muzyki (nie). Rekomendacja: BEZ muzyki, tlo ambientowe. Muzyki nie dodalem.

## Ograniczenia
Nic nie odsluchano; tlo to jedno 12-sekundowe nagranie, potrzebny odsluch (powtarzalnosc, szum po +25,5 dB). UJ13-06 nadal oryginal (FAIL obrazu).

## C) Wygenerowane efekty (Operator, runda R2; 61 kr wg naglowkow, 1 wywolanie na efekt)
Skrypt `dzwiek/gen_efekty_sc9.py`, log `dzwiek/efekty_sc9_koszt_log.json`. Prompty (EN, `prompt_influence` 0,5):
1. `S9_klik_touchpada_v1.mp3`, 1 s: "One single very quiet click of a laptop touchpad in a quiet room. No voices, no music."
2. `S9_oddech_cichy_v1.mp3`, 2 s: "Very quiet slow breath of an adult woman, through the nose, close, subtle. No voices, no music."
3. `S9_telefon_z_blatu_v1.mp3`, 1,5 s: "A smartphone lifted off a wooden desk, soft small scrape. No voices, no music."
4. `S9_wdech_ledwo_v1.mp3`, 1 s: "One faint inhale of an adult woman, barely audible. No voices, no music."
Niezatwierdzone, nieodsluchane.
