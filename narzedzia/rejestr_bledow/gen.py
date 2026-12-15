# -*- coding: utf-8 -*-
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dane_rejestru import *

# uzupełnienia
r("po_odblask", PO, NS + ", K02–K04 (okulary dinozaura na naszywce)",
  "Odblask/zmiana szczegółu naszywki (okulary dinozaura) między ujęciami.",
  "obserwacja własna [O], REGENERACJA_sceny_1 §2b",
  "Detal naszywki nieopisany.", "Detale kanonu stroju w opisie postaci.",
  "Wycinek naszywki ×3 w każdym ujęciu: te same elementy (okulary, kolor, kształt).",
  "wideo", "przyjęte w filmie")
r("mi_ton_twarz", MI, SZP + ", „Ty też.” (zamiast „Wiem o tym”); " + NS + " (kwestie czułe)",
  "Twarz nie zgadza się z tonem nagrania (kwestia z uśmiechem w głosie, twarz neutralna lub odwrotnie).",
  "„Ty też” z uśmiechem (2026-12-06); ECHO-110; ECHO-047",
  "Mimika w prompcie opisana niezależnie od nagrania.",
  "Mimika w oknie mowy wynika z tonu nagrania (miękko/ciepło → rozluźniona twarz, półuśmiech).",
  "Odsłuchaj kwestię i obejrzyj klatki co 0,25 s okna mowy: wyraz twarzy (kąciki ust, oczy, brwi) zgodny z tonem.",
  "wideo", "stałe ryzyko")
r("mi_przesada", MI, "karty ujęć sc. 4–19 (zakazy „no tears”, „no dramatic gestures”)",
  "Ryzyko przesadzonej emocji (łzy, melodramatyczne gesty) tam, gdzie karta jej zabrania.",
  "zakazy w kartach ujęć; uwagi o „przesadzonych” kwestiach P1 (2026-12-06)",
  "Generator wzmacnia emocje z promptu.",
  "Emocję opisywać z natężeniem; zakazy jawnie w prompcie.",
  "Klatki co 0,25 s: brak łez, załamanych gestów, szeroko otwartych ust — gdy karta zabrania.",
  "wideo", "stałe ryzyko")
r("mi_plynnosc", MI, NS + " (przejście uśmiech→troska przy telefonie); " + UW + " (Vera: niepewność→ulga)",
  "Zmiana emocji skokowa albo w złym momencie względem kwestii.",
  "wymóg ECHO-047; karty ujęć (moment zmiany mimiki)",
  "Brak momentu zmiany w karcie.",
  "Karta podaje sekundę zmiany mimiki; zmiana trwa ok. 0,3–1 s.",
  "Zmierz w klatkach moment zmiany wyrazu twarzy i porównaj z sekundą w karcie (±0,3 s); brak skoku między dwiema klatkami.",
  "wideo", "stałe ryzyko")
r("mo_wersje", MO, UW + " (złożenie, 2026-12-07)",
  "Ryzyko pomieszania wersji klipów i dźwięków przy składaniu (stara wersja wraca do montażu).",
  "„żebyś nie poprzestawał czasem dźwięków” (2026-12-07)",
  "Ręczne listy plików do złożenia.",
  "Lista plików złożenia z wersjami zapisana w skrypcie; porównanie z listą zaakceptowanych.",
  "Porównaj listę wejść skryptu montażu z listą zaakceptowanych wersji (nazwa i `_vN` każdego klipu/kwestii).",
  "montaż", "zasada")
r("at_tekst_zmiana", AT, UW + ", „Słowniki, kursy…”",
  "Zmiana tekstu kwestii przez właściciela wymaga nowego nagrania i zgodności scenariusza.",
  "polecenie zmiany kwestii (2026-12-07)",
  "Tekst kwestii zmieniany tylko w jednym miejscu.",
  "Zmiana kwestii = nowe nagranie + STT + scenariusz + karta.",
  "STT nowej kwestii vs nowy tekst; ten sam tekst w scenariuszu i karcie.",
  "audio", "rozwiązane")

# ---------------- CHECKLISTY ----------------
CH = collections.OrderedDict()
CH["K"] = ("1. Klatki startowe, końcowe i referencyjne (przed jakimkolwiek wideo)", [])
CH["G"] = ("GEOGRAFIA MIEJSCA — sekcja obowiązkowa (dla klatek ORAZ wideo)", [])
CH["W"] = ("2. Wygenerowane wideo", [])
CH["A"] = ("3. Audio sceny (i audio względem obrazu)", [])
CH["M"] = ("4. Montaż i plik dla właściciela (oraz proces)", [])

def c(lst, txt, jak, keys, sub=""):
    assert txt.startswith("Sprawdź"), txt
    CH[lst][1].append([None, sub, txt, jak, keys])

# --- K: klatki ---
s = "Postacie i stroje"
c("K", "Sprawdź, czy każda postać wygląda jak na referencji (kolor i krój stroju, warstwy, buty, dodatki), a opis stroju w prompcie jest przepisany z obrazu, nie ze scenariusza.",
  "Klatka obok referencji postaci, w pełnej rozdzielczości; próbnik koloru na ubraniu; prompt czytany zdanie po zdaniu wobec obrazu.",
  ["po_stroj_opis", "po_sweter_kolor", "po_buty", "po_fartuch_spodnica"], s)
c("K", "Sprawdź, czy elementy kanonu stroju są widoczne z KAŻDEJ strony, z której widać postać (przód, tył, profil) — w tej samej wielkości i z tymi samymi detalami.",
  "Plansza wszystkich widoków postaci; wycinek elementu ×3 (naszywka, okulary, logo) w każdym widoku.",
  ["po_dino_plecy", "po_dino_profil", "po_fartuch_spodnica", "po_odblask"], s)
c("K", "Sprawdź, czy w kadrze jest dokładnie tyle osób, ile wymienia karta (wszystkie obecne w pomieszczeniu i widoczne z tego kąta), każda raz, nikt przy krawędzi blisko obiektywu.",
  "Policz głowy w pełnej klatce; z mapy miejsca wyznacz, kto powinien być w kadrze z tej kamery; przejrzyj krawędzie, drzwi, szyby, lustra.",
  ["po_dubel_postac", "po_druga_postac", "po_brak_osoby", "po_liczba_statystow", "po_odbicie", "po_dubel_statysta"], s)
c("K", "Sprawdź, czy żadna osoba w tle nie przypomina postaci głównej (fryzura, kolor włosów, strój).",
  "Wycinek ×2 każdej osoby w tle, porównanie z referencjami bohaterów.", ["po_statysci_podobni"], s)
s = "Anatomia"
c("K", "Sprawdź, czy każda osoba ma jedną głowę, dwie ręce, dwie dłonie po pięć palców i dwie nogi, a każda dłoń należy do właściwego ramienia.",
  "Wycinek każdej dłoni ×3; policz kończyny w pełnej klatce; dziwny kształt przy krawędzi = podejrzenie duplikatu.",
  ["an_dwie_glowy", "an_palce_dlonie", "an_zakretka"], s)
c("K", "Sprawdź, czy proporcje przedmiotów do ludzi są realne (łóżko ok. 2 m z zarysem nóg, drzwi ok. 0,5× wysokości osoby szerokości, krzesło na wysokość kolan).",
  "Zmierz w px wysokość stojącej osoby i długość/szerokość przedmiotu; porównaj proporcję z realną.",
  ["an_lozko_krotkie", "ge_drzwi_podwojne", "ge_pokoj_skala"], s)
s = "Rekwizyty i ciągłość"
c("K", "Sprawdź, czy stan każdego rekwizytu na tej klatce (gdzie leży/wisi, w której ręce, jak trzymany, otwarty/pełny) jest identyczny z końcem poprzedniego ujęcia i z tabelą ciągłości.",
  "Ostatnia klatka N−1 obok klatki startowej N; lista rekwizytów z tabeli ciągłości odhaczana pozycja po pozycji; wycinek dłoni ×2.",
  ["rk_plecak_marta", "rk_mapa_reka", "rk_mapa_pojawia", "rk_stan_fiolki", "rk_teczka", "rk_znikaja_ogolnie", "rk_rekawiczki"], s)
c("K", "Sprawdź, czy ten sam rekwizyt ma ten sam kształt, kolor i materiał we wszystkich ujęciach sceny (kubek, telefon, pojazd, monitor).",
  "Wycinki rekwizytu ×2 ze wszystkich ujęć sceny ułożone w rząd.",
  ["rk_kubek", "rk_tramwaj_typ", "ek_monitor_laptop", "po_odblask"], s)
c("K", "Sprawdź, czy postawa każdej postaci (stoi/siedzi/przytulona/osobno) zgadza się z poprzednim i następnym ujęciem.",
  "Tabela postaw sceny; ostatnia klatka N−1, startowa N, pierwsza N+1 obok siebie.",
  ["rk_poza_ciaglosc", "wr_przytulenie_telefon"], s)
c("K", "Sprawdź, czy ręka, która ma otwierać drzwi/sięgać po coś, jest wolna, a rekwizyt jest w drugiej ręce (zgodnie z geometrią drzwi).",
  "Z mapy miejsca wyznacz rękę otwierającą; wycinek dłoni ×2 na klatce.", ["rk_kubek_reka"], s)
c("K", "Sprawdź, czy żaden przedmiot ani osoba nie zasłania więcej niż 1/4 kadru, jeśli karta tego nie przewiduje.",
  "Oszacuj powierzchnię obiektu na pierwszym planie w siatce 4×4.", ["rk_mapa_zaslania"], s)
s = "Ekrany, napisy, format"
c("K", "Sprawdź, czy treść każdego ekranu/mapy pasuje do miejsca i etapu (właściwy kraj, kolor mapy wg karty, brak wyróżnień niezapisanych w karcie) i czy użyto tylko referencji w wersji właściwej.",
  "Wycinek ekranu ×2; porównanie z kartą sceny (kolor mapy) i z nazwą pliku referencji (`_PL_`).",
  ["ek_mapa_kraju", "ek_mapa_kolor", "ek_punkt_sieci"], s)
c("K", "Sprawdź, czy w obrazie nie ma czytelnego tekstu, flag ani logo poza tekstem dosłownie zapisanym w karcie (tytuły — litera po literze).",
  "Powiększenie ×3 szyldów, ekranów, kartek; tytuły czytane litera po literze w pełnej rozdzielczości.",
  ["ek_pseudonapisy", "ek_flagi_kraj", "ek_tytul_generator"], s)
c("K", "Sprawdź, czy klatka jest pełnym kadrem 16:9 bez czarnych pasów, a tło jest w tych samych pikselach co w klatkach sąsiednich z tej samej kamery.",
  "Krawędzie klatki; różnica obrazów (nałożenie) z klatką sąsiednią z tej samej kamery.",
  ["wk_czarne_pasy", "wk_kadr_przesuniety"], s)
s = "Kadr i usta"
c("K", "Sprawdź, czy kąt i wysokość kamery na klatce są zgodne z kartą, a zmiana ujęcia zmienia kąt (ok. 60°) lub plan — nie tylko odległość.",
  "Ostatnia klatka N−1 vs startowa N: inne linie zbiegu tła; linia horyzontu; wysokość postaci w px / wysokość kadru.",
  ["wk_urwana_klatka", "wk_slowa_kamera", "wk_kamera_wysokosc"], s)
c("K", "Sprawdź, czy plan zdjęciowy sceny nie ma trzech kolejnych ujęć o tym samym planie i kącie i czy nie powtarzają się prawie identyczne kadry.",
  "Wypisz plan/kąt każdego ujęcia; klatki środkowe wszystkich ujęć w jednej planszy.",
  ["wk_monotonia", "wk_powtorzony_kadr"], s)
c("K", "Sprawdź, czy usta są zamknięte na klatce startowej i będą widoczne (nie zasłonięte, ≥ ok. 40 px) w oknie mowy.",
  "Wycinek ust ×3 na klatce startowej; z karty okna mowy i plan kadru.", ["us_usta_poza_oknem", "us_niemierzalne"], s)
c("K", "Sprawdź, czy klatka startowa przeszła tę checklistę, zanim zlecono z niej wideo (także klatka będąca kontynuacją poprzedniego klipu) i czy łańcuch kontynuacji ma najwyżej 2–3 ogniwa.",
  "Raport Evaluatora dla klatki; pochodzenie klatki (czysta / ostatnia klatka klipu, który ogniwo).",
  ["wk_kontynuacja", "wk_lancuch_szum", "pr_plansze_przed"], s)
c("K", "Sprawdź, czy prompt zawiera wszystkie ustalenia karty (strój, rekwizyty, postawy, drzwi, epoka, liczba osób) i nie ma starych, sprzecznych zdań.",
  "Prompt obok karty, pozycja po pozycji; grep starych sformułowań (np. liczba naszywek, epoka „years ago”).",
  ["pr_karta_vs_prompt", "pr_epoka_prompt", "rk_rekawiczki"], s)
s = "MIMIKA i emocje (klatki)"
c("K", "Sprawdź, czy opis mimiki w karcie ujęcia zgadza się z emocją kwestii w scenariuszu i z tonem nagrania (np. miękko/ciepło → rozluźniona twarz, półuśmiech).",
  "Scenariusz (emocja kwestii) + odsłuch nagrania + karta; na klatce wycinek twarzy ×2: kąciki ust, oczy, brwi.",
  ["mi_autentycznosc", "mi_ton_twarz", "mi_smiech_obraz"], s)
c("K", "Sprawdź, czy postawa i dystans postaci oddają relację z karty (bliskość, dotyk, rozluźnienie), a nie pozę „do zdjęcia”.",
  "Pełna klatka: odległość między postaciami, dotyk, napięcie ramion i szyi.", ["mi_sztywni", "mi_czule_objecie"], s)
c("K", "Sprawdź, czy kierunek i wysokość spojrzenia każdej postaci trafiają w rozmówcę (siedzący patrzy w górę na stojącego itd.).",
  "Wycinek oczu ×2; pozycja rozmówcy z mapy miejsca i sąsiedniego kadru.", ["mi_wzrok"], s)

# --- G: geografia ---
s = ""
c("G", "Sprawdź, czy istnieje mapa miejsca (plan z góry) z wymiarami, pozycjami kamer i wszystkimi elementami poniżej, zanim powstanie pierwsza klatka sceny.",
  "Plik planu w folderze sceny; każda klatka ma przypisaną pozycję kamery z planu.",
  ["ge_gabinet_uklad", "ge_ref_niespojne", "ge_dwa_lozka"], s)
c("G", "Sprawdź, czy liczba drzwi na każdej ścianie w klatce/wideo zgadza się z mapą co do sztuki (żadnych drugich drzwi za otwartym skrzydłem).",
  "Policz drzwi, skrzydła, ościeżnice i klamki w każdej klatce miejsca; porównaj z innymi ujęciami tego miejsca.",
  ["ge_drzwi_liczba", "ge_drugie_drzwi", "ge_drzwi_podwojne"], s)
c("G", "Sprawdź, czy strona zawiasów i strona klamki każdych drzwi zgadza się z mapą — a z drugiej strony tych samych drzwi jest lustrzanym odbiciem.",
  "Wycinek drzwi ×2; zestaw klatkę z korytarza i z wnętrza: zawias po przeciwnej stronie kadru.",
  ["ge_klamka_wyjscie", "ge_klamka_wejscie", "ge_klamki_korytarz"], s)
c("G", "Sprawdź, czy typ klamki (dźwignia/gałka/pochwyt) i wygląd drzwi (kolor, szybka, naklejki, tablica) są identyczne w każdym ujęciu i przed/po otwarciu.",
  "Wycinek klamki ×3 i całych drzwi ×2 z każdego ujęcia w jednym rzędzie.",
  ["ge_klamka_galka", "ge_drzwi_rozne", "rk_naklejki_tablica"], s)
c("G", "Sprawdź, czy drzwi są w stanie z tabeli ciągłości (otwarte/zamknięte), otwierają się w kierunku z mapy (do środka/na zewnątrz), a otwarte skrzydło stoi przy właściwej ścianie jako wąski pas po stronie zawiasów.",
  "Klatka z otwartymi drzwiami + mapa; ostatnia klatka poprzedniego ujęcia (stan drzwi).",
  ["ge_drzwi_kierunek", "ge_drzwi_perspektywa", "ge_drugie_drzwi"], s)
c("G", "Sprawdź, czy szerokość otworu drzwiowego jest stała przez cały klip (ok. 90 cm, jedno skrzydło) i proporcjonalna do postaci.",
  "Zmierz szerokość otworu w px na pierwszej, środkowej i ostatniej klatce (różnica < 5 %).", ["ge_drzwi_podwojne", "ge_drzwi_perspektywa"], s)
c("G", "Sprawdź, czy ręka otwierająca i zamykająca drzwi wynika z geometrii (klamka po prawej → lewa ręka otwiera, obrót, prawa zamyka; od drugiej strony odwrotnie) i jest zapisana w karcie, a kamera przy otwieraniu stoi na wprost drzwi.",
  "Z mapy: strona klamki + kierunek przejścia → ręka; karta; kąt kamery do płaszczyzny drzwi na klatce startowej.",
  ["wr_reka_drzwi", "rk_kubek_reka", "wk_drzwi_z_boku", "ge_klamka_wyjscie"], s)
c("G", "Sprawdź, czy okna są na tej ścianie i po tej stronie kadru, którą wyznacza mapa dla danej pozycji kamery, i czy za każdą postacią/meblem widać to, co mówi mapa (okno/regał/ściana).",
  "Z planu wyznacz, co jest na lewo/prawo/za postacią z tej kamery; OK/FAIL dla okna, regału, ściany.",
  ["ge_fotel_tlo", "ge_gabinet_uklad", "ge_tla_rozne"], s)
c("G", "Sprawdź, czy rozstawienie mebli (biurko, krzesła, fotele, łóżka, regały) jest identyczne we wszystkich ujęciach i ilość mebli się zgadza (np. jedno łóżko).",
  "Każda klatka z zaznaczeniem mebli na planie; policz łóżka/krzesła; porównanie kąt po kącie.",
  ["ge_gabinet_uklad", "ge_dwa_lozka", "rk_krzeslo_znika"], s)
c("G", "Sprawdź, czy meble, na których ktoś ma usiąść, stoją w odległości do siadania (krzesło przy krawędzi biurka, ≤ ok. 0,3 m), a za biurkiem/obok łóżka jest miejsce na osobę (≥ ok. 0,8 m).",
  "Oszacuj odległości względem szerokości barków postaci; sprawdź, czy postać zmieści się tam, gdzie karta ją prowadzi.",
  ["ge_krzeslo_odleglosc", "ge_biurko_okno", "ge_dwa_lozka"], s)
c("G", "Sprawdź, czy skala pomieszczenia (odległości mebel–ściana) jest taka sama na klatkach z różnych kamer.",
  "Porównaj odległości w odniesieniu do wzrostu postaci na klatkach K1/K2.", ["ge_pokoj_skala"], s)
c("G", "Sprawdź, czy postacie wchodzą i wychodzą tam, gdzie wskazuje mapa (właściwe drzwi, właściwa krawędź kadru), a początek ruchu jest w miejscu z poprzedniego ujęcia.",
  "Klatki co 0,25 s: krawędź wejścia/wyjścia; ostatnia klatka N−1 vs pierwsza N (miejsce w pomieszczeniu).",
  ["ge_wejscie_strona", "wr_wyjscie_kierunek", "wr_przechodzi_pokoj"], s)
c("G", "Sprawdź, czy oś akcji jest stała (kto z lewej, kto z prawej) we wszystkich ujęciach rozmowy, a zamiana stron wynika z widoku od tyłu.",
  "Tabela ujęć: lewa/prawa strona każdej postaci i kierunek patrzenia.", ["ge_os_akcji"], s)
c("G", "Sprawdź, czy przeszkody (murek, tory, biurka) są po stronie z mapy i czy na referencji miejsca nie ma elementu, którego nie może być w ujęciu.",
  "Lista elementów zakazanych spisana z referencji przed wideo; klatki co 0,25 s, czy nic nie wyrasta.",
  ["ge_ref_element", "ge_murek_strona"], s)
c("G", "Sprawdź, czy otoczenie (budynki, szyldy, sala) jest tym samym miejscem co na referencji, a nie wymyślonym.",
  "Tło klatki obok referencji miejsca: liczba pięter, szyldy, układ.", ["ge_inne_budynki", "ge_ref_niespojne"], s)
c("G", "Sprawdź, czy zagęszczenie ludzi w miejscu zgadza się z kartą i z tłem dźwiękowym (gwar = większość stanowisk zajęta).",
  "Policz zajęte stanowiska w klatce ogólnej; porównaj z kartą i z planem audio.", ["ge_sala_pusta"], s)

# --- W: wideo ---
s = "Kontrola ogólna"
c("W", "Sprawdź, czy kontrola obejmuje CAŁY klip od 0 s do końca, krok 0,25 s, a przy drzwiach, meblach i przejściach krok 0,1 s, w pełnej rozdzielczości.",
  "Raport kontroli: zakres czasu, krok, liczba klatek; arkusze klatek dołączone.", ["pr_probkowanie", "pr_nie_sprawdzil"], s)
c("W", "Sprawdź, czy liczba osób i kończyn jest poprawna na początku, w środku i na końcu klipu (nikt się nie dubluje, nie znika, nie pojawia).",
  "Pełne klatki 0 s, połowa, koniec + co 0,25 s; policz głowy i dłonie.",
  ["po_dubel_postac", "po_dubel_statysta", "po_druga_postac", "an_dwie_glowy", "wr_znikaja", "po_liczba_statystow"], s)
c("W", "Sprawdź, czy wszystkie postacie z karty są widoczne w całości aż do ostatniej klatki.",
  "Ostatnie 10 klatek klipu.", ["wr_znikaja", "po_brak_osoby"], s)
s = "Ruch i fizyka"
c("W", "Sprawdź, czy nikt nie przechodzi przez meble, ściany ani drzwi i nie wyłania się z muru — stopy zawsze na widocznej podłodze.",
  "Klatki co 0,25 s (przy meblach 0,1 s) + wycinek stóp ×2; sylwetka nie nachodzi na zarys mebla.",
  ["wr_przez_meble", "wr_ze_sciany", "ge_murek_strona"], s)
c("W", "Sprawdź, czy drzwi otwierają się na zawiasach (krawędź z zawiasami nieruchoma, widoczna szerokość skrzydła maleje), nie przesuwają się i nie przenikają.",
  "Klatki co 0,1 s przez cały ruch skrzydła.", ["wr_drzwi_przesuwne", "ge_drugie_drzwi"], s)
c("W", "Sprawdź, czy każdy ruch drzwi jest poprzedzony kontaktem ręki postaci (brak samozamykacza), a otwarcie i zamknięcie są pokazane, jeśli postać przechodzi przez drzwi.",
  "Klatki co 0,1 s wokół drzwi: odczytaj sekundę otwarcia i zamknięcia, ręka na klamce/skrzydle.",
  ["wr_drzwi_same", "wr_drzwi_bez_otwarcia"], s)
c("W", "Sprawdź, czy ręka na klamce jest zgodna z kartą i chwyt jest naturalny (dłoń nad dźwignią, postać po stronie klamki, której dotyka).",
  "Wycinek dłoni ×3 przy otwarciu i zamknięciu.", ["wr_reka_drzwi", "wr_chwyt_klamki"], s)
c("W", "Sprawdź, czy strona klamki i zawiasu nie zmienia się w trakcie klipu ani między ujęciami.",
  "Klatki co 0,1 s; porównanie z klatką startową i poprzednim ujęciem.", ["ge_klamka_wyjscie", "ge_klamki_korytarz", "ge_klamka_galka"], s)
c("W", "Sprawdź, czy siadanie/wstawanie pokazuje odsunięcie i dosunięcie krzesła ręką, a mebel nie zmienia położenia skokiem ani nie traci podłokietników.",
  "Klatki co 0,25 s: położenie krzesła (bez skoku między klatkami), liczba podłokietników, ciało nie przenika.",
  ["wr_siadanie", "rk_podlokietniki"], s)
c("W", "Sprawdź, czy wszystkie meble i rekwizyty z mapy i tabeli ciągłości zostają na miejscu przez cały klip (nic nie znika, nie pojawia się, nie zmienia ręki).",
  "Klatki co 0,5 s i ostatnia: lista mebli/rekwizytów odhaczana; wycinki dłoni ×2.",
  ["rk_krzeslo_znika", "rk_znikaja_ogolnie", "rk_mapa_pojawia", "rk_plecak_marta", "rk_naklejki_tablica", "rk_mapa_reka"], s)
c("W", "Sprawdź, czy pojazdy jadą po torach/jezdni zgodnie z ich przebiegiem (koła na szynach, bez skręcania przez budynki).",
  "Wycinek dołu kadru ×2 co 0,25 s.", ["wr_tramwaj_szyny", "wr_tramwaj_skreca"], s)
c("W", "Sprawdź, czy zachowanie ludzi ma sens życiowy: rozmówcy podchodzą i stoją w dystansie rozmowy, statyści robią swoje, reakcja na zdarzenie przychodzi w ≤ 0,5 s.",
  "Obejrzyj w czasie rzeczywistym + klatki co 0,5 s; zmierz w klatkach zdarzenie i reakcję.",
  ["wr_oddalaja", "wr_zachowanie_nienaturalne", "mi_dziwactwo"], s)
c("W", "Sprawdź, czy akcja dłoni jest dokładnie ta z karty (która ręka, jaki ruch, gdzie) i czy nie ma gestów niezapisanych w karcie (wskazywanie palcem).",
  "Wycinek dłoni ×2 co 0,25 s.", ["wr_dotyk_sweter", "mi_wskazywanie", "an_zakretka"], s)
c("W", "Sprawdź, czy informacja, której nie ma w dialogu, jest pokazana akcją (rekwizyt zwrócony do odbiorcy, odbiorca na niego patrzy).",
  "Klatki co 0,5 s w momencie z karty.", ["wr_pokazuje_mape"], s)
c("W", "Sprawdź, czy każda zmiana pozy względem poprzedniego ujęcia (np. odsunięcie z objęcia) jest pokazana akcją w kadrze.",
  "Ostatnia klatka N−1 vs pierwsza N i przebieg N.", ["wr_przytulenie_telefon", "rk_poza_ciaglosc"], s)
s = "Kamera i cięcia"
c("W", "Sprawdź, czy kamera robi to, co karta (statyczna = tło nieruchome; ruch = zgodny kierunek), a plan nie zmienia się w trakcie klipu (brak przenikania).",
  "Klatki 0 s, 1,5 s i końcowa; klatki co 0,1 s pod kątem półprzezroczystego nakładania.",
  ["wk_kamera_wysokosc", "wk_monotonia", "wk_przenikanie_plan"], s)
c("W", "Sprawdź, czy ostatnia sekunda klipu nie ma skoku do klatki końcowej i czy jakość obrazu nie spada względem poprzedniego ujęcia (plamy, szum).",
  "Ostatnia sekunda klatka po klatce; gładkie powierzchnie ×3 w pierwszych klatkach kolejnych ujęć.",
  ["wk_skok_koncowa", "wk_lancuch_szum"], s)
c("W", "Sprawdź, czy cięcie z poprzedniego ujęcia nie wygląda jak urwana klatka (zmienia się perspektywa tła, nie tylko wielkość postaci).",
  "Ostatnia klatka N−1 i pierwsza N obok siebie.", ["wk_urwana_klatka", "wk_slowa_kamera"], s)
c("W", "Sprawdź, czy tło w kolejnych ujęciach rozmowy to ten sam fragment miejsca, zgodny z kierunkiem kamery.",
  "Klatki środkowe ujęć rozmowy obok planu miejsca.", ["ge_tla_rozne", "ge_inne_budynki"], s)
s = "Usta (obraz)"
c("W", "Sprawdź, czy usta rusza wyłącznie osoba przypisana do kwestii, a pozostałe mają usta zamknięte poza swoimi oknami.",
  "Wycinek ust każdej osoby (ok. 130×70 px) co 0,1 s w oknie każdej kwestii.", ["us_zamiana", "us_usta_poza_oknem", "us_glos_przypisanie"], s)
c("W", "Sprawdź, czy start ruchu ust jest zmierzony na wycinku ust (nie głowy) i czy długość ruchu ust zgadza się z mową netto w naturalnym tempie (±0,2 s).",
  "Arkusz wycinków ust co 0,1 s; mowa netto z `E01_czasy_realne.json`.",
  ["us_pomiar_glowy", "us_spoznienie", "us_okno_plik", "ate_michal_szybko"], s)
s = "MIMIKA i emocje (wideo)"
c("W", "Sprawdź, czy mimika zmienia się płynnie i w momencie podanym w karcie (zmierz w klatkach).",
  "Klatki co 0,1 s wokół momentu z karty; wycinek twarzy ×2; brak skoku między dwiema klatkami; ±0,3 s.", ["mi_plynnosc"], s)
c("W", "Sprawdź, czy postać słuchająca reaguje (oczy, brwi, oddech), a nie jest nieruchoma jak manekin, chyba że karta każe zastygnąć.",
  "Wycinek twarzy słuchacza co 0,5 s w oknach mowy rozmówcy.", ["mi_reakcja_sluchacza", "mi_sztywni"], s)
c("W", "Sprawdź, czy emocja nie jest przesadzona (łzy, melodramatyczne gesty), gdy karta tego zabrania.",
  "Klatki co 0,25 s; wycinek twarzy ×2; gesty rąk.", ["mi_przesada", "mi_dziwactwo"], s)
c("W", "Sprawdź spójność emocji między sąsiednimi ujęciami (ta sama emocja na cięciu, chyba że zmiana jest w akcji).",
  "Wycinek twarzy z ostatniej klatki N−1 i pierwszej N.", ["mi_plynnosc", "mi_ton_twarz"], s)
c("W", "Sprawdź, czy ciało i gesty są rozluźnione i czułe tam, gdzie karta mówi o bliskości (objęcie, dłoń na barku), a nie sztywne i na odległość.",
  "Klatki co 0,25 s w czasie gestu; dystans i kontakt.", ["mi_czule_objecie", "mi_sztywni"], s)
c("W", "Sprawdź, czy wyraz twarzy w oknie mowy pasuje do tonu nagrania i do dźwięków niewerbalnych (śmiech, westchnienie — właściwa osoba, właściwa reakcja).",
  "Odsłuch kwestii + klatki co 0,25 s okna mowy: kąciki ust, oczy, brwi.", ["mi_ton_twarz", "mi_smiech_obraz", "mi_autentycznosc"], s)
c("W", "Sprawdź, czy spojrzenie trafia w rozmówcę przez cały klip.", "Wycinek oczu ×2 co 0,5 s.", ["mi_wzrok"], s)

# --- A: audio ---
s = "Tekst i wymowa"
c("A", "Sprawdź, czy tekst każdego nagrania zgadza się słowo w słowo (z końcówkami rodzaju) ze scenariuszem, bez powtórzeń i bez narracji spoza kwestii.",
  "STT (scribe_v1) każdego pliku i ścieżki sceny; porównanie tekst w tekst; liczba wystąpień kwestii = 1.",
  ["at_powtorzenie", "at_slowo", "at_rodzaj", "at_lektor", "at_tekst_zmiana", "at_plik_wspolny"], s)
c("A", "Sprawdź, czy język nagrania jest językiem z karty, a głos pochodzi z ElevenLabs (dźwięk generatora wideo wyciszony).",
  "STT z wykrywaniem języka; ffprobe mapowania strumieni w złożeniu.", ["at_jezyk", "at_seedance_pl"], s)
c("A", "Sprawdź, czy głos należy do postaci (ID głosu z tabeli głosów) i jest czysty, bez pogłosu i „pudełka”.",
  "Nazwa/ID głosu z logu generacji vs tabela; odsłuch na słuchawkach, porównanie z innymi kwestiami postaci.",
  ["at_glos_pudlo", "at_glos_tozsamosc"], s)
c("A", "Sprawdź, czy ostatnie słowo nie jest ucięte (cisza ≥ 0,1 s na końcu pliku).", "silencedetect + odsłuch końcówki.", ["at_ucieta"], s)
s = "MIMIKA i emocje (audio względem obrazu)"
c("A", "Sprawdź, czy ton kwestii odpowiada sytuacji i relacji postaci (troska, nie euforia; skromnie wobec profesora; neutralnie w sprawach codziennych; spokojnie w sprawach rzeczowych).",
  "Odsłuch całej kwestii do końca; porównanie z opisem emocji w karcie i relacją w scenariuszu.",
  ["at_odbierz", "at_ton_neutralny", "at_ton_skromny", "at_ton_profesor"], s)
c("A", "Sprawdź, czy dźwięki niewerbalne (śmiech, westchnienie) mają natężenie i długość z karty i są tej osoby, która w obrazie reaguje.",
  "Odsłuch; długość (np. śmiech ≤ 1,5 s); poziom nie wyższy niż kwestie; zestaw z klatkami twarzy.", ["at_smiech", "mi_smiech_obraz"], s)
c("A", "Sprawdź, czy emocja nagrania zgadza się z mimiką w obrazie w tym samym oknie (miękko/ciepło → rozluźniona twarz, półuśmiech).",
  "Odsłuch + klatki co 0,25 s okna mowy.", ["mi_ton_twarz", "mi_autentycznosc"], s)
s = "Tempo"
c("A", "Sprawdź, czy żadna kwestia nie jest przyspieszona ani zwolniona (tempo 1,0; długość w miksie = długość pliku ±1 %).",
  "Skrypt miksu: filtry atempo; pomiar długości kwestii w miksie i w pliku.", ["ate_przyspieszone", "ate_michal_szybko"], s)
c("A", "Sprawdź, czy odstępy między kwestiami wynoszą ≤ 1 s, a każdy dłuższy ma uzasadnienie w karcie.",
  "silencedetect: koniec kwestii → start następnej; tabela odstępów.", ["ate_przerwy", "ate_reakcja"], s)
s = "Synchronizacja dźwięku z obrazem"
c("A", "Sprawdź, czy start każdej kwestii (i szeptu) jest dokładnie w klatce otwarcia ust (|Δ| ≤ 0,05–0,1 s), a koniec nie wychodzi poza ruch ust.",
  "Arkusz wycinków ust co 0,1 s vs start mowy w osi miksu.",
  ["us_start_otwarcie", "us_pomiar_glowy", "us_spoznienie", "us_szept", "us_zamiana"], s)
c("A", "Sprawdź, czy każdy efekt (drzwi, telefon, krzesło, kroki, pióro) startuje na zmierzonej klatce zdarzenia, a efektu nie ma bez zdarzenia w kadrze.",
  "Lista zdarzeń z klatkami; start efektu w osi (|Δ| ≤ 0,1 s).",
  ["ae_drzwi_efekt", "ae_efekt_przed_ruchem", "us_start_otwarcie", "ae_kroki"], s)
c("A", "Sprawdź, czy rodzaj efektu pasuje do przedmiotu w kadrze (drewniane krzesło po podłodze, fotel na kółkach, spokojny chód bez kroków) i nie ma kliknięć.",
  "Odsłuch; szczyty < 5 ms w widmie/oscylogramie; porównanie z kadrem.", ["ae_pstrykania", "ae_kroki"], s)
c("A", "Sprawdź, czy każde ważne zdarzenie dźwiękowe w kadrze (pojazd, drzwi, telefon) ma efekt albo zapisaną decyzję „bez”.",
  "Lista zdarzeń z kadru vs lista efektów w miksie.", ["ae_tramwaj_brak", "ae_drzwi_efekt"], s)
s = "Tła i poziomy"
c("A", "Sprawdź, czy tło brzmi jak to miejsce (biuro, nie transformator; cichy oddział; laboratorium bez ulicy) i nie ma ciągłego buczenia.",
  "volumedetect lowpass=200 vs highpass=200 (niskie ≥ 15 dB ciszej); silencedetect −65 dB (tło ma przerwy); odsłuch.",
  ["ae_transformator", "ae_buczenie", "ae_samochody"], s)
c("A", "Sprawdź, czy przewidziane tła z inwentarza audio zostały użyte albo jest zapisana decyzja.",
  "Inwentarz audio vs lista ścieżek w miksie.", ["ae_tla_nieuzyte"], s)
c("A", "Sprawdź, czy tło jest ≥ 15–20 dB poniżej kwestii, drobne efekty ≥ 20 dB poniżej mowy, a kwestie są wyrównane (rozrzut ≤ 2 LU).",
  "ebur128/volumedetect: kwestie, tło w oknach bez mowy, efekty osobno.", ["ap_tlo_glosne", "ap_pioro", "ap_wyrownanie"], s)
c("A", "Sprawdź, czy plik ma strumień audio i dźwięk w każdym ujęciu (> −60 dB).",
  "ffprobe + volumedetect w oknie każdego ujęcia.", ["ap_brak_sciezki"], s)

# --- M: montaż ---
s = "Złożenie"
c("M", "Sprawdź, czy złożenie zawiera sceny w kolejności z tabeli NUMERACJA_SCEN (bloki P jako sceny) i tylko zaakceptowane wersje klipów i dźwięków.",
  "Lista wejść skryptu montażu vs tabela numeracji i lista zaakceptowanych `_vN`.",
  ["mo_kolejnosc", "mo_wersje", "pr_scena_pominieta"], s)
c("M", "Sprawdź, czy po złożeniu przesunięcie audio względem obrazu jest takie samo jak w plikach scen (0,000 s) — co 5 s i na początku każdej sceny.",
  "Porównanie złożenia z plikami scen; odsłuch początku każdej sceny i pierwszej kwestii.", ["mo_rozjazd", "mo_k06_przyciecie"], s)
c("M", "Sprawdź, czy poprawka zmieniła tylko poprawiany element, a reszta jest bitowo/strumieniowo taka sama jak w poprzedniej wersji.",
  "Sumy kontrolne lub porównanie strumieni niezmienianych klipów i audio.", ["mo_zaakceptowane"], s)
c("M", "Sprawdź, czy długość sceny (ffprobe) zgadza się z poleceniem właściciela, a przy niejasnej liczbie wysłano wcześniej zdanie potwierdzenia.",
  "ffprobe; cytat polecenia i potwierdzenia w raporcie.", ["mo_scena0_dlugosc", "pr_odczyt"], s)
s = "Napisy w filmie"
c("M", "Sprawdź, czy plansze tytułowe i napisy czasu są w miejscu z polecenia (ZERO na początku, ADAM na końcu; „T−N” na początku sceny; retrospekcje „CITY. N YEARS AGO” po angielsku) i mają poprawny tekst znak po znaku.",
  "Klatki 0–5 s każdej sceny i ostatnie 6 s filmu; tekst czytany znak po znaku (minus U+2212).",
  ["mo_tytuly", "mo_napis_t", "mo_napis_retro", "ek_tytul_generator"], s)
s = "Plik i raport dla właściciela"
c("M", "Sprawdź, czy nazwy plików układają się alfabetycznie w kolejności filmu, wg wzoru `E01_SCENANN_ADAM_<Tytuł>.mp4`, z nową numeracją, a w raporcie każde ujęcie ma folder lub nową nr sceny z dawną w nawiasie.",
  "`ls` posortowany; przegląd odwołań w raporcie.", ["na_nazwy", "na_numeracja"], s)
c("M", "Sprawdź, czy plansze i zestawienia pokazują tylko najnowsze wersje, a podpisy są duże, białe na czarnym pasku, ze statusem słowem.",
  "Plansza w pomniejszeniu do 50 %; nazwy plików z najwyższym `_vN`.", ["na_kolor", "na_najnowsze", "pr_rekomendacja"], s)
c("M", "Sprawdź, czy każdy plik jest w repozytorium (commit + push) i ma ≤ 90 MB.", "`git status` czysty; `kontrola_rozmiaru.sh`.", ["mo_90mb_git"], s)
c("M", "Sprawdź, czy wynik przeszedł niezależną kontrolę Evaluatora z dowodami przed wysłaniem, a FAIL nie trafił do właściciela.",
  "Raport Evaluatora z wycinkami; brak pozycji FAIL.", ["pr_nie_sprawdzil", "pr_probkowanie"], s)
s = "Proces i komunikacja"
c("M", "Sprawdź, czy każda uwaga właściciela od ostatniej wysyłki ma pozycję na liście zmian, a każda decyzja ECHO dla sceny jest wdrożona w pliku albo oznaczona jako otwarta.",
  "Lista uwag z czatu obok listy zmian; decyzje ECHO vs zawartość pliku (STT, klatki).",
  ["pr_uwagi_pominiete", "pr_decyzja_niewdrozona", "rk_rekawiczki"], s)
c("M", "Sprawdź, czy przed każdym płatnym wywołaniem jest zatwierdzona plansza/klatka, zdanie „co zmieniam” i zgoda właściciela z nazwą ujęcia i kwotą, a ujęcia generowane są po jednym.",
  "Cytat zgody w raporcie; link do zaakceptowanej klatki; log kosztów.",
  ["pr_zgoda_koszt", "pr_blokada", "pr_plansze_przed", "pr_odczyt", "pr_po_jednym"], s)
c("M", "Sprawdź, czy raport podaje koszt każdego wywołania, sumę i źródło liczby.", "Raport vs log kosztów.", ["pr_koszty"], s)
c("M", "Sprawdź, czy wiadomość do właściciela jest po polsku, na „ty”, z pytaniami A/B/C, instrukcje mają jeden krok z pełną ścieżką, a nazwy narzędzi i projektów są cytowane dosłownie.",
  "Przegląd wiadomości przed wysłaniem.", ["pr_forma", "pr_instrukcje", "pr_narzedzie", "pr_rekomendacja"], s)
c("M", "Sprawdź, czy dokumentacja (scenopis wg filmu, karty, REGENERACJA) odpowiada temu, co jest w filmie, a nowe błędy są dopisane do rejestru.",
  "Scenopis vs złożona scena (czasy, ujęcia, akcje); nowe uwagi → pozycje B-nnn.", ["pr_dokumentacja", "pr_rejestr"], s)
c("M", "Sprawdź, czy wynik skryptów pomocniczych (dopasowanie kwestii do ujęć) przypisuje każdą kwestię do dokładnie jednego ujęcia.",
  "Lista kwestii sceny vs wynik skryptu.", ["pr_skrypt_dopasowania"], s)

# ---------- numeracja i weryfikacja ----------
keys = [e[0] for e in R]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
order = sorted(R, key=lambda e: KATEGORIE.index(e[1]))
BID = {e[0]: "B-%03d" % (i + 1) for i, e in enumerate(order)}
cov = collections.defaultdict(list)
for lst, (tyt, items) in CH.items():
    for i, it in enumerate(items):
        it[0] = "%s-%02d" % (lst, i + 1)
        for k in it[4]:
            assert k in BID, ("nieznany klucz", k)
            cov[k].append(it[0])
missing = [k for k in keys if not cov[k]]
assert not missing, missing

def esc(t): return t.replace("|", "\\|")

# ---------- REJESTR ----------
cnt = collections.Counter(e[1] for e in R)
TOP = [
 ("Geometria drzwi (liczba, zawias, klamka, kierunek, przesuwne/podwójne, samozamykanie)",
  ["ge_klamka_wyjscie","ge_klamka_wejscie","ge_klamki_korytarz","ge_klamka_galka","ge_drzwi_podwojne","ge_drzwi_kierunek","ge_drugie_drzwi","ge_drzwi_perspektywa","wr_drzwi_przesuwne","wr_drzwi_same","wr_reka_drzwi","wr_chwyt_klamki","wr_drzwi_bez_otwarcia"],
  "najczęstszy i najdroższy: ok. 20 prób wideo i klatek w sc. 4 i 5"),
 ("Usta nie zgadzają się z mową (zamiana osób, spóźnienie, pomiar głowy zamiast ust)",
  ["us_zamiana","us_pomiar_glowy","us_spoznienie","us_okno_plik","us_start_otwarcie","us_szept"], "w każdej scenie z dialogiem"),
 ("Układ pomieszczenia niespójny między ujęciami (meble, okno, łóżka, skala)",
  ["ge_gabinet_uklad","ge_fotel_tlo","ge_biurko_okno","ge_pokoj_skala","ge_dwa_lozka","ge_krzeslo_odleglosc"], "kilkanaście wersji obrazów sc. 4–5"),
 ("Cięcie „urwana klatka” i słowny opis kamery bez skutku", ["wk_urwana_klatka","wk_slowa_kamera"], "8 wersji K07"),
 ("Rekwizyty i meble znikają/pojawiają się/zmieniają rękę", ["rk_krzeslo_znika","rk_podlokietniki","rk_mapa_reka","rk_mapa_pojawia","rk_plecak_marta","rk_naklejki_tablica","rk_znikaja_ogolnie"], "w każdej scenie"),
 ("Element z referencji wygrywa z promptem (murek, tory, inne budynki)", ["ge_ref_element","ge_inne_budynki","wr_tramwaj_szyny","wr_tramwaj_skreca"], "kilka wersji K01/K08"),
 ("Przenikanie przez meble i ściany", ["wr_przez_meble","wr_ze_sciany","wr_siadanie"], "S2-L v1–v3, UJ5-02, UJ3-19"),
 ("Ton/emocja kwestii i mimika niezgodne z sytuacją (sztywno, euforia, przesada)", ["at_odbierz","at_smiech","at_ton_neutralny","at_ton_skromny","at_ton_profesor","mi_sztywni","mi_czule_objecie"], "nowe nagrania i klipy w sc. 2, 4, 5"),
 ("Tło audio z buczeniem / za głośne / niepasujące", ["ae_buczenie","ae_transformator","ae_samochody","ap_tlo_glosne"], "sc. 1, 2, 3"),
 ("Poprawka wysłana bez sprawdzenia / pominięte uwagi właściciela", ["pr_nie_sprawdzil","pr_probkowanie","pr_uwagi_pominiete","pr_decyzja_niewdrozona"], "źródło frustracji; powielało koszty wszystkich powyższych"),
]

L = []
A = L.append
A("# Rejestr błędów E01 — wszystkie błędy obrazu, wideo, audio, montażu i procesu")
A("")
A("Stan: 2026-12-07. Źródła: wszystkie wiadomości właściciela z sesji produkcji E01 (bezpośrednie i kolejkowane, ok. 570), odpowiedzi ABC, `autobot/DECYZJE.md` (ECHO), `docs/produkcja/wideo/INSTRUKCJA_unikanie_bledow_generowania_wideo.md` (§0–§19), pliki `REGENERACJA_sceny_*.md`, karty ujęć (`KARTY_UJEC_*`).")
A("")
A("**Numeracja scen:** nowa (kolejność w filmie) z dawną w nawiasie kwadratowym, wg `NUMERACJA_SCEN_E01.md`. Uwaga: prefiks `UJ3-` występuje w sc. 1 (`media/scena3`, Oslo) i w sc. 5 (`media/blokP1`, gabinet Dąbrowskiego) — zawsze podawaj folder.")
A("")
A("**Jak używać:** Operator i Evaluator czytają rejestr przed każdą serią. Kontrola odbywa się według `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` — każda pozycja rejestru ma tam co najmniej jeden punkt (tabela pokrycia na końcu checklist). Nowy błąd = nowy wiersz B-nnn + punkt checklisty.")
A("")
A("**Oznaczenia źródeł:** cytat właściciela w „…” z datą; ECHO-nnn = decyzja w `autobot/DECYZJE.md`; §n = sekcja instrukcji unikania błędów; [O] = obserwacja własna orkiestratora (bez uwagi właściciela). **Etap**: klatka / wideo / audio / montaż / raport — etap, na którym błąd MUSI zostać złapany.")
A("")
for kat in KATEGORIE:
    ents = [e for e in order if e[1] == kat]
    A("## %s (%d)" % (kat, len(ents)))
    A("")
    A("| Nr | Gdzie | Co się stało | Cytat właściciela / źródło | Przyczyna | Zasada zapobiegania | JAK SPRAWDZIĆ | Etap | Status | Punkty checklist |")
    A("|---|---|---|---|---|---|---|---|---|---|")
    for e in ents:
        A("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (BID[e[0]], esc(e[2]), esc(e[3]), esc(e[4]), esc(e[5]), esc(e[6]), esc(e[7]), e[8], esc(e[9]), ", ".join(cov[e[0]])))
    A("")
A("## Podsumowanie")
A("")
A("### Liczba pozycji wg kategorii")
A("")
A("| Kategoria | Liczba |")
A("|---|---|")
for kat in KATEGORIE:
    A("| %s | %d |" % (kat, cnt[kat]))
A("| **Razem** | **%d** |" % len(R))
A("")
A("### Top 10 najczęstszych lub najdroższych typów błędów")
A("")
A("| # | Typ błędu | Pozycje rejestru | Dlaczego w top 10 |")
A("|---|---|---|---|")
for i, (t, ks, why) in enumerate(TOP, 1):
    A("| %d | %s | %s | %s |" % (i, t, ", ".join(sorted(BID[k] for k in ks)), why))
A("")
A("Wniosek ogólny: większość kosztów brała się z tego, że (1) geometria miejsca nie była spisana przed generowaniem, (2) kontrola była na miniaturach lub fragmencie klipu, (3) poprawka nie była sprawdzana przed wysłaniem. Dlatego checklisty zaczynają się od mapy miejsca i wymagają kontroli całego klipu z krokiem 0,1–0,25 s.")
A("")
L.append("\n## Obowiązkowa kontrola ciągłości po scenach 7–10\n\nIntegralna część rejestru obejmuje przypadki R01–R16. Zachowaj ich odrębne identyfikatory przy raportowaniu. Zobacz [przykłady, procedurę i narzędzie pomiarowe](wideo/REGRESJE_SC07_SC10.md).\n")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../docs/produkcja/REJESTR_BLEDOW_E01.md"), "w").write("\n".join(L))

# ---------- CHECKLISTY ----------
L = []
A = L.append
A("# Checklisty kontroli E01 — klatki, wideo, audio, montaż")
A("")
A("Stan: 2026-12-07. Podstawa: `docs/produkcja/REJESTR_BLEDOW_E01.md` (pozycje B-nnn). Lektura obowiązkowa dla Operatora i Evaluatora.")
A("")
A("**Zasady:**")
A("")
A("- Każdy punkt ma wynik **OK** albo **FAIL** — nie ma „prawie”. Jeden FAIL = wynik nie idzie do właściciela.")
A("- Pytania są ogólne: obowiązują w każdej scenie, nie tylko tam, gdzie błąd wystąpił (np. „krzesło za daleko” → „Sprawdź, czy mebel stoi w odległości do siadania”).")
A("- Kontrola zawsze w pełnej rozdzielczości, cały klip od 0 s do końca; powiększenia „×2/×3” = wycinek fragmentu powiększony 2–3 razy.")
A("- Evaluator dołącza dowody (wycinki, liczby z pomiarów) do każdego FAIL i do punktów geografii.")
A("- Sekcja GEOGRAFIA MIEJSCA jest obowiązkowa przy klatkach ORAZ przy wideo każdego ujęcia, w którym widać pomieszczenie.")
A("")
for lst, (tyt, items) in CH.items():
    A("## %s" % tyt)
    A("")
    if lst == "G":
        A("Przed pierwszą klatką sceny wypełnij **mapę miejsca** (plan z góry) z polami: liczba i położenie drzwi na każdej ścianie; strona zawiasów i klamki z każdej strony; typ klamki; drzwi otwarte/zamknięte w każdym ujęciu; kierunek otwierania; szerokość (ok. 90 cm, jedno skrzydło); okna — ściana i strona; rozstawienie mebli z odległościami; skąd postacie wchodzą i dokąd wychodzą; pozycje kamer i oś akcji (kto z lewej, kto z prawej). Każda klatka i każdy klip są sprawdzane względem tej mapy.")
        A("")
    sub = None
    A("| ID | Sprawdź | Jak sprawdzić | Rejestr | OK/FAIL |")
    A("|---|---|---|---|---|")
    for it in items:
        if it[1] and it[1] != sub:
            sub = it[1]
            A("| | **%s** | | | |" % sub)
        A("| %s | %s | %s | %s | ☐ OK ☐ FAIL |" % (it[0], esc(it[2]), esc(it[3]), ", ".join(sorted(BID[k] for k in set(it[4])))))
    A("")
A("## Tabela pokrycia: pozycja rejestru → punkty checklist")
A("")
A("Każda pozycja rejestru ma co najmniej jeden punkt kontrolny (sprawdzone skryptem: %d/%d pozycji pokrytych)." % (len([k for k in keys if cov[k]]), len(keys)))
A("")
A("| Rejestr | Kategoria | Punkty checklist |")
A("|---|---|---|")
for e in order:
    A("| %s | %s | %s |" % (BID[e[0]], e[1], ", ".join(cov[e[0]])))
A("")
L.append("\n## Obowiązkowa kontrola ciągłości po scenach 7–10\n\n- [ ] Przed nagraniem opisz oczekiwane stany i wyjątki. Po montażu rozlicz każdy test R01–R16 na rzeczywistym eksporcie. Dołącz pomiar stałych punktów, sprawdzenie prostych linii, zgodności dialogu i gestów, pauz oraz ostatnich sylab. Brak dowodu oznacza WAIT. Zobacz [przykłady, procedurę i narzędzie pomiarowe](wideo/REGRESJE_SC07_SC10.md).\n")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../docs/produkcja/CHECKLISTY_KONTROLI_E01.md"), "w").write("\n".join(L))

print("pozycji", len(R))
for k in KATEGORIE: print(cnt[k], k)
print({l: len(v[1]) for l, v in CH.items()})
for i, (t, ks, w) in enumerate(TOP, 1): print(i, t)
