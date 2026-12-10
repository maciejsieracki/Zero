# ZERO E01 — poprawki P01 i kolejne etapy scen 7–8

Ten plan porządkuje kolejkę. Nie zmienia briefu, nie odblokowuje ujęć ani nie zastępuje odbioru Wideo.

## 1. Poprawki do pierwszej paczki

- Źródła: [rejestr uwag Wideo](REJESTR_UWAG_WIDEO_DO_KLATEK.md) i [paczka poprawek 01](POPRAWKI_PACZKA_01_sc7_sc8.md). Dla każdej uwagi zachować identyfikator ujęcia i fazy, SHA wersji wejściowej, zakres korekty oraz ochronę pozostałych elementów.
- Najpierw zabezpieczyć dokładne wejście i rozliczyć wskazaną poprawkę. Po ocenie błędu ten sam Operator poprawia wyłącznie uzgodniony obszar. Po ponownej ocenie Final Control sprawdza te same bajty. Pliki poprawek przekazywać jako oddzielne wersje do ponownego odbioru Wideo, bez nadpisywania pierwotnej paczki.
- UJ8-25 START to poprawka P01, nie nowa pozycja kolejnej paczki. Po zwolnieniu bramki BG wejściem jest dokładna klatka P01, a zakres obejmuje twarz Agi i jej mimikę; Vera, łyżka w prawej dłoni, kadr i kuchnia pozostają nienaruszone. UJ8-24 START v2 musi zachować ustawienie krzesła z zatwierdzonego UJ8-23 END v2; od tego zależą UJ8-24 END i UJ8-29.

## 2. Druga paczka i kolejne klatki

- [Paczka 02: 16 klatek do weryfikacji Wideo](../grafika_wyniki/E01_sc7_sc8/paczka_02_16_do_weryfikacji/README.md). Klatki statyczne, nie potwierdzenie animacji ani zgoda na produkcję. Nowa paczka bierze wyłącznie kolejne klucze scena + ujęcie + faza, bez duplikatów P01/P02 i bez roboczych klatek END.
- [Zatwierdzone wzorce małej Agi](../referencje/postacie/AGA_P2_mala_zatwierdzenie.md) są przygotowane do oceny bramki. UJ8-27 START: stała kamera i jedna baza kuchni; Vera oraz Aga, przejście puste. Marek i wydruk wchodzą później. Najpierw kontrola gotowości właściwej instrukcji START; END dopiero po przyjęciu dokładnego START-u, UJ8-28 po przyjęciu END-u. Nie uruchamiać razem etapów zależnych.
- Scena 8: UJ9-03 END wymaga rozstrzygnięcia położenia Marty w kadrze przy zachowaniu ciągłości ze START-em. Dopiero po odbiorze właściwego END-u można rozpatrzyć osobno UJ9-04, UJ9-08 START i UJ9-14 START, wraz z ich pozostałymi wejściami. UJ8-07 nie omija osobnej diagnozy geometrii K2.

Klatkę uznawać za gotową do przekazania tylko z odpowiadającym jej raportem i sprawdzonymi sumami kontrolnymi. Reguła kolejki: Operator → Ewaluator → w razie uwag Obrona → ponowna ocena → Final Control. Wynik przekazuje pracę dalej od razu; heartbeat wyłapuje pominięte przekazania, nie zastępuje kontroli.
