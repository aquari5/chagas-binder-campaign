# 36. Bieg kary: różnica między ramionami jest realna, kara jej NIE spowodowała

**Data:** 22 XI 2026. Bieg `kara-szczelina`, Kaggle GPU, **8,00 h** (ramię g1
ucięte zegarem, kod −15), 6 trajektorii, 7 struktur. Numeracja poprawiona
(notatka 34).

**Ta notatka była napisana rano w wersji „pierwszy sygnał, który bije tło"
i została przepisana po tym, jak Antoni wskazał sprzeczność z moim wczorajszym
werdyktem.** Dobrze zrobił — po zmierzeniu właściwej rzeczy sygnał nie
przeżył. Historia obu wersji jest niżej, bo sam błąd jest pouczający.

## Wynik liczbowy, który się nie zmienia

Parami, po wymuszonych nasionach, liczba reszt epitopu w styku:

| nasiono | g0 (bez kary) | g1 (kara) |
|---|---|---|
| 655780 | 1 | 6 |
| 931809 | 0 | 1 |
| 675465 | 1 | 7 i 5 |
| średnia | 0,7 | 4,8 |

Układ był poprawny — sprawdzone w zapisanych plikach, nie w logu, bo log
wypisał karę przy obu kartach i to był błąd wydruku:

    advanced_g0.json: brak klucza zakazane_reszty              <- kontrola
    advanced_g1.json: zakazane_reszty [219,250,252,253,254,282,283]
                      waga_zakazu 1.0, prog_zakazu_A 14.0       <- badane

Oba ramiona: `sample_models False`, te same trzy nasiona, promień 20 Å,
hotspoty 117,118,127. Para była parą.

## Dlaczego to jednak nie jest zasługa kary

Policzyłem **człon kary na gotowych strukturach** — czyli to, co ten człon
naprawdę wnosił, zamiast rozumować o nim:

| struktura | ramię | człon kary | min dystans CA do karanych reszt |
|---|---|---|---|
| g0 675465 | g0 | 0,39 | 12,3 Å |
| g0 931809 | g0 | 0,00 | 17,2 Å |
| g0 655780 | g0 | 0,64 | 10,9 Å |
| g1 655780 | **g1** | 0,43 | 12,2 Å |
| g1 931809 | **g1** | 0,00 | 19,2 Å |
| g1 675465 | **g1** | 0,70 | 10,5 Å |
| g1 675465 | **g1** | 0,40 | 11,7 Å |

Dwie rzeczy przesądzają:

1. **Człon wynosi 0,0–0,7, a `i_con` w tych biegach 4–7.** Czyli kara to
   ~10 % tego, z czym miała konkurować. Dokładnie ta sama słabość, którą
   notatka 33 zdiagnozowała i którą miałem naprawić wagą 1,0 i progiem 14 Å.
   Nie naprawiłem.
2. **Ramię karane NIE odeszło od karanych reszt.** Dystanse są praktycznie
   identyczne w obu ramionach, a w parach nasion ramię z karą wyszło nawet
   *bliżej* (0,43 wobec 0,39; 0,70 i 0,40 wobec 0,64). Kara, która działa,
   zwiększa ten dystans. Ta go nie zwiększyła.

Różnica 0,7 wobec 4,8 reszty epitopu jest więc **n = 3 i słabe ramię
kontrolne** (0,7 wobec tła 1,8 reszty na strukturę), a nie efekt kary.

## Jak numeracja zepsuła samą kalibrację

Notatka 33 mierzyła dystanse CA „8–10 Å" na resztach `219, 250, 252, 253,
254, 282, 283` — ale **w numeracji trajektorii**, bo stamtąd je wziąłem.
W numeracji PDB to reszty `248, 279, 281, 282, 283, 311, 312`:

| zbiór reszt | człon kary na naszych strukturach | min CA |
|---|---|---|
| `248–312` (to, co mierzyła notatka 33) | **1,2–2,8** | 8,7–11,4 Å |
| `219–283` (to, co kara dostała) | **0,0–0,7** | 10,5–19,2 Å |

Czyli **kalibrację policzyłem na jednych resztach, a karę postawiłem na
innych.** Nawet gdyby trafiła tam, gdzie liczyłem, człon 1,2–2,8 przy
`i_con` 4–7 nadal byłby za słaby. Dodatkowo reszty 248, 311 i 312 **należą
do epitopu**, więc kara postawiona „poprawnie" karałaby cel.

## Dwa moje sprzeczne zdania i co z nimi

**Wczoraj:** „bieg jest martwy, kara działa na nic, bo pięciu z siedmiu
karanych reszt nie dotyka żadna struktura". **Wniosek trafny, uzasadnienie
błędne:** sprawdziłem **kontakt** (5 Å, ciężkie atomy), a orzekałem o członie
działającym na **14 Å na CA**. Człon był niezerowy. To ten sam typ pomyłki,
co w notatce 30 — mierzenie czegoś innego niż to, o czym się wnioskuje.

**Rano:** „pierwszy sygnał bijący tło, p = 0,044, mechanizm przez reszty 282
i 283". Liczba jest prawdziwa, **przypisanie przyczyny nie**. Zobaczyłem
różnicę między ramionami i przypisałem ją jedynej rzeczy, która je różniła,
bez sprawdzenia, czy ta rzecz w ogóle zadziałała. Sprawdzenie zajęło dwie
minuty i obaliło wniosek.

Do rejestru (notatka 32, dział B): **„różniły się tylko tym, więc to przez
to" — bez pomiaru, czy ten czynnik cokolwiek zrobił.**

## Co z tego biegu zostaje jako fakt

- Dwie trajektorie w trybie **monomer** przeszły bramki: g0 pLDDT **0,82**,
  g1 **0,76**. Czyli monomer potrafi, tylko rzadko i wolno (2,5–2,9 h na
  trajektorię wobec 22 min na L40S w multimerze).
- 6 z 7 struktur dotyka epitopu, 3 z 7 ma ≥ 5 reszt epitopu i 3–5 hotspotów
  w styku, w tym **117, 118, 119**. To zasila statystykę miejsca z notatki 34.
- **Kara za szczelinę pozostaje niesprawdzona.** Żeby ją sprawdzić, trzeba
  reszt, które binder faktycznie zajmuje i które **nie** są epitopem —
  kandydaci z pomiaru: PDB **279, 281, 282, 283** (dotykane 17, 20, 12, 9 razy
  na 87 struktur) — przy wadze dającej człon rzędu `i_con`, czyli co najmniej
  3–5x większej niż teraz.

Powiązane: [34] (numeracja), [33] (kalibracja — policzona na złych resztach),
[35] (multimer), [32] (rejestr).
