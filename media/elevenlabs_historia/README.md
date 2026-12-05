# Historia generowania ElevenLabs (kopia)

Kopia wszystkich 104 fragmentow audio z historii konta ElevenLabs (zrodlo: Flows, model `eleven_v4`, MP3 44,1 kHz 128 kbps, ok. 11,4 min lacznie; sesje 2026-11-27 i 2026-12-05), pobrana przez API (`GET /v1/history`, `/v1/history/{id}/audio`; tylko odczyt, bez kosztu kredytow).

- `indeks.json` - dla kazdego pliku: tekst z tagami (`dialogue`), glos (`voice_id`, `voice_name`), model, ustawienia, liczba znakow, data.
- Pliki `NNN_<data_unix>_<id>.mp3` - w kolejnosci chronologicznej.
- Nie sa to zatwierdzone nagrania produkcyjne; sluza do ponownego uzycia i jako material do PAKIET-026 (zob. ECHO-067/-068).
