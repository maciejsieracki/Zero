# ZERO · Adam · dokumentacja do zdjęć, animacji i udźwiękowienia

Rozpocznij od [sceny 11](SC11.md) i [sceny 12](SC12.md). [Wstawka T−5](T5.md) jest osobnym materiałem po scenie 12. [Kolejka obrazów](ZDJECIA.tsv) obejmuje wszystkie bazy i klatki. [Lista montażowa](MONTAZ.tsv) zawiera ujęcia, źródłowe IN/OUT, czas ust w sekundach surowego klipu, tekst, efekty i test odbioru. Oś łączna zaczyna się od zera w SC11.

| Segment | Dawna scena / ujęcia | Obrazy | Klipy / brutto | Po montażu przy 24 kl./s | Dialog |
|---|---|---:|---:|---:|---|
| 11 · szpital T−7 | 7 / UJ12 | 16 | 12 / 79 s | 1707 kl. · 71,125 s | S07 · 5 |
| 12 · salon T−6 | 9 / UJ16 | 15 | 14 / 73 s | 1274 kl. · 53,083 s | S09 · 9 |
| Wstawka T−5 | UJ14 | 8 | 6 / 44 s | 1014 kl. · 42,250 s | W05 · 1 |

**Dwie sceny** to 2981 klatek, 2:04,208. Ze wstawką 3995 klatek, 2:46,458. Szacunki z nagłówków scenariusza nie wyznaczają długości klipów. Po retrospekcji SC10 wracamy do dorosłej Agi. Nie używać jej wersji 19-letniej. UJ18 i UJ19 oznaczają dziś inne sceny.

## Źródła i decyzje

Podstawa [scenariusz](../../../scenariusze/ZERO_mini_serial_E01_ADAM_rev.md) · maciejsieracki/Zero · claude/friendly-franklin-mn4e88 · b4e624a2c9a7a592cff21c33080a5b8856d00993. SHA-256 tekstu b45f3dc0fb07ec618a10fafecd6558fb004983aa15b88343e04c03fcae7250b6. [Szpital](../../../docs/produkcja/wideo/ANALIZA_gotowosci_scena11.md) §7 i [salon ze wstawką](../../../docs/produkcja/wideo/ANALIZA_gotowosci_scena12_i_T5.md) §6 zawierają macierze decyzji. Przyjęto ich warianty domyślne wyłącznie do przygotowania. Zachowaj przyrostek DOMYSLNY zgodnie z kolejką. Po zmianie decyzji odśwież zależne bloki i ich potomków.

1. **Szpital.** Chłodna sala M13, ciemne tło Berlina z lampką. Drzwi zamknięte na zachodzie, nie dodawać drugich przy szybie. W UJ12-08 lekarz. Paweł gestykuluje bez słyszalnego śmiechu. Najpierw kamerka lekarza (blok 2), następnie bazy. Przed wideo sprawdź wymowę „wu-ha-o” i cichą kwestię Agi.
2. **Salon.** M15, widok E. Jeden pełny talerz z domowym obiadem, książka, lampa, TV i jeden telefon z jasnoniebieskim tyłem i różowo-miedzianą ramką. Przygotuj czysty blat oraz maski talerza i widelca z B1. Przy przejściu 10–13 telefon zostaje w lewej dłoni na kolanach. Wstawka na talerz pozwala ukryć zwolnienie prawej dłoni. Ruch widelca zaczyna się dopiero po chwycie.
3. **T−5.** Studio M08, jedna oś i zmiana planu. Karolina w M16 na brzegu łóżka w dzień. Wariant domyślny przewiduje klip pustego interfejsu. Tekst zawsze w postprodukcji. Po tej sekwencji odrębna retrospekcja SC13.

## Kontrola przed zdjęciami

[Atlas 39 bloków z oryginalnymi zdjęciami i zależnościami](REFERENCJE.md). Przed generacją potwierdź wersję każdej bazy. Oznaczenie PLAN nie oznacza odbioru. Poniższe wskazówki realizacyjne zachowują dialog i cięcia z MONTAZ.tsv. Czasy dotyczą surowego klipu.

- **UJ12-09–13.** Klik około klatki 34, laptop zostaje otwarty, ekran ciemnieje do 1,9 s. Krzesło cofa się o 0,5 m. Po dwóch krokach Aga zatrzymuje się około 30 cm od szyby z opuszczonymi rękami. Porównaj END z BZ2 i BZ3. Paweł i rezydentka pozostają za szkłem bez słyszalnych słów. Po pustym szkle w detalu wchodzi prawa dłoń z białym mankietem w 2,6–3,0 s. W profilu prawy łokieć nadal uniesiony.
- **UJ16-08–14.** Zabezpiecz blat, talerz i widelec względem B1. Pod osłoną przeciwujęcia przenieś telefon z obu dłoni do lewej na kolanach. Prawa sięga po widelec od góry, podnosi go dopiero po chwycie. W finale położenie talerza i ilość jedzenia jak w otwarciu.
- **UJ16-10 i 11.** Oba IN wypadają w klatce 25 (1,042 s). Proponowana korekta ruchu przed animacją — przy „Co?” rozpocznij unoszenie głowy po IN, w klatkach 26–34, usta 1,50–2,04 s, OUT 57. Przy „Jedz.” przenieś zmianę spojrzenia do klatek 26–35, usta 1,50–2,13 s. Sprawdź czytelność gestów w montażu. Gdy ruch jest za szybki, zacznij w poprzednim widocznym planie tej postaci i zachowaj stan po cięciu.
- **UJ14-02–03.** Jeden ciągły W05 przez cięcie, bez drugiego startu i powtórki oddechu. Wersja „bardzo wysoka”. Krzesło z T10-04 jest jedynym elementem do przeniesienia z tego obrazu.
- **UJ14-05–07.** Wiadomość o 09:47 widoczna od 0,5 do 4,2 s. Lewy kciuk dotyka ekranu w 5,8 s. Połączenie od 6 s. Pokaż drogę telefonu do lewego ucha bez zmiany ręki.

## Kolejność pracy

- Najpierw odsłuchaj ścieżki. Do animacji wybierz FLAC 48 kHz stereo. MP3 służą do odsłuchu i ewentualnego ponownego złożenia kwestii. Nie dodawaj ich drugi raz do FLAC. [FC dialogów](../../../docs/produkcja/audio/FC_AUDIO_sc11_sc12_T5.md). Pomiary FLAC w kolejności tabeli wynoszą −20,7 / −20,8 / −20,5 LUFS i −2,8 / −4,7 / −4,0 dBTP. Utrzymaj różnicę głośności S07-004. Sprawdź przerwę S09-002 → 003 na pliku, blisko limitu 1 s. Nie skracaj ciszy na połączeniu.
- Dla każdego obrazu wczytaj [instrukcję szpitala](../../../media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc11.md) lub [salonu](../../../media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc12_T5.md). Zastosuj pełny prompt i negatywy z §5 briefu. Jedna wiadomość na obraz. PNG 16:9, cel 1920 × 1080, pełny kadr, bez napisów. Zapisz natywne wymiary, wersję, SHA i decyzję. [Odbiór obrazu](../../../media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md) na pełnych pikselach. Porównaj twarz, ręce, osie, styki, światło, odbicia i chronione piksele. W UJ12-10 po START opracuj END na tej samej bazie. Przy dogrywce w jednej osi pobierz rzeczywiste klatki graniczne bez powtarzania ich w montażu.
- Po odbiorze zdjęć i zgodzie na koszt uruchamiaj po jednym klipie. Roboczo Seedance Flash 480p, 16:9, 24 kl./s jak SC10. Użyj START i przewidzianego END. **Instrukcja do każdego klipu** — zachowaj styl, sylwetki, perspektywę i statyczną kamerę. Wykonaj tylko akcję z karty. Bez cięć, zoomu, dodatkowych ludzi, deformacji, tekstów i przestawiania rekwizytów. Kwestię z tabeli traktuj jako niemy wzorzec artykulacji. Tylko wskazany mówca porusza ustami w oknie, z pauzami. Wyjątkiem jest niesłyszalna rozmowa za szkłem. Generuj tylko efekty synchroniczne i tło, bez głosów, narracji i muzyki. Odrzuć przecieki. Zachowaj oddzielne ścieżki dialogów, efektów i atmosfer.
- Montuj według TSV i A0.4. Dawne wartości w opisach sekundowych są pomocnicze. UJ14-02 i 03 dzielą jeden W05-001. Nie kopiuj pełnego okna z JSON do pierwszego klipu. W 02 domknij usta od 6,95 s, tnij w pauzie przy klatce 173. W 03 IN 23, artykulacja 1,00–6,38 s. Słowa „bardzo wysoka” zastępują nieaktualny nagłówek o stuprocentowej śmiertelności. Sprawdź oddech na nagraniu.
- **Grafika po montażu.** UJ16-01 i 14, pasek TE01 w perspektywie TV, dokładnie „WIRUS Y (HYV-1): WHO -- ŚMIERTELNOŚĆ U MĘŻCZYZN BARDZO WYSOKA.” UJ14-05, T01 „Michał”, „09:47”, „Jestem w szpitalu, to pewnie nic. Przyjdź dzisiaj?” Zachowaj zakrycie przez kciuk. Odczytaj na ekranie telefonu po kompresji.
- **Odbiór.** [Kontrola filmu](../../../docs/produkcja/wideo/CHECKLISTA_ODBIORU_FILMU_MEDIAKIT.md) i [R01–R16](../../../docs/produkcja/wideo/REGRESJE_SC07_SC10.md). Sprawdzaj usta względem fonemów na początku, przy oddechu i na końcu. Najpierw wycentruj dźwięk. Dla dryfu mierz punkty i proste na całej ścianie. Stosuj lokalną stabilizację z maską i cieniem, jeżeli wypada naturalnie. Potem rozważ MediaKit i dogrywkę. Obejrzyj komplet 1×, wszystkie cięcia klatkami, odsłuchaj bez obrazu. Po publikacji pobierz i sprawdź eksport, długość, rozdzielczość, głośność, szczyty i brak przesunięcia. EVAL i FC na tej samej wersji. Brak dowodu = WAIT. Odbiór dokumentacji nie jest zgodą na generowanie.
- **Budżet orientacyjny.** Według historycznego przelicznika kart 0,0675 USD/s jedna próba 152 s to 10,26 USD. Ze wstawką 196 s to 13,23 USD. Bez ponowień, opłat za obrazy i dodatkowe usługi. Przed produkcją sprawdź bieżącą taryfę. Nic nie zlecono.
