# 24. Dwanascie kandydatow po relaksacji: szesc przechodzi wszystkie progi Rosetty

**Data:** 18 XI 2026, lokalnie na macu. Ciag dalszy notatki 23.

## Lekcja metodologiczna, ktora kosztowala mnie bledna teze

Punktowalem 120 sekwencji na **nieruchomym** szkielecie (tylko przepakowanie
lancuchow bocznych) i oglosilem ranking. Byl prawie bezwartosciowy.
Po `FastRelax` **wszystkie dwanascie** zrelaksowanych kandydatow ma dG < 0:

| kandydat | dG przed | dG po | zmiana |
|---|---|---|---|
| g1_l57_s931809 mpnn15 | **+20,89** | **−22,45** | 43 jednostki |
| g1_l57_s931809 mpnn20 | **+20,42** | **−22,03** | 42 |
| g0_l63_s329454 mpnn12 | +0,74 | −10,31 | 11 |
| g0_l64_s675465 mpnn5 | −5,45 | **−29,52** | 24 |

Dodatnie dG bylo **wylacznie artefaktem nanoszenia** sekwencji na sztywny
szkielet. Co wazniejsze: na podstawie tych liczb napisalem, ze moja wczesniejsza
typa (g1_l57, wybrana po skladzie aminokwasow) jest zla. **Ta korekta byla
przedwczesna** — po relaksacji g1_l57 wypada bardzo dobrze, a jedna jej
sekwencja ma najlepsze dopasowanie ksztaltu w calej stawce (SC 0,77).
Regula: **nie oglaszac rankingu z punktacji na sztywnym szkielecie.**

## Wynik koncowy, uszeregowany po dG

| # | kandydat | dG | dSASA | dG/dSASA | SC | n_res | unsat |
|---|---|---|---|---|---|---|---|
| 1 | g0_l64_s675465 mpnn5 | **−29,52** | 1176,6 | −2,51 | 0,71 | **16** | 1 |
| 2 | g0_l64_s675465 mpnn12 | −25,70 | **1269,6** | −2,02 | 0,61 | 14 | 1 |
| 3 | g1_l67_s874507 mpnn6 | −24,65 | 1109,5 | −2,22 | 0,65 | 9 | 1 |
| 4 | g1_l57_s931809 mpnn15 | −22,45 | 1040,8 | −2,16 | 0,65 | 12 | **0** |
| 5 | g1_l57_s931809 mpnn20 | −22,03 | 1018,4 | −2,16 | **0,77** | 10 | 1 |
| 6 | g1_l67_s874507 mpnn3 | −21,41 | 864,9 | −2,48 | 0,68 | 8 | 2 |
| 7 | g0_l73_s772034 mpnn10 | −17,82 | 923,2 | −1,93 | 0,69 | 11 | 1 |
| 8 | g0_l61_s350389 mpnn3 | −15,89 | 757,3 | −2,10 | 0,68 | 10 | 1 |
| 9 | g0_l73_s772034 mpnn20 | −15,89 | 924,3 | −1,72 | 0,67 | 11 | 2 |
| 10 | g0_l61_s350389 mpnn10 | −13,31 | 700,4 | −1,90 | **0,75** | 8 | 1 |
| 11 | g0_l63_s329454 mpnn12 | −10,31 | 827,9 | −1,25 | 0,57 | 12 | 0 |
| 12 | g0_l63_s329454 mpnn2 | −6,97 | 868,3 | −0,80 | 0,40 | 10 | 1 |

**Szesc pierwszych przechodzi wszystkie progi filtrow BindCraftu po stronie
Rosetty**: dG < 0, dSASA >= 1, ShapeComplementarity >= 0,6, n_res >= 7.

## MPNN naprawde poprawil interfejsy

| struktura | dG trajektorii | dG najlepszej | dSASA traj. | dSASA najl. |
|---|---|---|---|---|
| g0_l64_s675465 | −13,80 | **−29,52** | 778,7 | **1176,6** |
| g1_l67_s874507 | −18,48 | −24,65 | 867,1 | 1109,5 |
| g1_l57_s931809 | −18,00 | −22,45 | 1048,4 | 1040,8 |
| g0_l63_s329454 | −2,49 | −10,31 | 476,4 | 827,9 |
| g0_l73_s772034 | −15,95 | −17,82 | 840,8 | 923,2 |
| g0_l61_s350389 | −12,94 | −15,89 | 675,2 | 757,3 |

Czyli **nasza teza, ze interfejsy sa beznadziejnie chude, byla za ostra.**
Szkielety mialy 5-12 reszt kontaktu i 476-1048 A^2; po przeprojektowaniu
sekwencji i relaksacji mamy 8-16 reszt i do 1270 A^2. Interfejs 1177 A^2
z dG −29,5 i SC 0,71 to nie otarcie, to interfejs.

## Czego nadal NIE wiemy, i to jest polowa odpowiedzi

Brakuje **calej strony AF2**: `pLDDT >= 0,8` i `i_pTM >= 0,5` liczone na
ponownym przewidzeniu struktury dla tych sekwencji. Rosetta mowi, ze kompleks
jest korzystny energetycznie **przy zalozeniu, ze ta struktura istnieje**.
Czy AF2 ja potwierdzi — nie wiemy, a `FastRelax` potrafi „naprawic" rzeczy,
na ktore AF2 sie nie zgodzi. To wymaga karty.

Czolowy kandydat ma hotspoty z **kieszeni** (59,119,312), trzeci z **epitopu**
(117,199,200,201,127). Zadnej historii z tego nie buduje — notatka 22
pokazala brak roznicy przy p = 1,000.

## Pliki

- `~/bialka-env/chagas/mpnn_szostka/rosetta.csv` — 120 sekwencji, przepakowanie
- `~/bialka-env/chagas/mpnn_szostka/rosetta_relax.csv` — 12 po relaksacji
- `~/bialka-env/chagas/mpnn_szostka/zrelaksowane/*.pdb` — struktury
- `03_sekwencje/chagas_mpnn/kandydaci.csv` — tabela uszeregowana

Powiazane: [23], [22].

---

# UZUPELNIENIE 19 XI: siodmy szkielet i druga stochastyczna pulapka

Po dolaczeniu struktury z biegu schladzania (notatka 25) mamy **7 szkieletow,
140 sekwencji, 14 zrelaksowanych kandydatow**. Pelny ranking po dG:

| # | kandydat | dG | dSASA | SC | n_res | unsat | progi |
|---|---|---|---|---|---|---|---|
| 1 | g1_l67_s874507 m13 | **−27,27** | 1175,9 | 0,71 | 11 | 1 | OK |
| 2 | g1_l57_s931809 m12 | −25,06 | 1016,2 | 0,74 | 12 | **0** | OK |
| 3 | g0_l64_s675465 m2 | −24,25 | 934,2 | 0,67 | 12 | **0** | OK |
| 4 | g1_l57_s931809 m20 | −22,03 | 1018,4 | **0,77** | 10 | 1 | OK |
| 5 | g1_l67_s874507 m1 | −21,93 | 1001,2 | 0,71 | 9 | 1 | OK |
| 6 | g0_l64_s675465 m10 | −20,81 | 858,2 | 0,57 | 10 | 0 | nie |
| 7 | g0_l73_s772034 m8 | −18,27 | 914,8 | 0,71 | 12 | 1 | OK |
| 8 | g0_l73_s772034 m10 | −17,82 | 923,2 | 0,69 | 11 | 1 | OK |
| 9 | g0_l63_s329454 m3 | −16,85 | 987,7 | 0,64 | 13 | **0** | OK |
| 10 | g0_l61_s350389 m5 | −15,88 | 769,9 | 0,73 | 9 | 0 | OK |
| 11 | **g0_l62_s655780 m3** | −15,76 | 714,0 | 0,70 | 9 | 1 | OK |
| 12 | **g0_l62_s655780 m15** | −13,89 | 704,8 | 0,68 | 8 | 1 | OK |
| 13 | g0_l61_s350389 m19 | −12,87 | 685,7 | 0,69 | 9 | 0 | OK |
| 14 | g0_l63_s329454 m2 | −6,97 | 868,3 | 0,40 | 10 | 1 | nie |

**12 z 14 przechodzi wszystkie progi Rosetty** (dG < 0, dSASA >= 1,
SC >= 0,6, n_res >= 7). Nowy szkielet (pogrubiony) wchodzi na miejsca 11-12,
dokladnie tam, gdzie zapowiadala jego mala zakopana powierzchnia.

## Druga pulapka stochastyczna tego samego dnia

Ranking **zmienil sie miedzy biegami** i nie dlatego, ze zmienily sie dane.
PyRosetta zasiewa generator liczb losowych **z zegara**, jesli nie podac
`-run:constant_seed`. Ta sama sekwencja na tym samym szkielecie:

    g0_l64_s675465 mpnn5:  dG −5,45 (pierwszy bieg)  wobec  −2,76 (drugi)

To przesunelo wybor czolowki do relaksacji, wiec w kazdym biegu relaksowaly
sie **inne** sekwencje i „najlepszy kandydat" byl inny. Sprawdzilem osobno,
ze w obrebie jednego procesu przepakowanie jest powtarzalne — rozbieznosc
bierze sie z zasiewu przy `pr.init()`.

**Poprawione:** oba skrypty punktujace maja teraz
`-run:constant_seed -run:jran 1618033`.

Wniosek, ktory trzeba zapamietac razem z notatka 25: **nie ogladac rankingu
z niezasianego losowania.** Zakres dG (−27 do −7) jest stabilny, pojedynczy
zwyciezca nie byl.

---

# KOREKTA 19 XI, wieczorem: te liczby Rosetty NIE potwierdzily sie w AF2

Walidacja AF2 wszystkich 140 sekwencji (notatka 26) dala **0 kandydatow
przechodzacych progi**, przy najlepszym i_pTM 0,206 wobec progu 0,50.
Korelacja dG z i_pTM: **r = +0,161**, czyli brak zwiazku (zgodnosc dalaby
r ujemne, bo dG jest tym lepsze im nizsze).

Zdanie z tej notatki — „interfejs 1177 A^2 z dG −29,5 i SC 0,71 to nie
otarcie, to interfejs" — **jest nieuprawnione**. `FastRelax` wtlacza
kompleks w najblizsze minimum, zakladajac, ze kompleks istnieje; AF2 pyta,
czy powstanie. Tabela nizej zostaje jako zapis tego, co Rosetta policzyla,
ale **nie jest to dowod na wiazanie**.
