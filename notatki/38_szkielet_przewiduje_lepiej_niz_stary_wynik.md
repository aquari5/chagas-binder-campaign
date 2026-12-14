# 38. Szkielet przewiduje wynik lepiej niz jakakolwiek ocena sekwencji

**Data:** 22 XI 2026, po 67 ze 140 sekwencji przeliczonych multimerem.

## Pomiar

Ponowna walidacja (notatka 35) dala pierwsze 67 sekwencji. Ustawione byly
w kolejnosci malejacego **starego** wyniku monomerowego. Sprawdzenie, czy ta
kolejnosc cos znaczy:

| porownanie | wynik |
|---|---|
| stary monomer i_pTM vs nowy multimer i_pTM | r = +0,451 (n = 67) |
| to samo bez odstajacego 0,745 | r = +0,471 (n = 66) |

Czyli stary wynik **cos** niesie — ale caly jego zakres to 0,131–0,250,
a LCB1, prawdziwy binder, dostal w tym trybie 0,102. To pasmo szumu.

Szkielet dzieli te same dane znacznie ostrzej:

| szkielet | n | najlepszy | mediana |
|---|---|---|---|
| g0_l62_s655780 | 4 | **0,745** | 0,138 |
| g1_l67_s874507 | 12 | 0,439 | **0,254** |
| g0_l61_s350389 | 2 | 0,309 | 0,224 |
| g0_l73_s772034 | 9 | 0,216 | 0,193 |
| g1_l57_s931809 | 20 | 0,257 | 0,150 |
| g0_l64_s675465 | 18 | 0,239 | 0,150 |
| g0_l63_s329454 | 2 | 0,137 | 0,135 |

Mann-Whitney:

- g1_l67_s874507 (n = 12) vs g1_l57_s931809 (n = 20): **p = 0,0001**
- g1_l67_s874507 (n = 12) vs cala reszta bez odstajacego (n = 54): **p < 0,0001**

## Co z tego wynika

**Sekwencje z jednego szkieletu daja podobne wyniki, a szkielety roznia sie
miedzy soba bardziej, niz ocena sekwencji potrafi przewidziec.** To znaczy, ze
MPNN nie jest tu wasktym gardlem — geometria szkieletu jest. Dwadziescia
sekwencji ze zlego szkieletu nie dogoni jednej z dobrego.

### Blad w kolejce, ktory to ujawnilo

**16 z 20 sekwencji szkieletu g0_l62_s655780 lezalo nieprzeliczonych na koncu
kolejki** — bo ich stare wyniki monomerowe sa niskie. A to jest szkielet,
ktory dal nasz jedyny projekt powyzej 0,50 (i_pTM 0,745, drugi w kolejnosci
ma 0,439). Monomer ich nie widzi dokladnie tak, jak nie widzial LCB1.

Kolejke przestawilem (`walidacja_multimer_szkielet.py`, dopisuje do tego
samego CSV i pomija policzone): najpierw trzy szkielety z gory tabeli, potem
reszta. 42 z 73 pozostalych sekwencji to te trzy szkielety.

Jedno ostrzezenie do samego siebie: g0_l62_s655780 ma mediane 0,138 przy
najlepszym 0,745, a pierwsza jego dopisana sekwencja (mpnn16) dala 0,123.
Ten szkielet moze byc **zmienny**, nie rownomiernie dobry. Pierwszenstwo
dalem mu dlatego, ze 0,745 to jedyne trafienie jakie mamy — nie dlatego, ze
wiem, ze reszta jego sekwencji bedzie dobra. Te 15 pomiarow to rozstrzygnie.

## Konsekwencja dla projektu

Przy wybieraniu kandydatow do nastepnej rundy **licze na szkielet, nie na
sekwencje**: lepiej wziac kilka sekwencji z kazdego dobrego szkieletu niz
wszystkie najlepsze sekwencje, bo te ostatnie moga pochodzic z jednego.
Dotyczy to tez 140 nowych sekwencji z `mpnn_tpu/sekwencje.csv` (7 szkieletow
z TPU, te siedzace na epitopie) — tam tez bede patrzyl na szkielet.

Powiazane: [35] filtr byl slepy, [33] rozmiar interfejsu, [37] rów po cieciu.

---

## SPROSTOWANIE, 23 XI 2026 (po domknieciu wszystkich 140)

Wniosek "szkielet przewiduje lepiej" jest prawdziwy, ale **test, ktory tu
uzylem, byl zly**. Mann-Whitney porownuje medianY, a na pelnych 140
sekwencjach mediana szkieletu nie mowi nic o tym, czy szkielet da trafienie:

`g0_l62_s655780` ma **szosta z siedmiu median** (0,136) i trzyma
**4 z 5 trafien**, w tym maksimum 0,774.

Czyli gdybym w chwili pisania tej notatki wybieral szkielet pierwszenstwa
wedlug mediany i swojego wlasnego testu, wybralbym zly. Wybralem dobrze
z innego powodu: `g0_l62_s655780` dal jedyne znane wtedy trafienie,
i to - nie statystyka - zadecydowalo. Napisalem to zresztą wprost
w ostrzezeniu na koncu tej notatki i dobrze, ze napisalem.

Wlasciwa miara to **rozrzut**, nie srodek. Szczegoly w notatce 40.
