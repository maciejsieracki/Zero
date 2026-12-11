"""Bramka platnej generacji wideo sc. 7-8 (temat WIDEO-SHA-KLATEK; warunek FC d044ab4, ECHO-245).

Klip przechodzi do zadania platnego tylko, gdy:
  (1) kazda klatka wejsciowa (START, a w trybie klatek tez KONIEC) ma odbior: wpis w ODBIORY, ktorego rola == rola
      z nazwy pliku (`_start`/`_koniec`, bez wielkosci liter; brak roli w nazwie = ODMOWA; DT-BRAMKA-ROLA), a w chwili
      uruchomienia (a) STATUS sek. A ma wiersz z ID w PIERWSZEJ komorce (albo status_wpis); rola podana tam jawnie
      ("ID START") musi byc ta sama, (b) plik zrodla odbioru (EVAL/FC) zawiera zapisany SHA-256 (fragment jak w zrodle);
  (2) SHA-256 pliku klatki zgadza sie z SHA zapisanym w odbiorze (pelny albo poczatek…koniec, poczatek >= 8 znakow hex);
  (3) ujecie nie jest zablokowane w karcie: blokady czytane z sekcji A0.2 pliku karty (punkty z „nie generować UJ…”),
      z numerem wiersza; blokada dotyczy tez trybu --audio-echo218.
  (4) ROZSZERZENIE SC7 (ECHO-318 pkt 4): 29 klatek sc. 7 spoza STATUS sek. A ma odbior z SC7_ZAMKNIECIE.md (wiersz
      klatka|plik|werdykt: A/PWN/PASS, nazwa pliku zgodna, rola S/K zgodna) + pelny SHA-256 przypiety w ODBIORY, rowny SHA
      pliku i wystepujacy w zrodle (meta/EVAL/RAPORT). Klatka spoza ODBIORY albo z innym SHA = ODMOWA (zadne pole spec
      tego nie zmienia). Opis: media/E01_sc7/BRAMKA_SC7_ROZSZERZENIE.md.
  (5) ROZSZERZENIE SC8 (temat SC8-WIDEO-PRZYG): 17 klatek sc. 8 (UJ9) spoza STATUS sek. A ma odbior z SC8_ZAMKNIECIE.md (wiersz
      klatka|plik|werdykt: PASS/PWN/CLEAR, pierwszy token komorki pliku == nazwa pliku bez rozszerzenia, rola START/KONIEC
      zgodna) + pelny SHA-256 przypiety w ODBIORY (rowny SHA pliku i wystepujacy w zrodle). UJ9-15 i UJ9-17 maja odbior
      ze STATUS sek. A (bez zmian). Opis: media/E01_sc8/BRAMKA_SC8_ROZSZERZENIE.md.
Modul tylko czyta pliki; nie wykonuje zadan sieciowych.
"""
import hashlib, os, re

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
STATUS = 'media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md'
W = 'media/grafika_wyniki/E01_sc7_sc8/'
A = 'media/grafika_api/'

SC7_ZAMKNIECIE = 'media/grafika_seedream/E01_sc7_sc8/SC7_ZAMKNIECIE.md'
SC8_ZAMKNIECIE = 'media/grafika_seedream/E01_sc7_sc8/SC8_ZAMKNIECIE.md'
PRZ = 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/'


def _zam(kod, plik, sha256, zrodlo):
    """Wpis odbioru z SC7_ZAMKNIECIE (kod np. '05-06S', '07K'); sha = sha256 = pelny SHA-256 przypiety."""
    return dict(plik=plik, sha=sha256, sha256=sha256, zrodlo=zrodlo, zamkniecie=kod,
                opis=f'SC7_ZAMKNIECIE (ECHO-301) wiersz {kod}; SHA w {os.path.basename(zrodlo)}')



def _zam8(kod, plik, sha256, zrodlo):
    """Wpis odbioru z SC8_ZAMKNIECIE (kod np. '03 KONIEC', '11/12 START'); sha = sha256 = pelny SHA-256 przypiety."""
    return dict(plik=plik, sha=sha256, sha256=sha256, zrodlo=zrodlo, zamkniecie=kod, dok='sc8',
                opis=f'SC8_ZAMKNIECIE (ECHO-303) wiersz {kod}; SHA w {os.path.basename(zrodlo)}')


# Blokady twarde (kod, nie karta): zdjecie wymaga zmiany kodu i zgody. UJ8-09: decyzja Q25 wlasciciela (otwarta).
BLOKADY_TWARDE = {'UJ8-09': 'decyzja Q25 wlasciciela otwarta (blokada w kodzie bramki, niezalezna od karty)'}

# Jedyna lista odbiorow (sciezki wzgledem repo). sha = fragment DOKLADNIE jak w pliku zrodla odbioru.
ODBIORY = {
 ('UJ8-22', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png', sha='a6eba878…1470',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_d.md', sha256='a6eba8784608a11927c6b3fe687ce2c0d9949d76c824f33e1bdd533c2e1d1470',
                          opis='STATUS sek. A (eksporty HD ab355d7); FC zalegle_1434: CLEAR; SHA w EVAL_d w. 16'),
 ('UJ8-25', 'start'): dict(plik=W + 'poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png', sha='18ef01cd…',
                          zrodlo=A + '2026-12-10_weryfikacja_D2_eksporty/EVAL_a.md', sha256='18ef01cd62324d4ea55da805c46d82853e8fc37f721f636f0f463345073e3149',
                          opis='STATUS sek. A (UJ8-25 START v2); FC D2_eksporty: CLEAR; SHA w EVAL_a w. 9 (tylko poczatek)'),
 ('UJ8-26', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png', sha='a4c39a0c…630b',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_d.md', sha256='a4c39a0cf887a460a7c6fb3fc982da6c0ae79ca403c76978742df039c61e630b',
                          opis='STATUS sek. A (eksporty HD ab355d7); FC zalegle_1434: CLEAR; SHA w EVAL_d w. 16'),
 ('UJ8-30', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png', sha='4e9895fa…f920',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_d.md', sha256='4e9895fa1f5640b0e389d6846a1ab6e4a135434c10d05947bd92442d3995f920',
                          opis='STATUS sek. A (eksporty HD ab355d7); FC zalegle_1434: CLEAR; SHA w EVAL_d w. 16'),
 ('UJ9-15', 'start'): dict(plik=W + 'poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png', sha='67fca974…87486e',
                          zrodlo=A + '2026-12-10_weryfikacja_zalegle_1434/EVAL_c.md', sha256='67fca97492100d0f007ec154de94ab245082c48727a550bd2021957db087486e',
                          opis='STATUS sek. A (UJ9-15 START v2); FC GRAF-API-012: CLEAR; SHA w EVAL_c w. 11'),
 ('UJ8-10', 'start'): dict(plik=W + 'eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png',
                          sha='eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474',
                          sha256='eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474',
                          zrodlo=A + '2026-12-10_weryfikacja_UJ8-10_eksport/FC_r3.md',
                          status_wpis='Eksport UJ8-10 v2: **CLEAR (FC GRAF-API-014 r3)**',
                          opis='STATUS sek. A w. 25 (wiersz eksportow HD, komorka 3: CLEAR FC GRAF-API-014 r3); '
                               'FC_r3 w. 5 CLEAR, SHA w FC_r3 w. 9; bilans 78b97fe (STATUS w. 372)'),
 ('UJ8-20', 'start'): dict(plik=W + 'poprawki_paczka_02/UJ8-20_START_R3/E01_SC07_UJ8-20_start_v3.png', sha='7d3b8421760fc8d9f55ac47fd94fe9f62cbc59d77ff794311f14add132904af8',
                          zrodlo=A + '2026-12-10_odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md', sha256='7d3b8421760fc8d9f55ac47fd94fe9f62cbc59d77ff794311f14add132904af8',
                          opis='STATUS sek. A (UJ8-20 START v3, DT-STATUS-A-WPIS); FC a9c44f8 ODBIOR-GRAFIK-5 r1: PRZYJETA; SHA w FC'),
 ('UJ9-17', 'start'): dict(plik=W + 'poprawki_paczka_02/UJ9-17_START_R4/E01_SC08_UJ9-17_start_v4.png', sha='7858145ebbfb00d3d255741698fcc186aff0c7a01c6a72b73475d4342ba4ada0',
                          zrodlo=A + '2026-12-10_odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md', sha256='7858145ebbfb00d3d255741698fcc186aff0c7a01c6a72b73475d4342ba4ada0',
                          opis='STATUS sek. A (UJ9-17 START R4, DT-STATUS-A-WPIS); FC a9c44f8 ODBIOR-GRAFIK-5 r1: PRZYJETA; SHA w FC'),
}
# ECHO-318 pkt 4: pozostale 29 klatek sc. 7 (35 w SC7_ZAMKNIECIE = 6 powyzej + 29 ponizej); odbior z SC7_ZAMKNIECIE.md.
ODBIORY.update({
 ('UJ8-01', 'start'): _zam('01S', PRZ + 'UJ8-01_START_5.5_r3_lokalny.png', 'fe73d2a4409c5471b37aeddc0f502272c7ec6a4401cf06d98439607ac7919a72', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-01_START_5.5_r3_lokalny.meta.json'),
 ('UJ8-02', 'start'): _zam('02S', PRZ + 'UJ8-02_START_5.5_r3.png', '141fbb6731153e7955fa48df8a633f18c492e6dd8373bb4410261fcf6a895c4c', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ8-03', 'start'): _zam('03S', PRZ + 'UJ8-03_START_5.5_r2_lokalny.png', '96e4857e0f9442a30fc8d44087d3e457fb469b087548da21569df0c9c5035ecf', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-03_START_5.5_r2_lokalny.meta.json'),
 ('UJ8-04', 'start'): _zam('04S', PRZ + 'UJ8-04_START_5.5_r3_lokalny.png', '424bbae463b8e8e00f09fb639f30196d505480aaed612a1a2b020d3c3f861497', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-04_START_5.5_r3_lokalny.meta.json'),
 ('UJ8-05/06', 'start'): _zam('05-06S', PRZ + 'UJ8-05-06_START_5.5_r3.png', '5e5fcffd3595475e8e69f0d182fcf05408cc47cc640a70ff203105f2608fac83', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ8-07', 'start'): _zam('07S', PRZ + 'UJ8-07_START_5.5_r2_lokalny_v2.png', '56e67e418ef372b1dc073f36e995ac0f97cadbf4ee4d49953abea9c4fed0f222', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-07_START_5.5_r2_lokalny_v2.meta.json'),
 ('UJ8-07', 'koniec'): _zam('07K', PRZ + 'UJ8-07_KONIEC_5.5_r2_lokalny.png', '92ac0b297f08bc7d44246b0e034b5c63aa086561465f9a50c97817ead9bf71c2', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-07_KONIEC_5.5_r2_lokalny.meta.json'),
 ('UJ8-08', 'start'): _zam('08S', PRZ + 'UJ8-08_START_5.5_r3.png', '6b774eb84b7af1684e36bc308d99992c900c51fef46ac1dabab9aa5d3796f314', 'media/grafika_seedream/E01_sc7_sc8/RAPORT_FALA_paczkaB_r3.md'),
 ('UJ8-09', 'start'): _zam('09S', PRZ + 'UJ8-09_START_5.5_r3_lokalny.png', '4d8a3ab20537ba2b1a89ca86161816fbd39c076d9ec532fcdbb6252d2a2bd9e3', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-09_START_5.5_r3_lokalny.meta.json'),
 ('UJ8-11', 'start'): _zam('11S', PRZ + 'UJ8-11_START_5.5_r2.png', '02f45606f77815dd8736a8f1e2097b87955e3efddd77545c89be23d2f183145e', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ8-12', 'start'): _zam('12S', PRZ + 'UJ8-12_START_v6_lokalny.png', 'd7a588327c4a123bed294feb5e4eb7d379ba6e98dff6a0578f3b20489db03df5', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-12_START_v6_lokalny.meta.json'),
 ('UJ8-13', 'start'): _zam('13S', PRZ + 'UJ8-13_START_5.5_r2_lokalny.png', 'a4c9b81b6fc6a5f6855e66e54a9c6997ae97fd00e423f89c0fa20f7dcd4848ac', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-13_START_5.5_r2_lokalny.meta.json'),
 ('UJ8-14', 'start'): _zam('14S', W + 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-14_start.png', '515c31f21a0fb222a86f60be69380c1bcc404f936ab0e46ff49edb769c2d5e89', 'media/grafika_seedream/E01_sc7_sc8/E01_SC07_UJ8-14_start_odbior_stan.meta.json'),
 ('UJ8-15', 'start'): _zam('15S', PRZ + 'UJ8-15_START_5.5_r1.png', '061fc663ba45c6d8040bc92c948c81298ff9795dced67662fcf70d5aa807f4fe', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ8-15', 'koniec'): _zam('15K', PRZ + 'UJ8-15_KONIEC_5.5_r1.png', '2a42d1cff86c87a5c9694c569f59f5ded07a98fef53bf12038fa50fff818c6b6', 'media/grafika_seedream/E01_sc7_sc8/RAPORT_FALA_paczkaB_r3.md'),
 ('UJ8-16', 'start'): _zam('16S', PRZ + 'UJ8-16_START_5.5_r2.png', '0e4d469bd7d9314301d1bb88e433cbb9a542022709f6d4a9db24ee83d7a50c01', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ8-17', 'start'): _zam('17S', PRZ + 'UJ8-17_START_5.5_r3_lokalny.png', '8420bc912980722aaa5bc136d31d9ddc7c1224e1fafe8a455a08b1baec0b8ee1', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-17_START_5.5_r3_lokalny.meta.json'),
 ('UJ8-17', 'koniec'): _zam('17K', PRZ + 'UJ8-17_KONIEC_5.5_r2_lokalny.png', 'dc0584aebcaaa00a92a86abc2defcc3216eb3cff94f0cbe6b145aaeb3742f3fe', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-17_KONIEC_5.5_r2_lokalny.meta.json'),
 ('UJ8-18', 'start'): _zam('18S', PRZ + 'UJ8-18_START_5.5_r3_lokalny_v2.png', '6a15495bca6bf23d7014157d5027e29f25c917cf7db9620d6d59d02c81f24a1b', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-18_START_5.5_r3_lokalny_v2.meta.json'),
 ('UJ8-19', 'start'): _zam('19S', PRZ + 'UJ8-19_START_5.5_r2_lokalny.png', 'eddd281abe5ce8c2f90d1c0aa486e06428abf5c978d8254e207a0db7a574123a', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-19_START_5.5_r2_lokalny.meta.json'),
 ('UJ8-21', 'start'): _zam('21S', PRZ + 'UJ8-21_START_5.5_r3_lokalny.png', '1a5497ef021a31395430c3a33074892db872ce4064fe30afc00e8be946000313', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-21_START_5.5_r3_lokalny.meta.json'),
 ('UJ8-23', 'start'): _zam('23S', PRZ + 'UJ8-23_START_5.5_r2.png', '999dd780d470ce27e553b3d68b98b61bdb3a78c3d18f665c39a9f9f85201fe4b', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ8-23', 'koniec'): _zam('23K', PRZ + 'UJ8-23_KONIEC_5.5_r2_lokalny.png', '38085e5f6f04ba81359a3ba70bb2093ff1cc6147faed5389ccb2bdba7e37204d', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-23_KONIEC_5.5_r2_lokalny.meta.json'),
 ('UJ8-24', 'start'): _zam('24S', PRZ + 'UJ8-24_START_5.5_r1.png', 'b77a0bc3b1a5f472808fabc5bdf863d3594a2a55c1f1c8807aaf4aa9cff20683', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ8-24', 'koniec'): _zam('24K', PRZ + 'UJ8-24_KONIEC_5.5_r1.png', 'a81cfc0483d6b0282b270672a3f8cf010194de1ed7305c5052cbdf99c246872e', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ8-27', 'start'): _zam('27S', PRZ + 'UJ8-27_START_5.5_r1_lokalny.png', 'a2903a63e45876eedd1b2628305578d8783f7fe5b4849ae1f701c2aeeb241456', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-27_START_5.5_r1_lokalny.meta.json'),
 ('UJ8-27', 'koniec'): _zam('27K', PRZ + 'UJ8-27_KONIEC_5.5_r2.png', '2e574f0d782c9598de2d5f4fd7bb97c314e6d508468e32b20db5cb77e5d09f50', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ8-28', 'start'): _zam('28S', PRZ + 'UJ8-28_START_5.5_r6_lokalny_v4.png', '93b3e255411803fb17477e44b705786f30b597c89a4ae075de4c6f7869737595', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-28_START_5.5_r6_lokalny_v4.meta.json'),
 ('UJ8-29', 'start'): _zam('29S', PRZ + 'UJ8-29_START_5.5_r1.png', 'ad421a525dae4f123c96dc8a40785cb4170286466ceb4808965630e61c0da187', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
})

# SC8-WIDEO-PRZYG: 17 klatek sc. 8 (UJ9) z SC8_ZAMKNIECIE.md (UJ9-15 i UJ9-17 sa wyzej, ze STATUS sek. A).
ODBIORY.update({
 ('UJ9-01', 'start'): _zam8('01 START', PRZ + 'UJ9-01_START_5.5_r3.png', '244930a9ad85802a2a026624ab511efde1374c94957fa9897344fcdfbb6e9f79', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-01_START_5.5_r3.meta.json'),
 ('UJ9-02', 'start'): _zam8('02 START', PRZ + 'UJ9-02_START_5.5_r3.png', 'a186fe75b48808a9c320ee89f5320f38ee31798d9c6f59126e20d1036e3f776a', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-02_START_5.5_r3.meta.json'),
 ('UJ9-03', 'start'): _zam8('03 START', PRZ + 'UJ9-03_START_5.5_r1_lokalny.png', '35421234ad834867eea1382a27b2fa7c287c829a5abd464ea6584c1adf8e5214', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-03_START_5.5_r1_lokalny.meta.json'),
 ('UJ9-03', 'koniec'): _zam8('03 KONIEC', PRZ + 'UJ9-03_KONIEC_5.5_r2.png', '1793247ecba3151d9b65ff37ec86b285cd6b9431530f1e4513a8041a8124ccfe', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ9-04', 'start'): _zam8('04 START', PRZ + 'UJ9-04_START_5.5_r2.png', '39d2824ff713543cc2e70a9ae48c95da3c1c76c9682596528b3b4b48660f8e53', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ9-05', 'start'): _zam8('05 START', PRZ + 'UJ9-05_START_5.5_r1.png', '3a86b0408b30807d4f5ec82a7b4c28692f3c43df3fd3a36362f2744af59e8bdf', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ9-06', 'start'): _zam8('06 START', PRZ + 'UJ9-06_START_5.5_r3.png', '6985a846e180f5198bdda8b25cab0002d607c28e1fa9c53c7c2c5e450e12a8f9', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-06_START_5.5_r3.meta.json'),
 ('UJ9-07', 'start'): _zam8('07 START', PRZ + 'UJ9-07_START_5.5_r2_lokalny.png', '724c47d2a967f1711683ff32b6658974fcac098f99edd278cbc3b4b23dfc993d', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-07_START_5.5_r2_lokalny.meta.json'),
 ('UJ9-08', 'start'): _zam8('08 START', PRZ + 'UJ9-08_START_5.5_r3_lokalny_v2.png', '75c938ce75d262bbedc8b8d5c805dcc645858a49d0ec854d78540c3b679c91fa', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-08_START_5.5_r3_lokalny_v2.meta.json'),
 ('UJ9-08', 'koniec'): _zam8('08 KONIEC', PRZ + 'UJ9-08_KONIEC_5.5_r2.png', 'a5fd1d2a7bb70ed1fa16775e855efcfdd4590550bf03d5439c4d1318213d5d88', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-08_KONIEC_5.5_r2.meta.json'),
 ('UJ9-09', 'start'): _zam8('09 START', PRZ + 'UJ9-09_START_5.5_r1_lokalny_v3.png', '00cd5b919e39d61062f3e99430371970f31e2dd03e9d4c09cf9954dc4210a160', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-09_START_5.5_r1_lokalny_v3.meta.json'),
 ('UJ9-10', 'start'): _zam8('10 START', PRZ + 'UJ9-10_START_5.5_r1.png', '316530570a98e744fc7b62904ef156843c3b5a2e396282cbdcb346637bf492f4', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ9-11/12', 'start'): _zam8('11/12 START', PRZ + 'UJ9-11-12_START_5.5_r1.png', 'c5ccc1acbec57d7ef41fc095cf2e49b30e6d51fd5d0c7303c6d07c3336b064e4', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-11-12_START_5.5_r1.meta.json'),
 ('UJ9-13', 'start'): _zam8('13 START', PRZ + 'UJ9-13_START_5.5_r2.png', 'e230374e2de04db2a1e1b195ad895ece9ab9066065289bb092d1e1e8d03a60f6', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
 ('UJ9-14', 'start'): _zam8('14 START', PRZ + 'UJ9-14_START_5.5_r1_lokalny.png', '8346eb207cfdb3456005c54d1f7619fd44dfddec2f65121990f3de752f476370', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-14_START_5.5_r1_lokalny.meta.json'),
 ('UJ9-14', 'koniec'): _zam8('14 KONIEC', PRZ + 'UJ9-14_KONIEC_5.5_r2_lokalny.png', '799a0f9be623b19460990df403d2003f26e87d016a185d154fc905abab3cc8b3', 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-14_KONIEC_5.5_r2_lokalny.meta.json'),
 ('UJ9-16', 'start'): _zam8('16 START', PRZ + 'UJ9-16_START_5.5_r2.png', 'c28690cc3abd57f3be2c8e80f2a5434cf26dccd87abc9d888b2d4e5ea11c2748', 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'),
})

# sha256 = pelny SHA-256 policzony z pliku na dysku (BRAMKA-ODBIORY-SYNC r1); bramka wymaga rownosci z plikiem.
# status_wpis (opcjonalnie): gdy ID nie stoi w PIERWSZEJ komorce wiersza STATUS sek. A, wymagany jest wiersz sek. A
# zawierajacy ID ORAZ dokladnie ten tekst (UJ8-10: komorka 3 wiersza eksportow HD).
# Rola (DT-BRAMKA-ROLA): klucz ODBIORY (ID, rola) musi zgadzac sie z rola w nazwie pliku; gdy wiersz STATUS sek. A
# podaje role jawnie ("ID START" / "ID KONIEC"), musi zgadzac sie takze z nia. MANIFEST dostawcy NIE jest zrodlem
# odbioru (lekcja GRAF-API-014).
# BRAMKA-ROLA-SHA: ODMOWA, gdy sha256 wpisu wystepuje w ODBIORY takze dla innej roli tego ID albo plik ma sha256
# rowny plikowi innej roli tego ID; nazwa z obiema rolami = brak roli; rola jawna w STATUS tylko z granica z lewej.
ROLE = ('start', 'koniec')


def rola_z_nazwy(plik):
    """'start' / 'koniec' z nazwy pliku (`_start` / `_koniec`, bez wielkosci liter) albo None (brak lub obie).
    Obie role w nazwie w dowolnym zapisie (`_start_koniec`, `_start-koniec`, `startkoniec`, ...) = None (BRAMKA-ROLA-SHA)."""
    stem = os.path.splitext(os.path.basename(plik))[0]
    if 'start' in stem.lower() and 'koniec' in stem.lower():
        return None
    r = {m.lower() for m in re.findall(r'_(start|koniec)(?=[_.\-]|$)', stem + '.', re.I)}
    return r.pop() if len(r) == 1 else None


def role_jawne_status(uid, wiersze):
    """Role podane jawnie po ID w wierszach STATUS sek. A ("UJ8-25 START")."""
    rx = r'(?<![\w-])' + re.escape(uid) + r'(?![0-9])\s+(START|KONIEC)\b'
    return {m.lower() for ln in wiersze for m in re.findall(rx, ln, re.I)}


def _txt(p):
    with open(os.path.join(REPO, p), encoding='utf-8') as f:
        return f.read()


def sha256(p):
    h = hashlib.sha256()
    with open(os.path.join(REPO, p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def sha_zgodny(pelny, frag):
    frag = frag.replace('...', '…').strip('`').lower()
    if '…' not in frag:
        return pelny == frag
    a, b = frag.split('…', 1)
    return len(a) >= 8 and re.fullmatch(r'[0-9a-f]*', a + b) is not None and pelny.startswith(a) and pelny.endswith(b)


def status_sek_a_wiersze():
    """Pelne wiersze tabeli sekcji A STATUS (czytane przy kazdym uruchomieniu)."""
    t = _txt(STATUS)
    sek = t.split('## A.', 1)[1].split('\n## ', 1)[0] if '## A.' in t else ''
    return [ln for ln in sek.splitlines()
            if ln.startswith('|') and not ln.startswith('|---') and not ln.startswith('| Klatka')]


def odbior_zamkniecie_sc8(uid, rola, w):
    """None albo powod. Wiersz tabeli SC8_ZAMKNIECIE (`| 03 KONIEC | plik (uwagi) | PWN |`): klatka == w['zamkniecie'],
    pierwszy token komorki pliku == nazwa pliku wpisu bez rozszerzenia, werdykt PASS/PWN/CLEAR (FAIL i inne = odmowa)."""
    kod = w['zamkniecie']
    if not kod.endswith({'start': ' START', 'koniec': ' KONIEC'}[rola]):
        return f'{uid} {rola}: kod klatki {kod} nie odpowiada roli'
    stem = os.path.splitext(os.path.basename(w['plik']))[0]
    for ln in _txt(SC8_ZAMKNIECIE).splitlines():
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) == 3 and c[0] == kod:
            if c[1].split()[0] != stem:
                return f'{uid} {rola}: plik {stem} != plik w {SC8_ZAMKNIECIE} wiersz {kod} ({c[1]})'
            if not re.match(r'(PASS|PWN|CLEAR)(?![A-Za-z])', c[2]):
                return f'{uid} {rola}: werdykt {c[2]!r} w {SC8_ZAMKNIECIE} nie jest odbiorem (PASS/PWN/CLEAR)'
            return None
    return f'{uid} {rola}: brak wiersza {kod} w {SC8_ZAMKNIECIE}'


def odbior_zamkniecie(uid, rola, w):
    """None albo powod. Wiersz SC7_ZAMKNIECIE: klatka == w['zamkniecie'], plik == nazwa pliku wpisu, werdykt A/PWN/PASS."""
    if w.get('dok') == 'sc8':
        return odbior_zamkniecie_sc8(uid, rola, w)
    kod = w['zamkniecie']
    if not kod.endswith({'start': 'S', 'koniec': 'K'}[rola]):
        return f'{uid} {rola}: kod klatki {kod} nie odpowiada roli'
    pl = os.path.basename(w['plik'])
    for ln in _txt(SC7_ZAMKNIECIE).splitlines():
        c = [x.strip() for x in ln.split('|')]
        if len(c) == 3 and c[0] == kod:
            if c[1] != pl:
                return f'{uid} {rola}: plik {pl} != plik w {SC7_ZAMKNIECIE} wiersz {kod} ({c[1]})'
            if not re.match(r'(A|PWN|PASS)(?![A-Za-z])', c[2]):
                return f'{uid} {rola}: werdykt {c[2]!r} w {SC7_ZAMKNIECIE} nie jest odbiorem (A/PWN/PASS)'
            return None
    return f'{uid} {rola}: brak wiersza {kod} w {SC7_ZAMKNIECIE}'


def odbior(uid, rola):
    """(True, wpis) albo (False, powod)."""
    w = ODBIORY.get((uid, rola))
    if not w:
        return False, f'{uid} {rola}: klatka bez odbioru w STATUS/FC'
    if rola not in ROLE:
        return False, f'{uid} {rola}: nieznana rola klatki'
    rn = rola_z_nazwy(w['plik'])
    if rn is None:
        return False, f'{uid} {rola}: brak jednoznacznej roli (_start/_koniec) w nazwie pliku {w["plik"]}'
    if rn != rola:
        return False, f'{uid} {rola}: rola wpisu ODBIORY != rola z nazwy pliku ({rn}) {w["plik"]}'
    if w.get('zamkniecie'):
        powod = odbior_zamkniecie(uid, rola, w)
        if powod:
            return False, powod
    else:
        rx = re.escape(uid) + r'(?![0-9])'
        wiersze = status_sek_a_wiersze()
        if w.get('status_wpis'):
            wiersze = [ln for ln in wiersze if re.search(rx, ln) and w['status_wpis'] in ln]
            if not wiersze:
                return False, f'{uid} {rola}: brak wiersza odbioru w {STATUS} sek. A z tekstem {w["status_wpis"]!r}'
        else:
            wiersze = [ln for ln in wiersze if re.search(rx, ln.strip().strip('|').split('|')[0])]
            if not wiersze:
                return False, f'{uid} {rola}: brak wiersza odbioru w {STATUS} sek. A'
        rj = role_jawne_status(uid, wiersze)
        if rj and rola not in rj:
            return False, f'{uid} {rola}: rola != rola podana jawnie w {STATUS} sek. A ({", ".join(sorted(rj))})'
    if w['sha'] not in _txt(w['zrodlo']):
        return False, f'{uid} {rola}: SHA {w["sha"]} nie wystepuje w zrodle odbioru {w["zrodlo"]}'
    if not os.path.isfile(os.path.join(REPO, w['plik'])):
        return False, f'{uid} {rola}: brak pliku {w["plik"]}'
    s = sha256(w['plik'])
    if not sha_zgodny(s, w['sha']):
        return False, f'{uid} {rola}: SHA pliku {s} != SHA w odbiorze {w["sha"]} ({w["zrodlo"]})'
    if s != w.get('sha256'):
        return False, f'{uid} {rola}: SHA pliku {s} != pelny SHA odbioru {w.get("sha256")}'
    for inna in ROLE:   # BRAMKA-ROLA-SHA: jedna klatka nie moze byc odebrana dla dwoch rol tego samego ID
        w2 = ODBIORY.get((uid, inna))
        if inna == rola or not w2:
            continue
        if w2.get('sha256') == w.get('sha256'):
            return False, f'{uid} {rola}: ten sam sha256 w ODBIORY takze dla roli {inna} ({w2["plik"]})'
        if os.path.isfile(os.path.join(REPO, w2['plik'])) and sha256(w2['plik']) == s:
            return False, f'{uid} {rola}: plik ma sha256 rowny plikowi roli {inna} ({w2["plik"]})'
    return True, w


def blokady_karty(karta, prefiks):
    """{ID: 'karta w. N: tekst'} z punktow sekcji A0.2 karty zawierajacych „nie generować UJx-…”."""
    linie = _txt(karta).splitlines()
    out, w_a02 = {}, False
    for n, ln in enumerate(linie, 1):
        if ln.startswith('### A0.2'):
            w_a02 = True
            continue
        if w_a02 and ln.startswith('#'):
            break
        if not w_a02:
            continue
        for m in re.finditer(r'nie generować ((?:%s-\d+)(?:\s*…\s*\d+)?)' % re.escape(prefiks), ln, re.I):
            g = re.match(r'%s-(\d+)(?:\s*…\s*(\d+))?' % re.escape(prefiks), m.group(1))
            a = int(g.group(1)); b = int(g.group(2) or a)
            for i in range(a, b + 1):
                out[f'{prefiks}-{i:02d}'] = f'{karta} w. {n}: ' + ln.strip()[:160]
    return out


def bramka(clip, karta, prefiks):
    """Lista powodow odmowy dla klipu ze spec (pusta = przepuszcza). Liczona od nowa, nie z pola spec."""
    pow_ = []
    b = blokady_karty(karta, prefiks)
    for cz in clip['id'].split('/'):
        uid = cz if cz.startswith(prefiks) else f'{prefiks}-{cz}'
        if uid in b:
            pow_.append(f'{clip["id"]}: blokada karty ({b[uid]})')
        if uid in BLOKADY_TWARDE:
            pow_.append(f'{clip["id"]}: blokada twarda bramki ({BLOKADY_TWARDE[uid]})')
    role = ['start'] + (['koniec'] if clip.get('tryb_klatek') == 'pierwsza + ostatnia' else [])
    for r in role:
        ok, w = odbior(clip['id'], r)
        if not ok:
            pow_.append(w)
    return pow_
