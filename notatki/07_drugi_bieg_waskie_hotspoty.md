# 07. Drugi bieg: waskie hotspoty, OSOBNY kernel

Data: 10 XI 2026, 19:20.

## Nie zatrzymalem starego

Antoni zapytal, czy zatrzymam poprzedni bieg i puszcze nowy. **Nie** — i to
nie z ostroznosci, tylko z arytmetyki:

- przerwany commit Kaggle **nie zapisuje wyniku**, wiec zatrzymanie starego
  skasowalo by 16 szkieletow, ktore i tak odpowiedza na pytanie o miejsce
  wiazania (PDB zapisuje sie bezwarunkowo, `colabdesign_utils.py:181`),
- Kaggle pozwala pchnac **osobny kernel** o innym slugu, wiec nie trzeba
  wybierac miedzy biegami.

Pchnalem wiec `aquari5/ts-chagas-waskie` jako drugi kernel. Potwierdzone zaraz
po pchnieciu: nowy `QUEUED`, stary dalej `RUNNING`.

## Co jest zmienione — JEDNA rzecz na bieg

| | kontrolny | waski |
|---|---|---|
| kernel | `ts-chagas-bindcraft` | `ts-chagas-waskie` |
| hotspoty g0 | 117,199,200,201,127 | **199,200,201** (5,3 A) |
| hotspoty g1 | 117,199,200,201,127 | **117,127** (13,1 A) |
| wszystko inne | — | **identyczne** |

Kazda karta dostaje INNY waski zestaw, wiec jeden bieg daje zarazem
porownanie dwoch zestawow przy wszystkim innym bez zmian.

Druga poprawka (nie dotyczaca projektowania, tylko liczenia): pelna lista
twarzy ciecia, **85 reszt / 2856 A^2** zamiast 10 reszt / 255 A^2. Komorka 9
liczy teraz takze, ile wynosilby odsetek "obojetny":
`2856 / (2856 + 870) = 77 %`. Wiecej niz to znaczy, ze projektowanie lgnie do
latwej powierzchni mocniej, niz wynika z samej jej wielkosci.

## Sprawdzone PRZED pchnieciem

- wszystkie **10 komorek kodu kompiluje sie**
- zero pozostalosci po starej konfiguracji (`HOTSPOTY   =`,
  `"117,199,200,201,127"`, `255 A^2`, stara dziesiatka reszt)
- komorka konfiguracji **wykonana na Macu**: rachunek pamieci 416 reszt ->
  9,7 GiB przechodzi, straznik zgodnosci zestawow z kartami przechodzi,
  przeciecie twarzy ciecia z epitopem puste

## Bilans kwoty przy DWOCH biegach naraz

Rownolegle zjadaja 2 h kwoty na godzine zegara (tempo 1,04 na bieg, zmierzone):

| | h |
|---|---|
| zostalo przy pchnieciu | 22,91 |
| stary bieg dolozy jeszcze | ~6,4 |
| nowy bieg dolozy | ~10,8 |
| **zostanie do soboty** | **~5,7** |

Margines jest cienki ale realny. Gdyby kwota skonczyla sie w trakcie, Kaggle
ubija sesje, a ubita sesja nie zapisuje wyniku — dlatego to pilnuje czuwacz,
ktory loguje kwote przy **kazdym** odpytaniu.

## Czuwacze

Zamiast trzeciego skryptu zrobilem jeden parametryczny
(`czuwaj_kernel.sh SLUG KATALOG [ODPYTAN]`), ktory:

- loguje status **i kwote** co 5 min,
- pobiera **tylko przy COMPLETE**,
- rozpakowuje paczki, czysci pliki `._*` z exFAT,
- sam odpala `gdzie_siadly.py` z pelna lista 85 reszt.

Oba czuwacze maja przypiety `caffeinate -i -w PID`, wiec Mac nie zasnie,
dopoki pilnuja, i puszcza sam, gdy skoncza.

## DOPISANE 19:44 — oba biegi chodza, tempo kwoty potwierdzone

```
aquari5/ts-chagas-bindcraft   RUNNING   (od 17:42)
aquari5/ts-chagas-waskie      RUNNING   (od 19:35, kolejka tylko 16 min)
```

Kolejka przy drugim pchnieciu byla **16 minut**, nie 75 jak przy pierwszym —
czyli te 75 minut to byla chwilowa zajetosc kart u Kaggle, nie nasz problem.

Tempo kwoty zmierzone na tym samym logu, w dwoch rezimach:

| | tempo |
|---|---|
| biegl tylko stary | **1,02** h kwoty na h zegara |
| biegna oba | **1,92** h kwoty na h zegara |

Czyli dokladnie tak, jak zalozylem: kazda sesja liczy sie raz, dwie
rownolegle licza sie podwojnie. Bilans bez zmian — na koniec ~24,9 z 30 h,
zostanie ~5,1 h do sobotniego resetu.

## Kiedy bedzie wiadomo, czy poprawka dziala

Bramka pLDDT strzela **po 50 krokach etapu 1**, czyli po ~godzinie liczenia.
Nowy bieg: instalacja do ~19:55, wiec **pierwszy werdykt zwijania ~20:55**.

To jedna linia w logu i caly test poprawki:

- `Initial trajectory pLDDT good, continuing: 0,7x` -> waskie hotspoty
  rozwiazaly problem, idziemy dalej z tym ustawieniem na pelnym enzymie
- `Initial trajectory pLDDT too low: 0,5x` -> przyczyna jest glebsza niz
  rozstaw hotspotow i trzeba szukac dalej (podejrzany nr 1: model 1 jest
  systematycznie gorszy na styku, `i_ptm` 0,11 kontra 0,19)
