# Zakaz twarzy ciecia nie robi roznicy. Powtorka zabila pozorny efekt

Data: 23 XI 2026. Dwa niezalezne uruchomienia, nastawy sprawdzone diffem
jako **identyczne** (`settings_zakaz.json` i `advanced_zakaz.json` zgodne
bit w bit miedzy biegami).

- bieg **A**: `aquari5/tpu-zakaz-twarzy`, 25 153 s (7 h 00),
  `~/bialka-env/chagas/tpu_zakaz_A/`
- bieg **B**: `antoniklimczak/notebook2100aadd4b`, 25 620 s (7 h 07),
  `~/bialka-env/chagas/tpu_zakaz_B/`

Razem **14 godzin TPU, 29 trajektorii**.

## Co bylo porownywane

Ta sama tarcza (`cel.pdb`, 1MS4 A 30-380), hotspoty 117/118/127, dlugosc 62,
te same wagi i iteracje. Jedyna roznica miedzy ramionami: ramie **zakaz**
ma 65 reszt twarzy ciecia w `zakazane_reszty`, `waga_zakazu` 2.0,
`prog_zakazu_A` 14.0. Ramie **bezkary** - bez kary.

## Wynik

| bieg | ramie | trajektorie | Relaxed | sekwencje MPNN | przyjete |
|---|---|---|---|---|---|
| A | bezkary | 6 | **2** | 40 | 0 |
| A | zakaz | 7 | **0** | 0 | 0 |
| B | bezkary | 8 | **0** | 0 | 0 |
| B | zakaz | 7 | **1** | 0 | 0 |
| razem | bezkary | 14 | 2 | 40 | **0** |
| razem | zakaz | 14 | 1 | 0 | **0** |

Fisher dwustronny:

- bieg A osobno: 0/7 vs 2/6, p = 0,19
- bieg B osobno: 1/7 vs 0/8, p = 0,47 - **i w przeciwna strone**
- oba razem: 1/14 vs 2/14, **p = 1,00**

## Wniosek

**Zakaz twarzy nie robi roznicy.** Pozorny efekt z biegu A ("kara zabila
wszystkie trajektorie") byl szumem - w biegu B kara wypadla lepiej od braku
kary. To jest dokladnie to, przed czym ostrzegalo p = 0,19: przy szesciu
i siedmiu trajektoriach kierunek jest losowy.

Warto to zapamietac jako przestroge. Gdyby bieg B nie istnial, notatka
mowilaby "kara psuje zwijanie" i brzmialoby to wiarygodnie, bo zgadzaloby
sie z notatka 27. Zgodnosc z wczesniejsza hipoteza nie jest dowodem.

## Drugi wniosek, wazniejszy

Najlepsza trajektoria z 29 to i_pTM **0,18** (ts_zakaz_l62_s786819: pLDDT
0,76, i_pAE 0,76, SC 0,64, dG -9,75, 14 reszt interfejsu). Zadna z 29 nie
doszla do etapu przyjecia. 40 sekwencji MPNN z biegu A odpadlo na pLDDT,
i_pTM i i_pAE - po 40 na 40.

Etap trajektorii BindCrafta na tej tarczy nie produkuje nic sensownego,
i 14 h TPU tego nie zmienilo. Przy ~29 min na trajektorie rozstrzygniecie
pytania o kare wymagaloby ~60 h TPU na ramie - wiecej niz tygodniowy limit.
**Ten kierunek jest zamkniety.** Jedyne, co na tej tarczy dalo trafienia, to
MPNN plus walidacja multimerowa na Macu (notatka 38), a nie dokrecanie
trajektorii.

Patrz tez: 38 (szkielet przewiduje lepiej), 27 (dyskretyzacja zabija
interfejs), 26 (walidacja AF2 zero na 140), 22 (nigdy nie doszlismy do MPNN),
21 (zacisk, zero przyjetych).
