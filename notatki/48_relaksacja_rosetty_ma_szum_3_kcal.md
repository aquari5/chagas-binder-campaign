# Relaksacja Rosetty ma szum ~3 kcal. Przewaga mpnn8 jest prawdziwa

Data: **26 XI 2026**. Skrypt: `~/bialka-env/chagas/szum_relaksacji.py`,
wynik: `~/bialka-env/chagas/czolowka_pozy_af2/szum_relaksacji.json`.

## Skad to pytanie

Ta sama struktura mpnn2 (poza AF2 model 1) dala dG **-36,37** w jednym
przebiegu i **-30,84** w drugim. **Mimo `-run:constant_seed`.**
FastRelax jest stochastyczny, a ustalone ziarno nie wystarcza: kolejnosc
pobierania liczb losowych zalezy od tego, co dzialo sie w procesie
wczesniej, wiec dwa skrypty wywolujace relaks w innym momencie dostaja
inna trajektorie.

15% roznicy na tej samej strukturze podwaza **kazde** porownanie dG
w calym projekcie.

## Pomiar: 4 niezalezne relaksacje tej samej struktury

**mpnn8** (poza AF2 model 1):

| powt. | dG | dSASA | SC | hb | unsat |
|---|---|---|---|---|---|
| 0 | -40,35 | 1825,2 | 0,58 | 9 | 2 |
| 1 | **-45,14** | 1964,1 | 0,61 | 9 | 3 |
| 2 | -41,71 | 1776,8 | 0,56 | 10 | 3 |
| 3 | **-37,09** | 1792,3 | 0,59 | 8 | 1 |
| | **-41,07 +- 3,33** | **1839,6 +- 85,4** | 0,56-0,61 | 8-10 | 1-3 |

**mpnn2** (poza AF2 model 1):

| powt. | dG | dSASA | SC | hb | unsat |
|---|---|---|---|---|---|
| 0 | -32,24 | 1907,8 | 0,58 | 6 | 3 |
| 1 | -30,59 | 1897,6 | 0,55 | 7 | 3 |
| 2 | **-34,94** | 1858,3 | 0,53 | 7 | 6 |
| 3 | -31,23 | 1771,7 | 0,52 | 5 | 4 |
| | **-32,25 +- 1,92** | **1858,8 +- 61,9** | 0,52-0,58 | 5-7 | 3-6 |

## Wnioski

**1. Szum dG to odchylenie 2-3,3 kcal**, czyli pojedynczy pomiar moze byc
o **~6-7 kcal** obok prawdy (2 sigma). Praktyczna zasada: **roznicy w dG
mniejszej niz 7 kcal z jednego przebiegu nie wolno uznawac za prawdziwa.**
dSASA ma odchylenie 60-85 A^2 (3-5%), czyli jest znacznie stabilniejsze.
Liczba wiazan wodorowych waha sie o +-1 do +-2, a `unsat` nawet 1-6 na tej
samej strukturze - to najbardziej chwiejna miara z calego zestawu i nie
powinna rozstrzygac o niczym.

**2. Przewaga mpnn8 nad mpnn2 jest prawdziwa.**
Zakresy **nie zachodza**: mpnn8 -45,14..-37,09 wobec mpnn2 -34,94..-30,59.
Roznica srednich 8,8 kcal przy szumie 3,3. Czyli nowy ranking z notatki 47
sie utrzymuje - i to niezaleznie od RMSD miedzy modelami, ktore i tak byl
glownym kryterium.

**3. mpnn8 ma energie interfejsu na poziomie przeciwciala.**
Srednia **-41,07 +- 3,33** wobec 13G9 **-40,48**. Czyli nie "95%
przeciwciala" - **tyle samo, w granicach bledu**. Zastrzezenie: liczba
13G9 tez byla policzona **raz**, wiec niesie ten sam szum; slupki bledu
dla skali odniesienia liczone osobno (notatka 49).

dSASA mpnn8 **1839,6 +- 85,4** lezy miedzy 13G9 (1750) i LCB1 (1879).

## Co trzeba poprawic w dotychczasowych notatkach

Wszystkie pojedyncze wartosci dG w notatkach 37, 41, 46 i 47 niosa
+-3 kcal i **nie wolno na ich podstawie szeregowac projektow rozniacych
sie o kilka kcal**. Nie dotyczy to:

- **dSASA** (szum 3-5%),
- **RMSD miedzy modelami AF2** - liczone na nierelaksowanych strukturach,
  calkowicie deterministyczne,
- **kontaktow i pokrycia epitopu** - jak wyzej.

Dlatego ranking w notatce 47 oparlem na zgodnosci modeli, a nie na dG -
i to byl dobry wybor, choc wtedy jeszcze nie wiedzialem, jak duzy jest
szum.

## Nauczka

Caly projekt porownywal dG do dwoch cyfr po przecinku ("dG -15,11",
"38% energii 13G9"), a trzecia cyfra znaczaca nie istniala. **Zanim
porownasz dwie liczby z narzedzia stochastycznego, policz je kilka razy.**
To koszt 3 minut i unieważnia albo potwierdza wszystkie pozostale
porownania.

Patrz tez: 47 (ranking na zgodnosci modeli), 49 (slupki bledu dla 13G9
i LCB1), 46, 41.
