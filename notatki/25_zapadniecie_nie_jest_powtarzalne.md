# 25. Zapadnięcie NIE jest powtarzalne. Ramię kontrolne wywróciło moją diagnozę

**Data:** 19 XI 2026. Bieg `schladzanie_45_vs_90` na koncie siostry,
6 h 34 min, wymuszone nasienie 655780, długość 62 na obu kartach.

## Po co było ramię kontrolne

Karta 0 miała `temporary_iterations = 45`, czyli **dokładnie te nastawy**,
przy których 17 XI nasienie 655780 zapadło się na iteracji 98
(plddt 0,69 → 0,39, rg 6,5 → 15,2). Jej jedynym zadaniem było sprawdzić,
czy zapadnięcie jest powtarzalne.

## Odpowiedź: nie jest

| | 17 XI, temp_iter 45 | 19 XI, temp_iter 45 (kontrola) | 19 XI, temp_iter 90 |
|---|---|---|---|
| szczyt plddt w etapie 2 | 0,69 | **0,92** | 0,93 |
| koniec etapu 2 | ~0,45 | **0,85** | 0,67 |
| rg w etapie 2 | 6,5 → 15,2 | **3,3–3,7, stabilne** | 3,2–8,8 |
| bramka 3 (one-hot) | **0,39 OBLAŁA** | **0,69 PRZESZŁA** | 0,55 oblała |
| werdykt śladu | ZAPADŁA SIĘ | **utrzymała się** | ZAPADŁA SIĘ |

**Te same nastawy, to samo nasienie, przeciwny wynik.**

## Dlaczego, i to jest naprawa na przyszłość

`sample_models` jest domyślnie **`True`**. Wymuszone nasienie steruje tylko
inicjalizacją sekwencji, a **wybór modelu AF2 w każdej iteracji jest losowany
niezależnie** — widać to w logu jako `models [0]` i `models [1]` przeplatane
bez żadnego wzorca. Trajektoria jest więc nieodwracalnie stochastyczna, a moje
„porównanie parowane" nie było parowane.

**Do każdego przyszłego porównania par: `sample_models = False`.** Inaczej
nawet identyczne nastawy i nasienie dają różne biegi.

## Co to robi z moją diagnozą z notatki 21

Napisałem tam, że winowajcą jest schładzanie w etapie 2, i zbudowałem na tym
cały test. **Ta diagnoza opierała się na jednym losowaniu z hałaśliwego
procesu.** Nie da się jej utrzymać. Porównanie 45 wobec 90 jest przy n = 1
na ramię i braku powtarzalności **nieinterpretowalne** — nie dowiedzieliśmy
się nic o długości schładzania.

Druga rzecz: ramię badane (90) zapadło się, a kontrolne (45) nie. Gdybym
czytał to bez ramienia kontrolnego, ogłosiłbym, że łagodniejsze schładzanie
**szkodzi**. To też byłby wniosek z jednego losowania.

## Co jednak wyszło, i jest nowe

Trajektoria kontrolna **przeszła wszystkie trzy bramki** — pierwszy raz
widzimy to w śladzie iteracyjnym — i poszła do etapu 4. Tam:

| etap | iteracji | plddt koniec | rg koniec |
|---|---|---|---|
| 2 (softmax) | 45 | **0,85** | 3,40 |
| 3 (one-hot) | 5 | **0,68** | 3,84 |
| **4 (semigreedy)** | 15 | **0,46** | 4,00 |

Czyli struktura przeżyła dyskretyzację i **rozpadła się w etapie 4**,
w optymalizacji semigreedy: 0,68 → 0,46. Potem BindCraft zgłosił
„Trajectory starting confidence low, skipping analysis and MPNN optimisation".

**Nie buduję na tym teorii.** To znowu n = 1, a właśnie pokazałem, że jedno
losowanie nie wystarcza. Zapisuję jako hipotezę do sprawdzenia
(`greedy_iterations`), z warunkiem: **kilka trajektorii na ramię i
`sample_models = False`**, nie wymuszone nasienie.

## Dorobek materialny

Siódma struktura w `Trajectory/Relaxed`: `ts_chagas_g0_l62_s655780`,
pLDDT 0,81, i_pTM 0,18, 8 reszt interfejsu, hotspoty 59,119,312.
Przepuszczona przez MPNN lokalnie — 20 sekwencji, najlepszy score 1,019.
Miejsce wiązania: „gdzie indziej". Licznik epitopu: **0 trafień na 44**.

## Osobno: bieg TPU padł na moim błędzie

Wersja 5 stała w kolejce **48 godzin** i padła po minucie na
`NameError: name 'sh' is not defined`. Przepisując komórkę 3 na podproces
(notatka 19) skasowałem pomocnika powłoki, którego używa komórka 4.
Kontrola składni tego nie łapie, bo `sh(...)` jest poprawne składniowo.

Napisałem `sprawdz_notatnik.py`, który symuluje wykonanie komórka po komórce
i zgłasza nazwy nigdzie wcześniej nie zdefiniowane. Sprawdzone, że łapie
dokładnie ten błąd. Trzy notatniki w użyciu przechodzą kontrolę.
Wersja 6 z przywróconym `sh()` wysłana i stoi w kolejce.

Powiązane: [21] (diagnoza, która upada), [24], [22], [19].

---

# DOPISEK 19 XI: prawdziwa przyczyna klopotow z TPU to nasz pin numpy

Antoni zapytal, czy jestem pewien, ze bieg pojdzie na TPU, i kazal poszukac
w sieci. Dobrze zrobil, bo znalazlem **blad we wlasnej instalacji**, nie
w Kaggle.

## Lancuch

1. Dokumentacja BindCraftu: wiekszosc klopotow to **niezgodnosc wersji JAX**.
   Spolecznosciowa latka do Colaba powstala, bo nowsze jaxy psuly ColabDesign.
2. Sprawdzilem lokalnie: nasz jax 0.12.0.1 + ColabDesign -> sciezka
   projektowania **dziala** (`mk_afdesign_model` -> `prep_inputs` ->
   `design_logits`, 14 s na malym celu).
3. Ale obraz TPU Kaggle ma jax **0.11.0**, wiec postawilem osobne srodowisko
   z ta wersja. I tu wyszlo:

       przed ColabDesign:  jax 0.11.0
       po  ColabDesign:    jax 0.7.1, numpy 1.26.4

4. Przyczyna: `jax >= 0.11` **wymaga `numpy >= 2.2`**, a nasza linia
   instalacyjna pinowala **`'numpy<2'`**. Sprzecznosc pip rozwiazuje
   cofajac **jaxa**.
5. **jaxlib 0.7.1 nie ma obslugi TPU zgodnej z libtpu Kaggle.** Czyli nasza
   wlasna komorka instalacyjna zabijala uklad, na ktory czekalismy dobe.
   Diagnostyka w komorce 3 raportowala osiem ukladow — bo dzialala PRZED
   instalacja.

## Potwierdzenie naprawy

Po zdjeciu pinu, z **cala** nasza linia instalacyjna (ColabDesign,
ml-collections, dm-haiku, dm-tree, optax, immutabledict, chex, biopython,
matplotlib<3.9, seaborn, pandas, tqdm):

    jax 0.11.0, numpy 2.5.5   — bez zmian

A sciezka projektowania na tej parze: **dziala** (20 s).

## Co zmienione w notatniku

- zdjety pin `'numpy<2'`,
- dodana **kontrola po instalacji**: osobny podproces sprawdza jax, numpy
  i widocznosc TPU juz PO doinstalowaniu i przerywa bieg z jasnym
  komunikatem, jesli backend przestal byc `tpu`,
- jesli jax sie zmieni, ale TPU zostanie — notatnik to wypisze i pojedzie.

## Uwaga do notatnikow GPU

`zacisk` i `schladzanie` maja ten sam pin i **dzialaly**, bo na GPU stary
jax z CUDA jest w porzadku. Nie ruszam ich bez testu — ale wiadomo, ze
chodzily prawdopodobnie na cofnietym jaxie.

## Blad w mojej wlasnej kontroli

Sprawdzajac naprawe szukalem `'numpy<2'` w calej komorce i dostalem „pin
nadal jest" — bo trafilem na **wlasny komentarz** opisujacy usuniety pin.
Kontrola musi patrzec na linie `pip install`, nie na caly tekst.
