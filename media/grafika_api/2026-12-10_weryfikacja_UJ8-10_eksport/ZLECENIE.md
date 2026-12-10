# GRAF-API-014-weryfikacja-UJ8-10-eksport (sesja graficzna)

WYZWALACZ: heartbeat 15 min, 2026-12-10 16:49. Nowe commity na claude/friendly-franklin-mn4e88 @ 58d25c0: 16bddfd (publikacja eksportu HD UJ8-10 v2) i c04f983 (poprawione bajty PNG tego eksportu).
GOAL: eksport `eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png` (wersja z c04f983) ma niezależny werdykt CLEAR / WAIT / BLOCK, potwierdzony przez osobny FC na tych samych bajtach (SHA-256).
KONIEC: PRAWDA, gdy istnieją EVAL.md i FC.md z tym samym SHA-256 PNG. Kryteria jak w GRAF-API-006 węzeł b: eksport = Lanczos z przyjętego oryginału UJ8-10 (P01), skala ≤ ×1,5, bez zmiany treści, paczka według 695da97 (bez SHA dla plików .md).
ALLOWLISTA: tylko ten katalog. RUNDA: 1. DEPLOY/PUSH: NIE WYKONANO

## RUNDA 2 (heartbeat 17:21): ponowny push eksportu
Wyzwalacz: commit f2aa429 („przywróć pełny eksport HD UJ8-10 po GRAF-API-014”). GOAL i kryteria bez zmian. Ocena dotyczy bajtów z f2aa429. Evaluator i FC muszą wskazać ten sam SHA-256. Licznik: eksport nie ma licznika przebiegów generacji; to runda 2 oceny.

## RUNDA 3 (heartbeat 18:09): poprawka metadanych
Wyzwalacz: commit 171aca7 („popraw historię odbioru w metadanych po FC r2”). Zakres: sprawdzić, że PNG ma te same bajty co w f2aa429 (SHA eed8e95e…b474) oraz że MANIFEST i .md nie zawierają już fałszywych wpisów PASS Evaluatora i FC. Jeśli oba warunki są spełnione, eksport dostaje CLEAR.
