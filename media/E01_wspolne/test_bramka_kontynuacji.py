"""Testy twardej bramki kontynuacji (ECHO-388). Bez sieci, 0 USD. Uruchomienie: python3 -I media/E01_wspolne/test_bramka_kontynuacji.py"""
import json, os, sys, tempfile, unittest
from unittest import mock

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import bramka_kontynuacji as BK  # noqa: E402


class Kontynuacja(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.t = self.d.name
        self.ost = os.path.join(self.t, 'ostatnia.png')
        open(self.ost, 'wb').write(b'ostatnia dobra klatka')
        self.sha = BK.sha256(self.ost)
        self.rej = os.path.join(self.t, 'rej.json')
        self.log = os.path.join(self.t, 'log.jsonl')

    def tearDown(self):
        self.d.cleanup()

    def zapisz(self, klipy):
        json.dump({'klipy': klipy}, open(self.rej, 'w'))

    def wpis(self, **kw):
        w = {'rodzaj': 'kontynuacja', 'poprzednie': 'UJ8-01', 'ostatnia_klatka_plik': 'ostatnia.png', 'ostatnia_klatka_sha256': self.sha}
        w.update(kw)
        return w

    def _b(self, cid, pk, zmiana):
        with mock.patch.object(BK, 'REPO', self.t):
            p, w = BK.klip(cid, pk, zmiana, self.rej, self.t, self.t)
            if not p:
                BK.zapisz_wyjatki([w] if w else [], self.log)
            return p

    def test_brak_wpisu_odmowa(self):
        self.zapisz({})
        self.assertTrue(self._b('UJ8-02', 'ostatnia.png', None))

    def test_zgodny_sha_przechodzi_bez_logu(self):
        self.zapisz({'UJ8-02': self.wpis()})
        self.assertEqual(self._b('UJ8-02', 'ostatnia.png', None), [])
        self.assertFalse(os.path.exists(self.log))

    def test_inny_sha_pierwszej_klatki_odmowa(self):
        open(os.path.join(self.t, 'inna.png'), 'wb').write(b'inna klatka')
        self.zapisz({'UJ8-02': self.wpis()})
        p = self._b('UJ8-02', 'inna.png', None)
        self.assertTrue(p and 'SHA pierwszej klatki' in p[0])

    def test_brak_pierwszej_klatki_odmowa(self):
        self.zapisz({'UJ8-02': self.wpis()})
        self.assertTrue(self._b('UJ8-02', None, None))
        self.assertTrue(self._b('UJ8-02', 'nie_ma.png', None))

    def test_rejestr_z_innym_sha_pliku_odmowa(self):
        self.zapisz({'UJ8-02': self.wpis(ostatnia_klatka_sha256='a' * 64)})
        self.assertTrue(self._b('UJ8-02', 'ostatnia.png', None))

    def test_jawna_zmiana_sceny_przechodzi_i_trafia_do_logu(self):
        self.zapisz({})
        self.assertEqual(self._b('UJ8-02', None, 'zmiana widoku: kamera z korytarza do kuchni'), [])
        w = json.loads(open(self.log).read().strip())
        self.assertEqual(w['id'], 'UJ8-02')
        self.assertIn('kuchni', w['uzasadnienie'])

    def test_zmiana_bez_uzasadnienia_odmowa(self):
        self.zapisz({})
        self.assertTrue(self._b('UJ8-02', None, 'krotko'))
        self.assertTrue(self._b('UJ8-02', None, ''))

    def test_wpis_zmiany_w_rejestrze(self):
        self.zapisz({'UJ8-02': {'rodzaj': 'zmiana_sceny_widoku', 'uzasadnienie': 'nowa scena: laboratorium po cieciu'}})
        self.assertEqual(self._b('UJ8-02', None, None), [])

    def test_start_zlecenia_odmowa_bez_zmiany_i_przejscie_z_parametrem(self):
        self.zapisz({'UJ8-02': self.wpis()})
        self.assertTrue(BK.start_zlecenia('UJ8-02_START', None, self.rej)[0])
        self.assertTrue(BK.start_zlecenia('UJ8-77_START', None, self.rej)[0])
        self.assertEqual(BK.start_zlecenia('UJ8-02_START', 'zmiana sceny i widoku: nowe wnetrze', self.rej)[0], [])
        self.assertEqual(BK.start_zlecenia('UJ8-02_KONIEC', None, self.rej)[0], [])

    def test_argument_zmiany(self):
        self.assertIsNone(BK.argument_zmiany(['--generuj']))
        self.assertEqual(BK.argument_zmiany(['--zmiana-sceny-widoku', 'abc']), 'abc')

    def test_generuj_sc7_bez_wpisu_kod2_zero_sieci(self):
        import importlib.util
        s = importlib.util.spec_from_file_location('z7', os.path.join(H, '..', 'E01_sc7', 'zbuduj_spec_sc7.py'))
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        spec = json.load(open(os.path.join(H, '..', 'E01_sc7', 'spec_sc7_flash480.json'), encoding='utf-8'))
        with mock.patch.object(BK, 'REJESTR', self.rej), mock.patch.object(sys, 'argv', ['x']), \
             mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')) as u, self.assertRaises(SystemExit) as e:
            self.zapisz({})
            m.generuj(spec, ['UJ8-04'], 99.0, False)
        self.assertEqual(e.exception.code, 2)
        u.assert_not_called()


if __name__ == '__main__':
    unittest.main()
