# EVAL UJ13-02 START v2_lokalny (Evaluator, retusz 0 USD)

**Werdykt: PASS.**

## Weryfikacja własnym skryptem
- SHA-256 wejścia, wyjścia i maski zgodne z meta.json (3/3).
- Piksele maski 11264, zmienione 11106, zmienione poza maską 0. Rozmiar 2560x1440 bez zmian.
- Obszar zmiany: pas x 488-2125, y 322-354, górna część ekranu (pasek przeglądarki).

## Ocena wzrokowa
- Obowiązująca wersja: UJ13-02 START v2 (EVAL PWN, FC z zastrzeżeniem). Jej wada: dwa pasy rozmytych kropek okna u góry ekranu.
- Całość: kadr, pokój (okno z zatoką, lampa, biurko), układ ekranu (pusty pas nagłówka, szare bloki, prostokąt zdjęcia) identyczne z v2. Ciągłość pomieszczenia i zgodność z kartą (bez liter, logo i liczb) zachowane.
- Powiększenie i podbita jasność/kontrast: kropki po lewej i prawej usunięte, nie ma smugi ani plamy. Pas ma ziarno zbliżone do otoczenia; przy skrajnym rozciągnięciu kontrastu (8x) łata jest co najwyżej odrobinę gładsza, w normalnym podglądzie niewidoczna.
- Montaż: pas leży pod nakładką TE01 w pustym nagłówku, więc ewentualny ślad nie będzie widoczny.

## Zalecenie
Nowa v2_lokalny zastępuje obowiązującą v2 jako klatka START UJ13-02. Bez rundy płatnej. FC_SC9_r1 nie obejmuje UJ13-02 (brak sprzeczności); RAPORT_POPRAWA_SC9_G1 deklaruje to samo, co sprawdzone.
