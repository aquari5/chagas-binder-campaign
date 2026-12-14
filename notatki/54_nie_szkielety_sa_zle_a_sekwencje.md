# 54. Nie szkielety są złe, a sekwencje — poprawka do notatki 53

Data: 2 XII 2026. Koszt obliczeniowy: zero (wszystko z plików już na dysku).

## Co twierdziła notatka 53

Że nasze projekty są „za mało helikalne" i że problem leży w szkieletach,
a nie w filtrach. **Pierwsza część była prawdziwa dla póz AF2, ale wniosek
o szkieletach był zły.** Nie sprawdziłem wtedy samych szkieletów.

## Co pokazują szkielety

Helikalność zaprojektowanych szkieletów (łańcuch B w `mpnn_szostka/robocze/`,
heurystyka geometrii CA, ta sama co w notatce 53). Pula to **7 szkieletów
po 20 sekwencji MPNN** — MPNN nie zmienia szkieletu, więc 140 projektów
ma 7 wartości:

| szkielet | długość | helikalność | w pasmie 0,70–0,87? |
|---|---|---|---|
| ts_chagas_g1_l57_s931809 | 57 | 0,849 | tak |
| ts_chagas_g0_l61_s350389 | 61 | 0,684 | nie, tuż poniżej (p5 = 0,702) |
| ts_chagas_g0_l62_s655780 | 62 | 0,828 | tak |
| ts_chagas_g0_l63_s329454 | 63 | 0,847 | tak |
| ts_chagas_g0_l64_s675465 | 64 | **0,900** | nie, **powyżej maksimum** (0,867) |
| ts_chagas_g1_l67_s874507 | 67 | 0,825 | tak |
| ts_chagas_g0_l73_s772034 | 73 | 0,797 | tak |

Zawartość nitki β: 0,019–0,070, czyli jak u zmierzonych (mediana 0,04).

**Pięć z siedmiu szkieletów leży w pasmie zmierzonych białek, jeden tuż pod
dolną krawędzią, jeden nad górną.** Szkielety nie są defektem.

## Gdzie jest defekt

Dla ósemki z czołówki mam i szkielet, i pozę AF2. Różnica jest rozstrzygająca:

| projekt | helikalność pozy AF2 | helikalność szkieletu | Δ |
|---|---|---|---|
| mpnn7 | 0,345 | 0,828 | **−0,483** |
| mpnn2 | 0,552 | 0,828 | **−0,276** |
| mpnn6 | 0,698 | 0,825 | −0,127 |
| mpnn9 | 0,741 | 0,828 | −0,086 |
| mpnn18 | 0,702 | 0,684 | +0,018 |
| mpnn8 | 0,845 | 0,828 | **+0,017** |
| mpnn11 | 0,825 | 0,825 | **0,000** |
| mpnn17 | 0,825 | 0,825 | **0,000** |

Zaprojektowany szkielet mpnn2 i mpnn7 jest identyczny (0,828, ten sam rodzic
l62) i jest w normie. Różnią się tylko sekwencją. AF2 odtwarza ten szkielet
dokładnie dla mpnn8 (Δ = +0,017) i w ogóle go nie odtwarza dla mpnn7
(Δ = −0,483).

**To nie jest zła architektura białka. To sekwencja, która nie koduje
zaprojektowanej architektury.** Klasyczna porażka etapu projektowania
sekwencji (ProteinMPNN), nie etapu szkieletu (AFdesign/BindCraft).

## Czego to NIE znaczy

Δhelikalności jest **miarą samozgodności** — mierzy, czy AF2 wierzy naszej
sekwencji, a nie czy białko się wiąże. Należy do dokładnie tej rodziny miar,
którą notatka 52 obaliła na zmierzonych danych (zgodność pozy, AUC 0,562).
Na Proteinbase **nie da się jej przetestować**, bo tam są tylko sekwencje,
bez zaprojektowanych szkieletów — nie ma do czego liczyć Δ.

Więc traktuję ją tak i tylko tak: **filtr odrzucający**, nie rankingowy.
Δ ≈ −0,5 znaczy „ten projekt jest zepsuty". Δ ≈ 0 nie znaczy „ten się zwiąże".

## Co zostaje jako jedyny defekt całej puli

Długość. Wszystkie 7 szkieletów ma **57–73 aa**. Zmierzone PD-L1: najkrótszy
63, mediana 98. Całe Proteinbase: mediana 105, kwartyle 82–129. **Cała nasza
pula leży poniżej dolnego kwartyla wszystkiego, co ktokolwiek zmierzył** —
nie tylko ósemka z czołówki, jak sugerowała notatka 53.

Przy czym (notatka 53, nauczka G4) długość **też nie przewiduje wiązania**:
Wilcoxon p = 0,339 na 13 celach. Jest to więc stwierdzenie o nietypowości
naszej puli, a nie o jej skuteczności.

## Wniosek dla ewentualnej nowej rundy

Nie szukać lepszego filtra na istniejącej puli — 140 projektów to
7 szkieletów, a każdy z nich jest za krótki. Zmiana, która ma sens, jest
na wejściu, nie na wyjściu: **dłuższe szkielety (95–130 aa)** i **więcej
sekwencji MPNN na szkielet, odsiewanych po Δhelikalności przed AF2-walidacją**.

Potwierdzenie faworyta z notatki 53 zostaje i jest teraz mocniejsze:
mpnn8, mpnn11 i mpnn17 są jedynymi projektami, których sekwencja odtwarza
własny szkielet. mpnn2 — faworyt przez tygodnie — tego nie robi.
