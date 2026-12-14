# 63. Modal, GPU czy TPU — arytmetyka po zmierzeniu prędkości

Data: 10.12.2026. Pytanie Antoniego: „może Modal?"

## Zmierzone (nie szacowane)

| | |
|---|---|
| TPU v5e-8, iteracja przy 451 resztach | **5,81 s** |
| TPU, realna przepustowość | **8 trajektorii / 6,82 h = 51 min na trajektorię** |
| przewaga TPU nad T4 (zmierzona w tym samym biegu) | **11,70×** |
| z tego T4 na trajektorię | **~10 h** |

51 min na trajektorię to czas **pełny**: projektowanie plus walidacja AF2
dwudziestu sekwencji MPNN. Nie 8 min, które log podaje dla samego
projektowania — tej pomyłki nie powtarzam (nauczka G10).

## Stawki Modal (odczytane z `modal billing rates`, 10.12)

| karta | stawka | szacowana przewaga nad T4 | h na trajektorię | **koszt trajektorii** |
|---|---|---|---|---|
| T4 | $0,59/h | 1× | 10 | **$5,90** |
| A10G | $1,10/h | ~2× | 5,0 | **$5,50** |
| L40S | $1,95/h | ~4× | 2,5 | **$4,88** |
| A100 40 GB | $2,10/h | ~5,5× | 1,8 | **$3,82** |
| H100 | $3,95/h | ~8× | 1,25 | **$4,94** |

Przewagi nad T4 to **szacunki**, nie pomiary — jedyna liczba zmierzona przez
nas to 11,70× dla TPU. Ale wniosek jest odporny na ich niedokładność:
**koszt trajektorii na Modalu jest praktycznie stały, $4–6**, bo szybsze
karty kosztują proporcjonalnie więcej. Wybór mocniejszej karty skraca
czekanie, nie rachunek.

Poprawka do mojego wcześniejszego twierdzenia: podawałem L40S jako $2,33/h.
Faktycznie **$1,95/h**. Liczba była z pamięci, nie z `billing rates`.

## Ile to znaczy w praktyce

Osiem trajektorii z biegu Tyr209 kosztowałoby na Modalu **$31–47**.
Dostaliśmy je za zero.

## Darmowe pule na Kaggle

| pula | limit | stan |
|---|---|---|
| TPU v5e-8 | 20 h / tydzień | wyczerpana, **odnowienie 12.12** → ~23 trajektorie |
| GPU (T4×2 / P100) | **30 h / tydzień** | w dużej części nietknięta |

GPU wygląda na dużo, ale przy ~10 h na trajektorię 30 h daje **~3
trajektorie**, i dochodzi problem pamięci: 451 reszt to 11,45 GiB wobec
~15 GiB na T4, przy mojej bramce ustawionej zachowawczo na 10,0 GiB.
TPU daje z 20 h około ośmiu razy więcej.

## Stan kredytów Modal — czego NIE wiem

`modal billing summary` pokazuje za ten okres: koszt licznikowy $0,15
(wolumeny), darmowy magazyn −$0,15, **koszt do zapłaty $0,00**. Żadna
komenda CLI nie podaje **salda kredytów** — nie ma `balance`. Moje
wcześniejsze „~2–5 USD" było zgadywaniem i je wycofuję. Realne saldo widać
tylko na modal.com w ustawieniach warsztatu, czyli u Antoniego.

Żadna aplikacja Modal nie biegnie (`modal app list` pusty), więc nic tam nie
kapie.

## Rekomendacja

**Czekać dwa dni na odnowienie TPU.** Za $4–6 od trajektorii kupowalibyśmy
coś, co 12.12 dostaniemy w ilości ~23 sztuk za darmo, a pytanie naukowe
(czy przy n większym niż 8 któryś projekt przejdzie filtry) wymaga
właśnie wielu trajektorii, nie szybkiego startu.

## Kiedy Modal BYŁBY właściwy

Jedna rzecz, której Kaggle nie potrafi: **sesja dłuższa niż 9 h**. Nasz
budżet 6,4 h na ramię wynika z tego limitu, a nie z potrzeby. Modal nie ma
takiego ograniczenia, więc pozwala na jeden ciągły bieg np. 20-godzinny bez
cięcia terminem ramienia. Koszt: rzędu $40 za ~8–10 trajektorii na A100.
Warte rozważenia dopiero wtedy, gdy będziemy wiedzieć, że dłuższy nieprzerwany
bieg jest tym, czego brakuje — a tego jeszcze nie wiemy.
