# 34. KOREKTA CALEGO PROJEKTU: trafialismy w epitop od poczatku

**Data:** 21 XI 2026. Znalezione przy analizie biegu `promien-20-vs-8`.

To jest najwazniejsza notatka w tym projekcie i uniewaznia glowny wniosek
dziesieciu poprzednich.

## Blad

BindCraft zapisuje w pliku trajektorii lancuch A (cel) **przenumerowany
na 1..N**. Epitop w `cele/cel.json` jest w numeracji PDB (115-312).
`gdzie_siadly.py` czytal numery z pliku trajektorii i porownywal je z lista
PDB — czyli **porownywal dwa rozne uklady liczb**. Dlatego kazdy bieg
zglaszal „epitop 0", a wracajace reszty „219 / 252 / 282 / 283" wygladaly
na obca szczeline.

Przesuniecie zalezy od celu:

| cel | reszty | przesuniecie |
|---|---|---|
| `cel_akt.pdb` | 30-380, 351 reszt | **+29** |
| `cel_kaggle.pdb` | 40-380, 341 reszt | **+39** |
| `cel_projekt.pdb` | 1-380 | 0 (biegi na nim byly policzone dobrze) |

Czyli to, co nazywalismy szczelina, w numeracji PDB jest:

    traj 219 -> PDB 248   <- EPITOP
    traj 282 -> PDB 311   <- EPITOP
    traj 283 -> PDB 312   <- EPITOP
    traj 254 -> PDB 283
    traj 250 -> PDB 279

**Trzy z czterech „resztek szczeliny", do ktorych bindery lgnely od notatki
09, to reszty epitopu 13G9.** Walczylem z wlasnym celem.

## Potwierdzenie mapy — trzy niezalezne drogi

1. **Typ w typ:** 351 z 351 reszt zgadza sie aminokwasem przy +29
   (przy +30 zgadza sie 19, przy 0 — 21).
2. **Nalozenie CA:** RMSD lancucha A na `cel_akt.pdb` po mapie +29 wynosi
   **0,184 A**; po mapie przesunietej o jedna reszte — **3,808 A**.
3. **Zapis z notatki 30:** ColabDesign dostal PDB 117 i zwrocil indeks 87
   (0-based) = 88 (1-based); 88 + 29 = 117. Zgadza sie.

## Co naprawde wyszlo, na 87 unikalnych trajektoriach

| | stara liczba | **poprawna** |
|---|---|---|
| dotyka epitopu (>= 1 reszta) | 0 | **58 / 87 (67 %)** |
| styk NA epitopie (>= 3 reszty) | 0 | **24 / 87 (28 %)** |
| ma hotspot w styku | 0 | **27 / 87 (31 %)** |

Najczesciej trafiane reszty celu, w numeracji PDB: **311 (39x), 248 (34x),
312 (20x), 119 (18x), 122 (12x), 117 (9x), 118 (8x)** — pierwsza siodemka
to w szesciu przypadkach epitop.

## Najmocniejszy pojedynczy wynik: binder 232-resztowy z Modala

Notatka 33 zapisala go jako „HOTSPOTY w styku: [], epitop: [171]".
Po przeliczeniu:

    epitop w styku: [117, 118, 119, 121, 122, 200, 201, 248, 311, 312]
    min. dystans do hotspotu: 3,2 A

**Dziesiec z dziewietnastu reszt epitopu, oba hotspoty 117 i 118 w styku.**
A do tego, z notatki 33: dSASA **1706 A2 = 97 %** przeciwciala 13G9,
21 reszt celu w styku, dG −24,98 (62 %), SC 0,49 wobec 0,56.

Czyli mamy projekt o **powierzchni interfejsu jak przeciwcialo, na wlasciwym
epitopie, z oba hotspotami zajetymi** — wyrzucony przez moja zepsuta analize.

## Co z tego upada

- **„0 trafien na 56 / 62"** — artefakt, w kazdej notatce od 09 do 33.
- **Notatka 30 w calosci.** „Wiez spelnialna palcem", „min dystans do
  hotspotu 3,7 A", „zero kontaktow z hotspotami" — wszystkie te dystanse
  liczono do reszt PDB 146/147/156, bo tak wypadaly numery 117/118/127
  w przenumerowanym lancuchu.
- **Mechanizm „szczelina wygrywa z epitopem"** (notatki 09, 30, 33) — nie
  ma szczeliny, jest epitop.
- **Klasyfikacja „TWARZ CIECIA"** — liczona na tych samych zlych numerach.
- **Bieg `kara-szczelina`, ktory wlasnie liczy.** Latka mapuje numery PDB
  poprawnie, wiec karze reszty PDB 219/250/252/253/254/282/283. Sprawdzone
  na 87 trajektoriach: **PDB 219, 250, 252, 253, 254 nie sa dotknięte przez
  ani jedna strukture**. Kara dziala na nic; oba ramiona sa tym samym
  ramieniem. Bieg jest martwy, zostawiony tylko po struktury.

## Co zostaje prawda

- i_pTM 0,15-0,25 **niezaleznie od miejsca i rozmiaru** (notatka 26, n = 140;
  notatka 33, 530 kontra 1706 A2) — ta miara nie dotyka numeracji.
- Skala odniesienia 13G9 i to, ze **nasz rurociag nie rozpoznaje prawdziwego
  przeciwciala** (notatka 29, pLDDT 0,345).
- Paratop z 3OPZ (notatka 28), brak korelacji Rosetta-AF2 (r = +0,161),
  prawo pamieci, TPU 13,85x.

## Wynik samego biegu promienia, policzony poprawnie

Parami, po nasionach, liczba reszt epitopu w styku:

| nasiono | 20 A | 8 A |
|---|---|---|
| 655780 | 2 | **8** |
| 675465 | **5** | 2 |
| 931809 | 0 | 0 |

1-1-1. **Brak sygnalu na promieniu** — ale z innego powodu, niz ogloszilem:
oba ramiona trafiaja w epitop. Wszystkie 6 trajektorii oblalo bramki pLDDT
(0,38-0,59 przy progu 0,65); `i_con` przy 8 A siedzi na 7,50 wobec 5,45
przy 20 A, czyli przy cisnietym promieniu czlon nigdy sie nie nasyca
i optymalizator placi za to zwijaniem. 0 z 6 wobec historycznych ~6 z 56
to **nie** jest rozpoznawalny spadek, wiec nie przypisuje tego
`sample_models = False`.

## Co to zmienia w kierunku pracy

Waskie gardlo **nie jest miejscem**. Miejsce dziala. Zostaje:

1. **Pewnosc interfejsu** (i_pTM 0,17) — ale nasza miara oblala kontrole ze
   znana odpowiedzia, wiec najpierw trzeba miare, ktora widzi 13G9:
   AF2 z MSA dla celu (nie dla bindera) albo inny predyktor.
2. **Binder 232-resztowy jest kandydatem**, nie odpadem. Nalezy go
   przepuscic przez MPNN i punktacje jeszcze raz, ze swiadomoscia, ze
   siedzi na epitopie.
3. Dluzsze bindery maja teraz uzasadnienie **mierzone**: jedyna struktura
   z 10 resztami epitopu to ta najdluzsza.

## Jak to nie wroci

`gdzie_siadly.py` **nie daje sie uruchomic** — zglasza STOP i odsyla do
`przelicz_numeracje.py`, ktory wyznacza mape sam, dopasowaniem typow reszt,
i odmawia wyniku ponizej 99 % zgodnosci. Stare liczby da sie odtworzyc tylko
flaga `--wiem-ze-zepsuty`.

**Lekcja do rejestru bledow (notatka 32, dzial D):** nie sprawdzilem, ze
numery w pliku wyjsciowym znacza to samo, co numery na wejsciu. Kosztowalo
to dziesiec dni kierunku pracy i wszystkie werdykty o miejscu. Kontrola
byla za darmo: jedno porownanie typu aminokwasu.

Powiazane: [33] (binder 232 — wnioski odwrocone), [30] (upada w calosci),
[29] (skala, zostaje), [28] (paratop, zostaje), [26] (i_pTM, zostaje),
[32] (rejestr).
