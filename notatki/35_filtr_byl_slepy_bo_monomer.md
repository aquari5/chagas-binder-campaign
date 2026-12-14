# 35. Filtr AF2 byl slepy, bo liczylismy monomerem. Kontrola na LCB1

**Data:** 21 XI 2026, wieczor tego samego dnia co notatka 34.
Drugi blad rzedu projektu, znaleziony w ciagu jednej godziny po pierwszym.

## Wlasciwa kontrola ze znana odpowiedzia

Notatka 29 puscila przez nasz rurociag przeciwcialo 13G9 i dostala
pLDDT 0,345. Uznalem wiec, ze „nasza miara nie rozpoznaje znanej
odpowiedzi". **To byla zla kontrola.** AF2 z pusta MSA z zalozenia nie zwija
domeny zmiennej przeciwciala — przeciwciala wymagaja kontekstu linii
germinalnej. To nic nie mowi o tym, czy rurociag ocenia **nasze** bindery,
bo nasze to male wiazki helikalne de novo.

Wlasciwa kontrola to prawdziwy binder **de novo** o zmierzonym
powinowactwie: **LCB1 przeciw RBD SARS-CoV-2** (Cao i in., *Science* 2020),
55 reszt, struktura **7JZU**, lancuch A = LCB1, B = RBD.

## Rosetta nasz rozpoznaje LCB1 bez zarzutu

| miara | LCB1 surowy | **LCB1 zrelaksowany** | 13G9 | prog BindCraftu |
|---|---|---|---|---|
| dG | −19,49 | **−67,26** | −40,48 | — |
| dSASA | 1960 | **1879** | 1750 | — |
| dG/dSASA | −0,99 | **−3,58** | −2,31 | — |
| dopasowanie kształtu | 0,70 | **0,72** | 0,56 | ≥ 0,60 |
| wiazania wodorowe | 9 | 9 | 10 | — |
| hydrofobowosc | 0,28 | 0,28 | 0,28 | ≤ 0,35 |

Czyli **polowa rurociagu na Rosetcie dziala** — przepuszcza prawdziwy
binder de novo z duzym zapasem i stawia go wyzej od przeciwciala.

## AF2: tu lezal blad, i jest jednoliniowy

Te same nastawy, co w naszej walidacji (pusta MSA, 3 recykle, dwa modele):

| tryb | LCB1 model 0 | LCB1 model 1 |
|---|---|---|
| **`use_multimer = False`** (nasz) | i_pTM **0,102** | i_pTM 0,073 |
| **`use_multimer = True`** | i_pTM **0,846**, i_pAE 0,198, pAE 0,180 | i_pTM 0,177 |

**W trybie monomer nasz filtr daje binderowi o potwierdzonym
powinowactwie i_pTM 0,10 — czyli mniej, niz dawal naszym projektom
(mediana 0,145, maks 0,206).** Filtr nie byl surowy. Byl slepy.

`MULTIMER = False` wziąłem, żeby zmieścić się w pamięci T4. Oszczędność
pamięci skasowała jedyny pomiar, który w pracy o BindCrafcie koreluje
z doswiadczeniem.

## A teraz rzecz, ktora boli: po naprawie wyrok zostaje

Pierwszy nasz kandydat przeliczony multimerem (ten z najwyzszym starym
i_pTM, 0,25):

    ts_chagas_g1_l67_s874507_mpnn13   stare 0,250 -> multimer 0,204

Czyli multimer **podnosi LCB1 z 0,10 na 0,85, a naszego nie rusza.**
Jesli to sie utrzyma na calej stawce, oznacza to dwie rzeczy naraz:

1. **Miara wreszcie przechodzi wlasna kontrole** — rozdziela prawdziwy
   binder (0,85) od naszych projektow (0,20). W trybie monomer nie
   rozdzielala nic.
2. **Nasze projekty rzeczywiscie nie wiaza** — i teraz pierwszy raz
   mozna w to wierzyc, bo miara, ktora to mowi, zdala egzamin.

Zastrzezenie: to n = 1 kandydat i jeden model. Przeliczanie leci
(`walidacja_multimer.py`, 140 unikalnych sekwencji w kolejnosci malejacego
starego i_pTM, wiersz zapisywany po kazdej predykcji, ~10 min na predykcje
na Macu). Werdykt stawiam po kilkunastu.

## Co to zmienia w projektowaniu, nie tylko w ocenie

Wszystkie nasze trajektorie **projektowaly** tez w trybie monomer, bo
`MULTIMER = False` szlo i do projektowania. Czyli optymalizowalismy
i oceniali tym samym slepym modelem. Pierwsza zmiana, ktora ma teraz
mierzone uzasadnienie, to **projektowanie w trybie multimer** — czyli
domyslne nastawy BindCraftu, ktorych nigdy nie uzylismy.

Multimer przy 351 + 62 reszt nie zmiesci sie na T4 ani na jednym ukladzie
TPU. **To jest dokladnie to, na co trzymamy 12,4 USD na Modalu** (L40S,
48 GB).

## Status biegow na Kaggle w swietle notatek 34 i 35

- **`promien-20-vs-8`** — skonczony, policzony poprawnie, brak sygnalu
  (notatka 34).
- **`kara-szczelina`** — martwy: karze reszty PDB 219/250/252/253/254,
  ktorych nie dotyka ani jedna z 87 struktur. Zostaje tylko po 6 struktur.
- **`ts-tpu-nowy`** (w kolejce 17 h) i **plik TPU dla siostry** — oba
  badaja promien, czyli pytanie uniewaznione przez notatke 34. Nie warte
  slotu.

Powiazane: [34] (numeracja), [29] (zla kontrola — oslabiona), [26]
(„0 na 140" — uniewaznione trybem monomer), [32] (rejestr).
