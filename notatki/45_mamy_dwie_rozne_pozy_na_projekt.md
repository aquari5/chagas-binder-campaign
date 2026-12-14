# Mamy DWIE rozne pozy na kazdy projekt i caly czas opisywalismy zla

Data: **25 XI 2026**. Skrypt: `~/bialka-env/chagas/czy_oba_modele_zgadzaja_sie.py`,
wynik: `~/bialka-env/chagas/czy_oba_modele_zgadzaja/wynik.json`.

## Skad to pytanie

Notatka 44: i_pTM sledzi **poze**, nie pewnosc. Przy LCB1 model z i_pTM
0,846 stal 0,83 A od krystalu, a model z 0,102 - 41,7 A. Czyli jesli nasz
mpnn2 ma 0,774 na modelu 1 i 0,132 na modelu 0, to te dwa modele
**nie zgadzaja sie, GDZIE** to bialko siada.

## Wynik: nie zgadzaja sie, i to bardzo

| projekt | model | i_pTM | pLDDT | kontaktow | w epitopie 13G9 |
|---|---|---|---|---|---|
| mpnn2 | **1** | **0,774** | 0,868 | **23** | **9** |
| mpnn2 | 0 | 0,132 | 0,651 | 14 | 1 |
| mpnn11 | 0 | 0,559 | 0,837 | 20 | 7 |
| mpnn11 | 1 | 0,454 | 0,823 | 15 | 5 |

RMSD bindera miedzy modelami: **mpnn2 30,1 A**, **mpnn11 48,1 A**.
(To RMSD miedzy dwoma przewidywaniami, nie wobec prawdy - krystalu nie ma.)

## Rzecz, ktorej nie zauwazylem przez caly projekt

**Istnieja dwie rozne struktury na kazdy projekt i caly czas mierzylismy
fizyke na tej mniej wiarygodnej:**

1. **poza z MPNN** - `mpnn_szostka/robocze/*.pdb`, z etapu projektowania.
   **Wszystkie liczby Rosetty w notatce 41 i w NAJLEPSZE_BIALKA pochodza
   stad.**
2. **poza z walidacji AF2** - niezalezne przewidzenie tej samej sekwencji.
   **To ona dostala i_pTM 0,774** i to jej nigdy nie policzylismy.

Dla mpnn2 te dwie pozy roznia sie o **30 A**. Czyli dG -15,11 i dSASA
770,6, ktore podawalem jako "fizyke naszego najlepszego bialka", opisuja
**poze, z ktora najbardziej pewny model AF2 sie nie zgadza**.

## Gdzie wiec naprawde siada mpnn2

Trzy odpowiedzi, uporzadkowane po wiarygodnosci (kryterium z notatki 44:
wyzszy i_pTM = bardziej wiarygodna poza):

| zrodlo pozy | kontakty (1MS4) | epitop | miejsce aktywne |
|---|---|---|---|
| **AF2 model 1 (0,774)** | 35, 58, 59, 60, 118, 119, 121, 122, 200-203, 225-227, 246-249, 311, 312, 362, 364 | **9** | **35, 59** |
| poza z MPNN | 117, 119, 122, 201, 248, 279, 282, 309, 311, 312 | 7 | 0 |
| AF2 model 0 (0,132) | 248-250, 272-282, 327 | 1 | 0 |

**Dwie z trzech pozy zgadzaja sie, ze to okolica epitopu 13G9**, i obie
dotykaja Tyr119, Leu122, Asn201, 248, 311, 312. A ta najbardziej
wiarygodna dotyka dodatkowo **Arg35 i Asp59 - czyli miejsca aktywnego**
(Asp59 to reszta kwasowo-zasadowa, Arg35 wiaze karboksylan kwasu
sialowego). To lepsza wiadomosc, niz podawalem do tej pory: najpewniejsza
poza siedzi **miedzy epitopem 13G9 a kieszenia katalityczna**.

## Sprostowanie do sprostowania notatki 41

Wczoraj napisalem w notatce 41, ze szkielet `g1_l67` (mpnn11) "wiaze
przypadkowa latke po drugiej stronie bialka, zero pokrycia z epitopem".
**To bylo prawda o jego pozie z MPNN, a nie o nim.** W obu pozach AF2
mpnn11 siada w okolicy epitopu (7 i 5 reszt epitopu, oba modele dotykaja
59, 119, 311, 312).

Czyli zdanie "ten szkielet celuje w zle miejsce" trzeba wycofac. Zostaje
natomiast slabsze i nadal wazne: **jego dwie pozy roznia sie o 48 A**, przy
nizszym i_pTM niz mpnn2 - czyli AF2 jest mniej zgodny co do tego, jak on
siada. Przy zblizonych zestawach kontaktow a ogromnym RMSD najprostsze
wyjasnienie to **ta sama latka, inna orientacja bindera**.

## Co z tego wynika na przyszlosc

1. **Fizyke liczy sie na pozie z najwyzszym i_pTM, nie na pozie z MPNN.**
   To jest jednoliniowa zmiana w `punktuj_czolowke_multimer.py` (brac PDB
   z walidacji, nie z `robocze/`) i uniewaznia tabele w notatce 41.
   Przeliczone: notatka 46.
2. **Zgodnosc pozy miedzy modelami to darmowa miara jakosci projektu.**
   Nie wymaga krystalu: wystarczy policzyc RMSD miedzy modelami. Projekt,
   ktorego dwa modele stawiaja o 30-48 A od siebie, jest slabo okreslony,
   niezaleznie od tego, jaki ma najlepszy i_pTM. Dla LCB1 mielismy to samo
   (0,846 vs 0,177) - wiec sama rozbieznosc nie dyskwalifikuje; ale
   **zgodnosc** (jak u BINDI: 0,90-0,91 na pieciu modelach) jest mocnym
   sygnalem.
3. Przy zamawianiu do pomiaru warto policzyc RMSD miedzy modelami dla
   calej piatki i wybierac takze po tym, nie tylko po i_pTM.

Patrz tez: 44 (i_pTM sledzi poze), 41 (ze sprostowaniem i tym
sprostowaniem sprostowania), 43 (BINDI zgodny na pieciu modelach).
