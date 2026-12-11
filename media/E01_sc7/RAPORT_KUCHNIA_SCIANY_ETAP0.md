# Raport: ściany kuchni sc7, etap 0 USD (ECHO-380/381)

**Status:** po operatorze, niezatwierdzone. Zero płatnych wywołań, zero zadań sieciowych.

## Rzut przewidywał?
Geometrię w dużej mierze tak, listy i prompty nie:
- **W1:** stół z trzema krzesłami stoi w pokoju (rzut v1), ale lista W1 i prompt zabraniały „stołu”. Błąd list.
- **W2:** lewy skraj kadru to W1 w skrócie: bok lodówki, krzesełko, futryna, kredens. Prompt kazał dać tam pusty tynk (EVAL R2 pkt 2 już to wytknął).
- **W4:** szafka stykała się z frontem lodówki, więc ją zasłaniała; narożny blat L pochodził z M10. Rzut poprawiony: szafka prosta, ok. 0,6 m od lodówki.

## Wytworzone (nowe pliki, stare nietknięte, kopie w `pokoje/backup_przed_ECHO380/`)
- `pokoje/POKOJ_KUCHNIA_sc7_v2.md` i `.svg` (listy NA ŚCIANIE / W KADRZE / NIE MA, kamery R1, R2, R4).
- `pokoje/klatki_kuchnia_gen_v2.py`: prompty W1, W2, W4, UJ8-24, UJ8-28 (433-512 słów, limit 650). Płatna ścieżka zablokowana bez pliku zgody z limitem.
- `pokoje/DRYRUN_KUCHNIA_V2_ECHO380.txt`.
- Karty UJ8-24 i UJ8-28 oraz sekcja kuchni: dopisane uwagi ECHO-380 (kopia: `backup_przed_ECHO380/KARTY_UJEC_P2.md`).
- Macierz: DIFF RAZEM = 0; skan zestawu: kod 0.

## Kosztorys (cennik, kwoty szacowane)
Jedna runda pięciu klatek: 5 wywołań, 0,319 USD. Maksimum 3 rundy każdej: 15 wywołań, 0,957 USD. **Do zlecenia: limit 1,00 USD** (stary limit 0,50 wyczerpany: 0,48). Kolejność: ściany, ocena, dopiero klatki startowe.

## Niejasności (do sprostowania)
1. „Trzecia plansza” = W4, nie W3 (W3 za kamerą, P17).
2. „Komoda” = kredens z W1 (widoczny na skraju W2); „małe krzesełko” = dziecięce z W1.
3. Lodówka „na ścianie” = róg przy W1, drzwi ku W3; alternatywa zmieniłaby wszystkie klatki.
4. Przerwa 0,6 m to decyzja operatora.
5. Osobny licznik rund serii v2 wymaga potwierdzenia FC (BG-527).
6. Klatka UJ8-28 ma geometrię KA, karta mówi KB.

Odpowiedź właściciela na pytania 1-3 i na limit 1,00 USD jest potrzebna (formularz: ponowienie przez orkiestratora).
