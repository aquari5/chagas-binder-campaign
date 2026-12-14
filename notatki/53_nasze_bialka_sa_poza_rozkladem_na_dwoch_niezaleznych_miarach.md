# 53. Nasze bialka sa poza rozkladem na DWOCH niezaleznych miarach

Data: 2026-12-02. Wszystko policzone na gotowych strukturach z notatki
52 — zero nowych przewidywan, zero kosztu.

## Pytanie

Notatka 52 pokazala, ze nasze projekty maja mediane niezgody poz 27,3 A
przy 0,54 A u zmierzonych. Czym to sie TLUMACZY? Trzy hipotezy, wszystkie
sprawdzalne na danych, ktore juz mam.

## Hipoteza 1: nasze bindery sa za krotkie — UPADLA jako wyjasnienie

Nasze maja 62-67 aa, zmierzone PD-L1 maja mediane 98 (kwartyle 95-113,
najkrotszy 63). Czyli **62 aa to centyl 0,0 tej probki** — ponizej
wszystkiego. W calym Proteinbase mediana to 105, a tylko 16% pomiarow
dotyczy binderow <= 70 aa.

Ale dlugosc NIE tlumaczy niezgody poz:

| | r Pearsona | r Spearmana |
|---|---|---|
| dlugosc vs RMSD miedzy modelami | **+0,063** | +0,167 |

A tercyl najkrotszy ma NAJLEPSZA zgodnosc poz (80% ponizej 2 A przy 62%
w tercylu najdluzszym). Czyli krotkie bialka nie sa z natury trudniejsze
do zgodnego ulozenia. Nasz problem nie jest problemem dlugosci.

### Poprawka do notatki 52

W notatce 52 napisalem, ze dlugosc bindera to jedyna miara istotna
statystycznie (AUC 0,614, p = 0,029). **To nie replikuje sie na
szerszych danych.** Na 13 celach Proteinbase z dosc duza liczba krotkich
i dlugich binderow roznica wynosi +6,5% na korzysc dlugich, ale
**Wilcoxon p = 0,339**, a kierunek jest niespojny: il7r 87,5% krotkich
przeciw 58,8% dlugich, sars-cov-2-rbd 100% przeciw 83,3%, a trem2
odwrotnie (5,0% przeciw 50,0%).

Czyli to p = 0,029 bylo **swoistoscia jednej probki**, nie zjawiskiem.
Dobrze, ze sprawdzilem je od razu. Wniosek z notatki 52 zostaje w
wersji slabszej: miary oparte na modelach struktury sa tak slabe, ze
rozmiar bialka jest z nimi porownywalny — ale rozmiar sam nie jest
predyktorem.

## Hipoteza 2: zmierzone projekty maja kartke beta, nasze nie — UPADLA

Struktura drugorzedowa z geometrii CA, ten sam kod na obu zestawach:

| | udzial nitki beta (mediana) | projektow z nitka >= 0,10 |
|---|---|---|
| zmierzone PD-L1 (n=120) | 0,04 | **0%** |
| nasze (n=8) | 0,03 | 0% |

**Zadne** z 120 zmierzonych bialek nie ma istotnej kartki beta. Oba
zestawy to czyste wiazki helikalne. Ta roznica nie istnieje.

## Hipoteza 3: helikalnosc — POTWIERDZONA, i to mocno

Zmierzone projekty PD-L1 leza w zaskakujaco waskim pasmie:

| centyl | udzial helisy |
|---|---|
| 0 (min) | 0,564 |
| 5 | 0,702 |
| 25 | 0,769 |
| 50 | 0,797 |
| 75 | 0,822 |
| 100 (max) | 0,867 |

Nasza osemka na tym tle:

| projekt | helikalnosc | pozycja w rozkladzie zmierzonych |
|---|---|---|
| mpnn7 | 0,34 | **PONIZEJ CALEGO ROZKLADU** |
| **mpnn2** | **0,55** | **PONIZEJ CALEGO ROZKLADU** |
| mpnn18 | 0,70 | centyl 4,2 |
| mpnn6 | 0,70 | centyl 4,2 |
| mpnn9 | 0,74 | centyl 15,8 |
| mpnn17 | 0,83 | centyl 85,8 |
| mpnn11 | 0,83 | centyl 85,8 |
| **mpnn8** | **0,84** | **centyl 90,0** |

## Najwazniejsze: dwa niezalezne pomiary daja ten sam wynik

Zgodnosc poz i helikalnosc **nie koreluja ze soba** (r = -0,053,
Spearman +0,026). Sa niezalezne. A mowia to samo:

| projekt | centyl zgodnosci poz | centyl helikalnosci | wniosek |
|---|---|---|---|
| **mpnn8** | 72,5 | 90,0 | **w normie na obu** |
| mpnn9 | 80,8 | 15,8 | w zakresie na obu |
| mpnn18 | 95,8 | 4,2 | skrajny na obu |
| mpnn17 | 100,0 | 85,8 | skrajny na jednej |
| mpnn6 | 100,0 | 4,2 | skrajny na obu |
| mpnn11 | 100,0 | 85,8 | skrajny na jednej |
| mpnn7 | 98,3 | **ponizej rozkladu** | skrajny na obu |
| **mpnn2** | **100,0** | **ponizej rozkladu** | **skrajny na obu** |

**mpnn2 — nasz faworyt przez wiele tygodni — jest poza rozkladem
zmierzonych bialek na obu niezaleznych miarach jednoczesnie.**
**mpnn8 jest jedynym naszym projektem w normie na obu.**

To jest zbieznosc dwoch niezaleznych dowodow, mocniejsza niz kazdy
z nich osobno. Potwierdza zmiane faworyta z notatki 47 — ale innym
argumentem, bo tamten (zgodnosc poz jako miara jakosci bindera) upadl
w notatce 52.

## Czego te miary NIE robia

Trzeba to napisac wyraznie, zeby nie powtorzyc bledu z notatki 51.

| miara | AUC dla wiazania | p |
|---|---|---|
| helikalnosc | 0,533 | 0,537 |
| zgodnosc poz | 0,562 | 0,122 |

**Zadna z nich nie przewiduje wiazania.** Nie wolno ich tak nazywac.

To miary **normalnosci**, nie skutecznosci: mowia "to bialko wyglada
jak te, ktore ludzie projektuja i wysylaja do pomiaru" albo "nie
wyglada". Bycie poza rozkladem nie dowodzi, ze bialko nie wiaze —
dowodzi, ze model struktury nie jest co do niego spojny, a kazde
bialko, o ktorym wiemy, ze wiaze, bylo spojne.

## Co z tego wynika dla projektowania

1. **mpnn8 zostaje jedynym sensownym kandydatem.** mpnn9 jako drugi.
   Pozostalych szesciu nie ma sensu rozpatrywac.
2. Nowe projekty powinny byc odrzucane, jesli wypadaja poza pasmo
   zmierzonych bialek: **helikalnosc 0,70-0,87 i zgodnosc poz < 5 A.**
   Nie dlatego, ze to przewiduje wiazanie — dlatego, ze wszystko, co
   zmierzono, miescilo sie w tym pasmie.
3. Dlugosc 62 aa jest ponizej calej zmierzonej probki PD-L1 i w dolnych
   16% calego Proteinbase. Nie udowodnilem, ze to szkodzi, ale **nie ma
   powodu, zeby sie tam trzymac** — skoro wszyscy projektuja 95-130 aa,
   a nasze krotkie szkielety nie daja nam nic w zamian.

## Zastrzezenia

- Struktura drugorzedowa liczona z geometrii CA (odleglosci i->i+3 i
  i->i+4), nie DSSP. Wartosci bezwzgledne nie sa wartosciami DSSP;
  porownanie jest wazne, bo ten sam kod liczyl oba zestawy.
- Poze zmierzonych projektow sa z MOJEGO przewidywania (AF2, puste MSA),
  nie z krystalow. To dobrze — nasze tez — ale to nie prawda o
  strukturze, tylko ta sama operacja na obu zestawach.
- Jeden cel (PD-L1), jedna rodzina projektow. Pasmo helikalnosci
  0,70-0,87 moze byc swoistoscia AlphaProteo/ProteinMPNN.
- n=8 dla nas. Kazdy pojedynczy centyl naszego projektu ma duza
  niepewnosc; mocny jest wzorzec, nie pojedyncza liczba.

---

## POPRAWKA 2 XII 2026 (notatka 54)

Ta notatka mówi o helikalności **póz AF2** i na tej podstawie sugeruje, że
problem leży w szkieletach. Sprawdziłem dzień później same szkielety:
**5 z 7 leży w pasmie zmierzonych białek, jeden tuż pod, jeden nad.**
Szkielety nie są defektem.

Defektem jest sekwencja. Ten sam szkielet (0,828) daje pozę AF2 o
helikalności 0,845 dla mpnn8 i 0,345 dla mpnn7 — różnią się wyłącznie
sekwencją. Szczegóły i tabela Δhelikalności w notatce 54.

Co w tej notatce zostaje bez zmian: pasmo 0,70–0,87, brak kartki β w obu
zestawach, brak korelacji helikalności ze zgodnością pozy (r = −0,053),
oba AUC poniżej istotności, i poprawka do notatki 52 o długości bindera.
