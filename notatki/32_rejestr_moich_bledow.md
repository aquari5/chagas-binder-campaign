# 32. Rejestr moich błędów w tym projekcie

**Data:** 20 XI 2026. Antoni poprosił o przegląd wszystkich błędów. Spisuję
je w jednym miejscu, z kosztem i z tym, co je zatrzymuje na przyszłość.

## A. Błędy, które spaliły czas obliczeniowy

| # | błąd | koszt | co go teraz łapie |
|---|---|---|---|
| A1 | `GODZIN_MAX = 6.0` uciął obie trajektorie, które przeszły bramkę | pełny bieg zacisku | `sprawdz_budzet.py` + rachunek na **najgorszy** przypadek |
| A2 | Skasowane `sh()` przy przepisywaniu komórki 3 | **48 h kolejki TPU** | `sprawdz_notatnik.py` (symuluje wykonanie, sprawdza nazwy) |
| A3 | Pin `numpy<2` cofał jaxa 0.11 → 0.7.1 i zabierał obsługę TPU | **~40 h kolejki TPU** | kontrola **po** instalacji w notatniku |
| A4 | BindCraft pyta `platform == 'gpu'`, kończy „No GPU device found" z kodem 0 | 1 slot TPU (31 min) | łatka `in ('gpu','tpu','mps')`, sprawdzona na świeżym upstreamie |
| A5 | Łatka limitu nie pasowała do upstreamu (brakujące `and not f.startswith('.')`) | jeden bieg na Modalu | podmiana **całej funkcji**, nie fragmentu tekstu |
| A6 | Wagi AF2 ściągane na A100 zamiast na procesorze | ~1 USD | osobna funkcja CPU-only |
| A7 | `modal app stop` bez `--yes` przerywał się, kontener dalej liczył | niepoliczone | zasada: **zawsze** `--yes`, zawsze po ID |
| A8 | Zostawione martwe zmienne (`ODLEGLOSC_KARTY`, `WAGI_IPTM`, `ODLEGLOSC`, `HOTSPOTY_KARTY`) | 0 — złapane przed wysłaniem, 4x | `sprawdz_notatnik.py` |
| A9 | `launchctl unload` na własnym agencie zabił zadanie w trakcie | jeden automatyczny bieg | agent usunięty, nie używamy |
| A10 | Edycja skryptu w trakcie jego działania (bash czyta przyrostowo) | `czuwaj_kernel.sh` | nowy plik zamiast edycji działającego |

## B. Błędy wnioskowania — groźniejsze, bo nie widać ich w logu

| # | błąd | jak upadł |
|---|---|---|
| B1 | „Wąskie hotspoty naprawiły zwijanie" — z **dwóch** trajektorii | pełne logi: szerokie przeszły bramkę 5x |
| B2 | „i_ptm jest płaskie na 0,12–0,17" | pełna próbka: max 0,57 |
| B3 | „Zapadnięcie w etapie 2 to przyczyna" — z **jednego** przebiegu | ramię kontrolne nie odtworzyło zapadnięcia |
| B4 | Ranking kandydatów z punktacji na **sztywnym** szkielecie | po relaksacji dG +20 → −22, ranking inny |
| B5 | „Nie mamy bindera, wiemy z n = 140" | miara nie rozpoznaje 13G9 (pLDDT 0,345) |
| B6 | „i_ptm 0,69, przełom" | szczyt padł przy `soft = 0,6`, czyli na rozmytej sekwencji |
| B7 | „12 kandydatów przechodzi progi Rosetty" | korelacja z AF2 r = +0,161, czyli żadna |
| B8 | „Zacisk 14 Å jest bezpieczny" | 1/9 wobec 3/8, a potem: test nie mógł zadziałać |
| B9 | „Odeszliśmy od jedynej działającej konfiguracji" | policzyłem **przed** napisaniem: p = 1,000 |
| B10 | Filtr `/roz` wyciął `wyn_szerokie/rozpakowane` → „0 przeszło bramki" | było 6 |

**Wspólny mianownik B1–B8: wniosek z jednej obserwacji albo z miary, której
nie sprawdziłem.** B9 i B10 to te same błędy złapane w trakcie — różnica
polega tylko na tym, że policzyłem przed ogłoszeniem.

## C. Błędy w moich własnych narzędziach

| # | błąd | skutek |
|---|---|---|
| C1 | Remis w `gdzie_siadly.py` rozstrzygany kolejnością kluczy słownika | 2 kontakty = „EPITOP"; prawie ogłosiłem trafienie |
| C2 | PyRosetta zasiewana z zegara | ranking inny w każdym biegu; `-run:constant_seed` |
| C3 | `sample_models = True` losuje model AF2 co iterację | „porównanie parowane" nie było parowane |
| C4 | Miara „max i_ptm po iteracjach" | liczyła rozmyte sekwencje; teraz `hard = 1` |
| C5 | Kontrola pinu szukała `numpy<2` w całej komórce | trafiała we własny komentarz |
| C6 | Filtr magii Jupytera ucinał linie od `%` | trzy fałszywe alarmy |
| C7 | `if/elif` w budowniczym — gałąź dla tej samej komórki nie wykonała się | martwe zmienne, dwa razy |

## D. Czego nie sprawdziłem, a powinienem od początku

1. **Kontrola ze znaną odpowiedzią.** Zrobiona dopiero 20 XI. Pokazała, że
   nasza miara nie rozpoznaje przeciwciała o KD 0,72 nM.
2. **Czy struktura kompleksu istnieje.** 3OPZ leżała publicznie od 2010.
   Dziesięć dni projektowaliśmy bez znajomości paratopu.
3. **Czy nastawa w ogóle coś robi.** Dopiero od `temporary_iterations`
   sprawdzam w kodzie, że wartość dociera do funkcji straty.
4. **Czy więź robi to, co myślę.** 56 struktur minęło, zanim zmierzyłem,
   że więź 20 Å spełnia się palcem.

## E. Co z tego zostało na stałe

- `sprawdz_budzet.py` — budżet liczony na najgorszy przypadek
- `sprawdz_notatnik.py` — nazwy i składnia przed wysłaniem (złapał 4 błędy)
- kryteria wpisywane **w notatnik przed** biegiem
- ramię kontrolne w każdej parze
- stałe ziarna: `-run:constant_seed`, `sample_models = False`
- kontrola **po** instalacji, nie tylko przed
- łatki sprawdzane na świeżym klonie upstreamu
- skala odniesienia z prawdziwego bindera (notatka 29), nie progi z pudełka

## F. Bilans uczciwie

Cztery podejścia do TPU, trzy padły na moich błędach (A2, A3, A4), czwarte
dało pomiar 13,85x. Każdy z tych trzech był typu „jedna linia, której nie
sprawdziłem przed wysłaniem" — i każdy kosztował dobę kolejki.
Narzędzie, które te błędy łapie, napisałem po drugim z nich.

---

# DOPISEK 21 XI 2026: blad, ktory przebija wszystkie powyzsze

| # | blad | koszt | co go teraz lapie |
|---|---|---|---|
| D5 | Numery reszt w pliku trajektorii (cel przenumerowany 1..N) porownywane z epitopem w numeracji PDB | **dziesiec dni kierunku pracy; wszystkie werdykty „0 trafien w epitop"** | `przelicz_numeracje.py` wyznacza mape dopasowaniem typow reszt i odmawia wyniku < 99 %; `gdzie_siadly.py` zablokowany |

Poprawnie: **58 z 87 trajektorii dotyka epitopu, 27 ma hotspot w styku.**
Szczegoly i trzy niezalezne potwierdzenia mapy: notatka 34.

Ten blad nalezy do dzialu D („czego nie sprawdzilem od poczatku") i jest
jego najdrozszym przykladem: **nie sprawdzilem, ze liczby na wyjsciu znacza
to samo, co liczby na wejsciu.** Kontrola kosztowala jedno porownanie typu
aminokwasu.

| # | blad | koszt | co go teraz lapie |
|---|---|---|---|
| D6 | `use_multimer = False` (dla pamieci T4) uzyte tez do WALIDACJI — filtr daje prawdziwemu binderowi de novo LCB1 i_pTM 0,10, czyli mniej niz naszym projektom | **wszystkie werdykty „0 na 140"** | kontrola na LCB1 (7JZU) przed wierzeniem jakiemukolwiek progowi; notatka 35 |

Lekcja wspolna D5 i D6: **kontrola ze znana odpowiedzia musi byc z tej samej
klasy, co badany obiekt.** 13G9 to przeciwcialo, wiec jego porazka nic nie
mowila o binderach de novo. LCB1 powiedzial wszystko w dziesiec minut.

| # | blad | koszt | co go teraz lapie |
|---|---|---|---|
| B11 | „Ramiona roznily sie tylko kara, wiec roznica jest przez kare" — bez sprawdzenia, czy kara cokolwiek zrobila | 0 — zlapane w godzine, bo Antoni wskazal sprzecznosc | **pomiar czlonu straty na gotowych strukturach** przed przypisaniem przyczyny (notatka 36) |
| C8 | Werdykt o czlonie dzialajacym na 14 A na CA postawiony na podstawie kontaktu 5 A ciezkich atomow | bledne „bieg jest martwy" | liczyc **te sama miare**, ktora liczy funkcja straty |
| D7 | Kalibracja kary policzona na resztach w numeracji trajektorii, a kara postawiona na tych samych liczbach jako PDB | caly bieg kary (8 h GPU) | `przelicz_numeracje.py` przed kazda kalibracja |

| # | blad | koszt | co go teraz lapie |
|---|---|---|---|
| A11 | Ostrzegalem, ze przerwanie biegu na Modalu traci wszystko, bo `VOL.commit()` jest na koncu — a Modal zapisuje wolumin na biezaco | 0, ale blokowalo mi decyzje o zatrzymaniu biegu | `modal volume ls/get` **w trakcie** biegu, zamiast wnioskowac z kodu |

**Dobra praktyka, ktora pierwszy raz zadzialala (notatka 37):** liczba za dobra
na swoj rozmiar (dSASA 3400 A2 przy binderze 64-resztowym) sprawdzona **przed**
ogloszeniem — i okazala sie rowem po przycieciu celu, nie interfejsem.
