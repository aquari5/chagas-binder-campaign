# Na wlasciwej pozie interfejs jest wielkosci przeciwciala. Wyrok "brakuje
# powierzchni" byl artefaktem zlej struktury

Data: **25 XI 2026**. Skrypt: `~/bialka-env/chagas/punktuj_poze_af2.py`,
wynik: `~/bialka-env/chagas/czy_oba_modele_zgadzaja/rosetta_poz_af2.json`.

Notatka 45 ustalila, ze fizyke liczylismy na pozie z MPNN, a i_pTM 0,774
dostala poza z walidacji AF2 - inna o **30 A**. Tu ta sama Rosetta,
te same progi, ale na pozach AF2.

## Wynik

| struktura | dG | dSASA | SC | n_res | hb | unsat | hydrofob |
|---|---|---|---|---|---|---|---|
| **mpnn2, AF2 model 1 (i_pTM 0,774)** | **-36,37** | **1927,5** | 0,54 | **18** | 5 | 6 | 0,28 |
| mpnn2, AF2 model 0 (i_pTM 0,132) | -9,19 | 922,8 | 0,60 | 10 | 1 | 1 | 0,27 |
| mpnn2, **poza z MPNN** (to podawalismy) | -15,11 | 770,6 | 0,73 | 10 | 2 | 1 | 0,28 |
| mpnn11, AF2 model 0 (i_pTM 0,559) | -28,86 | 1356,0 | 0,67 | 13 | 4 | 3 | 0,15 |
| mpnn11, AF2 model 1 (i_pTM 0,454) | -26,50 | 1404,2 | 0,66 | 12 | 4 | **0** | 0,15 |
| mpnn11, **poza z MPNN** | -24,48 | 1027,3 | 0,68 | 10 | 4 | - | 0,17 |
| **13G9** (KD 0,72 nM) | -40,48 | 1750,2 | 0,56 | - | 10 | - | 0,28 |
| **LCB1** (de novo, dziala) | -67,26 | 1879,4 | 0,72 | 20 | 9 | 6 | 0,28 |

## Co to zmienia

**Wyrok "brakuje nam powierzchni kontaktu", powtarzany w notatkach 37, 41
i w PODSUMOWANIU, byl artefaktem liczenia na zlej strukturze.**

Na pozie, ktora przewiduje najpewniejszy model AF2, mpnn2 ma:

- **dSASA 1927,5 A^2** - czyli **110% powierzchni 13G9** i wiecej niz
  LCB1 (1879,4). Nie "44% przeciwciala", jak pisalem.
- **dG -36,37** - **90% energii 13G9**. Nie 38%.
- **18 reszt interfejsu** - przy 20 u LCB1.
- 5 wiazan wodorowych (prog 3) - zdane, w przeciwienstwie do pozy z MPNN.

Czyli nie brakuje nam powierzchni. Na tej pozie mamy interfejs **skali
przeciwciala**.

## Ale to ciecie idzie w dwie strony - uczciwie

Na tej samej pozie **pogarsza sie** to, czym sie chwalilem:

- **SC spada z 0,73 na 0,54** - czyli ponizej progu BindCraftu (0,55)
  i ponizej 13G9 (0,56). "Przylegamy lepiej niz przeciwcialo" dotyczylo
  pozy z MPNN i trzeba to wycofac.
- **niezaspokojone wiazania wodorowe rosna z 1 na 6** (prog 4) - czyli
  duzy interfejs, ale nie wysycony. Dla porownania LCB1 ma tez 6, wiec
  nie jest to dyskwalifikacja.

Stan filtrow dla mpnn2 na pozie AF2 model 1: zdaje **wszystkie cztery
progi AF2** (pLDDT 0,868, pTM 0,921, i_pTM 0,774, i_pAE 0,257), zdaje dG,
dSASA, n_res, hbonds i hydrofobowosc. **Odpada na trzech rzeczach:**
modelu 0 (gdzie wszystko leci), SC 0,54 przy progu 0,55, i unsat 6 przy
progu 4.

## Dlaczego wolno wierzyc pozie AF2, a nie pozie MPNN

Trzeba to uzasadnic, bo inaczej jest to wybieranie liczb, ktore lepiej
wygladaja - czyli dokladnie blad z notatek 42-43.

Uzasadnienie jest **niezalezne od tych liczb** i pochodzi z notatki 44:
przy LCB1, gdzie **znamy prawde z krystalu**, poza modelu o wysokim i_pTM
stala **0,83 A od krystalu**, a poza o niskim i_pTM - 41,7 A. Czyli
kryterium "bierz poze modelu o najwyzszym i_pTM" zostalo sprawdzone na
przypadku ze znana odpowiedzia, **przed** zastosowaniem go tutaj.

Zastrzezenie: to kalibracja na **jednym** bialku. Dwie pozy mpnn2 roznia
sie o 30 A i **co najwyzej jedna jest prawdziwa** - albo zadna.

## mpnn11 wyglada teraz inaczej, niz myslalem

Jego dwie pozy AF2 sa **fizycznie zgodne** (dSASA 1356 i 1404, dG -28,9
i -26,5, SC 0,67 i 0,66), mimo 48 A RMSD miedzy nimi - co potwierdza
domysl z notatki 45, ze to ta sama latka w innej orientacji.
A poza modelu 1 **zdaje wszystkie progi Rosetty**, z **zerem
niezaspokojonych wiazan wodorowych** i hydrofobowoscia 0,15.

Jego jedynym problemem jest i_pTM: 0,559 i 0,454, czyli drugi model
ponizej progu 0,50.

## Ktory projekt jest lepszy - nie wiem, i tak to zapisuje

- **mpnn2**: najlepsza pojedyncza poza (interfejs skali przeciwciala,
  dG 90% 13G9) i najwyzszy i_pTM (0,774), ale modele **skrajnie
  niezgodne** - dG -9,19 vs -36,37, dSASA 923 vs 1928.
- **mpnn11**: slabsza pojedyncza poza, ale **powtarzalna** miedzy
  modelami i czystsza chemicznie (unsat 0, hydrofob 0,15).

Bez pomiaru nie da sie tego rozstrzygnac. Do zamowienia nalezy wziac
**oba**, i to jest argument za tym, zeby w piatce byly rozne szkielety.

## Co poprawic w plikach

- `punktuj_czolowke_multimer.py` bierze PDB z `mpnn_szostka/robocze/`.
  Powinien brac strukture z walidacji AF2 (model o najwyzszym i_pTM).
  **Nie poprawiam skryptu teraz** - zasada z notatki 32 - ale caly
  `rosetta_czolowka_multimer.csv` (8 projektow) jest policzony na
  niewlasciwych pozach i do przeliczenia.
- NAJLEPSZE_BIALKA i PODSUMOWANIE poprawione tego samego dnia.

Patrz tez: 45 (dwie pozy), 44 (i_pTM sledzi poze), 41 (liczby na pozie
MPNN), 37 ("binder lezy w rowie" - do sprawdzenia na wlasciwej pozie).
