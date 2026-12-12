# Raport: końcówka UJ9-13, etap 4 (ECHO-384/386/388): edycja Seedream 5.5 klatki kl1438

Status: **dwie klatki do EVAL (kandydat: r2)**. Klipu nie generowano, odbioru w `bramka_klatek.py` nie dodano.

## Wykonanie
- Wejście 1 (edytowany obraz): `UJ9-13_v8_kl1438_pierwsza_Marta.png`, SHA c61c2af9…abc33c. Wejście 2 (układ stanowiska): `UJ9-14_START_5.5_r1_lokalny.png`, SHA 8346eb20…f476370. Oba SHA sprawdzone skryptem przed wywołaniem.
- Skrypt `edycja_UJ9-13_kl1438_seedream.py`: dry-run (0 USD, bez sieci), potem jedno wywołanie naraz, wpisy w rejestrze wydatków (temat SEEDREAM-sc8-UJ9-13-KL1438-EDYCJA).
- r1: `UJ9-13_START_kl1438_gen_r1.png`, SHA fd3551d0…3432, 0,051 USD.
- r2 (prompt z blokadą kadru, wejście powiększone do 1920x1080): `..._gen_r2.png`, SHA a35f3fa5…1e66, 0,051 USD.
- Razem 0,102 USD z limitu 0,20 USD (z 1,30 USD ECHO-384); limit prób 2/2 wyczerpany. Obok `.meta.json`, podgląd `PODGLAD_UJ9-13_kl1438_wejscie_gen_r1_gen_r2.png`.

## Oględziny (własne, nie werdykt)
Spełnione w obu: 0 operatora przy lewym biurku, krzesło puste i odsunięte, dwa monitory i blat ciągłe, telefon na lewym końcu, kadr i skala zgodne z wejściem, brak widocznych artefaktów.
Ryzyka dla EVAL/FC: cała klatka wygenerowana na nowo (nie piksel w piksel), twarz, włosy i fałdy kurtki Marty narysowane inaczej niż w wejściu; r2 dodaje myszkę przy klawiaturze; w r1 krzesło mniej odsunięte niż w UJ9-14 START. Rozdzielczość 2560x1440 wobec 854x480 wejścia (do zmniejszenia przed klipem).

## Dalej
EVAL/FC wybiera r1, r2 albo FAIL. Kontrole: macierz DIFF RAZEM=0, skan_zestawu exit 0.
