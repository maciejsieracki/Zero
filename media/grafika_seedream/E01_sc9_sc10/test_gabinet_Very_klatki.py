#!/usr/bin/env python3
"""Test bez sieci i bez kosztu dla gabinet_Very_klatki.py (gniazda zablokowane, rejestr nietykany).
Uzycie: python3 -I media/grafika_seedream/E01_sc9_sc10/test_gabinet_Very_klatki.py"""
import contextlib, importlib.util, io, os, re, socket, sys, unittest

AQ = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQ, '..', '..', '..'))


def zaladuj():
    s = importlib.util.spec_from_file_location('gabinet_Very_klatki', os.path.join(AQ, 'gabinet_Very_klatki.py'))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def uruchom(m, *a):
    b = io.StringIO()
    with contextlib.redirect_stdout(b):
        rc = m.main(list(a))
    return rc, b.getvalue()


class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def zakaz(*a, **k):
            raise AssertionError('proba polaczenia sieciowego')
        cls._c, cls._g = socket.socket.connect, socket.getaddrinfo
        socket.socket.connect = zakaz
        socket.getaddrinfo = zakaz
        cls.m = zaladuj()
        cls.rej = os.path.join(REPO, cls.m.REJESTR)
        cls.rej0 = open(cls.rej, 'rb').read()

    @classmethod
    def tearDownClass(cls):
        socket.socket.connect, socket.getaddrinfo = cls._c, cls._g

    def test_lista_20_klatek(self):
        ids = [self.m.klucz(f) for f in self.m.F]
        self.assertEqual(len(ids), 20)
        self.assertEqual(len(set(ids)), 20)
        self.assertEqual(sorted(i for i in ids if i.endswith('START')), [f'UJ11-{n}_START' for n in range(26, 45)])
        self.assertIn('UJ11-35_KONIEC', ids)

    def test_prompty(self):
        for f in self.m.F:
            p, neg = self.m.prompt(f)
            self.assertLessEqual(len(p.split()), 650, self.m.klucz(f))
            self.assertEqual(self.m.kontrola_promptu(f), [], self.m.klucz(f))
            self.assertIn('AVOID (must not appear): ' + neg, p)
            self.assertIsNone(re.search(r'[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]', p))
            self.assertIn('no readable text', p)
            self.assertIn('lips closed', p)
            self.assertNotIn('Bearer', p)

    def test_referencje_i_bazy(self):
        self.assertEqual(self.m.bramki_baz(), [])
        for f in self.m.F:
            for rola, p, c in self.m.refy(f):
                if p and not p.startswith('<'):
                    self.assertTrue(os.path.exists(os.path.join(REPO, p)), p)
            self.assertLessEqual(len(self.m.refy(f)), 10)

    def test_wycinki_16_9(self):
        for f in self.m.F:
            if f[3]:
                x0, y0, x1, y1 = f[3]
                self.assertAlmostEqual((x1 - x0) / (y1 - y0), 16 / 9, delta=0.02, msg=self.m.klucz(f))
                self.assertTrue(0 <= x0 < x1 <= 2560 and 0 <= y0 < y1 <= 1440)

    def test_dry_run_bez_sieci_i_bez_zapisu(self):
        rc, out = uruchom(self.m)
        self.assertEqual(rc, 0)
        self.assertIn('DRY-RUN', out)
        self.assertEqual(open(self.rej, 'rb').read(), self.rej0)

    def test_bramki_generowania(self):
        for a in (['--generuj'], ['--generuj', '--tylko', 'UJ11-26_START'], ['--generuj', '--tylko', 'UJ11-26_START', '--limit-usd', '0.001'],
                  ['--generuj', '--tylko', 'UJ11-26_START', '--limit-usd', '9'], ['--generuj', '--limit-usd', '0.1'],
                  ['--generuj', '--tylko', 'UJ11-26_START,UJ11-27_START', '--limit-usd', '0.1'], ['--tylko', 'UJ11-99_START'],
                  ['--generuj', '--tylko', 'UJ11-26_START', '--model', '5.5', '--runda', '4', '--limit-usd', '0.1'],
                  ['--generuj', '--tylko', 'UJ11-35_KONIEC', '--limit-usd', '0.1']):
            rc, out = uruchom(self.m, *a)
            self.assertEqual(rc, 2, (a, out))
            self.assertIn('Nic nie wyslano', out)
        self.assertEqual(open(self.rej, 'rb').read(), self.rej0)

    def test_uj11_36_na_bv4(self):
        f = [x for x in self.m.F if self.m.klucz(x) == 'UJ11-36_START'][0]
        self.assertEqual(f[2], 'BV4')
        self.assertIn('BV4', [r[2][0] for r in self.m.refy(f) if r[2]])

    def test_uj11_36_aga_sama(self):
        f = [x for x in self.m.F if self.m.klucz(x) == 'UJ11-36_START'][0]
        self.assertEqual(f[4], ['Aga'])
        p, neg = self.m.prompt(f)
        pl = [r[1] for r in self.m.refy(f) if r[1]]
        for v in self.m.AGA:
            self.assertIn(v, pl)
        for v in self.m.VERA:
            self.assertNotIn(v, pl)
        self.assertIn('exactly ONE person in the whole frame, Aga', p)
        self.assertNotIn('IDENTITY:', p)
        self.assertNotIn('Vera, a middle-aged', p)
        self.assertIn(', Vera, second woman', neg)
        self.assertLessEqual(len(p.split()), 650)
        self.assertEqual(self.m.kontrola_promptu(f), [])
        g = [x for x in self.m.F if self.m.klucz(x) == 'UJ11-35_START'][0]
        self.assertEqual(g[4], ['Aga', 'Vera'])

    def test_status_przyjecia_startu(self):
        for st in ('ZAAKCEPTOWANA (FC)', 'Z ZASTRZEŻENIEM (FC): x', 'Z ZASTRZEZENIEM', 'PRZYJETA: EVAL+FC'):
            self.assertTrue(self.m.STATUS_PRZYJETY.match(st.upper()), st)
        for st in ('KANDYDAT', 'ODRZUCONA', 'ZWROT'):
            self.assertFalse(self.m.STATUS_PRZYJETY.match(st.upper()), st)

    def test_meta_35_start_przyjety_i_przeprowadza_dry_run_konca(self):
        rel = self.m.TU + 'E01_SC10_UJ11-35_start_flash_v1.png'
        self.assertEqual(self.m.przyjety_start(rel, 'UJ11-35_START'), [])
        rc, out = uruchom(self.m, '--tylko', 'UJ11-35_KONIEC', '--przyjeta', 'UJ11-35_START=' + rel)
        self.assertEqual(rc, 0, out)
        self.assertIn('DRY-RUN', out)
        self.assertEqual(open(self.rej, 'rb').read(), self.rej0)

    def test_tryb_55_sufiks_r_bez_nadpisania_oryginalu(self):
        f = [x for x in self.m.F if self.m.klucz(x) == 'UJ11-36_START'][0]
        o = self.m.wyjscie(f, self.m.M55, 1)
        self.assertTrue(o.endswith('E01_SC10_UJ11-36_start_r1.png'))
        self.assertNotEqual(o, self.m.wyjscie(f, self.m.FLASH, 1))
        rc, out = uruchom(self.m, '--tylko', 'UJ11-36_START', '--model', '5.5', '--runda', '1')
        self.assertEqual(rc, 0, out)
        self.assertIn('_start_r1.png', out)
        self.assertEqual(open(self.rej, 'rb').read(), self.rej0)

    def test_style_bez_dodatniego_okna(self):
        self.assertNotIn('no window', self.m.STYLE)
        self.assertIn('window', self.m.NEG)

    def test_bramka_koniec_status_startu(self):
        import json, tempfile
        d = tempfile.mkdtemp(dir=os.path.join(REPO, 'media'))
        try:
            rel = os.path.relpath(os.path.join(d, 'st.png'), REPO)
            with open(os.path.join(REPO, rel), 'wb') as fh:
                fh.write(b'\x89PNGtest')
            sh = self.m.sha(rel)
            mp = os.path.join(REPO, rel[:-4] + '.meta.json')

            def meta(**k):
                m = {'id': 'UJ11-35_START', 'sha256': sh, 'status': 'KANDYDAT: czeka'}
                m.update(k)
                json.dump(m, open(mp, 'w'))
            self.assertTrue(self.m.przyjety_start(None, 'UJ11-35_START'))
            self.assertTrue(self.m.przyjety_start(rel + 'x', 'UJ11-35_START'))
            self.assertTrue(self.m.przyjety_start(rel, 'UJ11-35_START'))          # brak meta
            meta()
            self.assertTrue(self.m.przyjety_start(rel, 'UJ11-35_START'))          # KANDYDAT
            meta(status='')
            self.assertTrue(self.m.przyjety_start(rel, 'UJ11-35_START'))          # pusty
            meta(status='PRZYJETA: EVAL+FC', id='UJ11-26_START')
            self.assertTrue(self.m.przyjety_start(rel, 'UJ11-35_START'))          # inna para
            meta(status='PRZYJETA: EVAL+FC', sha256='0' * 64)
            self.assertTrue(self.m.przyjety_start(rel, 'UJ11-35_START'))          # SHA
            meta(status='ODRZUCONA')
            self.assertTrue(self.m.przyjety_start(rel, 'UJ11-35_START'))          # obcy status
            meta(status='PRZYJETA: EVAL+FC')
            self.assertEqual(self.m.przyjety_start(rel, 'UJ11-35_START'), [])
            meta()                                                                 # przez main: KANDYDAT = odmowa, bez sieci
            rc, out = uruchom(self.m, '--generuj', '--tylko', 'UJ11-35_KONIEC', '--przyjeta', 'UJ11-35_START=' + rel, '--limit-usd', '0.1')
            self.assertEqual(rc, 2)
            self.assertIn('KANDYDAT', out)
            self.assertIn('Nic nie wyslano', out)
        finally:
            import shutil
            shutil.rmtree(d, ignore_errors=True)
        self.assertEqual(open(self.rej, 'rb').read(), self.rej0)

    def test_koszt(self):
        k = self.m.kosztorys()
        self.assertAlmostEqual(k['flash_1x'], 0.36, places=3)
        self.assertAlmostEqual(k['flash_3x'], 1.08, places=3)


if __name__ == '__main__':
    unittest.main(verbosity=1)
