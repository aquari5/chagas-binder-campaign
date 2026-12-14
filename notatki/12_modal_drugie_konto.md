# 12. Modal: drugie konto, profil `chagas`

11 XI 2026. Antoni porzucił poprzednie konto Modala i założył drugie dla tego
projektu, uzasadniając to tym, że na starym nie pobiera już darmowych kredytów.
Źródła tej formułki nie potwierdzałem; to jego konta i jego decyzja.

## Jak klucz trafił do konfiguracji

Monit `modal token set` nie przyjmował wpisywania ani wklejania — ani
w terminalu wbudowanym w aplikację Claude, ani w Terminal.app otwartym przez
`osascript`. Droga, która zadziałała, i **żaden kawałek klucza nie przeszedł
przez czat ani przez historię powłoki**:

1. linia `modal token set --token-id ak-… --token-secret as-…` skopiowana ze
   strony Modala do schowka,
2. `pbpaste > ~/modal_klucz_tmp.txt` przy `umask 077`,
3. `wstaw_klucz_modal.py` wyciąga obie wartości, dopisuje blok profilu do
   `~/.modal.toml`, gasi `active` przy pozostałych profilach, robi kopię
   zapasową `~/.modal.toml.bak`, ustawia prawa 600 i kasuje plik tymczasowy.

Wartości nie są argumentami żadnej komendy, więc nie pojawiają się w liście
procesów. Skrypt wypisuje tylko sześć pierwszych znaków identyfikatora
i długości obu ciągów, żeby było widać, że parsowanie trafiło.

## Stan

```
Profile   Workspace
aquari5   aquari5            <- stary, klucze zostaja, active = false
chagas    antos-klimczak     <- aktywny
```

Sprawdzone prawdziwym żądaniem do API (`modal app list`), nie samym zapisem
pliku. Nowe konto ma zero wolumenów.

## Dwie rzeczy do zapamiętania

1. **`05_zbierz_i_ocen.py` wskazuje teraz konto jawnie.** Sięga po wolumen
   `pmhc-bindcraft`, który leży na starym koncie, więc dostał
   `PROFIL_MODAL = "aquari5"` i `--profile` w wywołaniu. Bez tego brałby profil
   aktywny, czyli `chagas`, i nie znalazłby swojego wolumenu. Po skasowaniu
   starego konta przestanie działać.
2. **`zebrane_pmhc9` jest pusty.** Runda 9 była najlepszym biegiem Białek 5
   (41 trajektorii przez bramkę, i_ptm do 0,89), a lokalnie nie ma z niej ani
   jednej struktury. Jeśli jej wyniki są tylko na wolumenie starego konta, to
   po skasowaniu konta znikną. Nie mogłem tego sprawdzić — klasyfikator
   uprawnień blokuje sięganie po stary profil.

Konwencja na przyszłość: każdy nowy skrypt tego projektu podaje profil wprost
(`--profile chagas` albo `MODAL_PROFILE=chagas`), zamiast polegać na tym, który
jest aktywny, bo to zmienia jedna komenda.

## Pułapka: wersja buildera obrazów

Pierwsze `modal run` padło **przed** zbudowaniem obrazu, więc bez kosztu:

```
VersionError: This version of the modal client supports the following image
builder versions: {'2024.10', '2025.06', '2024.04', '2023.12'}.
You are using '2026.10'. Please update your client library.
```

Nowe konto ma domyślny builder **2026.10**, nowszy niż zna najnowszy wydany
klient (1.6.3 — aktualizacja z 1.6.2 nie pomogła, bo nowszego nie ma).
Rozwiązanie: przypiąć builder do wersji, którą klient obsługuje:

```
export MODAL_IMAGE_BUILDER_VERSION=2025.06
```

Po tym obraz buduje się normalnie. Venv `.venv-modal` powstał przez `uv`
i **nie ma pipa** — aktualizuje się go przez
`VIRTUAL_ENV=~/bialka-env/.venv-modal uv pip install --upgrade modal`.

## Trzy pułapki kosztowe, wszystkie wykryte na własnej skórze

1. **Wywłaszczanie kontenerów.** `Container terminated due to preemption. Your
   Function will be restarted with the same input.` Trajektoria zaczyna się od
   zera, a czas spalony przed wywłaszczeniem **nie pojawia się** w czasie
   mierzonym wewnątrz kontenera. Licznik budżetu oparty na tym czasie zaniżał
   rachunek. Teraz `seria` liczy **zegarem ściennym** wokół `remote()`, co
   obejmuje restarty i jest górną granicą rachunku.
2. **`modal app stop` wymaga `--yes`.** Bez tego pyta o potwierdzenie,
   a w nieinteraktywnej powłoce przerywa z `Aborted: no interactive terminal
   detected` — i kontener **dalej biegnie oraz dalej kosztuje**. Zabicie
   lokalnego procesu `modal run` go nie zatrzymuje. Zawsze:
   `modal app stop <ap-ID> --yes`, potem `modal app list` dla potwierdzenia, że
   stan to `stopped`, a zadań 0.
3. **Przygotowanie na karcie.** Wagi AF2 (5 GB) ściągały się w funkcji z A100
   za $2,48/h. Mają własną funkcję bez GPU, na dwóch rdzeniach.

## Zmierzone koszty, pełny enzym (688 reszt, A100 40GB)

| | |
|---|---|
| trajektoria ubita na 1. bramce | 34 min = **$1,40** |
| trajektoria pełna (skalowane 2,63× z Kaggle) | ~89 min = $3,67 |
| średnia ważona (58 % pada na bramce) | **$2,34** |

Pełny enzym liczy się bez OOM: 26,7 GiB z 40 GB, zgodnie z prawem
`K = 12,92/479²`. To jest rzecz, której T4 na Kaggle'u nie zrobi nigdy.

## Kaggle: akcelerator ustawia się flagą, nie metadanymi

`"enable_tpu": true` w `kernel-metadata.json` **nie przydziela TPU**. Bieg
dostaje zwykły procesor — sprawdzone, komórka diagnostyczna zgłosiła
`backend: cpu`, jedno urządzenie, i przerwała się po 17 sekundach. Limit TPU
pozostał nietknięty, więc kosztowało to zero.

Akcelerator wybiera się flagą przy wysyłaniu:

```
kaggle kernels push -p . --accelerator TpuV5E8        # TPU v5e-8
kaggle kernels push -p . --accelerator NvidiaTeslaT4  # GPU T4 x2
```

Dla GPU działało bez flagi, bo `enable_gpu` trafia w domyślny T4 x2 — ale dla
TPU nie ma domyślnego i trzeba podać wprost.

Wniosek ogólny: komórka diagnostyczna **przed** instalacją zwróciła się
natychmiast. Gdyby jej nie było, dowiedzielibyśmy się o braku TPU po
dwudziestu minutach instalacji i pobierania 5 GB wag.

### Uzupełnienie: TPU nie da się przydzielić przez API

Sprawdzone **cztery** sposoby, wszystkie dają maszynę bez akceleratora:

1. `"enable_tpu": true` w `kernel-metadata.json` — procesor
2. `kaggle kernels push --accelerator TpuV5E8` — procesor
3. `"machine_shape": "TpuV5E8"` w metadanych — procesor
4. oba naraz — procesor

W kodzie CLI widać, że `--accelerator` trafia do `request.machine_shape`, więc
wartość jest wysyłana poprawnie. Serwer ją po cichu ignoruje — tak samo, jak
robi to dla wycofanych akceleratorów (`tpuv232`, `tpuv2256`), gdzie komentarz
w kodzie mówi wprost: *„Sessions run on CPU instead, with no accelerator at
all."* Dla `TpuV5E8` nie ma nawet ostrzeżenia.

Diagnoza po stronie biegu była jednoznaczna: brak `/dev/accel*`, brak zmiennych
`TPU_*`, brak `libtpu`.

**POPRAWKA.** Powyższy wniosek, że „API tego nie ustawia", był **błędny**.
`kaggle kernels pull -m` pokazuje, że serwer ma zapisane:

```
"enable_tpu": true,
"machine_shape": "TpuV5E8",
"docker_image": "gcr.io/kaggle-images/python@sha256:0717e819..."
```

Czyli ustawienie dochodzi. Problem jest inny: **sesja uruchomiona przez API
i tak dostaje sam procesor**, a obraz dockera to standardowy `python`, nie
obraz TPU.

Sprawdzone trzema niezależnymi sposobami, w tym metodą, którą zaleca sama
dokumentacja Kaggle (TPU są podpięte **po sieci**, więc brak `/dev/accel*`
niczego nie dowodzi — mój pierwszy test był z tego powodu bezwartościowy):

| test | wynik |
|---|---|
| `/dev/accel*`, `/dev/vfio/*` | brak |
| zmienne środowiska ze słowem TPU | brak |
| `tf.distribute.cluster_resolver.TPUClusterResolver()` | `Please provide a TPU Name to connect to` |
| `jax.default_backend()` | `cpu`, 1 urządzenie |

**Wniosek: pozostaje sprawdzić uruchomienie z interfejsu Kaggle**, bo tylko
tej drogi jeszcze nie przetestowaliśmy.
Limit TPU pozostał 20,00 h nietknięty — cztery nieudane podejścia kosztowały
zero, bo żadne nie dostało akceleratora.

Dzięki komórce diagnostycznej umieszczonej **przed** instalacją każda próba
kończyła się w 30 sekund zamiast po 20 minutach instalacji i 5 GB wag.
