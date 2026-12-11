"""Testy bramki i specyfikacji sc. 9 (UJ13). Bez sieci, 0 USD.  Uruchomienie: python3 -I media/E01_sc9/test_sc9.py"""
import copy, io, json, os, re, sys, unittest, warnings
warnings.simplefilter('ignore', ResourceWarning)
from unittest import mock

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import bramka_sc9 as B9           # noqa: E402
import zbuduj_spec_sc9 as Z       # noqa: E402

BR = B9.BR


class Spec(unittest.TestCase):
    def test_kontrole_bez_bledow(self):
        err, s_mont, s_plan = Z.kontrole()
        self.assertEqual(err, [])
        self.assertAlmostEqual(s_mont, 57.0)
        self.assertEqual(s_plan, 57)

    def test_dwanascie_klipow_61_s(self):
        self.assertEqual(len(Z.C), 12)
        self.assertEqual(sum(c['gen'] for c in Z.C), 61)
        self.assertAlmostEqual(61 * Z.USD_S, 4.1175)

    def test_spec_na_dysku_zgodny_z_budowa(self):
        nowy = Z.buduj()
        stary = json.load(open(os.path.join(H, Z.OUT), encoding='utf-8'))['clips']
        self.assertEqual(json.loads(json.dumps(nowy)), stary)

    def test_parametry_tanie_flash_480p_bez_dzwieku_z_generatora(self):
        for k in Z.buduj():
            self.assertEqual((k['model'], k['resolution'], k['fps'], k['generate_audio']),
                             ('dreamina-seedance-2-5-flash-261115', '480p', 24, False))
            self.assertEqual(k['okna_ust_s'], [])
            self.assertEqual(k['kwestie'], [])

    def test_prompty_limit_slow_wiek_jezyk(self):
        for c in Z.C:
            p = Z.prompt(c)
            self.assertLessEqual(len(p.split()), 650, c['id'])
            self.assertIsNone(re.search(r'\b\d+[- ]?years?[- ]?old\b|\bage[d]? \d+', p, re.I), c['id'])
            self.assertIsNone(re.search(r'norwegian|english', p, re.I), c['id'])
            self.assertTrue('MOUTH RULE' in p or 'Nobody speaks' in p, c['id'])

    def test_tryb_klatek_tylko_uj13_10(self):
        self.assertEqual([c['id'] for c in Z.C if c['koniec']], ['UJ13-10'])

    def test_audio_sc9_istnieje_i_sha(self):
        self.assertTrue(os.path.isfile(os.path.join(B9.REPO, Z.AUDIO)))
        self.assertEqual(Z.sha256_pliku(Z.AUDIO), Z.AUDIO_SHA)
        self.assertTrue(os.path.isfile(os.path.join(B9.REPO, Z.AUDIO.replace('.flac', '.mp3'))))

    def test_brak_sekretow(self):
        for f in ('zbuduj_spec_sc9.py', 'bramka_sc9.py', Z.OUT):
            t = open(os.path.join(H, f), encoding='utf-8').read()
            self.assertIsNone(re.search(r'(sk-|ark-|api[_-]?key\s*[:=]\s*[\'"][A-Za-z0-9]{12,})', t, re.I), f)
            for m in re.finditer(r'Bearer\s+(\S+)', t):
                self.assertTrue(m.group(1).startswith('proxy-injected'), f)


class Bramka(unittest.TestCase):
    def test_wszystkie_13_klatek_maja_odbior(self):
        self.assertEqual(len(B9.ODBIORY9), 13)
        for (uid, rola) in B9.ODBIORY9:
            ok, w = B9.odbior(uid, rola)
            self.assertTrue(ok, w)

    def test_wszystkie_klipy_przechodza_bramke(self):
        for k in Z.buduj():
            self.assertEqual(B9.bramka(k), [], k['id'])

    def test_stara_bramka_nie_zna_sc9(self):
        ok, _ = BR.odbior('UJ13-01', 'start')
        self.assertFalse(ok)

    def test_klatka_spoza_listy(self):
        ok, w = B9.odbior('UJ13-03', 'koniec')
        self.assertFalse(ok)
        self.assertIn('bez odbioru', w)

    def test_klip_trybu_klatek_wymaga_koniec(self):
        k = {'id': 'UJ13-10', 'tryb_klatek': 'pierwsza + ostatnia'}
        with mock.patch.dict(B9.ODBIORY9):
            del B9.ODBIORY9[('UJ13-10', 'koniec')]
            self.assertTrue(any('koniec' in p for p in B9.bramka(k)))

    def test_zmieniony_plik_zla_suma(self):
        with mock.patch.object(BR, 'sha256', return_value='0' * 64):
            ok, w = B9.odbior('UJ13-01', 'start')
        self.assertFalse(ok)
        self.assertIn('SHA pliku', w)

    def test_zly_przypiety_sha(self):
        w2 = copy.deepcopy(B9.ODBIORY9)
        w2[('UJ13-01', 'start')]['sha256'] = 'f' * 64
        with mock.patch.object(B9, 'ODBIORY9', w2):
            ok, w = B9.odbior('UJ13-01', 'start')
        self.assertFalse(ok)

    def test_sha_nie_w_zrodle(self):
        w2 = copy.deepcopy(B9.ODBIORY9)
        w2[('UJ13-01', 'start')]['zrodlo'] = B9.M('E01_SC09_UJ13-06_start_v2')   # meta innej klatki
        with mock.patch.object(B9, 'ODBIORY9', w2):
            ok, w = B9.odbior('UJ13-01', 'start')
        self.assertFalse(ok)

    def test_log_wymaga_rekordu_o_tym_samym_pliku(self):
        w2 = copy.deepcopy(B9.ODBIORY9)
        w2[('UJ13-05', 'start')]['plik'] = B9.S + 'E01_SC09_UJ13-05_start_v2.png'   # inny plik, ten sam wpis
        with mock.patch.object(B9, 'ODBIORY9', w2):
            ok, w = B9.odbior('UJ13-05', 'start')
        self.assertFalse(ok)

    def test_rola_z_nazwy(self):
        w2 = copy.deepcopy(B9.ODBIORY9)
        w2[('UJ13-10', 'koniec')]['plik'] = w2[('UJ13-10', 'start')]['plik']
        with mock.patch.object(B9, 'ODBIORY9', w2):
            ok, w = B9.odbior('UJ13-10', 'koniec')
        self.assertFalse(ok)

    def test_ten_sam_sha_dla_dwoch_klatek(self):
        w2 = copy.deepcopy(B9.ODBIORY9)
        w2[('UJ13-12', 'start')].update(plik=w2[('UJ13-08', 'start')]['plik'], sha256=w2[('UJ13-08', 'start')]['sha256'],
                                         zrodlo=w2[('UJ13-08', 'start')]['zrodlo'])
        w2[('UJ13-12', 'start')]['stan'] = 'UJ13-12 START'
        with mock.patch.object(B9, 'ODBIORY9', w2):
            ok, w = B9.odbior('UJ13-12', 'start')
        self.assertFalse(ok)

    def test_werdykt_fail_blokuje(self):
        wiersz = ['UJ13-01 START', '`E01_SC09_UJ13-01_start_v2.png`', 'FAIL']
        with mock.patch.object(B9, 'wiersz_stanu', return_value=wiersz):
            ok, w = B9.odbior('UJ13-01', 'start')
        self.assertFalse(ok)
        self.assertIn('werdykt', w)

    def test_werdykt_zwrot_i_brak_wiersza(self):
        for wiersz in (['UJ13-01 START', '`E01_SC09_UJ13-01_start_v2.png`', 'ZWROT'], None):
            with mock.patch.object(B9, 'wiersz_stanu', return_value=wiersz):
                ok, _ = B9.odbior('UJ13-01', 'start')
            self.assertFalse(ok)

    def test_inny_plik_w_stanie(self):
        wiersz = ['UJ13-01 START', '`E01_SC09_UJ13-01_start_v1.png`', 'PASS']
        with mock.patch.object(B9, 'wiersz_stanu', return_value=wiersz):
            ok, w = B9.odbior('UJ13-01', 'start')
        self.assertFalse(ok)

    def test_brak_zamkniecia_echo(self):
        with mock.patch.object(B9, 'naglowki_echo', return_value={'ECHO-304'}):
            ok, w = B9.odbior('UJ13-01', 'start')
        self.assertFalse(ok)
        self.assertIn('ECHO-312', w)

    def test_brak_echo_decyzji_przyjecia(self):
        ech = B9.naglowki_echo() - {'ECHO-296'}
        with mock.patch.object(B9, 'naglowki_echo', return_value=ech):
            ok, w = B9.odbior('UJ13-05', 'start')
        self.assertFalse(ok)
        self.assertIn('ECHO-296', w)

    def test_blokada_twarda(self):
        with mock.patch.dict(B9.BLOKADY_TWARDE, {'UJ13-09': 'test'}):
            self.assertTrue(any('twarda' in p for p in B9.bramka({'id': 'UJ13-09', 'tryb_klatek': 'pierwsza'})))

    def test_blokada_karty_a02(self):
        with mock.patch.object(BR, 'blokady_karty', return_value={'UJ13-02': 'karta w. 1: test'}):
            self.assertTrue(any('blokada karty' in p for p in B9.bramka({'id': 'UJ13-02', 'tryb_klatek': 'pierwsza'})))

    def test_plik_klatki_nie_jest_odrzuconym_wariantem(self):
        # odrzucone wersje (SC9_STAN / DECYZJE): UJ13-10 START v2, UJ13-07 `_lokalny_v2`, UJ13-11 `_v2_lokalny` bez v2
        zle = {'E01_SC09_UJ13-10_start_v2.png', 'E01_SC09_UJ13-07_start_flash_v1_lokalny_v2.png',
               'E01_SC09_UJ13-11_start_v2_lokalny.png', 'E01_SC09_UJ13-08_start_v1.png'}
        for w in B9.ODBIORY9.values():
            self.assertNotIn(os.path.basename(w['plik']), zle)


class Generator(unittest.TestCase):
    def spec(self):
        return {'clips': Z.buduj()}

    def test_bez_ID_nic_nie_startuje(self):
        with mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')):
            with self.assertRaises(SystemExit) as e:
                Z.generuj(self.spec(), [], 1.0)
        self.assertIn('jawnych ID', str(e.exception))

    def test_nieznane_ID(self):
        with self.assertRaises(SystemExit):
            Z.generuj(self.spec(), ['UJ8-01'], 1.0)

    def test_odmowa_bramki_kod_2_przed_siecia(self):
        with mock.patch.object(B9, 'odbior', return_value=(False, 'UJ13-05 start: test')), \
             mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')), \
             mock.patch('urllib.request.urlretrieve', side_effect=AssertionError('siec!')), \
             mock.patch('sys.stdout', new_callable=io.StringIO):
            with self.assertRaises(SystemExit) as e:
                Z.generuj(self.spec(), ['UJ13-05'], 5.0)
        self.assertEqual(e.exception.code, 2)

    def test_limit_kosztu(self):
        with mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')):
            with self.assertRaises(SystemExit) as e:
                Z.generuj(self.spec(), ['UJ13-09'], 0.40)        # 7 s = 0,4725 USD
        self.assertIn('limit', str(e.exception))

    def test_main_bez_generuj_nie_importuje_sieci_i_nie_wola_generuj(self):
        with mock.patch.object(Z, 'generuj', side_effect=AssertionError('generuj!')), \
             mock.patch('sys.argv', ['x']), mock.patch('sys.stdout', new_callable=io.StringIO):
            Z.main()

    def test_generuj_bez_limitu_odmowa(self):
        with mock.patch.object(Z, 'generuj', side_effect=AssertionError('generuj!')), \
             mock.patch('sys.argv', ['x', '--generuj', 'UJ13-05']), mock.patch('sys.stdout', new_callable=io.StringIO):
            with self.assertRaises(SystemExit) as e:
                Z.main()
        self.assertIn('--limit-usd', str(e.exception))

    def test_sufiks_zly_format_odmowa_przed_siecia(self):
        for z in ('r2', '_r0', '_r10', '_x', ''):
            with mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')):
                with self.assertRaises(SystemExit) as e:
                    Z.generuj(self.spec(), ['UJ13-06'], 1.0, z)
            self.assertIn('--sufiks', str(e.exception))

    def test_sufiks_istniejacy_plik_odmowa_bez_nadpisania(self):
        with mock.patch('os.path.exists', return_value=True), \
             mock.patch('urllib.request.urlopen', side_effect=AssertionError('siec!')):
            with self.assertRaises(SystemExit) as e:
                Z.generuj(self.spec(), ['UJ13-06'], 1.0, '_r2')
        self.assertIn('juz istnieje', str(e.exception))

    def test_dopisek_tylko_przy_sufiksie(self):
        k = [x for x in self.spec()['clips'] if x['id'] == 'UJ13-06'][0]
        self.assertEqual(Z.tekst_klipu(k), k['prompt_en']['ANIME'])
        self.assertIn('exactly ONE phone', Z.tekst_klipu(k, '_r2'))
        k5 = [x for x in self.spec()['clips'] if x['id'] == 'UJ13-05'][0]
        self.assertEqual(Z.tekst_klipu(k5, '_r2'), k5['prompt_en']['ANIME'])

    def test_main_przekazuje_sufiks(self):
        with mock.patch.object(Z, 'generuj') as g, \
             mock.patch('sys.argv', ['x', '--generuj', 'UJ13-06', '--sufiks', '_r2', '--limit-usd', '0.35']), \
             mock.patch('sys.stdout', new_callable=io.StringIO):
            Z.main()
        self.assertEqual(g.call_args[0][3], '_r2')

    def test_brak_przelacznika_audio_z_generatora(self):
        src = open(os.path.join(H, 'zbuduj_spec_sc9.py'), encoding='utf-8').read()
        self.assertNotIn('audio-echo218', src)
        self.assertIn("'generate_audio': False", src)


if __name__ == '__main__':
    unittest.main(verbosity=1)
