# 14. Kryterium rozstrzygnięcia pary, ustalone przed zobaczeniem danych

13 XI 2026, przed sobotnim biegiem. Dotyczy `ts-chagas-para` i `-para-2`.

## Po co pisać kryterium wcześniej

Zjawisko jest zmienne: szczyt i_ptm wyszedł 0,57 na jednym celu, 0,71 na
drugim, a w większości trajektorii nie było go wcale. Przy kilku trajektoriach
na ramię bardzo łatwo dobrać po fakcie statystykę, która pokaże to, co się
chce zobaczyć. Dlatego `porownaj_pare.py` powstał **przed** biegiem.

## Co mierzy

Nie wysokość szczytu — ta zależy od celu i szczęścia — tylko **utrzymanie**:

```
utrzymanie = średnia i_ptm z iteracji 71-75  /  szczyt i_ptm z iteracji 51-75
```

Iteracje 51–75 to etap 1b, gdzie `soft` narasta od 0,04 do 0,9, czyli dokładnie
tam, gdzie interfejs powstaje i ginie (notatka 10).

## Pierwszy próg był zły i test na znanych danych to wyłapał

Ustawiłem „działa ≥ 0,50", bo policzyłem odniesienie **ręcznie z jednej
iteracji**: 0,13 na it 75 wobec szczytu 0,57, czyli 0,23. To był pojedynczy
zaszumiony odczyt.

Puszczenie skryptu na 24 trajektoriach z `ts-chagas-waskie` i
`ts-chagas-bindcraft` — wszystkie z **domyślną** wagą 0,05 — dało prawdziwy
rozkład:

| | |
|---|---|
| trajektorii ze szczytem ≥ 0,25 | **6 z 24 (25 %)** |
| utrzymanie | 0,33 – 0,48 |
| mediana | **0,40** |

Czyli odniesienie to 0,40, nie 0,20, i stary próg 0,50 kwalifikowałby domyślną
wagę jako „prawie działającą". Progi są teraz z pomiaru:

- **działa**: mediana karty 1 ≥ **0,60** (ponad całym zakresem odniesienia,
  który kończy się na 0,48) **oraz** p < 0,10 w teście permutacyjnym
- **nie działa**: mediana ≤ 0,48 (w zakresie odniesienia)
- **nierozstrzygnięte**: pomiędzy, albo gdy któreś ramię ma < 3 trajektorie
  ze szczytem

p < 0,10, a nie 0,05, bo przy n rzędu 3–7 na ramię test o progu 0,05 nie
wykryłby nawet dużego efektu. To przesiew, nie publikacja.

Kontrola z znaną odpowiedzią: na tych 24 trajektoriach, gdzie żadnej wagi nie
zmieniano, skrypt orzeka „waga nie działa". Poprawnie.

## Drugi problem, który ten sam test ujawnił: za mała moc

Skoro szczyt ma 25 % trajektorii, a jedna sesja daje ~7 na ramię, to wyszłoby
**1,7 szczytu na ramię** — poniżej własnego progu trzech.

Dlatego sobotnie zadanie wysyła **dwie sesje równolegle**, nie jedną:

| | |
|---|---|
| kwota | 2 × 11 h zegara × 1,92 = **21,1 h z 30**, zapas 8,9 h |
| trajektorii | 2 sesje × 2 karty × ~7 = 28, czyli **po 14 na ramię** |
| oczekiwanych szczytów | **po 3,5 na ramię** |

Tempo 1,92 h kwoty na godzinę zegara przy dwóch biegach jest zmierzone
(notatka 07), nie założone.

## Co jeśli waga nie zadziała

Skrypt sam wskazuje następny krok, też ustalony z góry: **`weights_rg`**.
Z dopasowania do 2131 iteracji zwartość bindera wnosi do straty 3,26, czyli
65 razy więcej niż i_ptm, a w najlepszej trajektorii `rg` zjechało do 1,45
dokładnie wtedy, gdy interfejs się sypał. To druga dźwignia z notatki 10 i
jedyna, której jeszcze nie tknęliśmy.
