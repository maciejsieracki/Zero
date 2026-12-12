# RAPORT: ściany kuchni sc7 W1, W2, W4 (ECHO-382/389), krok A i B

**Koszt rzeczywisty: 0,129 USD** (3 wywołania po 0,043 wg cennika; limit serii v2 1,00 USD, zostaje 0,871). Rejestr: temat SEEDREAM-sc7-KLATKI-KUCHNIA-V2, 3 wpisy. Klatek startowych UJ8-24/28 nie generowano.

## Krok A (0 USD, commit 9f9ac7e)
- Rzut v6 (`POKOJ_KUCHNIA_sc7_v6.md/.svg`, kopie v5 w `backup_przed_v6/`): tylne krzesło przeniesione z (472,307) na (388,336), poza linię widzenia kredensu. Zasłanianie liczone w azymucie i elewacji (kamera 1,6 m): kredens 26% w v5, 0% w v6.
- „corner cabinet” usunięte z W1 i UJ8-24/28 (kredens stoi w rogu).
- `KARTY_UJEC_P2.md` linia 216: 0,6 m na 1,0 m, rzut v6 (kopia w `_kopie_przed_RZUT_V6/`).
- Stół: jedna wartość 2,4 m (środek stołu od W1) w SVG, tabeli i prompcie W1. Prompty: W1 649, W2 575, W4 623 słów.
- `kontrola_wachlarzy_v6.py`: dodane zasłanianie kredensu, krzesełka i futryny, spójność 2,4 m, zakaz „corner cabinet”; wynik 0 niezgodności. `macierz_zaleznosci.py check`: DIFF RAZEM=0; `skan_zestawu.py`: exit 0.
- Poprawka generatora v6: `g.NEG` zgodny z dry-runem (inaczej 651 słów i odmowa; bez kosztu).

## Krok B: oceny obrazów (po 1 rundzie, każda ściana zaakceptowana)
- **W1 r1: PASS.** Stolik z trzema krzesłami JEST (dolny prawy plan), kredens z drzwiczkami, futryna, krzesełko, lodówka w rogu. Uwaga: szafka W4 na skraju wizualnie blisko lodówki.
- **W2 r1: PASS.** Kredens z widocznymi drzwiczkami, małe krzesełko, kawałek lodówki na lewym brzegu, stół z trzema krzesłami. Uwaga: kredens stoi w narożniku W1/W2 (częściowo na obu).
- **W4 r1: PASS.** Lodówka w całości widoczna, nic jej nie zasłania, szafka prosta, przerwa gładkiego tynku. Widok bardziej czołowy niż skośny.

Podglądy: `media/E01_sc7/pokoje/podglad/KUCHNIA_W{1,2,4}v2_gen_r1.png`. Pełne pliki: `media/E01_sc7/pokoje/KUCHNIA_W{1,2,4}v2_gen_r1.png`. Ocena moja (Operator), do EVAL i FC, potem pokazanie właścicielowi (ECHO-362). Dalej: klatki UJ8-24/28 z numerami rund `KUCHNIA_V2_R1=1 R2=1 R4=1`.
