# EVAL: ekran laptopa Very, UJ13-02 (scena 9)

**Werdykty:** wariant A = PWN; wariant B = FAIL. **Polecam A.**

**Wady**
- B: nagłówek gazety to czytelne w kształcie znaki japońskie (pseudo-pismo, BG-507); gazeta obca portalowi berlińskiemu; rozmyte postacie na zdjęciu. Nie do przyjęcia.
- A: bar-linie i tabliczki na korytarzu to pseudo-napisy, ale nieczytelne (kosmetyka).
- Oba: biel ekranu w masce ciemniejsza od oryginału (średnia luma ok. 121 A, 111 B, wobec 155), wbrew raportowi „zachowana jasność”. Ekran nadal jasny na tle nocy, bez dodatkowego migotania.
- EN: tekst się podmienia, ale zawija się z sierotą „BERLIN.” (kosmetyka).

**Kolejność:** karta, obraz, hash, raport (obrazy i klatki obejrzane przed raportem).

**Weryfikacja:** klatki poza maską: 0 różnic luma we wszystkich 97 klatkach, pierścień 8 px wokół maski też 0; halo przy x3 brak. Perspektywa zgodna z krawędziami ekranu. Wariant A bez marek, twarzy i krwi (postacie w korytarzu to rozmyte sylwetki). Nagłówek TE01 jest osobną warstwą; `--jezyk en` (uruchomione w kopii roboczej poza repo) daje 0 zmienionych próbek poza maską. Czytelność przy 480p: nagłówek czytelny, reszta to ciemne paski.

**Różnica wariantów:** sensowna (szpital kontra gazeta), ale tylko A pasuje do fabuły.

**Kodowanie 4:4:4:** nazwa profilu, dane to 4:2:0 qp 0. ffmpeg dekoduje bez problemu. Miks `zlacz_sceny.sh` i tak koduje ponownie (crf 18), więc zgodne. Rozmiar ok. 5,4 MB na klip, mieści się w limicie 90 MB. Plik pośredni, nie do odtwarzaczy (problem z zgodnością).

**Zalecenie:** A do FC, decyzja o jasności ekranu (podbić o ok. 25 proc.) opcjonalna.
