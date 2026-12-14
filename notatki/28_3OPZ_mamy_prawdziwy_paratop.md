# 28. PDB 3OPZ: mamy rozwiązaną strukturę 13G9 na naszym epitopie

**Data:** 20 XI 2026. Szukałem alternatyw dla BindCraftu i znalazłem coś
ważniejszego od narzędzia.

## Rzecz, której nie wiedzieliśmy

**PDB 3OPZ: „Crystal structure of trans-sialidase in complex with the Fab
fragment of a neutralizing monoclonal IgG antibody".** Czyli kompleks
trans-sialidazy z Fab **13G9** — dokładnie tym przeciwciałem, którego epitop
atakujemy — rozwiązany i publiczny od 2010 roku.

Nasz cel budowaliśmy z **1MS4**, a tam przeciwciała **nie ma** (sprawdzone:
jedna encja, trans-sialidaza, chainy A i B, żadnego Fab). Epitop mieliśmy
więc z literatury, nie ze struktury.

3OPZ zawiera trzy kopie kompleksu: cel A/B/C (625 reszt), łańcuch ciężki
H/I/J (220 reszt), łańcuch lekki L/M/N (212 reszt).

## Nasza definicja epitopu jest dokładnie poprawna

Policzyłem reszty celu w 5 Å od Fab w kopii A+H+L:

    prawdziwy epitop (19 reszt): 115,116,117,118,119,121,122,123,124,125,
                                 127,128,171,199,200,201,248,311,312
    nasz zalozony  (19 reszt): identyczny
    czesc wspolna: 19/19, roznic ZERO

To jedyna rzecz w tym projekcie, która od początku była zrobiona bezbłędnie.

## Paratop, czyli co naprawdę wiąże ten epitop

| łańcuch | reszty w kontakcie |
|---|---|
| ciężki (H) | **TYR31, ASP32, TRP33**, **TYR52, TYR57, ILE58, ASN59**, **TYR101, ASP102, GLY103, SER104** |
| lekki (L) | **SER28, SER30, HIS31**, **TYR48, ILE49, TYR52**, **SER66, GLY67**, **TRP90, SER91, THR92, PHE93** |

To są CDR-y: H1, H2, H3 oraz L1, L2, L3. Mamy więc **gotową odpowiedź na
pytanie, czym się wiąże ten epitop**.

## I tu jest wyjaśnienie, dlaczego nasze projekty nie wiążą

Paratop jest **aromatyczny**: 6 tyrozyn, 2 tryptofany, 1 fenyloalanina na
23 reszty kontaktu. Klasyczny, aromatyczny paratop przeciwciała.

Nasze sekwencje z MPNN były **jonowe**: 57–66 % reszt D/E/K/R przy 26–34 %
hydrofobowych (notatka 23). Oferowaliśmy mostki solne powierzchni, która
chce stosu aromatycznego. To nie jest kwestia nastaw BindCraftu.

## Skala interfejsu

| | reszt celu | reszt bindera | kontaktów atomowych |
|---|---|---|---|
| **13G9 (KD ≈ 0,72 nM)** | **19** | **23** | **536** |
| nasze najlepsze projekty | 6 | 6 | — |

Prawdziwy, nanomolowy binder na tym epitopie ma **trzy razy więcej** reszt
w kontakcie niż cokolwiek, co zaprojektowaliśmy.

## Co to zmienia w kierunku

Przestaje to być zadanie „de novo halucynacja", a staje się **przeszczepem
znanego paratopu**:

1. **Kontrola ze znaną odpowiedzią, najpierw i za darmo.** Puścić nasz
   rurociąg AF2 na **prawdziwym** kompleksie 13G9 + cel i zobaczyć, jakie
   i_pTM daje binder o KD 0,72 nM. Jeśli AF2 wystawi prawdziwemu
   przeciwciału 0,2, to nasz próg 0,50 jest dla tego celu nieadekwatny
   i nasze 0,20 nie znaczy tego, co myśleliśmy. Jeśli wystawi 0,8 — nasze
   projekty naprawdę są złe. **Tej kontroli nie zrobiliśmy nigdy**, a jest
   darmowa.
   Uwaga na porównywalność: cały Fab + cel to 783 reszty (34 GiB, poza T4),
   więc kontrolę trzeba zrobić na **tym samym przyciętym celu** co nasze
   projekty — powłoka 18 Å wokół epitopu ma 92 reszty (notatka 17), co
   z domeną zmienną daje ~320 reszt i chodzi nawet na procesorze.
2. **Przeszczep CDR na rusztowanie nanociała** — zamiast wymyślać interfejs
   od zera, przenieść te 23 reszty na pojedynczą domenę VHH.
3. Dopiero gdyby to nie wyszło — narzędzia celowane w epitop:
   **RFantibody** (NVIDIA GPU, CUDA 11.8+, oparte na RFdiffusion, licencja
   permisywna) albo **EasyNano** (projektowanie CDR przez różniczkowalną
   optymalizację distogramu z ESMFold2, 10–20 min na mocnej stacji).
   **Germinal odpada**: README wymaga 40 GB VRAM, zalecane 60 GB.
   **BoltzDesign1** jest ciekawy (w benchmarku ODesign 61 udanych projektów
   na dobę H100 wobec 22 dla BindCraftu), ale to **nadal halucynacja**, więc
   najpewniej uderzy w tę samą ścianę dyskretyzacji z notatki 27.

## Źródła

- PDB 3OPZ (RCSB), rozdzielczość i skład sprawdzone bezpośrednio na stronie
- Buschiazzo i in., *PLoS Pathogens* 2012, DOI 10.1371/journal.ppat.1002474
  — mechanizm: przeciwciało nie blokuje miejsca katalitycznego, a ogranicza
  ruch Tyr119
- 1MS4: Buschiazzo i in., *Mol Cell* 2002, 10:757-768 — bez przeciwciała

Powiązane: [27] (ściana dyskretyzacji), [26], [08] (epitop wypukły), [01].
