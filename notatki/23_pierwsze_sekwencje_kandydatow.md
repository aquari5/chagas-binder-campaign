# 23. Pierwsze 120 sekwencji kandydatow — policzone lokalnie, w osiem sekund

**Data:** 18 XI 2026. Liczone na macu Antoniego, bez karty i bez kwoty.

## Co zostalo zrobione

Odtworzenie kroku MPNN z BindCraftu, **nie przyblizenie**: ten sam
`mk_mpnn_model` z ColabDesign (jest w `~/bialka-env/.venv`), model
`v_48_020`, wagi `soluble`, temperatura 0,1, 20 sekwencji na strukture,
cysteina wykluczona, `backbone_noise` 0, lancuch A zamrozony i reszty
interfejsu bindera tez zamrozone (`mpnn_fix_interface = True`).

Wejscie: szesc szkieletow z `Trajectory/Relaxed` z calej historii projektu
(notatka 22). Skrypt: `~/bialka-env/chagas/mpnn_lokalnie.py`.
Wyjscie: `~/bialka-env/chagas/mpnn_szostka/sekwencje.csv`.

**120 sekwencji, wszystkie unikalne. Czas: osiem sekund na procesorze.**
Etap, ktory przez 71 trajektorii nigdy nie zdazyl ruszyc na Kaggle,
wykonuje sie lokalnie w osiem sekund. Kosztowalo nas tygodnie czekania.

## Kontrola poprawnosci

Sprawdzilem, czy zamrozenie interfejsu naprawde dzialalo: **1020 pozycji
sprawdzonych, 0 niezgodnych.** MPNN zachowal wszystkie reszty kontaktu
z trajektorii i przepisal reszte bindera.

## Wyniki

| struktura | najlepszy score | mediana | i_pTM traj. | reszt interf. | D+E+K+R | hydrofob |
|---|---|---|---|---|---|---|
| g0_l63_s329454 | **0,859** | 0,923 | 0,17 | 5 | 65 % | 32 % |
| g0_l64_s675465 | 0,949 | 1,014 | **0,29** | 7 | 66 % | 28 % |
| g1_l57_s931809 | 0,974 | 1,070 | 0,23 | **12** | **35 %** | **56 %** |
| g1_l67_s874507 | 0,998 | 1,073 | 0,17 | 8 | 61 % | 31 % |
| g0_l61_s350389 | 1,037 | 1,113 | 0,18 | 8 | 57 % | 34 % |
| g0_l73_s772034 | 1,089 | 1,137 | 0,15 | 11 | 64 % | 26 % |

(score MPNN: **nizej znaczy lepiej**)

## Czego te liczby NIE mowia

**Nie wolno orzekac z i_pTM trajektorii.** To jest kluczowe i sam prawie
w to wpadlem. i_pTM 0,15-0,29 dotyczy **sekwencji trajektorii**, a ta nie
jest prawdziwym bialkiem — jest produktem gradientu przez AF2 i wyglada tak:

    EIEAMEHEIEAMEAM ... MMIMAIVAILM ... AAAAAAEAM

Caly sens MPNN polega na tym, ze zastepuje te sekwencje taka, ktora moglaby
sie zwinac. Po ponownym przewidzeniu AF2 wynik moze byc **lepszy albo
gorszy** — nie wiemy. Progi filtrow BindCraftu dotycza wlasnie tego
ponownego przewidzenia: `i_pTM >= 0,5`, `pLDDT >= 0,8`,
`n_InterfaceResidues >= 7`.

To przewidzenie potrzebuje karty, wiec czeka na kwote albo na TPU.

## Jedna obserwacja warta zapamietania

Piec z szesciu struktur dostalo sekwencje **skrajnie naladowane**: 57-66 %
reszt D/E/K/R przy 26-34 % hydrofobowych. Zwykle bialko globularne ma
~25 % naladowanych i 45-50 % hydrofobowych. Tyle ladunku przy tak malym
rdzeniu to typowe zachowanie MPNN na cienkim szkielecie bez porzadnego
wnetrza — czyli **niezalezne potwierdzenie**, ze te szkielety sa chude.

Wyjatkiem jest **g1_l57_s931809**: 35 % naladowanych, 56 % hydrofobowych,
najwiekszy interfejs (12 reszt). To jest najbardziej bialkowa z szostki
i na niej bym stawial.

Powiazane: [22] (skad te szkielety), [21], [14].
