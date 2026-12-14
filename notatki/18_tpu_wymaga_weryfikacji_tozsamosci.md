# 18. TPU na Kaggle wymaga WERYFIKACJI TOŻSAMOŚCI. Dziesięć prób w ślepą uliczkę

15 XI 2026. Siedem podejść, limit TPU po wszystkich: **20,00 h nietknięte**.

## Co miało z tego być

20 h tygodniowo, zużyte zero, osiem układów po 16 GB o przepustowości pamięci
819 GB/s wobec 320 GB/s w T4 — a AF2 jest ograniczony pamięcią. Potencjalnie
160 godzin układu tygodniowo wobec 58 z limitu GPU.

## Czego próbowaliśmy

| # | sposób | wynik |
|---|---|---|
| 1 | `"enable_tpu": true` w metadanych | procesor |
| 2 | `push --accelerator TpuV5E8` | procesor |
| 3 | `"machine_shape": "TpuV5E8"` | procesor |
| 4 | oba naraz | procesor |
| 5–6 | powtórki z lepszą diagnostyką | procesor |
| 7 | **uruchomienie z interfejsu Kaggle** | procesor |

## Dowód, że to nie wina ustawienia

`kaggle kernels pull -m` pokazuje po stronie serwera:

```
"enable_tpu": true,
"machine_shape": "TpuV5E8",
"docker_image": "gcr.io/kaggle-images/python@sha256:0717e819..."
```

Ustawienie dochodzi. Obraz to jednak standardowy `python`, a nie obraz TPU —
w logu widać `Could not find cuda drivers`, czyli maszyna jest szykowana pod
GPU.

## Dowód, że TPU nie ma na maszynie

Trzy niezależne testy, w tym metoda zalecana przez dokumentację Kaggle (TPU są
podpięte **po sieci**, więc szukanie `/dev/accel*` było bezwartościowe — to był
mój pierwszy, błędny test):

| test | wynik |
|---|---|
| zmienne środowiska ze słowem TPU | brak |
| `TPUClusterResolver()` | `Please provide a TPU Name to connect to` |
| `jax.default_backend()` | `cpu`, 1 urządzenie |

## Dwie moje pomyłki po drodze

1. Ogłosiłem, że **API nie ustawia akceleratora**. Nieprawda — ustawia,
   potwierdzone przez `pull -m`. Pomyliłem „bieg dostał procesor" z „ustawienie
   nie doszło".
2. Ogłosiłem brak sprzętu na podstawie braku `/dev/accel*`, podczas gdy
   dokumentacja mówi wprost, że TPU są sieciowe. Test był bezwartościowy, a
   wniosek wyciągnięty za wcześnie.

Obie wyszły dopiero, gdy Antoni kazał mi zajrzeć do dokumentacji.

## Co to kosztowało

Zero. Limit TPU po siedmiu podejściach: 20,00 h z 20,00 h. Limit GPU
nietknięty: 1,61 h. Żadna sesja nie dostała akceleratora, więc nie było czego
liczyć.

Zasługa komórki diagnostycznej umieszczonej **przed** instalacją: każda próba
kończyła się w 30–45 s zamiast po 20 minutach instalacji i 5 GB wag. To jest
wzorzec wart powtarzania przy każdym nowym środowisku.

## Co dalej zamiast TPU

Nierozstrzygnięta zostaje powtórka zacisku 20 Å kontra 14 Å (notatka 17).
Potrzebuje pełnej sesji z `MAX_TRAJ = 4` i `GODZIN_MAX = 10` — to przechodzi
przez `sprawdz_budzet.py`, więc klamra nie utnie trajektorii w locie.

Kwoty GPU zostało 1,61 h do soboty 21 XI. Do wyboru: poczekać do soboty
(30 h za darmo), poprosić siostrę o jedną sesję z jej limitu, albo użyć
pozostałych $15 na Modalu (~17 trajektorii na przyciętym celu).


---

## ROZWIĄZANIE: to był znany błąd Kaggle z przypiętym obrazem

Antoni kazał szukać dalej zamiast zamykać temat i miał rację. Zgłoszenie
[kaggle-cli #1197](https://github.com/Kaggle/kaggle-cli/issues/1197) opisuje
dokładnie nasz przypadek: `kaggle kernels push` przyjmuje `enable_tpu`
i `machine_shape`, po czym **po cichu uruchamia standardowy obraz bez TPU**,
bez żadnego błędu.

**Przyczyna, od pracownika Kaggle:** *„the pinned CPU/GPU container image
overrides the TPU VM environment"*. Sesje TPU VM nie mają po stronie serwera
obrazu kontenera w ogóle, więc przypięty obraz CPU/GPU je blokuje. Notatniki
pobrane z kerneli CPU/GPU niosą dodatkowo `dockerImageVersionId` w metadanych
samego `.ipynb`.

**Obejście, dwa kroki:**

1. w `kernel-metadata.json` usunąć pole `docker_image` (albo ustawić
   `docker_image_pinning_type` na `"latest"` bez `docker_image`),
2. w `.ipynb` usunąć `dockerImageVersionId` lub cały blok `kaggle`
   z metadanych.

Nasz notatnik był pod tym względem czysty — zbudowany od zera, bez bloku
`kaggle`. Jedynym przypięciem był `docker_image` w metadanych kernela, który
`pull` zapisał po pierwszym biegu procesorowym. Każde kolejne wysłanie
odtwarzało to przypięcie, więc wybór TPU nie miał szans, **także z interfejsu**.

Dlatego utworzyliśmy kernel od nowa, pod slugiem `aquari5/ts-tpu-nowy`,
z metadanych usuniętym `docker_image`.

**Uwaga o trybie:** wysłanie bez przypiętego obrazu idzie jako **wsadowa
sesja TPU**, która startuje wolniej i może być **tylko jedna naraz na
użytkownika** (*„Maximum batch TPU session count of 1 reached"*).

Kaggle zamknął zgłoszenie 29 X 2026 jako naprawione przez #1219, które ma samo
czyścić nieaktualne przypięcia przy wysyłkach celujących w TPU. Nasz CLI to
2.2.5 i u nas to nie zadziałało, więc przypięcie trzeba usuwać ręcznie.

## Czego to uczy

Objaw „nie działa i nie wiadomo czemu" przy cudzej platformie wart jest
jednego porządnego szukania, zanim się go zamknie. Siedem prób z własną
diagnostyką ustaliło **co** nie działa, ale przyczyny nie dało się stąd
zobaczyć — siedziała w interakcji między przypiętym obrazem a TPU VM, o której
wiedzą tylko pracownicy Kaggle.


## Oba udokumentowane obejścia zawiodły

| próba | co zrobiono | co serwer zapisał | wynik |
|---|---|---|---|
| 8 | nowy kernel `ts-tpu-nowy`, **bez** `docker_image` | `docker_image` doklejony sam | procesor |
| 9 | jawne `docker_image_pinning_type: "latest"` | pole **wyrzucone**, `docker_image` znowu doklejony | procesor |

To jest obserwacja wykraczająca poza zgłoszenie #1197: **Kaggle dokleja obraz
CPU przy każdej wysyłce przez API**, nawet kernelowi, który nigdy nie biegł na
procesorze i został wysłany bez tego pola. Obejście podane przez pracownika
zakłada, że przypięcie pochodzi z naszych metadanych — u nas powstaje po
stronie serwera.

## Jedyna nieprzetestowana droga

Notatnik **utworzony w interfejsie Kaggle**, bez udziału API. Zgłaszający
w #1197 widział wtedy „TPU v5e-8 On" i sekcję TPU VM. Nasze uruchomienie
z interfejsu nie liczy się jako test, bo dotyczyło notatnika **wcześniej
wysłanego przez API**, a więc już z przypiętym obrazem.

Kroki: na kaggle.com → **Create → New Notebook** → **File → Import Notebook**
→ wskazać `kaggle_ts_tpu.ipynb` (nasz plik nie ma bloku `kaggle` ani
`dockerImageVersionId`, więc jest czysty) → Accelerator **TPU VM v5e-8**,
Internet **On** → uruchomić.

Jeśli i to da procesor, TPU jest niedostępne dla tego konta i temat zamykamy
na dobre.

## Koszt dotychczas

Dziesięć prób, limit TPU **20,00 h z 20,00 h**, GPU nietknięte.


---

## PRAWDZIWA PRZYCZYNA: weryfikacja tożsamości

Antoni zobaczył w interfejsie Kaggle komunikat, którego **API nie zwraca
w żadnej formie**:

> *„To continue, please verify your identity. Verifying your identity helps us
> ensure competitions remain fair and equitable. **Scarce resources such as
> TPU v5e-8 also require identity verification.** You'll complete verification
> with a smartphone or webcam on Persona."*

TPU v5e-8 jest u Kaggle zasobem deficytowym i wymaga weryfikacji przez Personę.
Bez niej Kaggle **po cichu daje procesor** — bez błędu, bez ostrzeżenia, bez
żadnego śladu w API.

Po weryfikacji pierwsza wysyłka przez to samo API, tą samą komendą, dała
status **QUEUED** zamiast natychmiastowego RUNNING→ERROR. Kolejka jest zgodna
z tym, co pracownik Kaggle pisał o wsadowych sesjach TPU: startują wolniej
i może być tylko jedna naraz.

## Czego to uczy, i gdzie się pomyliłem

Dziesięć prób, trzy niezależne testy diagnostyczne i znalezione zgłoszenie
#1197 ustaliły bardzo dokładnie **co** się dzieje — sesja dostaje procesor —
i doprowadziły do hipotezy o przypiętym obrazie, która była **błędna**.
Pasowała do objawów, miała potwierdzenie od pracownika Kaggle w podobnej
sprawie i mimo to nie była naszą przyczyną.

Czego zabrakło: **nikt nie spojrzał na interfejs**. Komunikat o weryfikacji
wyświetla się tylko człowiekowi w przeglądarce. Cała moja diagnostyka działała
wewnątrz maszyny, która już dostała procesor, więc z definicji nie mogła
zobaczyć powodu, dla którego go dostała.

Reguła: **gdy platforma po cichu daje coś innego, niż się prosiło, sprawdź
interfejs, zanim zbudujesz teorię z logów.** Logi pokazują skutek po stronie
maszyny; przyczyna po stronie konta bywa widoczna wyłącznie w przeglądarce.

Koszt dziesięciu prób: zero. Limit TPU przez cały czas 20,00 h z 20,00 h.

## Dopisek 16 XI: kolejka po v5e-8 i brak alternatywy

Weryfikacja tozsamosci zostala przeszla, notatnik poszedl 15 XI o 22:59
(wersja 4, `machine_shape: TpuV5E8` potwierdzony przez `kernels pull -m`).
Po **19,6 h** stal nadal w stanie QUEUED, a zuzycie kwoty TPU wynosilo
0,00 z 20 h. Kolejka po v5e-8 jest wiec realnie dluga, a nie minutowa.

Sprawdzilem, czy da sie uciec na starsze, mniej oblegane TPU. **Nie da sie.**
`kaggle kernels push --accelerator` odpowiada:

    TpuV38     -> "'TpuV38' is retired. Sessions run on the default TPU (TpuV5E8) instead."
    Tpu1VmV38  -> to samo ostrzezenie

Czyli v3-8 na Kaggle nie istnieje — kazda sesja TPU ladauje na v5e-8.
Ksztalty `TpuVmV38`, `TpuV3`, `TpuV28` zostaly przyjete **bez zadnego
ostrzezenia**, co jest ta sama cicha porazka co w glownej czesci notatki:
Kaggle zapisuje nierozpoznana nazwe i daje co innego. Nie uzywac.

Wniosek operacyjny: TPU to zasob, na ktory sie czeka bez gwarancji, wiec
nie planujemy na nim nic, co ma termin. Kolejka nic nie kosztuje, zostaje
w niej. Rownolegle idzie wersja na T4 z konta siostry.
