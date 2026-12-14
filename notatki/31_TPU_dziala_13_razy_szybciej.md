# 31. TPU DZIAŁA. 4,91 s na iterację, czyli 13,85 razy szybciej od T4

**Data:** 20 XI 2026. Bieg `ts-tpu-nowy`, status **COMPLETE**, zużycie
0,33 h z 20 h kwoty.

## Pomiar, na który czekaliśmy od pięciu dni

    diagnoza: {'wersja': '0.11.0', 'backend': 'tpu', 'ukladow': 8}
    TPU obecne. jax widzi TPU: True, ukladow: 8
    jadro notatnika jaxa NIE importowalo — uklad jest wolny dla podprocesow
    po instalacji: {'jax': '0.11.0', 'numpy': '2.5.5', 'backend': 'tpu', 'ukladow': 8}
    jax 0.11.0, numpy 2.5.5, ukladow 8 — instalacja niczego nie zepsula
    WYNIK {"backend": "tpu", "ukladow": 8, "kompilacja_s": 655.8, "iteracja_s": 4.91}
    TPU: 8 ukladow, 4.91 s/iteracje -> 13.85x wzgledem T4
    trajektoria srednio 7 min -> MAX_TRAJ = 8 przy 5.0 h pracy

| | T4 | **TPU v5e-8** |
|---|---|---|
| sekundy na iterację | 68 | **4,91** |
| przyspieszenie | 1x | **13,85x** |
| trajektoria | ~96 min | **~7 min** |
| kompilacja (raz na długość) | sekundy | **11 min** |

**Wszystkie trzy naprawy z notatek 19 i 25 zadziałały:** jądro notatnika nie
dotyka jaxa (więc podproces dostaje układ), zdjęty pin `numpy<2` (więc jax
0.11.0 ocalał razem z obsługą TPU), i przywrócone `sh()`.

## Ale bieg projektowy nie ruszył — i to jedna linia

    uruchomiony, PID 4817
    ...
    No GPU device found, terminating.
    Koniec po 0.01 h, kod 0

`functions/generic_utils.py:202` w BindCrafcie:

    has_gpu = any(device.platform == 'gpu' for device in devices)
    if not has_gpu:
        print("No GPU device found, terminating.")
        exit()

BindCraft pyta o **GPU**, a TPU go nie interesuje — i wychodzi z kodem **0**,
czyli jak po sukcesie. Dlatego komórka zgłosiła „kod 0" i nic nie policzyła.

## Łatka, sprawdzona na świeżym klonie upstreamu

    bylo:  has_gpu = any(device.platform == 'gpu' for device in devices)
    jest:  has_gpu = any(d.platform in ('gpu', 'tpu', 'mps') for d in devices)

Regex pasuje do aktualnego upstreamu, plik po podmianie się kompiluje,
a brak dopasowania przerywa bieg z jasnym komunikatem, zamiast cicho
zużyć slot. Wstawiona zaraz po łatce limitu, bo obie ruszają ten sam plik.

## Co to zmienia w całym projekcie

Przy 7 minutach na trajektorię zamiast 96 **moc przestaje być wąskim
gardłem**. Dla porównania, w jednej 8-godzinnej sesji:

| | T4 x2 (dwie karty) | TPU v5e-8 (jeden układ) |
|---|---|---|
| trajektorii | ~6 | **~60** |

To jest różnica między „trzy trajektorie na ramię, nie orzekam" a
porównaniami, które naprawdę coś rozstrzygają. Cała bieda statystyczna
z notatek 21, 25 i 27 — n = 1 na ramię, kryteria odmawiające orzekania —
brała się z tego, że jedna trajektoria kosztowała półtorej godziny.

**Zastrzeżenie:** 4,91 s zmierzono przy jednym recyklu i długości 65.
Etapy 2–4 chodzą na trzech recyklach, więc realna trajektoria będzie
dłuższa niż 7 min. Stosunek 13,85x jest jednak zmierzony przy tych samych
nastawach na obu maszynach.

**Drugie zastrzeżenie:** TPU jest na wyłączność (notatka 19), więc dwa ramiona
idą po kolei, nie równolegle. Przy 13,85x to nadal wygrywa z dwiema kartami
na raz.

## Modal przestaje mieć sens

A100 na Modalu to 2,481 USD/h i jedna karta. TPU jest 13,85x szybsze od T4,
darmowe i mamy 19,48 h kwoty w tym tygodniu. Pytanie o saldo Modala staje
się nieistotne.

Powiązane: [19] (wyłączność TPU), [25] (pin numpy), [18] (weryfikacja
tożsamości), [30] (bieg, który teraz warto puścić na TPU).
