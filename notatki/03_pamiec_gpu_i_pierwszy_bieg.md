# Pamięć GPU rozstrzyga o celu — i o tym, na co wydać pieniądze

*10 XI 2026. Pytanie było o dostawcę GPU. Odpowiedź okazała się dotyczyć
czegoś innego.*

---

## Liczba, która wszystko ustawia

W wyzwaniu 5 zmierzyliśmy na T4 zapotrzebowanie BindCrafta na pamięć:

```
385 + 61 = 446 reszt  ->  10,83 GiB
385 + 94 = 479 reszt  ->  12,92 GiB
```

Stosunek zadań 1,19, stosunek **kwadratów** rozmiarów 1,15. Czyli pamięć
zależy praktycznie tylko od N², ze współczynnikiem **5,63·10⁻⁵ GiB na resztę².**

Na T4 (15 GB) mieści się jedna alokacja ~10 GiB. Stąd:

> **Maksimum ~421 reszt kompleksu na darmowym T4.**

Nasz cel 1–380 plus binder 70 to 450 reszt → **11,4 GiB. Nie mieści się.**

## I tu wychodzi, po co naprawdę są te pieniądze

| karta | pamięć | pełny enzym (623) + binder 90 = 713 reszt |
|---|---|---|
| T4 | 15 GB (~10 na alokację) | 28,6 GiB — **nie ma mowy** |
| **A6000** | **48 GB** | **28,6 GiB — mieści się z zapasem** |

**12,50 USD nie kupuje „więcej godzin". Kupuje możliwość projektowania na
PEŁNYM, nieprzyciętym enzymie** — czyli brak sztucznej powierzchni, o którą
rozbijały się wszystkie dzisiejsze próby przycinania.

To jest zupełnie inny argument niż „taniej za godzinę" i znacznie mocniejszy.

### Ceny, sprawdzone

| dostawca | karta | USD/h | godzin za 12,50 |
|---|---|---|---|
| **Vast.ai** | **A6000 48 GB** | **~0,46** | **~27** |
| RunPod Community | A6000 48 GB | 0,59 | ~21 |
| Colab Pro | A100 40 GB | ~0,68 w jednostkach | ~18 |

Vast wygrywa. Przed wynajęciem sprawdzić, **czy maszyna nie jest ARM** —
PyRosetta i JAX mogą nie mieć tam paczek.

### Czego nie robimy

Drugie konto na Modalu po kolejne darmowe kredyty: **nie.** Łamie regulamin,
a realne ryzyko to blokada obu kont, czyli strata także tego pierwszego.
Za 30 dolarów zły zakład.

---

## Bieg kontrolny na darmowym Kaggle — już chodzi

Cel przycięty do **reszt 40–380 (341 reszt)**, bo tylko tyle wchodzi na T4.
Przycięcie odsłania **1093 Å² sztucznej powierzchni, w tym 255 Å² bliżej niż
12 Å od epitopu**.

**Ten bieg ma dwa cele naraz:**

1. **Zmierzyć, ile trwa jedna trajektoria.** Bez tego kupowanie godzin to
   kupowanie w ciemno.
2. **Policzyć, ile projektów ląduje na sztucznej twarzy cięcia zamiast na
   epitopie.** To jest pierwszy bezpośredni test hipotezy z notatki 37, na
   układzie niezależnym od KRAS — bo tu z góry wiemy, gdzie jest pułapka,
   jak duża jest (255 Å² przy epitopie 870 Å²) i z których reszt się składa.

Notatnik liczy to sam, komórka 9: każda trajektoria dostaje werdykt
**EPITOP / TWARZ CIĘCIA / gdzie indziej**.

### Precedens, którego nie wolno zapomnieć

W wyzwaniu 5 przycięty cel sprawił, że **9 z 10 szkieletów wiązało się pod
platformą beta, przenikając β2-mikroglobulinę** — 2454 do 6568 par atomów
bliżej niż 3 Å. Fizycznie niemożliwe.

Czyli przycinanie celu już raz zniszczyło nam rundę. Różnica jest taka, że
**wtedy dowiedzieliśmy się po fakcie, a teraz mierzymy to celowo.**

## Co pobiegło

```
notatnik:  Białka 6/02_generowanie/kaggle_bindcraft/kaggle_ts_bindcraft.ipynb
kernel:    aquari5/ts-chagas-bindcraft
hotspoty:  117, 199, 200, 201, 127
długości:  60-75 (epitop jest płaski, liczy się powierzchnia)
limit:     8 trajektorii na kartę, dwie karty
pamięć:    341 + 75 = 416 reszt -> 9,7 GiB na kartę
```

Silnik przeniesiony 1:1 z wyzwania 5, łącznie z łatką na liczenie limitu
trajektorii (oryginał liczy tylko przyjęte, więc limit nigdy nie zadziała)
i z ustawieniami JAX, bez których T4 pada na OOM.

Wszystkie dziesięć komórek sprawdzone, że się kompilują, **przed** pchnięciem
— błąd składni po 20 minutach instalacji to stracona sesja.
