# 55. Rejestracja: pozytywna kontrola potoku na PD-L1

Data: 5 XII 2026. **Napisane PRZED jakimkolwiek obliczeniem**, jak notatka 51.

## Co dziś znalazłem na dysku i co to zmienia

Dwie liczby, które miałem od tygodni i na które nie spojrzałem.

**1. Wszystkie nasze szkielety mają i_pTM trajektorii 0,15–0,29.**

| szkielet | i_pTM traj. | hotspoty |
|---|---|---|
| ts_chagas_g0_l73_s772034 | 0,15 | 199,200,201 |
| ts_chagas_g0_l63_s329454 | 0,17 | 59,119,312 |
| ts_chagas_g1_l67_s874507 | 0,17 | 117,199,200,201,127 |
| ts_chagas_g0_l61_s350389 | 0,18 | 59,119,312 |
| ts_chagas_g0_l62_s655780 | 0,18 | 59,119,312 |
| ts_chagas_g1_l57_s931809 | 0,23 | 59,119,312 |
| ts_chagas_g0_l64_s675465 | 0,29 | 59,119,312 |

Domyślne filtry BindCrafta (`default_filters.json`, 218 progów) wymagają
**i_pTM ≥ 0,5** (`1_i_pTM` oraz `Average_i_pTM`), pLDDT ≥ 0,8 i i_pAE ≤ 0,35.
Walidacja AF2 na pełnej puli: mediana i_pTM **0,140**, a progu 0,5 nie
przekracza **273 z 279** predykcji. Żadna z 7 trajektorii nie dochodzi
nawet do 0,3.

Cztery różne epitopy na prawdziwym białku dają ~0,2. Jedyne miejsce, gdzie
BindCraft dostał i_pTM 0,90, to **nasza własna twarz cięcia** (notatka 37) —
artefakt przycięcia, nie epitop.

**2. Pozytywna kontrola potoku padła.** LCB1 — opublikowany, zmierzony
de novo binder RBD SARS-CoV-2 o sub-nanomolowym KD, jeden z najlepiej
scharakteryzowanych binderów na świecie — w naszym potoku:

| tryb | model 1 | model 2 | wyrok filtrów |
|---|---|---|---|
| ptm (domyślny) | i_pTM **0,10** | — | **nie zdał** |
| multimer | i_pTM **0,85** | i_pTM **0,18** | **nie zdał** |

Drugi kontrol (binder hemaglutyniny H1 1918, 82 aa, też opublikowany):
i_pTM 0,20 i 0,17. **Nie zdał.**

**Nasz potok odrzuca bindery, o których wiadomo, że działają.** I robi to
z tą samą sygnaturą, za którą skazałem nasze projekty w notatkach 47–54:
jeden model wysoko, drugi nisko. mpnn2 ma 0,115 i 0,774, mpnn8 0,120 i 0,745
— **to jest dokładnie wzór LCB1** (0,18 / 0,85).

## Dlaczego to podkopuje notatki 47–54

Każda miara, którą liczyłem przez trzy tygodnie — dG Rosetty, zgodność pozy,
helikalność, Δhelikalność, przerzucanie faworyta między mpnn2 i mpnn8 — była
liczona na kompleksach, których **ani generator, ani walidator nie uznaje**.
Jeśli kompleksu nie ma, to zgodność pozy nie ma czego mierzyć, a wariancja
1,6–48 Å nie jest sygnałem o wiązaniu, tylko szumem wokół nie-kompleksu.
Notatka 52 nazwała to „zapaścią wariancji" i uznała za własność zmierzonych
danych. Prawdziwa przyczyna mogła być po naszej stronie przez cały czas.

## Teza pod testem

**Nasz potok BindCraft/AF2 jest sprawny, a trans-sialidaza jest po prostu
trudnym celem.**

## Test

PD-L1, **na ustawieniach autorów BindCrafta, bez jednej naszej zmiany**
(`settings_target/PDL1.json` z ich repozytorium):
`chains: A`, `target_hotspot_residues: "56"`, `lengths: [65, 150]`.
Cel: ich własny `example/PDL1.pdb`, 115 reszt. Nastawy zaawansowane też
ich: `default_4stage_multimer.json` **bez naszych trzech dotychczasowych
odstępstw** (`use_multimer_design` True, `max_mpnn_sequences` 2,
`sample_models` True — w biegach Chagas mieliśmy False/1/False).
Filtry **domyślne, nierozluźnione** (w biegach Chagas luzowaliśmy
hydrofobowość powierzchni do 0,45 i niewysycone wiązania do 7).

Trzy odstępstwa wymuszone środowiskiem, żadne nie dotyczy jakości projektu:
długość **na stałe 100** zamiast zakresu [65,150] (na TPU każda nowa długość
to osobna kompilacja po 11 min, a 100 leży w ich zakresie i blisko mediany
zmierzonych binderów PD-L1, czyli 98), wykresy i animacje wyłączone,
`max_trajectories` ustawione liczbowo z pomiaru prędkości.

Dlaczego PD-L1: w Proteinbase ma **227 binderów na 392 testowanych** — to
najłatwiejszy znany cel, a ten plik jest kanonicznym przykładem BindCrafta,
tym, który uruchamia każdy. Kompleks ma 215–265 reszt wobec naszych 413,
czyli ~4x szybciej na iterację: w 6,4 h pracy TPU wejdzie **ponad 100
trajektorii**, pierwszy raz w tym projekcie będzie z czego orzekać.

Koszt: 0 PLN (kwota Kaggle TPU, 20 h, reset 12 XII).

## Warunki, zapisane przed wynikiem

**A. Potok sprawny, cel trudny.** ≥1 projekt przechodzi wszystkie
domyślne filtry BindCrafta (bez rozluźniania). → Teza utrzymana.
Nasze projekty Chagas nie są „złymi białkami", są projektami przeciw
miejscu, którego ta metoda nie potrafi zaatakować. Notatki 52–54 zostają,
ale ich wnioski dotyczą celu, nie naszych umiejętności.

**B. Projektuje, ale filtry za ostre.** 0 zaakceptowanych, ale ≥1
trajektoria osiąga i_pTM ≥ 0,6. → Filtry są źródłem fałszywych odrzuceń,
zgodnie z tym, co pokazał LCB1. Trzeba przeliczyć całą pulę Chagas
na **maksimum po modelach**, nie na minimum, i próg wziąć z LCB1 (0,85),
nie z 0,8 wszystkich modeli.

**C. POTOK ZEPSUTY.** Na ponad 50 trajektoriach PD-L1 i_pTM **ani razu**
nie przekracza 0,35, czyli tyle, ile widzimy na trans-sialidazie.
→ **Teza zabita.** Wszystko, co notatki 09–54 mówią o trans-sialidazie,
jest wtedy stwierdzeniem o naszym potoku, nie o celu. Konkretnie: pusty MSA
(wymóg bezpieczeństwa, nigdy nie wysyłamy sekwencji na publiczne serwery)
mógł od początku odbierać AF2 to, czego potrzebuje do pewnego kompleksu.
To byłby najważniejszy wynik tego projektu i wymagałby poprawki w każdej
notatce od 09 w górę.

**D. Nierozstrzygnięte.** Najlepsza trajektoria między 0,35 a 0,6,
0 zaakceptowanych. → Nie orzekam nic i mówię wprost, że nie wiem.

## Czego ten test NIE rozstrzyga

Nie mówi, czy jakikolwiek nasz projekt się zwiąże. Mierzy wyłącznie, czy
narzędzie w naszych rękach działa tak, jak w rękach autorów. To pytanie
o przyrząd, nie o białko.

## Dlaczego piszę to przed obliczeniem

Bo wynik C jest dla mnie najbardziej niewygodny — unieważnia trzy tygodnie
moich notatek. Nauczka z notatki 44 mówi szukać pomiaru, który może zabić
tezę, a nauczka G5 z 2 XII mówi mierzyć wejście, nie tylko wyjście. Gdybym
zapisał warunki po wyniku, miałbym pełną swobodę w nazwaniu 0,45 „obiecującym".
