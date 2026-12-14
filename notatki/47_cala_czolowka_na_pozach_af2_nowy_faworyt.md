# Cala czolowka na pozach AF2. Nowy faworyt i nowa darmowa miara jakosci

Data: **26 XI 2026**. Skrypt:
`~/bialka-env/chagas/przelicz_czolowke_na_pozach_af2.py`,
wynik: `~/bialka-env/chagas/czolowka_pozy_af2/wynik.json`.

Osiem czolowych projektow: oba modele AF2 multimer przewidziane i zapisane,
RMSD bindera **miedzy modelami**, kontakty z celem, a Rosetta na pozie
modelu o **wyzszym i_pTM** (kryterium sprawdzone na LCB1 - notatka 44).

Kontrola nalozenia: RMSD **celu** miedzy modelami 0,06-0,10 A we wszystkich
osmiu przypadkach, czyli wartosci RMSD bindera sa wiarygodne.

## Tabela

| projekt | i_pTM | **RMSD modeli** | dG | dSASA | SC | n_res | hb | unsat | epitop | m. aktywne |
|---|---|---|---|---|---|---|---|---|---|---|
| **mpnn8** g0_l62 | 0,745 | **1,6 A** | **-38,35** | 1822,0 | 0,59 | 17 | 8 | 5 | 8 | 1 |
| **mpnn9** g0_l62 | 0,689 | **4,8 A** | -28,44 | 1662,6 | 0,58 | 17 | **9** | 3 | 8 | 0 |
| mpnn18 g0_l61 | 0,450 | 23,1 A | -24,85 | 1251,1 | 0,47 | 13 | 4 | 1 | **0** | 0 |
| mpnn7 g0_l62 | 0,648 | 24,5 A | -36,06 | 1736,0 | 0,58 | 16 | **9** | 3 | 7 | 0 |
| mpnn2 g0_l62 | **0,774** | 30,1 A | -30,84 | 1800,8 | 0,52 | 18 | 4 | 4 | **9** | **2** |
| mpnn17 g1_l67 | 0,439 | 43,2 A | -25,57 | 1238,0 | 0,59 | 11 | 2 | 3 | 7 | 1 |
| mpnn6 g1_l67 | 0,431 | 45,3 A | -27,20 | 1452,0 | 0,64 | 12 | 5 | 1 | 5 | **3** |
| mpnn11 g1_l67 | 0,559 | 48,0 A | -28,02 | 1374,0 | 0,66 | 13 | 3 | 3 | 7 | 1 |
| **13G9** KD 0,72 nM | - | - | -40,48 | 1750,2 | 0,56 | - | 10 | - | - | - |
| **LCB1** dziala | - | - | -67,26 | 1879,4 | 0,72 | 20 | 9 | 6 | - | - |

Tabela uporzadkowana po **zgodnosci modeli**, nie po i_pTM.

## 1. Wyrok "brakuje nam powierzchni" upada dla CALEJ osmiorki

Na pozach AF2 interfejsy maja **1238-1822 A^2**, podczas gdy na pozach
z MPNN mialy 660-1030 (notatka 41). Cztery projekty przekraczaja
powierzchnie 13G9 (1750 A^2) albo sa jej bliskie, a **dG -38,35 to 95%
energii 13G9**. To nie dotyczylo tylko mpnn2 - to byl blad w calej ocenie
projektu.

## 2. Nowy faworyt: mpnn8, nie mpnn2

**mpnn8 ma RMSD miedzy modelami 1,6 A.** Oba modele AF2 stawiaja go
praktycznie w tym samym miejscu. Przy tym dG -38,35 (95% 13G9),
dSASA 1822 (104% 13G9), SC 0,59 (**lepsze niz 13G9** 0,56), 8 wiazan
wodorowych przy 10 u przeciwciala, 8 reszt epitopu.

**mpnn2, dotychczasowy faworyt, jest odstajacy.** Najwyzszy i_pTM (0,774),
ale 30,1 A rozbieznosci miedzy modelami, tylko 4 wiazania wodorowe
i najgorsze SC w rodzinie (0,52). Czyli jedna poza wyglada swietnie,
a druga mowi cos zupelnie innego.

**mpnn9 drugi**: 4,8 A zgodnosci, 9 wiazan wodorowych, tylko 3
niezaspokojone - chemicznie najczystszy z calej osmiorki.

## 3. NOWE: zgodnosc pozy NIE jest cecha szkieletu

To wazne, bo lamie wzor z notatek 40 i 41.

W obrebie jednego szkieletu `g0_l62_s655780`: **1,6 / 4,8 / 24,5 / 30,1 A**.
Rozstep dwudziestokrotny przy **tej samej bryle**. Tymczasem wielkosc
interfejsu byla cecha szkieletu z dokladnoscia 4% (notatka 41),
a podatnosc na trafienia tez (notatka 40).

Czyli: **szkielet decyduje, GDZIE i JAK DUZY bedzie interfejs. Sekwencja
decyduje, czy poza jest JEDNOZNACZNA.** To pierwsza cecha w calym
projekcie, ktora nalezy do sekwencji, a nie do bryly - i jedyna, ktora
rozdziela projekty w obrebie rodziny.

Cala rodzina `g1_l67` (mpnn11, 17, 6) ma 43-48 A, czyli jest
nieokreslona. Razem z mniejszymi interfejsami (1238-1452 A^2) to czyni ja
slabszym kandydatem, niezaleznie od tego, ze jej SC jest najwyzsze.

## 4. Miejsce wiazania jest powtarzalne, nawet gdy poza nie jest

**Siedem z osmiu projektow dotyka tego samego rdzenia: Tyr119, 121, 311,
312** - wszystkie w epitopie 13G9. Czesto dochodza 200, 201 i 248.
To zachodzi mimo RMSD 1,6-48 A miedzy modelami i mimo trzech roznych
szkieletow.

Czyli **latka jest odtwarzalna, orientacja bindera na niej nie**.
To tez tlumaczy zagadke z notatki 45: duze RMSD przy zblizonych zestawach
kontaktow = ta sama latka, inna orientacja.

Trzy projekty dotykaja dodatkowo **miejsca aktywnego**: mpnn2 (Arg35,
Asp59), mpnn6 (Arg35, Asp59, Arg314) i po jednej reszcie mpnn8, mpnn11,
mpnn17.

## 5. mpnn18 wypada z piatki do zamowienia

Na pozie z MPNN dotykal 4 reszt epitopu, w tym Tyr119 (notatka 41).
**Na pozie AF2 nie dotyka ani jednej.** Ma tez najgorsze SC (0,47)
i najmniejszy interfejs z g0. Zamiast niego do piatki wchodzi mpnn7.

## Nowa piatka do zamowienia (gdyby byly pieniadze)

Uporzadkowana po zgodnosci modeli, nie po i_pTM:

1. **mpnn8** - 1,6 A, dG -38,35, SC 0,59, 8 hb, 8 reszt epitopu
2. **mpnn9** - 4,8 A, 9 hb, unsat 3, 8 reszt epitopu
3. **mpnn7** - 24,5 A, dG -36,06, 9 hb, unsat 3
4. **mpnn2** - 30,1 A, ale najwyzszy i_pTM i 2 reszty miejsca aktywnego
5. **mpnn11** - inny szkielet (roznorodnosc), 7 reszt epitopu, SC 0,66

Plik: `05_zgloszenie/do_pomiaru_gdyby_byla_okazja.fasta` - zaktualizowany.

## Zastrzezenie: dG niesie szum relaksacji

Ta sama struktura mpnn2 dala dG **-36,37** w jednym przebiegu i **-30,84**
w drugim, mimo `-run:constant_seed`. FastRelax jest stochastyczny,
a ustalone ziarno nie wystarcza, bo kolejnosc pobierania liczb losowych
zalezy od tego, co w procesie dzialo sie wczesniej. Rozrzut zmierzony
osobno - **notatka 48**. Do tego czasu roznic w dG mniejszych niz ~6 kcal
nie wolno traktowac jako prawdziwych.

To nie dotyczy **RMSD miedzy modelami** ani **kontaktow** - te sa
deterministyczne (liczone na nierelaksowanych strukturach AF2) i wlasnie
na nich oparty jest nowy ranking.

Patrz tez: 46 (mpnn2 na pozie AF2), 45 (dwie pozy), 44 (i_pTM sledzi poze),
41 (liczby na pozach MPNN - uniewaznione), 43 (BINDI zgodny na 5 modelach).
