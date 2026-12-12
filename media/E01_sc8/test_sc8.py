"""Testy sc. 8 (UJ9): bramka klatek (SC8_ZAMKNIECIE), spec, zabezpieczenia --generuj. Bez sieci, 0 USD.
Uruchomienie: python3 -I media/E01_sc8/test_sc8.py"""
import importlib.util, json, os, shutil, sys, tempfile, unittest
from unittest import mock

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', 'E01_wspolne'))
import bramka_klatek as BR  # noqa: E402

SPEC = os.path.join(H, 'spec_sc8_flash480.json')
KARTA = 'docs/produkcja/wideo/KARTY_UJEC_scena6.md'
UJ9 = sorted(k for k in BR.ODBIORY if k[0].startswith('UJ9-'))


def zaladuj():
    s = importlib.util.spec_from_file_location('zbuduj_spec_sc8_test', os.path.join(H, 'zbuduj_spec_sc8.py'))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


class Pokrycie(unittest.TestCase):
    def test_19_klatek_sc8_znanych(self):
        wym = {('UJ9-%s' % n, 'start') for n in ('01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11/12',
                                               '13', '14', '15', '16', '17')}
        wym |= {('UJ9-03', 'koniec'), ('UJ9-08', 'koniec'), ('UJ9-14', 'koniec')}
        self.assertEqual(set(UJ9), wym)
        self.assertEqual(len(UJ9), 19)

    def test_kazda_klatka_przechodzi_odbior_i_sha(self):
        for uid, rola in UJ9:
            ok, w = BR.odbior(uid, rola)
            self.assertTrue(ok, (uid, rola, w))

    def test_wszystkie_klipy_spec_przechodza_bramke(self):
        for c in json.load(open(SPEC, encoding='utf-8'))['clips']:
            self.assertEqual(BR.bramka(c, KARTA, 'UJ9'), [], c['id'])
            self.assertTrue(c['gotowy_do_generacji'], c['id'])

    def test_klatka_spoza_listy_odmowa(self):
        ok, _ = BR.odbior('UJ9-99', 'start')
        self.assertFalse(ok)
        ok, _ = BR.odbior('UJ9-01', 'koniec')   # UJ9-01 nie ma klatki KONIEC
        self.assertFalse(ok)

    def test_brak_koniec_blokuje_tryb_klatek(self):
        pow_ = BR.bramka({'id': 'UJ9-04', 'tryb_klatek': 'pierwsza + ostatnia'}, KARTA, 'UJ9')
        self.assertTrue(any('UJ9-04 koniec' in p for p in pow_))

    def test_sc7_bez_zmian_uj8_09_nadal_zablokowane(self):
        pow_ = BR.bramka({'id': 'UJ8-09', 'tryb_klatek': 'pierwsza'}, 'docs/produkcja/wideo/KARTY_UJEC_P2.md', 'UJ8')
        self.assertTrue(any('blokada' in p for p in pow_))


class Zamkniecie(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def zam(self, tresc):
        p = os.path.join(self.tmp, 'ZAM.md')
        open(p, 'w', encoding='utf-8').write('| Klatka | Plik | Werdykt |\n|---|---|---|\n' + tresc)
        return mock.patch.object(BR, 'SC8_ZAMKNIECIE', p)

    def test_poprawny_wiersz_przechodzi(self):
        with self.zam('| 01 START | UJ9-01_START_5.5_r3 | PASS |\n'):
            self.assertTrue(BR.odbior('UJ9-01', 'start')[0])

    def test_uwagi_w_komorce_pliku_ok(self):
        with self.zam('| 13 START | UJ9-13_START_5.5_r2 (r3 FAIL, odrzucona) | PWN |\n'):
            self.assertTrue(BR.odbior('UJ9-13', 'start')[0])

    def test_werdykt_fail_blokuje(self):
        with self.zam('| 01 START | UJ9-01_START_5.5_r3 | FAIL |\n'):
            ok, w = BR.odbior('UJ9-01', 'start')
        self.assertFalse(ok)
        self.assertIn('werdykt', w)

    def test_inny_plik_blokuje(self):
        with self.zam('| 01 START | UJ9-01_START_5.5_r2 | PASS |\n'):
            self.assertFalse(BR.odbior('UJ9-01', 'start')[0])

    def test_brak_wiersza_blokuje(self):
        with self.zam(''):
            self.assertFalse(BR.odbior('UJ9-01', 'start')[0])

    def test_wiersz_innej_roli_nie_wystarcza(self):
        with self.zam('| 03 START | UJ9-03_START_5.5_r1_lokalny | PWN |\n'):
            self.assertFalse(BR.odbior('UJ9-03', 'koniec')[0])

    def test_zla_suma_w_odbiorze_blokuje(self):
        w = dict(BR.ODBIORY[('UJ9-02', 'start')])
        with mock.patch.dict(BR.ODBIORY, {('UJ9-02', 'start'): {**w, 'sha': 'e' * 64, 'sha256': 'e' * 64}}):
            self.assertFalse(BR.odbior('UJ9-02', 'start')[0])

    def test_suma_zrodla_ok_ale_inna_niz_pliku_blokuje(self):
        w = dict(BR.ODBIORY[('UJ9-02', 'start')])
        with mock.patch.dict(BR.ODBIORY, {('UJ9-02', 'start'): {**w, 'sha256': 'e' * 64}}):
            self.assertFalse(BR.odbior('UJ9-02', 'start')[0])

    def test_zmieniony_plik_blokuje(self):
        w = dict(BR.ODBIORY[('UJ9-02', 'start')])
        kopia = os.path.join(self.tmp, os.path.basename(w['plik']))
        shutil.copy(os.path.join(BR.REPO, w['plik']), kopia)
        with open(kopia, 'ab') as f:
            f.write(b'x')
        with mock.patch.dict(BR.ODBIORY, {('UJ9-02', 'start'): {**w, 'plik': kopia}}):
            ok, _ = BR.odbior('UJ9-02', 'start')
        self.assertFalse(ok)


class Spec(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = json.load(open(SPEC, encoding='utf-8'))

    def test_16_klipow_98_s_koszt(self):
        c = self.s['clips']
        self.assertEqual(len(c), 16)
        self.assertEqual(sum(x['duration_s'] for x in c), 98)
        self.assertAlmostEqual(self.s['kontrola']['koszt_usd'], 98 * 0.0675, places=3)

    def test_flash_480_bez_audio_generatora(self):
        for c in self.s['clips']:
            self.assertEqual(c['resolution'], '480p')
            self.assertIn('flash', c['model'])
            self.assertFalse(c['generate_audio'], c['id'])
            self.assertLessEqual(len(c['prompt_en']['ANIME'].split()), 650, c['id'])

    def test_okna_ust_w_klipie_i_zgodne_z_osia(self):
        os_ = json.load(open(os.path.join(H, '..', 'audio_scen', 'E01', 'E01_SCENA08_os_v3.json'), encoding='utf-8'))
        okna = {k['ujecie']: k['okno_ust_w_klipie_s'] for k in os_['kwestie']}
        for c in self.s['clips']:
            for o in c['okna_ust_s']:
                self.assertLessEqual(o['do'], c['duration_s'], c['id'])
                self.assertGreaterEqual(o['od'], 1.0 - 1e-9, c['id'])   # zapas >= 1 s przed pierwsza kwestia
                ax = okna[c['id']]
                # okna karty (A0.4) vs oś v3: roznica do 0,10 s (UJ9-07/09/13 > 40 ms: patrz SC8_WIDEO_PLAN, uwagi)
                self.assertLessEqual(abs(o['od'] - ax[0]), 0.1001, c['id'])
                self.assertLessEqual(abs(o['do'] - ax[1]), 0.1001, c['id'])

    def test_brak_wieku_dziecka_i_norweskiego(self):
        t = json.dumps(self.s, ensure_ascii=False).lower()
        self.assertNotRegex(t, r'\b\d+\s*-?\s*years?[- ]old')
        for s in ('norw', 'oslo', 'sekret', 'api_key'):
            self.assertNotIn(s, t)


class Generuj(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = zaladuj()
        cls.spec = json.load(open(SPEC, encoding='utf-8'))

    def siec(self):
        return mock.patch('urllib.request.urlopen', side_effect=AssertionError('wywolanie sieci!'))

    def test_bez_id_nic_nie_startuje(self):
        with self.siec() as u:
            self.m.generuj(self.spec, [], 1.0, False)
        u.assert_not_called()

    def test_zla_suma_kod2_przed_siecia(self):
        w = dict(BR.ODBIORY[('UJ9-15', 'start')])
        with mock.patch.dict(BR.ODBIORY, {('UJ9-15', 'start'): {**w, 'sha256': 'e' * 64}}), \
             self.siec() as u, self.assertRaises(SystemExit) as e:
            self.m.generuj(self.spec, ['UJ9-15'], 99.0, False)
        self.assertEqual(e.exception.code, 2)
        u.assert_not_called()

    def test_audio_echo218_nie_omija_bramki(self):
        w = dict(BR.ODBIORY[('UJ9-15', 'start')])
        with mock.patch.dict(BR.ODBIORY, {('UJ9-15', 'start'): {**w, 'sha256': 'e' * 64}}), \
             self.siec() as u, self.assertRaises(SystemExit) as e:
            self.m.generuj(self.spec, ['UJ9-15'], 99.0, True)
        self.assertEqual(e.exception.code, 2)
        u.assert_not_called()

    @mock.patch('bramka_kontynuacji.LOG', os.devnull)   # ECHO-388: obejscie jawnym parametrem, bez zapisu do logu repo
    @mock.patch('bramka_kontynuacji.argument_zmiany', lambda a: 'test zmiana sceny i widoku (ECHO-388)')
    def test_limit_kosztu_odmowa_przed_siecia(self):
        with self.siec() as u, self.assertRaises(SystemExit) as e:
            self.m.generuj(self.spec, ['UJ9-15'], 0.01, False)   # 4 s * 0,0675 = 0,27 USD
        self.assertIn('odmowa', str(e.exception.code))
        u.assert_not_called()

    def test_nieznane_id_odmowa(self):
        with self.siec() as u, self.assertRaises(SystemExit):
            self.m.generuj(self.spec, ['UJ9-77'], 99.0, False)
        u.assert_not_called()

    def test_generuj_bez_limit_usd_konczy_sie(self):
        with mock.patch.object(sys, 'argv', ['x', '--generuj', 'UJ9-15']), \
             mock.patch.object(self.m, 'kontrole', side_effect=RuntimeError('stop przed budowa')), self.siec() as u:
            with self.assertRaises(RuntimeError):
                self.m.main()
        u.assert_not_called()


class GenerujSufiksR(unittest.TestCase):
    """--sufiks _rN (regeneracja bez nadpisania oryginalu): bez sieci."""
    @classmethod
    def setUpClass(cls):
        cls.m = zaladuj()
        cls.spec = json.load(open(SPEC, encoding='utf-8'))

    def test_zly_sufiks_odmowa_przed_siecia(self):
        with mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')) as u, self.assertRaises(SystemExit):
            self.m.generuj(self.spec, ['UJ9-07'], 99.0, False, '../x')
        u.assert_not_called()

    @mock.patch('bramka_kontynuacji.LOG', os.devnull)   # ECHO-388: obejscie jawnym parametrem, bez zapisu do logu repo
    @mock.patch('bramka_kontynuacji.argument_zmiany', lambda a: 'test zmiana sceny i widoku (ECHO-388)')
    def test_istniejacy_wynik_r_odmowa_bez_nadpisania(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'wideo'))
            open(os.path.join(d, 'wideo', 'UJ9-07_r2.mp4'), 'w').close()
            with mock.patch.object(self.m, 'H', d), \
                 mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')) as u, \
                 self.assertRaises(SystemExit) as e:
                self.m.generuj(self.spec, ['UJ9-07'], 99.0, False, '_r2')
        self.assertIn('juz istnieje', str(e.exception.code))
        u.assert_not_called()

    def test_dopisek_tylko_z_sufiksem_i_tylko_dla_uj9_07(self):
        k = {k['id']: k for k in self.spec['clips']}
        bazowy = k['UJ9-07']['prompt_en']['ANIME']
        self.assertEqual(self.m.tekst_klipu(k['UJ9-07']), bazowy)
        r2 = self.m.tekst_klipu(k['UJ9-07'], '_r2')
        self.assertTrue(r2.startswith(bazowy) and 'NO CUT' in r2 and len(r2) > len(bazowy))
        self.assertEqual(self.m.tekst_klipu(k['UJ9-02'], '_r2'), k['UJ9-02']['prompt_en']['ANIME'])

    def test_dopisek_uj9_10_tylko_z_sufiksem(self):
        k = {k['id']: k for k in self.spec['clips']}
        bazowy = k['UJ9-10']['prompt_en']['ANIME']
        self.assertEqual(self.m.tekst_klipu(k['UJ9-10']), bazowy)
        r2 = self.m.tekst_klipu(k['UJ9-10'], '_r2')
        self.assertTrue(r2.startswith(bazowy) and 'NO CUT' in r2 and 'very beginning' in r2)
        self.assertLessEqual(len(r2.split()) - len(bazowy.split()), 120)

    def test_dopisek_uj9_10_r3_zastepuje_r2(self):
        k = {k['id']: k for k in self.spec['clips']}
        bazowy = k['UJ9-10']['prompt_en']['ANIME']
        r3 = self.m.tekst_klipu(k['UJ9-10'], '_r3')
        self.assertTrue(r3.startswith(bazowy) and 'immediately at 0.4 s' in r3 and 'NO CUT' in r3)
        self.assertNotIn(self.m.DOPISEK_R['UJ9-10'], r3)
        self.assertLessEqual(len(r3.split()) - len(bazowy.split()), 120)

    def test_bramka_nadal_dziala_z_sufiksem(self):
        w = dict(BR.ODBIORY[('UJ9-15', 'start')])
        with mock.patch.dict(BR.ODBIORY, {('UJ9-15', 'start'): {**w, 'sha256': 'e' * 64}}), \
             mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')) as u, \
             self.assertRaises(SystemExit) as e:
            self.m.generuj(self.spec, ['UJ9-15'], 99.0, False, '_r2')
        self.assertEqual(e.exception.code, 2)
        u.assert_not_called()


if __name__ == '__main__':
    unittest.main(verbosity=1)
