# 05. Kwota GPU: kolejka nie kosztuje, ale MAX_TRAJ=8 wyczerpie sesje

Data: 10 XI 2026, 18:00.

## Liczby, nie domysly

`kaggle quota` (jest takie polecenie, nie trzeba zgadywac):

```
GPU   uzyte 5.78h   zostalo 24.22h   z 30.00h   reset 2026-11-14T00:00 UTC
```

Reset w **sobote 14 XI**.

## Kolejka NIE zjada kwoty

| | |
|---|---|
| wepchniete | 16:27 |
| QUEUED | 16:27 - 17:42 (**75 min**) |
| RUNNING | od **17:42** |

Kwota ruszyla razem ze statusem RUNNING. Te 75 minut kolejki byly darmowe.

Ale **instalacja kwote zjada**: pierwsze ~20 minut sesji to `pip install`
jaxa, pyrosetty i ColabDesigna. Za kazdy bieg placimy ~20 min kwoty, zanim
cokolwiek sie policzy.

## Czego nie widac w trakcie

`kaggle kernels logs` w trakcie biegu zwraca **pusto** — log jest dostepny
dopiero po zakonczeniu wersji. W CLI nie ma tez polecenia stop/cancel;
zatrzymac mozna tylko przez strone. A zatrzymany commit **nie zapisuje
wyniku**, czyli zatrzymanie = strata wszystkiego, co dotad policzone.

Wniosek: po wepchnieciu biegu na Kaggle jestesmy slepi do konca i decyzja
"przerwiemy, jak bedzie dosc danych" jest niewykonalna.

## Ile trwa jedna trajektoria — mamy to z wyzwania 5

Nie trzeba bylo czekac na ten bieg. `trajectory_stats.csv` ze starych biegow:

| gdzie | dlugosc bindera | czas trajektorii |
|---|---|---|
| **Kaggle T4** (pMHC, 385+79 = 464 reszt) | 79 | **1 h 24 min 46 s** |
| Mac (lokalnie) | 73-85 | 31-37 min |
| karta wynajeta | 106-114 | 26-27 min |

Nasz cel Chagasa jest mniejszy (341 + 60-75 = ~411 reszt), wiec szacunek
**~60-70 min na trajektorie na T4**.

## I tu jest blad w nastawach tego biegu

MAX_TRAJ = 8 **na karte**, po kolei. 8 x 65 min = **~8,7 h** plus 20 min
instalacji. Czyli bieg **dojdzie do limitu 10,5 h, a nie do limitu
trajektorii** — dokladnie to, czemu mial zapobiec latanie limitu trajektorii
w wyzwaniu 4.

Na pomiar tempa wystarczylyby **2-3 trajektorie na karte**. Osiem to nastawa
na zbieranie projektow, nie na pomiar, i przy 85 min/trajektorie wiazacy
staje sie zegar.

**Regula: na sesji Kaggle (12 h) z trajektoria ~85 min MAX_TRAJ musi byc
<= 6 na karte, inaczej limit trajektorii nigdy nie zadziala i placimy
kwota za timeout.**

## Co z tego wynika dla wynajetej karty

Wynajeta A6000 robila 106-114 reszt bindera w 26-27 min, czyli jest
**3 razy szybsza od T4**. Przy 12,50 USD i 0,46 USD/h mamy ~27 h, czyli
okolo **60 trajektorii na pelnym enzymie** — wiecej, niz Kaggle da w caly
tydzien swojej kwoty.

## DOPISANE 18:10 — tempo zjadania kwoty ZMIERZONE

Pytanie bylo: czy sesja z dwiema kartami T4 liczy sie podwojnie? Gdyby tak,
10,5 h zegara = 21 h kwoty, czyli prawie cala reszta tygodnia.

Zmierzone (`mierz_kwote.sh`, probka co 2 min, 5 probek):

```
zegar 8,1 min   kwota 8,4 min   ->  1,04 h kwoty na godzine zegara
```

**Liczy sie JEDNOKROTNIE.** Dwie karty w jednej sesji to nadal jedna godzina
kwoty za godzine zegara.

Stad bilans:

| | h |
|---|---|
| kwota przed biegiem (wyliczona wstecz) | 5,46 |
| bieg, pelne 10,5 h | 10,5 |
| **razem** | **15,96 z 30** |
| **zostanie do soboty** | **14,04** |

Czyli bieg mozna spokojnie dokonczyc. Decyzja: **zostawiamy**, bo zatrzymanie
commitu i tak nie zapisuje wyniku, a 14 h kwoty do soboty wystarczy na
wszystko, co moglibysmy jeszcze na Kaggle chciec.

## A Mac? Sprawdzone: nie da rady, nawet przycietego celu

Mac ciagnal BindCrafta w wyzwaniu 5 na MPS (`bialka-env/bc_mac`), wiec
sprawdzilem, czy moze liczyc rownolegle za darmo.

| | |
|---|---|
| Mac | M6, 16 GB pamieci wspolnej, 12 rdzeni |
| cel, ktory tam szedl | `cel_Aw_maly.pdb`, **140 reszt** + binder 70-100 |
| czyli razem | ~215-240 reszt = **2,9 GiB** z naszego prawa |
| czas | 31-37 min na trajektorie |
| **straznik pamieci z tamtego biegu** | **ubijal BindCrafta powyzej 9 GB RSS** |

Nasz cel Chagasa, nawet **przyciety** (341 + 70 = 411 reszt), to **9,5 GiB** —
czyli ponad progiem, przy ktorym tamten straznik ubijal proces, i to na
maszynie, na ktorej "dwa BindCrafty naraz juz raz wyczerpaly pamiec systemu".
Pelny enzym (28,6 GiB) nie ma nawet sensu rozwazac.

**Mac wypada z projektowania Chagasa.** Zostaje do analizy wynikow, i to mu
wystarczy. Potwierdza to zarazem, ze wynajeta karta nie jest wygoda, tylko
jedyna droga do pelnego enzymu.
