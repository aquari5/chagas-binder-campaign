# Zadna miara obliczeniowa nie przekracza AUC 0,65. Na 4280 zmierzonych bialkach

Data: **30 XI 2026**. Zbior: **Proteinbase** (`adaptyvbio/proteinbase`,
licencja ODC-By, snapshot 1 XI 2026), pobrany do
`~/bialka-env/proteinbase_dane/proteins.parquet`.
Skrypty: `analiza_proteinbase.py` ... `analiza_proteinbase4.py` w `chagas/`.

**4280 bialek, 64 026 pomiarow doswiadczalnych, 141 352 metryk
obliczeniowych.** Etykieta `binding`: **2783 wiaze, 11 929 nie wiaze** -
pomiary BLI/SPR w jednym laboratorium (Adaptyv) wedlug jednego protokolu.
To pierwszy raz w tym projekcie, kiedy mamy **dane ujemne w ilosci**.

Pytanie: **ktora metryka obliczeniowa rzeczywiscie przewiduje zmierzone
wiazanie?** Miara: AUC (prawdopodobienstwo, ze losowy binder dostanie
lepsza wartosc niz losowy niebinder; 0,5 = rzut moneta).

## Najpierw pulapka, w ktora sam wpadlem

Policzone na **calym** zbiorze razem wyszlo tak:

| metryka | AUC na calosci |
|---|---|
| esmfold2_ptm | **0,768** |
| esmfold_plddt | 0,720 |
| proteinmpnn_seq_recovery | 0,690 |
| boltz2_iptm | 0,561 |

Z czego wynikalby mocny wniosek: "to, czy binder sam sie zwija, przewiduje
wiazanie lepiej niz jakakolwiek miara interfejsu". Zapisalem go sobie
i poszedlem sprawdzic zmylki - bo tak samo brzmiala teza o filtrze
BindCraftu (notatki 42-44), ktora upadla.

**Upadla i ta.** Po rozbiciu na cele:

| metryka | calosc | **wewnatrz celu** |
|---|---|---|
| esmfold2_ptm | 0,768 | **0,555** |
| esmfold_plddt | 0,720 | **0,587** |
| proteinmpnn_seq_recovery | 0,690 | **0,520** |
| boltz2_iptm | 0,561 | **0,632** (wzroslo!) |

To **paradoks Simpsona**. Zbior miesza 40 celow o roznej trudnosci
i rozne metody projektowania; cele latwe maja i wiecej binderow, i designy
o wyzszym pLDDT. Zaleznosc widoczna na calosci **nie istnieje wewnatrz
zadnego celu**. A prawdziwe pytanie brzmi zawsze: "mam **jeden** cel,
ktore projekty zamowic" - czyli liczy sie tylko AUC wewnatrz celu.

**Wniosek metodyczny dla kazdego, kto uzywa tego zbioru: AUC liczone na
calym Proteinbase zawyza. Trzeba stratyfikowac po celu.**

## Wynik wlasciwy: wszystko siedzi w pasmie 0,55-0,65

8 celow spelnia warunek >= 15 binderow i >= 15 niebinderow
(nipah 102/928, egfr 134/692, pd-l1 222/150, sars-cov-2-rbd 228/42,
vegf110 160/110, aah-i 19/114, trem2 46/64, il7r 61/35).
AUC wazone liczba par, w czterech wariantach odpornosciowych:

| metryka | wszystko | tylko wyrazone | bez 2 malych celow | oba warunki |
|---|---|---|---|---|
| **shape complementarity (Boltz2)** | **0,653** | 0,650 | **0,655** | **0,651** |
| boltz2_complex_iplddt | 0,651 | 0,631 | 0,643 | 0,624 |
| boltz2_min_ipsae | 0,644 | 0,644 | 0,625 | 0,623 |
| boltz2_ipsae | 0,643 | 0,637 | 0,628 | 0,620 |
| boltz2_plddt | 0,636 | 0,618 | 0,622 | 0,601 |
| **boltz2_iptm** | **0,632** | 0,623 | 0,605 | **0,592** |
| boltz2_complex_plddt | 0,612 | 0,591 | 0,602 | 0,580 |
| boltz2_lis | 0,589 | 0,574 | 0,583 | 0,566 |
| esmfold_plddt | 0,587 | 0,570 | 0,573 | 0,553 |
| boltz2_pdockq | 0,528 | 0,531 | 0,500 | 0,500 |

Kontrole odpornosciowe:

- **ekspresja**: bialko niewyrazone nie moze wiazac i dostaje etykiete
  "nie wiaze". Po odrzuceniu niewyrazonych liczby **nie drgaja** - czyli
  metryki nie przewidywaly glownie ekspresji.
- **male cele**: aah-i (19 binderow) i sars-cov-2-rbd (42 niebindery)
  moglyby ciagnac srednia. Bez nich - tez bez zmiany.

### To jest ten wynik

**Zadna metryka obliczeniowa w powszechnym uzyciu nie przekracza
AUC ~0,65 w rozdzielaniu binderow od niebinderow w obrebie jednego celu.
i_pTM, na ktorym opiera sie cala dziedzina - i caly filtr BindCraftu -
daje 0,59-0,63.**

AUC 0,63 znaczy: biorac losowego bindera i losowego niebindera, miara
ustawi je w prawidlowej kolejnosci w **63%** przypadkow. Przy 50% dla
rzutu moneta.

Wszystkie warianty pewnosci interfejsu (iptm, ipsae, pdockq, iplddt,
complex_plddt, lis) leza w tym samym waskim pasmie - czyli **mierza
praktycznie to samo, a to samo jest slabo informatywne**.

To wyjasnia skutecznosc zawodow wprost: EGFR 2,5%, RBX1 2,8%,
Nipah 9,3%, EGFR-2 14%. Przy filtrze o AUC 0,65 nie da sie lepiej.

### I co to mowi o naszym projekcie

Caly ranking projektow chagasowych robilismy po i_pTM - czyli po mierze
o zdolnosci rozdzielania **0,6**. To nie znaczy, ze nasze wybory byly zle;
znaczy, ze byly **prawie losowe**, i ze "najlepszy projekt" wedlug i_pTM
jest pojeciem o niewielkiej tresci.

Jednoczesnie: **prog do pobicia jest niski.** Nasze kryterium zgodnosci
pozy miedzy dwoma modelami (notatki 45, 47) ma realna szanse wejsc wyzej
niz 0,65, i da sie to sprawdzic na tych samych danych.

## Blad w samym zbiorze, wart zgloszenia

**`esmfold2_iptm` to kolumna zer.** 1489 wartosci, odchylenie 0,0000,
jedna unikalna wartosc, zakres 0,000..0,000. Dlatego dawala AUC dokladnie
0,500 w kazdym celu. To nie wynik o metryce - to zepsute pole w publicznym
zbiorze danych. Dla porownania: `boltz2_iptm` ma 2891 roznych wartosci
w zakresie 0,090-0,978, a `esmfold2_ptm` 1021 w zakresie 0,253-0,928.

To mozna zglosic Adaptyv - konkretne, sprawdzalne, kosztuje jeden e-mail.

## Zastrzezenia

1. **8 celow to malo** na wnioski o calej dziedzinie. Przedzial bootstrapowy
   po celach dla shape complementarity: 0,583-0,700; dla boltz2_iptm
   0,598-0,792 (szeroki, bo aah-i daje tam 0,950 przy n+ = 19).
2. Wewnatrz celu zostaja wymieszane **metody projektowania** - to moze
   byc kolejna warstwa tej samej pulapki. Nie sprawdzilem.
3. Etykieta jest **dwuwartosciowa** (wiaze / nie wiaze); `binding_strength`
   (Weak/Medium/Strong) nie byla tu uzyta.
4. Metryki Boltz-2, nie AF2. i_pTM to i_pTM, ale model inny niz nasz.
5. Niebindery to tez bialka, ktore nie wyrazily sie albo zle sie zwinely -
   kontrola "tylko wyrazone" to zdejmuje, i wynik sie nie zmienia.

## Co dalej

Sprawdzic **zgodnosc pozy miedzy modelami** na tych danych. Potrzebne:
struktury celow (nipah 2VSM, EGFR 1IVO, PD-L1 3BIK) i po dwie predykcje
na projekt. Zbalansowana probka 60 binderow + 60 niebinderow na dwa cele
to ~480 predykcji, czyli **1,5-2 dni Maca**. Prog do pobicia: **0,65**.

Patrz tez: 47 (zgodnosc pozy jako kryterium), 44 (i_pTM sledzi poze),
43 (BINDI zgodny na 5 modelach), 39 (ta sama nauczka o zgodnych liczbach).
