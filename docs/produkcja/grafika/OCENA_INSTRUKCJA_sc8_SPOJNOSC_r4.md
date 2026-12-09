# Ocena: INSTRUKCJA-sc8-SPOJNOSC (cc2826c), r4

**Werdykt: FAIL (pkt 1).**

| Pkt | Wynik |
|---|---|
| 1 | **NIE**. URL i plik są te same co w §0.6, nikt nie każe robić B2. Tekst nie jest jednak dosłowny, opis niżej. |
| 2 | TAK. B2 „ZASTĄPIONY” jest w briefie 5.0, nagłówku B2, A0.5 i instrukcji. `check`: DIFF = 0. |
| 3 | TAK. Skrypt: bloki 19–29 dołączają `M10_mirrored` (URL = 200). Wyniku B2 i `BAZA_kuchnia` nie ma w żadnym „Dołącz”, poza śladem „było”. |
| 4 | TAK. 14 promptów ma dopisek „the kitchen of the attached M10_mirrored image (already mirrored — use as is)”, wiernie jak w paczce 3.5–3.8. Bez nowych negacji. Układ zgadza się z kartą P2 i §0.6, pkt 3. |
| 5 | TAK. D2 i „PRZYJĘTY” to własne statusy z nagłówków, nie dziedziczą po B2. Domknięcie: 21 klatek + B2 = 22 = tabela B. |
| 6 | TAK. Zmiany są tylko w (a)–(d). Bez sekretów. |
| 7 | TAK. Kolejność: B1 → `M10_mirrored` → 4 eksporty → 10 klatek → tabela A (bez B1). Bez sprzeczności. |

## Pkt 1: pkt 3 (2) ≠ §0.6

W pkt 3 brakuje:
- kroku 3 z §0.6: sprawdzić, że kuchenka i lodówka są z LEWEJ, a stół i okno ze zlewem z PRAWEJ, inaczej zacząć od nowa. Chroni przed podwójnym odbiciem (L2);
- „(no crop, no resize, no colour change)”;
- „never the original M10 file”;
- SHA-256 w raporcie.

## Poprawka

W pkt 3 (2) wkleić dosłownie kroki 1–4 i zdanie końcowe „Kitchen base — one rule” z §0.6 paczki.

## Uwagi (poza ECHO-239)

- Brief §4.2, l. 128 i 132: „obraz B2” i „KA (ogólny jak B2)”. Zalecam „`M10_mirrored`; KA ok. 1,5 m dalej (karta P2)”.
- Brief §0 pkt 2: „B1, B2, 1–45”.
