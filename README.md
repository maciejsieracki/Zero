# ZERO · kopia odzyskiwania OIT 16

Zacznij od [przekazania projektu](ZERO-HANDOFF/README.md) i [szkicu rozmowy T−5](ZERO-HANDOFF/T5-ROZMOWA.md). Starsze decyzje w plikach roboczych mogą być nieaktualne.

## Odtworzenie

Potrzebujesz Git, Python 3.9+, zstd i około 9 GB wolnego miejsca w systemie Linux. Pobierz wyłącznie tę gałąź do nowego katalogu. Z katalogu kopii uruchom skrypt do pustego katalogu roboczego.

```sh
git clone --depth=1 --single-branch --branch backup/zero-recovery-oit16-01 https://github.com/maciejsieracki/Zero.git zero-kopia
cd zero-kopia
sha256sum -c SHA256SUMS
python3 restore.py /workspace
```

Możesz zmienić cel na inny katalog. Część skryptów roboczych odnosi się do /workspace. Skrypt odtwarzający nie uruchamia żadnych skryptów projektu. Pomija identyczne pliki i zatrzymuje się przed kolizją. Weryfikuje sumy przed i po zapisie.

manifest.json przypisuje każdej ścieżce rozmiar, tryb i SHA-256. existing zawiera już obecne na GitHub obiekty wskazane przez identyfikator Git blob. parts zawiera jedną kopię każdej nowej treści w dzielonym strumieniu TAR Zstandard. Wszystko jest na tej gałęzi.

Zachowano też wyniki kontroli w polu control manifestu. Zachowano materiały robocze i kontrolne, również wersje odrzucone. Kopia nie oznacza zatwierdzenia materiałów. Wyłączono zależności instalowane lokalnie, pamięć podręczną, pliki sesji i techniczne dzienniki archiwizacji, robocze zrzuty YUV, odtwarzalne klatki renderu T5/P2K/frames oraz powtarzające się archiwa ZIP. Dodatkowe unikatowe wpisy z ZIP są w extras. Z historycznej notatki usunięto link do prywatnego czatu, a w kartach zastąpiono ścieżki dawnych sesji prefiksem ARCHIWUM. Szablony automatyzacji są wyłącznie archiwalne. Odtworzenie nie wymaga płatnych usług.
