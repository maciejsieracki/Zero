# GRAF-API-005-weryfikacja-UJ8-12-v2 (sesja graficzna, orkiestracja weryfikacji)

WYZWALACZ: nowa wersja klatki na claude/friendly-franklin-mn4e88, commit 80814d6 („poprawka UJ8-12 do ponownej weryfikacji”). Weryfikacja obrazów należy do sesji graficznej: polecenie właściciela 2026-12-10 i zgoda orkiestratora.
GOAL: klatka E01_SC07_UJ8-12_start_v2.png (SHA d7ad12c9…) ma niezależny werdykt CLEAR / BLOCK / WAIT, oparty na obrazie, potwierdzony przez osobny Final Control.
KONIEC: PRAWDA, gdy istnieją EVAL.md i FC.md z werdyktem punkt po punkcie według pełnego zakresu z ORKIESTRACJA_WERYFIKACJI.md §2, z porównaniem do bazy P01 (SHA 7afe329a…) w obszarze maski.
WĘZŁY: jeden Evaluator, potem osobny FC.
ALLOWLISTA: tylko media/grafika_api/2026-12-10_weryfikacja_UJ8-12_v2/.
BAZA ŹRÓDEŁ: claude/friendly-franklin-mn4e88 @ e573de6 lub nowszy (paczka 01 §3.4 po PORZADKI-sc7-sc8-02; drzwi według 17309b6).
REGUŁY PRZECIW SAMOOSZUKIWANIU: ORKIESTRACJA_WERYFIKACJI.md §4. Raport wykonawcy (.md przy klatce) czytamy dopiero po werdykcie. Kompletność paczki według DECYZJE 695da97: brak elementu = WAIT procesowy.
RUNDA: 1 (oceny; limit poprawek należy do wykonawcy klatki).
DEPLOY/PUSH: NIE WYKONANO
