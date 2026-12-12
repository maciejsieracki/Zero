"""Testy bramki klatek sc. 7 (ECHO-318 pkt 4). Bez sieci i bez platnych wywolan.
Uruchomienie: python3 -I media/E01_wspolne/test_bramka_klatek.py"""
import importlib.util, json, os, shutil, subprocess, sys, tempfile, unittest
from unittest import mock

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import bramka_klatek as BR  # noqa: E402

KARTA = 'docs/produkcja/wideo/KARTY_UJEC_P2.md'
SPEC = os.path.join(H, '..', 'E01_sc7', 'spec_sc7_flash480.json')
SPEC_PY = os.path.join(H, '..', 'E01_sc7', 'zbuduj_spec_sc7.py')


def klip(uid, koniec=False):
    return {'id': uid, 'tryb_klatek': 'pierwsza + ostatnia' if koniec else 'pierwsza', 'duration_s': 4}


def zaladuj_spec_py():
    s = importlib.util.spec_from_file_location('zbuduj_spec_sc7_test', SPEC_PY)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)   # main() pod __main__: import nic nie buduje ani nie zapisuje
    return m


class Pokrycie(unittest.TestCase):
    def test_wszystkie_klatki_sc7_znane(self):
        """Kazda klatka wymagana przez 29 klipow sc. 7 ma wpis w ODBIORY (35 klatek)."""
        spec = json.load(open(SPEC, encoding='utf-8'))
        wym = set()
        for c in spec['clips']:
            wym.add((c['id'], 'start'))
            if c['tryb_klatek'] == 'pierwsza + ostatnia':
                wym.add((c['id'], 'koniec'))
        self.assertEqual(len(wym), 35)
        self.assertEqual(sorted(wym - set(BR.ODBIORY)), [])

    def test_kazda_klatka_przechodzi_kontrole_odbioru_i_sha(self):
        for (uid, rola) in sorted(BR.ODBIORY):
            if not uid.startswith('UJ8-'):
                continue
            ok, w = BR.odbior(uid, rola)
            self.assertTrue(ok, w)
            self.assertEqual(BR.sha256(w['plik']), w['sha256'])

    def test_dry_run_bramki_tylko_uj8_09_zablokowany_z_powodu_q25(self):
        spec = json.load(open(SPEC, encoding='utf-8'))
        odm = {c['id']: BR.bramka(c, KARTA, 'UJ8') for c in spec['clips']}
        self.assertTrue(any('twarda' in p for p in odm['UJ8-09']))
        for uid, pw in odm.items():
            if uid not in ('UJ8-09', 'UJ8-25', 'UJ8-26', 'UJ8-27'):   # 25-27: blokada karty, osobna decyzja
                self.assertEqual(pw, [], uid)

    def test_uj8_09_blokada_twarda_niezalezna_od_karty(self):
        with mock.patch.object(BR, 'blokady_karty', return_value={}):
            pw = BR.bramka(klip('UJ8-09'), KARTA, 'UJ8')
        self.assertTrue(any('blokada twarda' in p and 'Q25' in p for p in pw), pw)

    def test_klatka_spoza_listy_zablokowana(self):
        ok, w = BR.odbior('UJ8-99', 'start')
        self.assertFalse(ok)
        self.assertIn('bez odbioru', w)
        pw = BR.bramka(klip('UJ8-99'), KARTA, 'UJ8')
        self.assertTrue(pw)

    def test_brak_klatki_koniec_blokuje_tryb_klatek(self):
        pw = BR.bramka(klip('UJ8-01', koniec=True), KARTA, 'UJ8')   # 01 nie ma odbioru KONIEC
        self.assertTrue(any('koniec' in p for p in pw), pw)


class ZlaSuma(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)
        self.w = dict(BR.ODBIORY[('UJ8-02', 'start')])
        self.kopia = os.path.join(self.tmp, os.path.basename(self.w['plik']))
        shutil.copy(os.path.join(BR.REPO, self.w['plik']), self.kopia)
        self.w['plik'] = self.kopia   # sciezka bezwzgledna: os.path.join(REPO, abs) = abs

    def wpis(self, **kw):
        return mock.patch.dict(BR.ODBIORY, {('UJ8-02', 'start'): {**self.w, **kw}})

    def test_kopia_zgodna_przechodzi(self):
        with self.wpis():
            ok, w = BR.odbior('UJ8-02', 'start')
        self.assertTrue(ok, w)

    def test_zmieniony_plik_blokuje(self):
        with open(self.kopia, 'ab') as f:
            f.write(b'x')
        with self.wpis():
            ok, w = BR.odbior('UJ8-02', 'start')
            pw = BR.bramka(klip('UJ8-02'), KARTA, 'UJ8')
        self.assertFalse(ok)
        self.assertIn('SHA pliku', w)
        self.assertTrue(pw)

    def test_zla_suma_w_odbiorze_blokuje(self):
        zla = '0' * 64
        with self.wpis(sha=zla, sha256=zla):
            ok, w = BR.odbior('UJ8-02', 'start')
        self.assertFalse(ok)
        self.assertIn('nie wystepuje w zrodle', w)

    def test_suma_w_zrodle_ok_ale_inna_niz_przypieta_blokuje(self):
        with self.wpis(sha256='f' * 64):
            ok, w = BR.odbior('UJ8-02', 'start')
        self.assertFalse(ok)
        self.assertIn('pelny SHA odbioru', w)

    def test_skrocony_sha_za_krotki_lub_zly_blokuje(self):
        with self.wpis(sha='abcdef01…'):
            ok, w = BR.odbior('UJ8-02', 'start')
        self.assertFalse(ok)

    def test_werdykt_fail_w_zamknieciu_blokuje(self):
        zam = os.path.join(self.tmp, 'ZAM.md')
        open(zam, 'w', encoding='utf-8').write('klatka|plik|werdykt\n---|---|---\n02S|%s|FAIL\n' % os.path.basename(self.kopia))
        with self.wpis(), mock.patch.object(BR, 'SC7_ZAMKNIECIE', zam):
            ok, w = BR.odbior('UJ8-02', 'start')
        self.assertFalse(ok)
        self.assertIn('werdykt', w)

    def test_inny_plik_niz_w_zamknieciu_blokuje(self):
        zam = os.path.join(self.tmp, 'ZAM.md')
        open(zam, 'w', encoding='utf-8').write('klatka|plik|werdykt\n---|---|---\n02S|inny.png|A\n')
        with self.wpis(), mock.patch.object(BR, 'SC7_ZAMKNIECIE', zam):
            ok, w = BR.odbior('UJ8-02', 'start')
        self.assertFalse(ok)

    def test_brak_wiersza_w_zamknieciu_blokuje(self):
        zam = os.path.join(self.tmp, 'ZAM.md')
        open(zam, 'w', encoding='utf-8').write('klatka|plik|werdykt\n---|---|---\n')
        with self.wpis(), mock.patch.object(BR, 'SC7_ZAMKNIECIE', zam):
            ok, w = BR.odbior('UJ8-02', 'start')
        self.assertFalse(ok)

    def test_rola_start_w_pliku_koniec_blokuje(self):
        inny = os.path.join(self.tmp, 'UJ8-02_KONIEC_x.png')
        shutil.copy(self.kopia, inny)
        with self.wpis(plik=inny):
            ok, w = BR.odbior('UJ8-02', 'start')
        self.assertFalse(ok)
        self.assertIn('rola', w)


class GenerujZabezpieczenia(unittest.TestCase):
    """--generuj w zbuduj_spec_sc7.py: bramka przed siecia, limit kosztu, brak startu bez ID. Zadne zadanie nie wychodzi."""
    @classmethod
    def setUpClass(cls):
        cls.m = zaladuj_spec_py()

    def zadanie_zabronione(self):
        return mock.patch('urllib.request.urlopen', side_effect=AssertionError('wywolanie sieci!'))

    def spec(self):
        return json.load(open(SPEC, encoding='utf-8'))

    def test_generuj_bez_id_nie_wysyla_zadnego_zadania(self):
        with self.zadanie_zabronione() as u:
            self.m.generuj(self.spec(), [], 1.0, False)
        u.assert_not_called()

    def test_generuj_bez_limit_usd_konczy_sie_bez_sieci(self):
        with mock.patch.object(sys, 'argv', ['x', '--generuj', 'UJ8-02']), \
             mock.patch.object(self.m, 'kontrole', side_effect=RuntimeError('stop przed budowa')) as k, \
             self.zadanie_zabronione() as u:
            with self.assertRaises(RuntimeError):
                self.m.main()
        u.assert_not_called()

    def test_generuj_zablokowany_uj8_09_kod2_przed_siecia(self):
        with self.zadanie_zabronione() as u, self.assertRaises(SystemExit) as e:
            self.m.generuj(self.spec(), ['UJ8-09'], 99.0, False)
        self.assertEqual(e.exception.code, 2)
        u.assert_not_called()

    def test_generuj_zablokowany_takze_z_audio_echo218(self):
        with self.zadanie_zabronione() as u, self.assertRaises(SystemExit) as e:
            self.m.generuj(self.spec(), ['UJ8-09'], 99.0, True)
        self.assertEqual(e.exception.code, 2)
        u.assert_not_called()

    def test_generuj_zla_suma_sha_kod2_przed_siecia(self):
        w = dict(BR.ODBIORY[('UJ8-02', 'start')])
        with mock.patch.dict(BR.ODBIORY, {('UJ8-02', 'start'): {**w, 'sha256': 'e' * 64}}), \
             self.zadanie_zabronione() as u, self.assertRaises(SystemExit) as e:
            self.m.generuj(self.spec(), ['UJ8-02'], 99.0, False)
        self.assertEqual(e.exception.code, 2)
        u.assert_not_called()

    @mock.patch('bramka_kontynuacji.LOG', os.devnull)   # ECHO-388: obejscie jawnym parametrem, bez zapisu do logu repo
    @mock.patch('bramka_kontynuacji.argument_zmiany', lambda a: 'test zmiana sceny i widoku (ECHO-388)')
    def test_generuj_limit_kosztu_odmowa_przed_siecia(self):
        with self.zadanie_zabronione() as u, self.assertRaises(SystemExit) as e:
            self.m.generuj(self.spec(), ['UJ8-02'], 0.01, False)   # 4 s * 0,0675 = 0,27 USD > 0,01
        self.assertIn('odmowa', str(e.exception.code))
        u.assert_not_called()

    def test_nieznane_id_odmowa(self):
        with self.zadanie_zabronione() as u, self.assertRaises(SystemExit):
            self.m.generuj(self.spec(), ['UJ8-77'], 99.0, False)
        u.assert_not_called()


class GenerujSufiksR(unittest.TestCase):
    """--sufiks _rN (regeneracja bez nadpisania oryginalu): wszystko bez sieci."""
    @classmethod
    def setUpClass(cls):
        cls.m = zaladuj_spec_py()

    def spec(self):
        return json.load(open(SPEC, encoding='utf-8'))

    def test_zly_sufiks_odmowa_przed_siecia(self):
        with mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')) as u, self.assertRaises(SystemExit):
            self.m.generuj(self.spec(), ['UJ8-04'], 99.0, False, '../x')
        u.assert_not_called()

    @mock.patch('bramka_kontynuacji.LOG', os.devnull)   # ECHO-388: obejscie jawnym parametrem, bez zapisu do logu repo
    @mock.patch('bramka_kontynuacji.argument_zmiany', lambda a: 'test zmiana sceny i widoku (ECHO-388)')
    def test_istniejacy_wynik_r_odmowa_bez_nadpisania(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'wideo'))
            open(os.path.join(d, 'wideo', 'UJ8-04_r2.mp4'), 'w').close()
            with mock.patch.object(self.m, 'H', d), \
                 mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')) as u, \
                 self.assertRaises(SystemExit) as e:
                self.m.generuj(self.spec(), ['UJ8-04'], 99.0, False, '_r2')
        self.assertIn('juz istnieje', str(e.exception.code))
        u.assert_not_called()

    def test_dopisek_tylko_z_sufiksem_i_tylko_dla_dwoch_klipow(self):
        k = {k['id']: k for k in self.spec()['clips']}
        bazowy = k['UJ8-04']['prompt_en']['ANIME']
        self.assertEqual(self.m.tekst_klipu(k['UJ8-04']), bazowy)
        r2 = self.m.tekst_klipu(k['UJ8-04'], '_r2')
        self.assertTrue(r2.startswith(bazowy) and 'NO CUT' in r2 and len(r2) > len(bazowy))
        self.assertIn('NO CUT', self.m.tekst_klipu(k['UJ8-25'], '_r2'))
        self.assertEqual(self.m.tekst_klipu(k['UJ8-02']), k['UJ8-02']['prompt_en']['ANIME'])
        self.assertEqual(self.m.tekst_klipu(k['UJ8-07'], '_r2'), k['UJ8-07']['prompt_en']['ANIME'])

    def test_dopiski_paczki_platnej_tylko_z_sufiksem(self):
        k = {k['id']: k for k in self.spec()['clips']}
        frazy = {'UJ8-02': 'THIN, CONTINUOUS', 'UJ8-03': 'NO yellow X', 'UJ8-18': 'REPLACEMENT VARIANT',
                 'UJ8-29': 'KEEPS until the end', 'UJ8-30': 'KEEPS until the end'}
        for i, f in frazy.items():
            bazowy = k[i]['prompt_en']['ANIME']
            self.assertEqual(self.m.tekst_klipu(k[i]), bazowy)
            r2 = self.m.tekst_klipu(k[i], '_r2')
            self.assertTrue(r2.startswith(bazowy) and f in r2)
            self.assertLessEqual(len(r2.split()) - len(bazowy.split()), 120)
        d = self.m.tekst_klipu(k['UJ8-18'], '_r2')
        self.assertIn('handle on its RIGHT edge, hinges on its LEFT edge', d)
        for i in ('UJ8-29', 'UJ8-30'):
            self.assertNotRegex(self.m.DOPISEK_R[i], r'\b\d+[- ]year')

    def test_dopiski_r3_zastepuja_r2(self):
        k = {k['id']: k for k in self.spec()['clips']}
        for i, f in (('UJ8-03', 'board looks in every frame exactly like the START frame'),
                     ('UJ8-30', 'until the very last frame')):
            bazowy = k[i]['prompt_en']['ANIME']
            r3 = self.m.tekst_klipu(k[i], '_r3')
            self.assertTrue(r3.startswith(bazowy) and f in r3)
            self.assertNotIn(self.m.DOPISEK_R[i], r3)
            self.assertLessEqual(len(r3.split()) - len(bazowy.split()), 120)
            self.assertNotRegex(self.m.DOPISEK_R3[i], r'\b\d+[- ]year')
        self.assertEqual(self.m.tekst_klipu(k['UJ8-02'], '_r3'), self.m.tekst_klipu(k['UJ8-02'], '_r2'))

    def test_koszty_paczki_platnej_w_limicie(self):
        k = {k['id']: k for k in self.spec()['clips']}
        koszt = sum(k[i]['duration_s'] for i in ('UJ8-02', 'UJ8-03', 'UJ8-18', 'UJ8-29', 'UJ8-30')) * self.m.USD_S
        self.assertAlmostEqual(koszt, 2.0925, places=3)

    def test_bramka_nadal_dziala_z_sufiksem(self):
        with mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')) as u, self.assertRaises(SystemExit) as e:
            self.m.generuj(self.spec(), ['UJ8-09'], 99.0, False, '_r2')
        self.assertEqual(e.exception.code, 2)
        u.assert_not_called()


class KontrolaCLI(unittest.TestCase):
    """Sciezka kontroli zbuduj_spec_sc7.py end-to-end (main), bez sieci; spec pisany do katalogu tymczasowego."""
    @classmethod
    def setUpClass(cls):
        cls.m = zaladuj_spec_py()

    def uruchom(self, argv, tmp):
        sieć = mock.patch('urllib.request.urlopen', side_effect=AssertionError('wywolanie sieci!'))
        with mock.patch.object(sys, 'argv', ['x'] + argv), mock.patch.object(self.m, 'OUT', os.path.join(tmp, 's.json')), \
             sieć as u:
            try:
                self.m.main()
                kod = 0
            except SystemExit as e:
                kod = e.code
        u.assert_not_called()
        return kod

    def test_kontrole_przechodza_34_klatki_bez_bledow(self):
        err = self.m.kontrole()[0]
        self.assertEqual(err, [])
        spec = json.load(open(SPEC, encoding='utf-8'))
        ok = 0
        for c in spec['clips']:
            if BR.bramka(c, KARTA, 'UJ8'):
                continue
            ok += 1 + (c['tryb_klatek'] == 'pierwsza + ostatnia')
        self.assertEqual(ok, 34)

    def test_cli_bez_generuj_kod_0(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(self.uruchom([], t), 0)

    def test_cli_uj8_09_blokuje_kod_2(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(self.uruchom(['--generuj', 'UJ8-09', '--limit-usd', '99'], t), 2)

    def test_cli_zepsuta_klatka_blokuje(self):
        with tempfile.TemporaryDirectory() as t:
            w = BR.ODBIORY[('UJ8-02', 'start')]
            kopia = os.path.join(t, os.path.basename(w['plik']))
            shutil.copy(os.path.join(BR.REPO, w['plik']), kopia)
            with open(kopia, 'ab') as f:
                f.write(b'x')
            with mock.patch.dict(BR.ODBIORY, {('UJ8-02', 'start'): {**w, 'plik': kopia}}):
                self.assertEqual(self.uruchom(['--generuj', 'UJ8-02', '--limit-usd', '99'], t), 1)   # kontrole blokuja przed bramka
                self.assertEqual(self.uruchom([], t), 1)   # brak waznego odbioru

    def test_cli_klatka_bez_wiersza_zamkniecia_blokuje(self):
        with tempfile.TemporaryDirectory() as t:
            k = ('UJ8-03', 'start')
            w = {**BR.ODBIORY[k], 'zamkniecie': '99S'}
            with mock.patch.dict(BR.ODBIORY, {k: w}):
                self.assertEqual(self.uruchom([], t), 1)


class MontazDryRun(unittest.TestCase):
    """zloz_sc7.sh --dry-run (bez sieci, bez klipow): decyduje biezacy odbior klatki, nie stary FAIL ze STATUS."""
    SH = os.path.join(H, '..', 'E01_sc7', 'montaz', 'zloz_sc7.sh')
    ENV = {'SC': '07', 'KAT': 'media/E01_sc7', 'SPEC': 'media/E01_sc7/spec_sc7_flash480.json',
           'OS': 'media/audio_scen/E01/E01_SCENA07_os_v6.json', 'MIX': 'media/audio_scen/E01/E01_SCENA07_audio_v6.flac',
           'MOWA': 'media/audio_scen/E01/E01_SCENA07_stem_mowa_v6.flac',
           'STATUS': 'media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md', 'NAPIS': 'x', 'NAPIS_OD': '0', 'NAPIS_DO': '1',
           'TRYB': 'dry'}

    def kod(self):
        t = open(self.SH, encoding='utf-8').read()
        return t[t.index("<<'PY'\n") + 7:t.rindex('\nPY')]

    def uruchom(self, prelude=''):
        env = {**os.environ, **self.ENV}
        return subprocess.run(['python3', '-I', '-c', prelude + self.kod()], cwd=BR.REPO, env=env,
                              capture_output=True, text=True)

    def test_dry_run_kod_0(self):
        r = subprocess.run(['bash', self.SH, '--dry-run'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-600:] + r.stderr[-300:])
        self.assertIn('DRY-RUN OK', r.stdout)
        self.assertIn('UJ8-09: blokada twarda', r.stdout)

    def test_zepsuta_kopia_klatki_blokuje(self):
        with tempfile.TemporaryDirectory() as t:
            w = BR.ODBIORY[('UJ8-03', 'start')]
            kopia = os.path.join(t, os.path.basename(w['plik']))
            shutil.copy(os.path.join(BR.REPO, w['plik']), kopia)
            with open(kopia, 'ab') as f:
                f.write(b'x')
            pre = (f"import sys; sys.path.insert(0, {os.path.abspath(H)!r}); import bramka_klatek as B\n"
                   f"B.ODBIORY[('UJ8-03','start')] = {{**B.ODBIORY[('UJ8-03','start')], 'plik': {kopia!r}}}\n")
            r = self.uruchom(pre)
            self.assertEqual(r.returncode, 1, r.stdout[-400:])
            self.assertIn('UJ8-03 START: brak waznego odbioru', r.stdout)

    def test_brak_wiersza_zamkniecia_blokuje(self):
        pre = (f"import sys; sys.path.insert(0, {os.path.abspath(H)!r}); import bramka_klatek as B\n"
               "B.ODBIORY[('UJ8-03','start')] = {**B.ODBIORY[('UJ8-03','start')], 'zamkniecie': '99S'}\n")
        r = self.uruchom(pre)
        self.assertEqual(r.returncode, 1)
        self.assertIn('UJ8-03 START: brak waznego odbioru', r.stdout)


if __name__ == '__main__':
    unittest.main(verbosity=1)
