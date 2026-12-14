# 22. Przeglad calej historii: bindery SIE ZWIJAJA, a MPNN nie ruszyl ani razu

**Data:** 18 XI 2026, w czasie czekania na TPU i na bieg u siostry.
Przejrzalem **wszystkie** lokalne katalogi wynikow, nie tylko ostatnie.

## Dwie moje pomylki, ktore ten przeglad poprawia

**1. „Zero trajektorii nigdy nie przeszlo wszystkich bramek" — falsz.**
Pierwszy przeglad dal zero, bo moj filtr odrzucajacy kopie (`"/roz" in sciezka`)
wyciecal takze `wyn_szerokie/rozpakowane`, czyli prawdziwe dane. Po poprawce:
**szesc trajektorii przeszlo wszystkie trzy bramki.**

**2. Notatka 21: „waskim gardlem nie jest wybor miejsca, a samo zwijanie" —
tez falsz.** Te szesc struktur ma pLDDT bindera **0,70-0,86**. Zwijanie dziala.

## Co faktycznie mamy na dysku

| struktura | bieg | pLDDT | i_pTM | i_pAE | reszt interfejsu | hotspoty |
|---|---|---|---|---|---|---|
| g0_l61_s350389 | para | 0,81 | 0,18 | 0,76 | 8 | 59,119,312 |
| g0_l63_s329454 | para2 | 0,86 | 0,17 | 0,77 | 5 | 59,119,312 |
| g0_l64_s675465 | para2 | 0,81 | **0,29** | 0,63 | 7 | 59,119,312 |
| g0_l73_s772034 | waskie | 0,70 | 0,15 | 0,84 | 11 | 199,200,201 |
| g1_l57_s931809 | para2 | 0,83 | 0,23 | 0,71 | **12** | 59,119,312 |
| g1_l67_s874507 | szerokie | 0,80 | 0,17 | 0,81 | 8 | 117,199,200,201,127 |

Wniosek jest jednoznaczny i inny niz dotychczasowy: **binder zwija sie dobrze
i siada OBOK celu, nie na nim.** 5-12 reszt interfejsu to otarcie; realny
binder ma 20-40. i_pTM 0,15-0,29 mowi to samo.

## Rzecz najwazniejsza: MPNN nie wyprodukowal ANI JEDNEJ sekwencji

Przez cala historie projektu, przy 71 trajektoriach:

    Trajectory/Relaxed        6
    mpnn_design_stats.csv     0 wierszy
    MPNN/Relaxed              0
    Rejected                  0
    Accepted                  0

Sprawdzilem, czy to nie moja wina, i **nie jest**:

- `enable_mpnn` = `True` w domyslnych i nigdzie tego nie ruszamy.
- `trajectory_interface_residues` bylo niepuste (5-12), wiec warunek
  „No interface residues found, skipping MPNN" nie zadzialal.
- **Moja latka limitu jest niewinna**: `check_n_trajectories` stoi na
  POCZATKU petli (bindcraft.py:81), a MPNN w tej samej iteracji po
  trajektorii (bindcraft.py:185). Limit nie moze wyciac MPNN biezacej
  trajektorii. Sprawdzilem w kodzie, zanim oskarzylem wlasna latke.

Zostaje jedno wytlumaczenie: **zegar**. MPNN generuje 20 sekwencji, a potem
kazda przechodzi pelna walidacje AF2 z 3 recyklami na kompleksie 416 reszt.
To godziny. W kazdym z czterech biegow, w ktorych trajektoria przeszla bramki,
sesja konczyla sie wczesniej. Czyli **nigdy nie damy temu etapowi dozyc** —
i dlatego po tygodniach obliczen nie mamy ani jednej sekwencji kandydata.

## Co z tego wynika, i to jest darmowe

**Te szesc kompleksow lezy na dysku.** ProteinMPNN jest maly i mamy go
lokalnie (`narzedzia/ProteinMPNN` z wagami `v_48_020.pt`), a generowanie
sekwencji nie potrzebuje AF2 ani karty. Mozemy wiec **wyciagnac sekwencje
kandydatow bez jednej godziny kwoty i bez czekania na kolejke**. Walidacja
AF2 tych sekwencji to osobna sprawa i ona karty potrzebuje, ale punktacja
Rosetty chodzi lokalnie.

To jest pierwszy krok, ktory nie zalezy ani od TPU, ani od konta siostry.

## Sprzecznosc w pomiarze, ktora trzeba naprawic

Nasze obecne hotspoty to **59, 119, 312**. Z tego:

- 59 — tylko kieszen katalityczna,
- 119 i 312 — czesc **wspolna** kieszeni i epitopu.

Klasyfikator w notatniku uzywa `EPITOP_ROZL` (16 reszt, **bez** 119/311/312,
zeby kategorie byly rozlaczne). Zatem **zaden z naszych trzech hotspotow nie
nalezy do epitopu w rozumieniu naszej wlasnej metryki** — binder trafiajacy
idealnie w to, o co prosimy, zostanie policzony jako KIESZEN, nigdy jako
EPITOP. Celujemy w kieszen, a raportujemy „0 trafien w epitop".

Dodatkowo **dwa nasze narzedzia licza epitop inaczej**: `gdzie_siadly.py`
bierze z pliku celu pelne 19 reszt (z 119/311/312), a klasyfikator
w notatniku 16. Licznik „0 z 40" mieszal wiec dwie definicje.

To nie znaczy, ze wybor kieszeni byl bledem — notatka 08 pokazala, ze epitop
jest **wypukly**, a kieszen wklesla, i to jest dobry powod. Znaczy tylko, ze
**cel projektu i metryka projektu rozjechaly sie** i trzeba wybrac jedno.

## Czego ten przeglad NIE pokazal

Sprawdzilem, czy porzucilismy konfiguracje, ktora dzialala. **Nie.**

| hotspoty | trajektorii | przeszlo bramke 1 | przeszlo wszystkie |
|---|---|---|---|
| z epitopu (szerokie, waskie) | 24 | 10 (42 %) | 2 |
| z kieszeni (reszta) | 47 | 13 (28 %) | 4 |

Bramka 1: Fisher p = 0,29. Wszystkie bramki: **Fisher p = 1,000**.
Zadnej roznicy. Mialem na jezyku teze „odeszlismy od jedynego dzialajacego
ustawienia" i jest ona nieprawdziwa — dobrze, ze policzylem przed napisaniem.

Powiazane: [21] (korekta wniosku o zwijaniu), [17], [09], [08].
