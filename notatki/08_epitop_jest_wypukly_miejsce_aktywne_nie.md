# 08. Wąskie hotspoty naprawiły zwijanie. Interfejs i tak nie powstaje, bo epitop jest wypukły

10 XI 2026, wieczór. Dotyczy biegu `ts-chagas-waskie` na Kaggle.

## Co pokazał log

Karta 0 (hotspoty 199,200,201, średnica chmury 5,3 Å) przeszła bramkę:

    4415.5s  [g0] Initial trajectory pLDDT good, continuing: 0.83

Pierwszy raz na tym celu. Karta 1 (117,127) oblała pierwszą trajektorię (0,45,
rg 12–16, czyli binder rozwinięty), ale jej druga trajektoria do iteracji 25
doszła do pLDDT 0,91 i rg 5,47. Diagnoza z notatki 06 — hotspoty rozrzucone na
25,5 Å uniemożliwiają zwinięcie — była trafna, a poprawka działa.

## Ale i_ptm siedzi tam, gdzie zawsze siedział przed porażką

`i_ptm` na końcu etapu 1 (iteracja 50), ze wszystkich naszych logów, które
miały choć jedną trajektorię przez bramkę:

| biegi | i_ptm średnia | i_ptm max | rg |
|---|---|---|---|
| pMHC (Białka 5) — **dały projekty** | 0,25–0,88 | 0,81–0,89 | 1,0–2,8 |
| bc_mac — **zero projektów** | 0,15–0,20 | 0,21–0,33 | 5,3–7,1 |
| Chagas, teraz | 0,12–0,17 | 0,20 | 4,3–5,5 |

Czyli binder zwija się ładnie (pLDDT 0,85, rg 4,8 — zwarty pęk helis), ale AF2
nie wierzy, że cokolwiek dotyka celu. To dokładnie profil tych biegów, które
nie dały ani jednego przyjętego projektu.

## Model 0 i model 1 rozjeżdżają się systematycznie, w przeciwne strony

Model jest losowany co iterację (`sample_models: True`), więc porównanie jest
próbą randomizowaną. Dryf trajektorii zdjęty przez dopasowanie sąsiedztwem:
każda iteracja modelu 0 kontra średnia iteracji modelu 1 w odległości ≤2 kroków.
32 pary z czterech odcinków (g0 etap 1 i 1b, g1 trajektoria 1 i 2):

| miara | model 0 − model 1 | znaki | p (test znaków) |
|---|---|---|---|
| i_pae | **−0,073** (model 0 lepszy) | 0+/32− | 4,7e−10 |
| i_ptm | **+0,030** (model 0 lepszy) | 29+/1− | 5,8e−08 |
| pLDDT | −0,056 (model 0 gorszy) | 5+/26− | 1,9e−04 |

Model 1 jest pewny samego zwoju bindera i twierdzi, że interfejs jest do
niczego; model 0 odwrotnie. Konsekwencja praktyczna: zakodowana na sztywno
bramka `colabdesign_utils.py:103` patrzy **tylko na pLDDT**, a model 1 daje
pLDDT systematycznie wyższy — więc przeżycie trajektorii zależy po części od
tego, który model wypadł w losowaniu pod koniec etapu 1. To tłumaczy, dlaczego
wyniki trajektorii są tak nierówne. Nie tłumaczy jednak niskiego i_ptm: oba
modele dają i_pae 0,83–0,95, czyli oba mówią, że interfejsu nie ma.

## Dlaczego interfejsu nie ma: geometria epitopu

Napisany skrypt `wkleslosc.py` mierzy, czy łata hotspotów ma w co się wgryźć:

- **ściany** — atomy ciężkie celu w 16 Å od środka łaty, leżące po zewnętrznej
  stronie (iloczyn skalarny z normalną > 0,2), bez atomów samej łaty. Dużo =
  rowek, mało = wypuklenie.
- **wystawanie** — |środek łaty − środek białka| / średni promień atomów
  powierzchniowych. >1 wystaje, <1 wklęsłe.

**Kontrola z znaną odpowiedzią**: ten sam pomiar na celu pMHC z biegu `runda9`
(41 trajektorii przez bramkę, i_ptm do 0,89) z jego hotspotami 304–309 —
60 ścian, centyl 74, wystawanie 0,92. Miara ma więc ograniczoną, ale niezerową
moc rozdzielczą.

Nasz cel:

| łata | ściany | centyl | wystawanie |
|---|---|---|---|
| 117,127 | **0** | 0,0 | 1,23 |
| 199,200,201 | 6 | 33,9 | 1,18 |
| cały epitop 13G9 (przycięty 40–380) | 1 | 13,8 | 0,97 |
| cały epitop 13G9 (**pełny** enzym, 623 reszty) | 21 | 23,8 | 1,03 |
| rowek pMHC (działał) | 60 | 73,9 | 0,92 |

Epitop 13G9 leży na **wypukłym grzbiecie** i nie zmienia tego użycie pełnego
enzymu — przycięcie nie usunęło żadnych ścian, bo ich tam nigdy nie było.

### Wniosek o pieniądzach

Wynajem A6000 za ~12,50 $ miał sens tylko jako „pełny enzym naprawi kontekst".
Pomiar mówi, że nie naprawi. **Zakup wstrzymany.** `a6000_start.sh` zostaje
gotowy, ale nie na tę nastawę.

## Co jest wklęsłe: kieszeń katalityczna

Skan wszystkich 357 łat powierzchniowych pełnego enzymu — najbardziej
ościanione plastry to reszty 95, 96, 342, 181, 35, 59. Literatura potwierdza, że
miejsce aktywne TcTS to **Arg35, Asp59, Glu230, Arg245, Arg314, Tyr342**:
Tyr342 jest nukleofilem tworzącym kowalencyjny produkt przejściowy, Asp59
katalizatorem kwasowo-zasadowym, a trójka arginin wiąże karboksylan kwasu
sialowego. Czyli skan wklęsłości znalazł miejsce aktywne sam, z samej geometrii.

| łata (pełny enzym) | ściany | centyl | wystawanie |
|---|---|---|---|
| 35,59,230,245,314,342 | 267 | **99,2** | 0,62 |
| 59,230,342 | 279 | 99,2 | 0,66 |
| epitop 13G9 | 21 | 23,8 | 1,03 |

Trzynastokrotna różnica w ścianach.

### Przesłanka projektu przeżywa

14 z 19 reszt epitopu 13G9 leży w 15 Å od miejsca aktywnego; reszta 312 w
**2,7 Å**, 119 w 3,8 Å, 311 w 4,5 Å. Binder w kieszeni katalitycznej nadal
zakrywa część powierzchni 13G9 — tylko podchodzi do niej z wklęsłej strony —
i dodatkowo blokuje katalizę wprost, co jest niezależnym mechanizmem
neutralizacji (trans-sjalidaza jest czynnikiem wirulencji).

## Nowy cel: `cel_akt.pdb`, reszty 30–380

Ścian kieszeni (129 reszt w 16 Å od jej środka) tylko 3 leżą poza odcinkiem
30–380: reszty 11, 13 i 471. Przycięcie 30–380 zachowuje więc kieszeń.

- 351 reszt; pamięć z naszego prawa `K = 12,92/479² = 5,631e−5 GiB/reszta²`:
  binder 55 → 9,28 GiB, 60 → 9,51, 65 → 9,74, 70 → 9,98. Zmierzony pułap T4 to
  ~10 GiB na alokację, a 416 reszt razem przeszło bez OOM, więc binder do 65.
- miejsce aktywne po przycięciu: **238 ścian, centyl 98,6, wystawanie 0,45**.
  W czubku listy stoi teraz reszta 342 (294 ściany) — sam nukleofil.
- epitop 13G9 po przycięciu: 1 ściana, centyl 14,0. Bez zmian.
- **nowa twarz cięcia: 65 reszt, 2332,6 Å², zero reszt wspólnych z epitopem
  i zero wspólnych z miejscem aktywnym.** Czyli `gdzie_siadly.py` rozdzieli
  kieszeń od blizny bez dwuznaczności — czego przy poprzednim przycięciu nie
  dało się zrobić czysto.
- `cele/cel_akt.json`, suma kontrolna w `cele/cel_akt.sha256`.

## Poprawka do wcześniejszego odczytu

W trakcie analizy stwierdziłem, że najbardziej ościanione plastry przyciętego
celu to twarz cięcia. To było częściowo błędne: reszty 95, 96, 181 i 342 stoją
w czubku listy także na **pełnym** enzymie, gdzie żadnej blizny nie ma, więc są
prawdziwymi wklęsłościami. Artefaktami cięcia były tylko reszty 40 i 49.

## Reguła na przyszłość

„Wąskie hotspoty" są warunkiem koniecznym zwinięcia, nie wystarczającym dla
interfejsu. **Geometrię wybranego epitopu — ściany i wystawanie — trzeba
zmierzyć przed wydaniem na niego godzin GPU, z kontrolą z znanej odpowiedzi na
tej samej mierze.** Pomiar kosztował kilkanaście minut na Macu i zatrzymał
wydatek 12,50 $ oraz dziesiątki godzin kwoty.

---

**POPRAWKA (11 XI, notatka 10).** Pełne logi pokazały, że bramek jest trzy
(Initial, Softmax, One-hot) i że bieg z szerokimi hotspotami przechodził
bramkę zwijania pięć razy. Twierdzenie, że wąskie hotspoty naprawiły zwijanie,
jest nieprawdziwe. i_ptm też nie stoi płasko: maksimum w pełnej próbie to 0,57.
Główna przyczyna porażki to utrata interfejsu przy wyostrzaniu sekwencji
(`weights_iptm` = 0,05 wobec `weights_con_inter` = 1,0), a nie sama geometria
epitopu. Pomiary wklęsłości i „0 z 24 na epitopie" zostają w mocy.
