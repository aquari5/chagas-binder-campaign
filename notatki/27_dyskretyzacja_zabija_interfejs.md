# 27. Szczyt i_ptm 0,69 był iluzją rozmycia. Interfejs ginie przy dyskretyzacji

**Data:** 20 XI 2026. Bieg `iptm_005_vs_625` na koncie siostry, 5 h 09 min,
trzy wspólne nasiona, `sample_models = False`, dwa ramiona wagi i_ptm.

## Najpierw: kryterium odmówiło orzekania, i tak zostaje

Wpisane w notatnik przed biegiem: potrzeba **≥ 2** trajektorii na ramię
w etapie 2. Wyszło **1 i 1**. Werdykt notatnika:

    NIE ORZEKAM: w etapie 2 bylo 1 (kontrola) i 1 (badane), a wymagamy 2

**Nie nadpisuję tego.** Pytanie o wagę i_ptm pozostaje otwarte.

## Rzecz, na której prawie się przejechałem

Moja własna komórka analityczna wypisała:

    g0 (waga 0,05): i_ptm max 0.690
    g1 (waga 6,25): i_ptm max 0.650

Przy progu 0,50 wyglądało to na pierwszy przełom w projekcie. **Nie jest.**
Sprawdziłem, w jakim stanie była wtedy sekwencja:

| | iteracja | etap | hard | **soft** | i_ptm |
|---|---|---|---|---|---|
| g0 szczyt | 65 | 1 | 0 | **0,60** | 0,690 |
| g1 szczyt | 62 | 1 | 0 | **0,48** | 0,650 |

`soft = 0,6` znaczy, że sekwencja była wtedy **rozmytym rozkładem**, a nie
białkiem. AF2 ocenia rozmycie łaskawiej, bo może sobie w każdej pozycji
dobrać wygodny aminokwas. To ten sam gatunek złudzenia, co sekwencje
trajektorii pełne `EIEAMEHEIEAM`.

**Moja miara była zła.** „Maksimum i_ptm po wszystkich iteracjach" nie jest
wynikiem; wynikiem jest i_ptm przy **prawdziwej, dyskretnej sekwencji**.
Komórkę analityczną trzeba poprawić, zanim pójdzie w kolejny bieg.

## Prawdziwe liczby: spadek jest monotoniczny

| stan sekwencji | g0 (waga 0,05) | g1 (waga 6,25) |
|---|---|---|
| rozmyta (soft ≈ 0,5–0,6) | 0,690 | 0,650 |
| ciągła, soft = 1, hard = 0 | 0,280 | **0,490** |
| **dyskretna, hard = 1** | **0,210** | **0,200** |
| próg filtrów | 0,50 | 0,50 |

Im bardziej sekwencja staje się prawdziwa, tym bardziej interfejs znika.
Przy dyskretnej sekwencji oba ramiona siadają na **0,20–0,21** — dokładnie
tam, gdzie wylądowała walidacja 140 sekwencji (max 0,206, notatka 26).
Trzy niezależne drogi, ta sama liczba.

## Jeden trop wart pogoni

Przy `soft = 1, hard = 0` ramię z podniesioną wagą miało **0,49** wobec
**0,28** w kontroli — różnica 0,21 przy tej samej dyskretności. Przy
`hard = 1` przewaga **znika** (0,20 wobec 0,21).

Czyli waga i_ptm **coś robi, dopóki sekwencja jest ciągła**, a cała przewaga
gubi się **w momencie dyskretyzacji**. To n = 1 na ramię, więc nie jest to
wynik — ale jest to konkretna hipoteza o miejscu, nie o kierunku.

## Wąskie gardło jest teraz zlokalizowane

Zmierzony stan w szczycie g0, iteracja 65 — i to warto zobaczyć, bo to
jedyny raz, kiedy **wszystkie pięć progów** było spełnione naraz:

    pLDDT 0,92 (>= 0,80)   pae 0,30 (<= 0,35)   i_pae 0,27 (<= 0,35)
    i_ptm 0,690 (>= 0,50)  strata 5,09

Ta struktura spełniała kryteria AF2. Była jednak **rozmyta**, więc nie
istnieje jako białko. Po dyskretyzacji: i_ptm 0,16, pae 0,82, i_pae 0,88,
strata 12,18.

Czyli problem **nie** leży w bramkach, **nie** w hotspotach, **nie**
w wyborze miejsca i **nie** w samej wadze. Leży w tym, że
**żadna prawdziwa sekwencja nie utrzymuje tego interfejsu**.

## Dorobek

- **MPNN po raz pierwszy w historii projektu przeszedł do końca**: 20 sekwencji
  z trajektorii `g0_l62_s675465`, wszystkie oblały filtry pLDDT, i_pTM i i_pAE
  (`failure_csv`: po 20 na każdym). Rurociąg działa, projekty są złe.
- dwie nowe struktury w `Trajectory/Relaxed` (po jednej z ramienia),
  obie z 6 resztami interfejsu, dG −9,6 i −7,2, dSASA 532 i 553 Å².
- miejsce wiązania: 5 z 6 „gdzie indziej", epitop **0**. Licznik: **0 na 50**.

## Co z tego wynika dla kierunku

Trzy niezależne pomiary dają i_ptm prawdziwej sekwencji ≈ 0,20 przy progu
0,50. Przy takim rozjeździe dokręcanie nastaw BindCraftu (waga, schładzanie,
zacisk) wygląda na szukanie po kieszeniach. Sensowniejsze są dwie drogi:

1. **Większy, bardziej wklęsły cel** — nasz epitop jest wypukły (notatka 08),
   a 6 reszt interfejsu i 530 Å² to za mało na wiązanie. To wraca do pytania
   o granicę rozmiaru, odłożonego na Modala.
2. **Inne narzędzie do interfejsu** — BindCraft jest zoptymalizowany pod
   kieszenie; dla wypukłego epitopu właściwsze może być rusztowanie
   przeciwciałowe albo RFdiffusion, nie halucynacja AF2.

Powiązane: [26] (0 na 140, ta sama liczba 0,206), [25] (sample_models),
[08] (epitop jest wypukły), [14] (kryterium przed danymi).
