#!/usr/bin/env python3
"""Podglad sceny 5 v3 z muzyka wg ECHO-173 (50% / 30% / 50%): nakladka na
media/muzyka/E01/podglad/miks_muzyka_pod_scene.py (ten sam pomiar i kontrola), z innymi poziomami obwiedni:
przed pierwsza i po ostatniej kwestii 50% dotychczasowej pelnej glosnosci (ECHO-165: -12,7 dB wzgl. pliku muzyki),
pod dialogiem 30%. Rampy 0,5 s i fade 2 s bez zmian. Wywolanie jak skryptu bazowego, --pelna-db = poziom 50%.
Po zmiksowaniu poprawia w JSON opis zasady i dopisuje zmierzona roznice 50->30.
Uruchamiac z katalogu repozytorium: python3 -I media/blokP1/montaz/miks_muzyka_S5_v3.py --scena ... (patrz baza)"""
import importlib.util, json, os, sys
import numpy as np
BAZA = 'media/muzyka/E01/podglad/miks_muzyka_pod_scene.py'
spec = importlib.util.spec_from_file_location('miks', BAZA); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
SRODEK = 0.3 / 0.5      # 30% wzgledem 50% (amplituda) = -4,44 dB


def obwiednia(n, sr, pierwsza, ostatnia, pelna_db, rampa, fade_in, fade_out):
    t = np.arange(n) / sr
    pelna = 10 ** (pelna_db / 20)
    duck = np.ones(n)
    a, b = pierwsza - rampa, pierwsza
    c, d = ostatnia, ostatnia + rampa
    duck[(t >= b) & (t < c)] = SRODEK
    k = (t >= a) & (t < b); duck[k] = 1 - (1 - SRODEK) * (t[k] - a) / rampa
    k = (t >= c) & (t < d); duck[k] = SRODEK + (1 - SRODEK) * (t[k] - c) / rampa
    dlug = n / sr
    fade = np.clip(t / fade_in, 0, 1) * np.clip((dlug - t) / fade_out, 0, 1)
    return pelna * duck * fade


m.obwiednia = obwiednia
m.main()
a = sys.argv; wy = a[a.index('--wyjscie') + 1]; pel = float(a[a.index('--pelna-db') + 1])
jp = os.path.splitext(wy)[0] + '.json'; r = json.load(open(jp))
r['zasada'] = ('ECHO-173: 50% (-6,02 dB wzgl. dotychczasowej pelnej -12,7 dB) do pierwszej kwestii, 30% (-10,46 dB) od poczatku '
               'pierwszej do konca ostatniej, 50% po ostatniej; rampy 0,5 s')
r['obwiednia']['pelna_dB_wzgledem_pliku_muzyki'] = None
r['obwiednia']['poziom_50proc_dB_wzgledem_pliku_muzyki'] = pel
r['obwiednia']['srodek_dB'] = round(pel + 20 * np.log10(SRODEK), 2)
s = r['poziomy_muzyki_krotkoterminowe']['srodek']
s['ta_sama_muzyka_przy_50proc_S_LUFS_mediana'] = s.pop('ta_sama_muzyka_przy_100proc_S_LUFS_mediana')
s['roznica_50_vs_30_dB'] = s.pop('roznica_100_vs_50_dB')
r['oczekiwane'] = {'roznica_50_vs_30_dB': round(-20 * np.log10(SRODEK), 2), 'tolerancja_dB': 0.2}
json.dump(r, open(jp, 'w'), ensure_ascii=False, indent=1)
print('roznica 50->30 (LUFS):', s['roznica_50_vs_30_dB'], ' odczytana z pliku:', r['roznica_odczytana_dB'])
