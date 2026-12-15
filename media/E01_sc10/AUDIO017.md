# Vera · E01-P3-017 · UJ11-32 · plansza 34

„Jest projekt w Oslo. Dostałam dofinansowanie.”

[MP3](Vera-017.mp3) · [W rozmowie](Oslo-preview.mp3) · [Źródło montażowe](../elevenlabs_nowe/E01/E01-P3-017_v3.flac) · [Dialog v5](../audio_scen/E01/E01_SCENA10_dialog_v5.flac) · [Oś](../audio_scen/E01/E01_SCENA10_dialog_os_v5.json)

Jeden dubel ElevenLabs, Luiza P3, eleven_v4, pl, stability 0,5 i similarity 0,75. Wykonanie 7ecd1de2f0c0886ef2b65997cdda2578aae4725f. Surowy MP3 v2 powtarza pierwsze „Jest”. Wykluczyć go z montażu. Wycięto 460 ms do przerwy, zastosowano łagodne wejście i wyjście 5 ms, tempo i wysokość bez zmian. Nie ponawiano syntezy. [GitHub Actions](https://github.com/maciejsieracki/Zero/actions/runs/49624773473) potwierdził HTTP 200 i wartość character-cost równą 34. EVAL i FC potwierdziły wymowę na odsłuchu.

| Pomiar | Zdanie 1 | Zdanie 2 |
|---|---|---|
| RMS −35 dBFS, 10 ms w źródle v3 | 0,050–1,280 | 1,640–2,920 |
| RMS −35 dBFS w scenie | 139,870–141,100 | 141,460–142,740 |
| Okno z cichym wygłosem w scenie | 139,870–141,144 | 141,460–142,817 |
| Animacja w klipie przed cięciem | 0,995–2,269 | 2,585–3,942 |

RMS daje 360 ms przerwy. Zgodnie z [procedurą](../../docs/produkcja/audio/OKNA_UST_sc10_v4.md) koniec głoski chroni późniejszy początek ciszy przy −35 i −40 dB, minimum 0,2 s. Stąd 316 ms pełnego spoczynku. Pierwsze otwarcie od 0,995 s. Nie animować rozmówczyni. Książkę odłożyć po wypowiedzi.

PCM v3 od próbki 6 711 360 na kanał, czyli 139,820 s. Poza zakresem 139,820–143,200 s zachowano próbki v4. Sygnał 48 kHz, stereo, 24 bity, 9 656 001 próbek na kanał, −20,5 LUFS, LRA 9,0 LU, −3,8 dBTP. 4828 klatek przy 24 kl./s, cięcia bez zmian. Ścieżka zawiera wyłącznie dialogi. Seedance dostarcza same efekty. Usunąć każdy przypadkowy głos, oddech mówcy lub muzykę modelu przed miksem. Kontrola rzeczywistych ust po realizacji filmu.
