# RAPORT_POPRAWA_SC9_G1 (sc. 9, klatki Z; ECHO-297/298/302/303)

Koszt 0 USD. Bez generacji i publikacji, nic nie nadpisane; stare pliki zostają. Skrypt: `retusz_sc9_G1.py`. Każdy plik ma maskę i meta.json (SHA-256, bbox, piksele); poza maską zmienionych pikseli 0 (sprawdzone po ponownym wczytaniu). Nowe wersje wymagają Evaluatora i decyzji, zanim zastąpią starą.

## Tabela (9 klatek Z wg audytu)
| Klatka | Zastrzeżenie | Działanie | Plik |
|---|---|---|---|
| UJ13-02 | rozmyte kropki okna u góry ekranu (FC r2) | retusz lokalny: dwa pasy wypełnione z sąsiedztwa + ziarno | `E01_SC09_UJ13-02_start_v2_lokalny.png` |
| UJ13-04 | ostry stos w prawym rogu może wyglądać jak plik B (FC r1) | retusz lokalny: stos rozmyty, niższy kontrast | `E01_SC09_UJ13-04_start_v1_lokalny.png` |
| UJ13-11 | odbicie ekranu: jednolity, nasycony prostokąt (FC r3) | retusz lokalny: zmiękczone, gradient zaniku, mniejsze nasycenie | `E01_SC09_UJ13-11_start_v2_lokalny.png` |
| UJ13-03 | kosmetyka po retuszu (cień dawnego buta, łuk na ścianie) | bez zmian; EVAL PWN, ECHO-292 | `..._v2_lokalny.png` (istniejący) |
| UJ13-12 | laptop ciemny wobec jasnego w -02/-04; kadr głębszy niż karta | bez retuszu: to reguła ciągłości i przycięcie montażowe, nie defekt pikseli | brak |
| B2 v2 | brak stosu książek, biurko dłuższe | do rundy płatnej (dodanie obiektu, zmiana geometrii) | brak |
| UJ13-01 | plan szeroki, dłonie zamienione | przycięcie już jest; dłonie: runda płatna | brak |
| UJ13-06 | wzrok poziomo, telefon przy innej dłoni | zmiana wzroku i dłoni: runda płatna | brak |
| UJ13-10 START | Vera ok. połowy wysokości kadru | zmiana skali postaci: runda płatna, po decyzji 0,8 m / 1 m | brak |

## Do rundy płatnej (bez wykonywania)
Licznik wg `log_wywolan.jsonl` (katalog sc. 9 nie ma pliku LICZNIK_RUND; retusze lokalne nie liczą się):
- B2 v2: 2/3 (zostaje 1; zmiana układu bazy zmienia wszystkie klatki z B2).
- UJ13-01: 1/3.
- UJ13-06: 1/3.
- UJ13-10 START: 1/3 (zależna od UJ13-10 KONIEC, CZEKA FORMALNIE).
- UJ13-12: 1/3 (nie wymaga rundy).

Poza zakresem: UJ13-07, UJ13-09 (czekają na właściciela, ECHO-230).

## Uwagi
- Klatki UJ13-04 i UJ13-11 po retuszu: rozmycie jest wyraźne, Evaluator powinien ocenić, czy nie wygląda jak smuga.
- Kontrole macierzy i skanu: wyniki w opisie commita.
