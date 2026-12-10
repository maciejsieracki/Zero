# FC_FALA0_r3 (Final Control, SEEDREAM-sc9-sc10-FALA0)

Punkt odniesienia: obrazy obejrzane osobno narzędziem Read (kopie ok. 1600 px), porównane z blokami INWENTARZ i BRIEF oraz kartą sc. 10. Oceniam zgodność z kartą i arkuszem (ECHO-245); ECHO-274 domyślne A.

## Werdykty per obraz

| Obraz | Werdykt | SHA-256 |
|---|---|---|
| K1 v2 (kuchnia wieczór KA) | PRZYJĘTA, baza | da519634e18b9e734fa6c304347d23f77bc064018a6085c119dd8d99ab92e690 |
| K3 v2 (kuchnia noc KA) | PRZYJĘTA | 8afb52819c8531f6861e62f5182341f1743fd9f998856332db0f62975f1f59fb |
| UJ11-25 v1 | PRZYJĘTA | 1873e5235a102a0b9720ea763cce093c8dff2909ad4c23c2c847a7a6816e5c99 |

SHA policzone własnym poleceniem. K1 v2: 3 krzesła, brak krzesełka i ludzi, lodówka i drzwi zamknięte, kadr KA. K3 v2: ciemniejszy pokój, mała lampa, światła miasta za oknem. UJ11-25: okno z klamką, firanka lewa, ciemna zasłona prawa, zgodne z K3 v2; w górnej szybie widać odbicie lampy (drobne, nie blokuje).

## Rekwizyty K1: nie blokują
Kubek ze sztućcami, widelec zamiast łyżki, brak chochli, ścierki i pokrywki (karta w. 253) nie zmieniają kadru ani układu mebli. Wystarczy wymaganie w promptach UJ11-08b (ścierka) i UJ11-09 (chochla); jest już w INWENTARZU (wiersze 29 i 31). Pokrywka: brak wpisu, dopisać.

## K2: potwierdzenie
K2 v1 (krzesełko, plan szeroki), v2 (plan szeroki KA) i v3 (bliżej, ale nadal kuchnia ogólna ze stołem w kadrze) nie są poprawnym KC. K2 pozostaje BLOCK (Q105). Nie przyjmuję żadnej wersji.

## Sprawdzenia
1. Zlecenie: GOAL bez zmian (3 commity tylko dopisują rundy 2 i 3). Licznik 3 = 3 raporty, 3 oceny, EVAL r1 i r2; brak resetu. PASS.
2. Werdykty Evaluatora zgodne z obrazami. PASS.
3. Uwagi PASS-WITH-NOTES jawne, nie ukrywają GOAL. PASS.
4. Rejestr: wpisy fali 0 = 0,051+0,059+0,059+0,018+0,051+0,051+0,059+0,043 = 0,391 USD (r1 0,187, r2 0,161, r3 0,043); rejestr 1,403 USD z 7; limit rundy i fali (0,60) dotrzymany. PASS.
5. Granice: tylko `Bearer proxy-injected`, brak sekretów, ID urządzeń i wieku dziecka; zmiany poza allowlistą tylko w DECYZJE, REJESTR_TEMATOW (orkiestrator); pliki v1/v2 nienadpisane. PASS.

## Werdykt tematu: PRZYJĘTA Z ZASTRZEŻENIEM
Trzy obrazy przyjęte; K2 odrzucone po 3 rundach, czeka na właściciela (Q105, rekomendacja B). Nie wystawiam READY_FOR_DEPLOY. Wygląd rozstrzyga właściciel.

## Najsłabszy węzeł
Brak bramki wymuszającej rekwizyty: UJ11-08b i UJ11-09 używają K1 v2 jako wejścia, które ścierki, chochli i pokrywki nie ma, a Flash może dorysować kubek ze sztućcami. Tylko wpis w prompcie; Evaluator klatek musi sprawdzić rekwizyty z karty. Drobne: DECYZJE podaje commit Operatora r3 jako 32b4416, właściwy to 32b3f18.
