# 19. AlphaFold na TPU dziala. Padlo na wylacznosci urzadzenia, nie na matematyce

**Data:** 17 XI 2026. Bieg `ts-tpu-nowy` wersja 4: 40 h w kolejce, 11 minut
pracy, status ERROR.

## Co log faktycznie pokazal

Antoni zakwestionowal moje przypuszczenie, ze BindCraft moze nie chodzic na
TPU, bo „obie rzeczy sa Google". **Mial racje, a ja nie.** Log:

    TPU_ACCELERATOR_TYPE: v5litepod-8
    jax: 0.11.0 | backend: tpu | urzadzen: 8
    TPU obecne. jax widzi TPU: True, ukladow: 8

AlphaFold stoi na JAX-ie, JAX jest Google'a i TPU jest Google'a — warstwa
obliczeniowa wstala bez jednego problemu i zobaczyla wszystkie osiem ukladow.

## Prawdziwa przyczyna: to byl moj blad konstrukcyjny

    jaxlib._jax.XlaRuntimeError: UNKNOWN: TPU initialization failed:
    open(/dev/vfio/0): Device or resource busy: Device or resource busy;
    Couldn't open iommu group /dev/vfio/0

**TPU jest urzadzeniem na wylacznosc.** Pierwszy proces, ktory je zainicjuje,
trzyma `/dev/vfio/0` do konca sesji; kazdy nastepny odbija sie z „busy".
GPU tak nie dziala — na T4 x2 puszczalismy dwa procesy BindCraftu obok siebie
przez `CUDA_VISIBLE_DEVICES` i to jest normalna praktyka. Przeniosłem ten
nawyk na TPU i on tam nie obowiazuje.

Konkretnie: komorka 3 robila `import jax` **w jadrze notatnika**, zeby
sprawdzic, czy TPU w ogole jest. Tym samym je zajela. Komorka 7 uruchamiala
pomiar w **podprocesie** — i ten podproces juz ukladu nie dostal.

Ironia: podproces w komorce 7 byl moja wlasna poprawka, zeby swiezo
doinstalowany `jax[tpu]` zostal podniesiony. Poprawka na jeden problem
stworzyla drugi.

## Co uratowalo nam kwote

Straznik zadzialal, jak mial:

    SystemExit: STOP: pomiar sie nie udal, nie ustawie MAX_TRAJ na slepo

Bieg stanal swiadomie, zamiast ruszyc z liczba trajektorii wziecta z sufitu.
Koszt calej pomylki: **0,18 z 20 h** kwoty TPU.

## Naprawa (wersja 5, w kolejce od 17 XI 15:40)

Jadro notatnika **nigdy** nie dotyka jaxa. Diagnostyka, pomiar i sam bieg
ida kazde we wlasnym podprocesie, ktory sie konczy i oddaje uklad.
Sprawdzone maszynowo: zadnego `import jax` ani `import colabdesign` na
poziomie jadra, przy zachowanych importach wewnatrz trzech skryptow.

## Regula do zapamietania

> Na GPU procesy dziela karty. **Na TPU pierwszy proces zabiera cale
> urzadzenie.** Jesli cokolwiek ma pozniej liczyc w podprocesie, jadro
> notatnika nie moze zainicjowac jaxa ani razu — nawet zeby sprawdzic,
> czy sprzet jest.

Powiazane: [18] (TPU wymaga weryfikacji tozsamosci; v3-8 nie istnieje).
