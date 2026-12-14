# Wielkosc interfejsu tez jest cecha szkieletu. I kloci sie z i_pTM

Data: 23 XI 2026. Rosetta (FastRelax + `score_interface`) na osmiu czolowych
projektach wylonionych walidacja multimerowa ze wszystkich 140.
Zrodlo: `~/bialka-env/chagas/mpnn_szostka/rosetta_czolowka_multimer.csv`,
log `punktuj_czolowke_140.log`.

## Wyniki

| projekt | i_pTM | dG | dSASA | SC | reszty | unsat |
|---|---|---|---|---|---|---|
| g0_l62_s655780_mpnn2 | 0,774 | -15,11 | 770,6 | 0,73 | 10 | 1 |
| g0_l62_s655780_mpnn8 | 0,745 | -14,16 | 713,0 | 0,66 | 9 | 1 |
| g0_l62_s655780_mpnn9 | 0,689 | -16,10 | 701,8 | 0,71 | 8 | 1 |
| g0_l62_s655780_mpnn7 | 0,648 | -16,10 | 702,2 | 0,75 | 8 | 1 |
| g1_l67_s874507_mpnn11 | 0,559 | **-24,48** | **1027,3** | 0,68 | 10 | 2 |
| g0_l61_s350389_mpnn18 | 0,450 | -11,80 | 660,5 | 0,71 | 9 | 0 |
| g1_l67_s874507_mpnn17 | 0,439 | -21,45 | 946,8 | 0,64 | 8 | 2 |
| g1_l67_s874507_mpnn6 | 0,431 | -21,99 | 982,4 | 0,69 | 8 | 1 |
| **13G9** (KD 0,72 nM) | - | **-40,48** | **1750,2** | 0,56 | - | - |
| **LCB1** (de novo) | - | **-67,26** | **1879,4** | 0,72 | 20 | 6 |

## 1. Dopasowanie ksztaltu mamy lepsze niz przeciwcialo

SC naszych osmiu: 0,64-0,75, srednio 0,70. 13G9 ma 0,56, LCB1 0,72.
Nie jest to pochwala naszych projektow, a raczej uwaga o 13G9: prawdziwe
przeciwcialo nie potrzebuje idealnego przylegania, bo nadrabia
powierzchnia. My mamy odwrotnie - przylegamy swietnie na malej latce.

## 2. Wielkosc interfejsu jest cecha szkieletu, nie sekwencji

| szkielet | n | dSASA | dG | SC |
|---|---|---|---|---|
| g0_l62_s655780 | 4 | **721,9 +- 28,5** | -15,37 +- 0,81 | 0,71 +- 0,03 |
| g1_l67_s874507 | 3 | **985,5 +- 32,9** | -22,64 +- 1,32 | 0,67 +- 0,02 |

Zakres wewnatrz szkieletu: 69 i 81 A^2. **Odstep miedzy szkieletami:
176 A^2, bez zachodzenia.** Cztery rozne sekwencje na tym samym szkielecie
daja interfejs tej samej wielkosci z dokladnoscia 4%. To trzeci raz, kiedy
cecha okazuje sie wlasnoscia bryly, a nie sekwencji - po KRAS-ie
(rozroznianie peptydu) i po notatce 40 (podatnosc na trafienia). Tym razem
na **mierze fizycznej**, nie na przewidywaniu. To mocniejszy argument niz
tamte dwa.

## 3. I_pTM klóci sie z fizyka

Na tych osmiu: r(i_pTM, dSASA) = **-0,50**, r(i_pTM, dG) = **+0,43**
(dG ujemne znaczy lepsze, wiec dodatnie r to tez zly znak). Czyli nasza
miara wybierajaca trafienia wskazuje projekty o **mniejszym i slabszym**
interfejsie. Wewnatrz szkieletu g0_l62 to samo: najwyzszy i_pTM (0,774) ma
najgorsze dG z czworki (-15,11 przy -16,10).

**Ale uwaga - tego nie wolno przeceniac.** Osiem projektow i dwa szkielety,
ktore roznia sie w obu miarach naraz. Nie da sie odróżnić "i_pTM klóci sie
z dG" od "te dwa szkielety przypadkiem roznia sie w przeciwnych kierunkach".
Wniosek w mocnej formie wymagalby wiecej szkieletow z trafieniami, a mamy
dwa. Zapisuje jako sygnal do sprawdzenia, nie jako ustalenie.

## 4. Gdzie naprawde jestesmy

Najlepszy projekt: dG **38%** tego co 13G9 i 22% tego co LCB1, dSASA
**41%** i 38%. Szkielet g1_l67 jest pod tym wzgledem lepszy (56% / 59%
dSASA), tylko AF2 go nizej ocenia. Zaden z osmiu nie zbliza sie do skali
odniesienia. Brakuje nam **powierzchni kontaktu**, nie jakosci przylegania.

Wniosek projektowy: dluzsze bindery i szkielety o wiekszej twarzy kontaktu.
g1_l67 ma 67 reszt przeciw 62 u g0_l62 i daje o 36% wiekszy interfejs -
kierunek jest widoczny juz na tych dwoch.

Patrz tez: 40 (szkielet decyduje przez rozrzut), 35 (filtr byl slepy bo
monomer), 37 (binder lezy w rowie po cieciu), 39 (zakaz twarzy nic nie dal).

---

## SPROSTOWANIE, 25 XI 2026: wniosek projektowy z punktu 4 byl zly

Napisalem tu "wniosek projektowy: dluzsze bindery i szkielety o wiekszej
twarzy kontaktu; g1_l67 daje o 36% wiekszy interfejs, kierunek jest
widoczny". **To bylo przedwczesne, bo nie policzylem, GDZIE te interfejsy
siedza.** Policzone (kontakty 4,5 A na zrelaksowanych strukturach,
numeracja 1MS4):

| szkielet | reszty celu | w epitopie 13G9 |
|---|---|---|
| g0_l62_s655780 | 117, 119, 122, 201, 248, 279, 282, 309, 311, 312 | **5-7 z 7-10** |
| g1_l67_s874507 | 48, 49, 50, 107, 109, 237, 238, 273, 301, 302 | **0 z 10** |

`g1_l67_s874507` wiaze **przypadkowa latke po drugiej stronie bialka**.
Jego lepsze dG i wieksze dSASA sa bez znaczenia, bo nie dotyka celu,
o ktory chodzi. Rodzina `g0_l62` ma mniejszy interfejs, ale siada na
epitopie 13G9 i dotyka **Tyr119** - reszty, ktorej unieruchomienie jest
mechanizmem dzialania tego przeciwciala.

**Wlasciwy wniosek: tozsamosc miejsca bije wielkosc interfejsu.**
Powierzchni trzeba szukac **na szkielecie rodziny g0_l62**, nie przez
przeskok na szkielet, ktory jest wiekszy w zlym miejscu.

Szczegoly: `../NAJLEPSZE_BIALKA.md`, `../NAUCZKI.md` punkt C1.
