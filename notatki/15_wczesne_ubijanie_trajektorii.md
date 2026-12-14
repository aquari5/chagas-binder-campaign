# 15. Czy da się poznać straconą trajektorię po 15 iteracjach. Tak, ale słabo

13 XI 2026. Analiza na 25 trajektoriach z `ts-chagas-waskie` i
`ts-chagas-bindcraft` (11 przeszło pierwszą bramkę, 14 obiało).

## Po co

Bramka rozstrzyga się na iteracji 50, a trajektoria, która ją obleje, kosztuje
34–57 min. Oblewa 58 %. Gdyby dało się je rozpoznać wcześniej, odzyskalibyśmy
czas bez wydawania pieniędzy — na Kaggle'u z twardym limitem 30 h to znaczy
więcej eksperymentów za darmo.

## Czego NIE ma

Prostego progu nie ma. Zakresy `pLDDT` i `rg` nachodzą na siebie w każdym
oknie (15, 20, 25, 30, 35, 40 iteracji). Rozdzielenia nie da się uzyskać
żadnym pojedynczym progiem.

## Co jest

Reguła jednostronna: po **15 iteracjach ubij, gdy `rg` > próg**. Sprawdzona
**z pominięciem jednego** — próg uczony za każdym razem bez testowanej
trajektorii, bo dobrany na tym samym zbiorze dawałby „zero strat" z definicji:

| margines | ubite złe | ubite **dobre** | oszczędność czasu | netto dobrych |
|---|---|---|---|---|
| 1,00× | 10 z 14 | **1 z 11** (9 %) | 28 % | **1,26×** |
| 1,10× | 4 z 14 | 0 z 11 | 11 % | 1,12× |
| 1,20× | 1 z 14 | 0 z 11 | 3 % | 1,03× |

„Netto dobrych" to liczba dobrych trajektorii na tydzień: oszczędność czasu
daje więcej przebiegów, ale część dobrych ginie.

## Dlaczego tego NIE wdrażam teraz

Jeden fałszywy ubity to **jedna obserwacja z jedenastu**. Przedział ufności
sięga 41 %, a przy takim odsetku reguła jest szkodliwa (1,39 × 0,59 = 0,82).
Zostaje wariant ostrożny z zyskiem 12 % — za mało, żeby ruszać zwalidowany
łańcuch na kilka godzin przed automatycznym startem. Jeden błąd kosztowałby
całą sesję.

Po sobocie będzie 28 trajektorii więcej (łącznie 53) i próg da się ustawić
na danych, a nie na jednej obserwacji.

## Co zapamiętać

`rg` po 15 iteracjach **niesie sygnał** o losie trajektorii — to nie jest
oczywiste i nie wynikało z niczego, co wiedzieliśmy wcześniej. Sygnał jest
jednak słaby i asymetryczny: bardzo wysokie `rg` wcześnie oznacza porażkę
prawie na pewno, ale niskie `rg` nie oznacza sukcesu.
