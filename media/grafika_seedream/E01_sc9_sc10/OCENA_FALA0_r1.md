# Ocena Operatora, fala 0, runda 1 (obejrzane narzędziem Read, porównane z wejściami i briefem)

Ocena Operatora nie jest przyjęciem. Przyjęcie robi osobny Evaluator i FC, wygląd rozstrzyga właściciel (ECHO-245).

| Obraz | Plik | Model, koszt | Ocena |
|---|---|---|---|
| K1 | E01_SC10_BAZA_kuchnia_wieczor_KA_v1.png | 5.5, 0,051 USD | ODRZUCONA |
| K2 | E01_SC10_BAZA_kuchnia_wieczor_KC_v1.png | 5.5, 0,059 USD | ODRZUCONA |
| K3 | E01_SC10_BAZA_kuchnia_noc_KA_v1.png | 5.5, 0,059 USD | KANDYDAT z uwagami |
| UJ11-25 START | E01_SC10_UJ11-25_start_v1.png | Flash, 0,018 USD | KANDYDAT |

**K1, ODRZUCONA.** Zgadza się: układ jak M10_mirrored, kamera KA, trzy krzesła, kubek, talerz z łyżką, podstawka, garnek z chochlą, czajnik, ścierka, pokrywka na blacie, lodówka zamknięta, wieczorne światło, dalsze drzwi zamknięte. Wada: na tle ściany stoi krzesełko dziecięce z M10_mirrored, a inwentarz wymaga „bez krzesełka dziecięcego”. Przyczyna po stronie Operatora: prompt był za długi (limit 650 słów, opis z briefu 614), więc blok „Negative prompt” z briefu (zawiera „child high chair”) nie został dopisany. Nowy wariant wymaga zgody (zlecenie: jeden wariant).

**K2, ODRZUCONA.** Kadr to ta sama kamera KA co K1, nie KC (od stołu na kuchenkę jak UJ8-30); krzesełko dziecięce stoi na obrazie; negatyw też niedopisany (597 słów). Reszta układu zgodna.

**K3, KANDYDAT z uwagami.** Zgadza się: kamera KA, trzy krzesła dosunięte, pusty blat stołu, garnek z pokrywką na kuchence, czajnik, czarne okno ze światłami miasta, lodówka zamknięta, brak krzesełka. Uwagi: lampa nie wygląda na wyraźnie przygaszoną, półki kredensu są puste (w K1 i M10 leżą tam złożone tkaniny). Powstała z wadliwej K1, ale krzesełka nie przejęła.

**UJ11-25, KANDYDAT.** Statyczny widok przez okno nocą: rozproszone oświetlone okna, latarnie, kamienice, słabe odbicie lampy w szybie, brzeg firanki po lewej i ciemna zasłona po prawej, szyldy bez czytelnych napisów, brak ludzi. Wyszedł w 2560×1440 bez pasów (Flash daje 16:9 pełnej rozdzielczości). Uwaga: odbicie lampy jest w górnej części szyby, bez kuchennego wnętrza.

Wszystkie wywołania: pojedyncza próba, bez ponowień, wpisy w `media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json`, log `log_wywolan.jsonl`. Obrazy zawierają zapas rozdzielczości względem docelowych 1920×1080 (skalowanie osobno).
