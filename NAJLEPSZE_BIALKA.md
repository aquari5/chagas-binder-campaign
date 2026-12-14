> # !!! STAN AKTUALNY: 6 XII 2026. CZYTAJ TO, NIE TABELE PONIZEJ !!!
>
> **DRUGA POPRAWKA (notatka 57).** Pozytywna kontrola na PD-L1 przeszla:
> ten sam kod, ten sam sprzet i filtry DOMYSLNE daja 8 przyjetych
> projektow i mediane i_pTM trajektorii 0,79, podczas gdy nasz cel dawal
> 0 przyjetych i mediane 0,18. Rurociag jest wiec sprawny — wezszym
> gardlem jest WYBOR MIEJSCA na trans-sialidazie, nie narzedzie.
> To nie zmienia poprawki ponizej: i_pTM nadal nie przewiduje wiazania.
>
> **NAJWAZNIEJSZA POPRAWKA (notatki 55-56).** Caly ranking ponizej, wraz
> z przerzucaniem faworyta miedzy mpnn2 i mpnn8, opiera sie na miarach,
> ktore na ZMIERZONYCH danych nie przewiduja wiazania. Sprawdzone na 120
> projektach PD-L1 z Proteinbase: i_pTM (kanoniczny filtr BindCrafta)
> AUC 0,593, zgodnosc pozy 0,562, helikalnosc 0,533 — **zadna z 10 miar
> nie przechodzi poprawki Bonferroniego**. Prog i_pTM >= 0,5 przepuszcza
> 89 % zmierzonych projektow, a z 13 odrzuconych 4 to prawdziwe bindery.
>
> Czyli: **kolejnosc w tej tabeli nie jest rankingiem szansy na wiazanie.**
> Jest rankingiem podobienstwa do projektow, ktore ludzie wysylaja do
> pomiaru. mpnn8 zostaje wyborem, ale wylacznie z tego powodu.
>
> Osobno: wszystkie 7 szkieletow ma i_pTM trajektorii 0,15-0,29, a
> walidacja AF2 nie przekracza 0,5 w 273 z 279 predykcji. Nie dowodzi to,
> ze sie nie zwiaza (patrz wyzej), ale stawia cala pule poza rozkladem
> zmierzonych projektow na TRZECIEJ niezaleznej miarze.

>
> Tresc ponizej (od naglowka) opisuje **stan z 25 XI** i jest w dwoch
> miejscach **nieaktualna**. Co sie zmienilo:
>
> **1. Faworytem jest `mpnn8`, nie `mpnn2`.** Kryterium: zgodnosc pozy
> miedzy dwoma modelami AF2 (deterministyczna, w przeciwienstwie do dG).
> mpnn8 ma **1,6 A**, mpnn2 ma 30,1 A. Notatka 47.
>
> **POPRAWKA 1 XII 2026 (notatka 52).** Wniosek zostaje, ale POWOD byl
> zly. Zgodnosc pozy sprawdzilem na 120 zmierzonych w laboratorium
> projektach PD-L1: **AUC 0,562, p = 0,122 — nie przewiduje wiazania.**
> Nie wolno jej nazywac miara jakosci bindera. Jest miara jakosci
> MODELU: wykrywa, ze projekt jest zepsuty, nie ze nie wiaze.
>
> mpnn8 zostaje faworytem z innego, mocniejszego powodu. W rozkladzie
> 120 zmierzonych projektow mediana RMSD miedzy modelami to **0,54 A**,
> a powyzej 20 A siedzi tylko **5,8%** bialek. Nasza osemka ma mediane
> **27,3 A** i 75% powyzej 20 A. mpnn8 (1,6 A) i mpnn9 (4,8 A) to
> **jedyne dwa nasze projekty mieszczace sie w normalnym zakresie**;
> pozostale szesc jest poza 95. centylem, cztery poza calym rozkladem.
> Czyli: mpnn8 nie jest "najlepszy", jest **jedynym nie-zepsutym**.
>
> **POPRAWKA 2 XII 2026 (notatka 54).** Trzecie, niezalezne potwierdzenie
> tego samego wyboru. Helikalnosc zaprojektowanego szkieletu wzglednie
> helikalnosci pozy AF2 (Delta): mpnn11 i mpnn17 maja **0,000**,
> mpnn8 **+0,017**, mpnn18 **+0,018** — ich sekwencja odtwarza wlasny
> szkielet. mpnn2 ma **-0,276**, mpnn7 **-0,483** — ich sekwencja go nie
> odtwarza, mimo ze szkielet (0,828) jest ten sam i jest w normie.
>
> Czyli defekt mpnn2 nie jest w architekturze bialka, a w sekwencji.
> Zastrzezenie jak wyzej: Delta jest miara samozgodnosci, filtrem
> ODRZUCAJACYM, nie rankingowym — nie da sie jej przetestowac na
> Proteinbase, bo tam nie ma zaprojektowanych szkieletow.
>
> **2. Fizyka byla liczona na pozie z MPNN, a nie z walidacji AF2.**
> Na wlasciwej pozie, po 4 powtorzeniach relaksacji:
>
> | | dG | dSASA | SC |
> |---|---|---|---|
> | **mpnn8 (nasz najlepszy)** | **-41,07 +- 3,33** | 1839,6 +- 85,4 | 0,56-0,61 |
> | **13G9** (przeciwcialo, KD 0,72 nM) | **-38,34 +- 1,44** | 1809,0 +- 56,8 | 0,49-0,56 |
> | **LCB1** (de novo, dziala) | -69,84 +- 3,07 | 1919,8 +- 29,3 | 0,69-0,72 |
>
> Welch t dla mpnn8 vs 13G9: **-1,51, roznica nieistotna**. Czyli energia
> i powierzchnia naszego interfejsu sa **nieodroznialne od prawdziwego
> przeciwciala neutralizujacego**. LCB1 zostaje o ~29 kcal przed nami.
>
> **Zastrzezenie, ktore trzeba czytac razem z tym:** nasza struktura jest
> **przewidziana**, a 13G9 i LCB1 to **krysztaly**. Model moze dac
> interfejs wyidealizowany, i to jest najprawdopodobniejsze wyjasnienie
> tak dobrego wyniku. Rozstrzygnie tylko pomiar.
>
> **3. Pojedyncze wartosci dG niosa +-3 kcal** (notatka 48), wiec roznic
> mniejszych niz ~7 kcal z jednego przebiegu nie wolno uznawac za
> prawdziwe. Dotyczy wszystkich liczb w tabelach ponizej.
>
> Aktualna piatka do zamowienia:
> `05_zgloszenie/do_pomiaru_gdyby_byla_okazja.fasta`.
> Pelny rozbior: **notatki 47, 48, 49**.

# Najlepsze bialka, jakie mamy: co to jest, gdzie siada, jak dziala

Stan na **25 XI 2026**. Wszystko ponizej to **przewidywania**, nie pomiary.
Zaden z tych projektow nie byl w laboratorium. Liczby pochodza z AF2
multimer (pusta MSA, 3 recykle, 2 modele) i z Rosetty po FastRelax,
ta sama funkcja `score_interface`, ktora mierzyla 13G9 i LCB1.

Cel: **trans-sialidaza T. cruzi**, 1MS4 lancuch A, reszty 30-380.
**Numeracja ponizej jest numeracja 1MS4** (w plikach PDB cel jest
przenumerowany na 1-351, przesuniecie 29).

---

## 1. Projekt nr 1: `ts_chagas_g0_l62_s655780_mpnn2`

### Sekwencja (62 reszty)

```
MKEKVEELLWEVQYMEMEIERLKKYADAGDEDAVPKLEKLEKEYEEEAPKKLEEVKKLLEEK
```

Mala wiazka helikalna de novo, bez cystein. Struktura:
`~/bialka-env/chagas/mpnn_szostka/zrel_multimer/ts_chagas_g0_l62_s655780_mpnn2_rel.pdb`
(lancuch A = cel, lancuch B = binder).

### Gdzie siada - i to jest najlepsza wiadomosc w calym projekcie

Kontakty w promieniu 4,5 A, policzone na zrelaksowanej strukturze.
Dotyka **10 reszt celu**:

```
117, 119, 122, 201, 248, 279, 282, 309, 311, 312
```

**7 z tych 10 lezy w epitopie przeciwciala 13G9** (117, 119, 122, 201,
248, 311, 312). A wsrod nich **Tyr119** - ta sama reszta, ktorej
unieruchomienie jest **mechanizmem dzialania 13G9**. Petla Tyr119 jest tak
ruchoma, ze nie widac jej w szesciu strukturach krystalicznych;
13G9 (KD 0,72 nM, neutralizujace) dziala nie przez zatkanie kieszeni
katalitycznej, a przez przyszpilenie tej petli.

**Nie podpowiadalismy mu tego.** Hotspoty w nastawach to bylo 117/118/127.
Binder sam znalazl 119, 122, 201, 248, 311, 312. Zero kontaktow
z miejscem aktywnym i zero z twarza ciecia.

### Jak dziala - twarz wiazaca

Reszty bindera na interfejsie: **Glu7, Trp10, Gln13, Tyr14, Met17, Glu18,
Lys24, Tyr25, Asp30, Asp32.**

Czyli rdzen to **trzy pierscienie aromatyczne i metionina** (Trp10, Tyr14,
Tyr25, Met17) wbite w plaska latke celu, obstawione **obwodka polarna**
(Glu7, Gln13, Glu18, Lys24, Asp30, Asp32). Hydrofobowosc powierzchni 0,28 -
dokladnie tyle, ile ma 13G9 i LCB1, czyli nie jest to tluszczowa lata,
ktora skleja sie z czymkolwiek.

### Liczby

| miara | model 1 | model 0 | prog BindCraftu |
|---|---|---|---|
| pLDDT | **0,868** | 0,651 | >= 0,80 |
| pTM | **0,921** | 0,820 | >= 0,55 |
| i_pTM | **0,774** | 0,132 | >= 0,50 |
| i_pAE | **0,257** | 0,825 | <= 0,35 |

| Rosetta | wartosc | prog | 13G9 | LCB1 |
|---|---|---|---|---|
| dG | -15,11 | <= 0 | -40,48 | -67,26 |
| dSASA (A^2) | 770,6 | >= 1 | 1750,2 | 1879,4 |
| dG/dSASA | -1,96 | - | -2,31 | -3,58 |
| dopasowanie ksztaltu SC | **0,73** | >= 0,55 | 0,56 | 0,72 |
| reszty interfejsu | 10 | >= 7 | - | 20 |
| wiazania wodorowe | **2** | **>= 3** | 10 | 9 |
| niezaspokojone wiaz. | 1 | <= 4 | - | 6 |
| hydrofobowosc | 0,28 | <= 0,35 | 0,28 | 0,28 |

### Werdykt, uczciwie

**Na modelu 1 zdaje wszystkie cztery progi AF2.** Odpada na dwoch rzeczach:
na **modelu 0** (gdzie pLDDT, i_pTM i i_pAE leca) i na **liczbie wiazan
wodorowych** (2 przy wymaganych 3).

I tu rzecz, ktora trzeba zapisac, bo jest uderzajaca: **dokladnie taki sam
profil ma LCB1**, prawdziwy binder de novo o zmierzonym powinowactwie -
**0,846 na jednym modelu i 0,177 na drugim**. Nasz: 0,774 i 0,132.
Zasada "oba modele musza zdac" odrzuca oba.

**Czego to NIE dowodzi:** ze nasz projekt wiaze. Podobienstwo profilu
do LCB1 znaczy tylko, ze **ta regula odrzuca tez prawdziwe bindery** -
nie, ze wszystko, co ona odrzuca, wiaze. To jest argument o filtrze,
nie o naszym bialku.

**Czego brakuje fizycznie:** powierzchni. 770 A^2 to **44% tego, co ma
13G9**. Energia -15,1 to **38%**. Dopasowanie ksztaltu mamy lepsze od
przeciwciala, ale na dwa razy mniejszej latce.

---

## 2. Rodzina: ten sam szkielet, cztery sekwencje, to samo miejsce

| projekt | i_pTM | dG | dSASA | SC | reszty celu | w epitopie |
|---|---|---|---|---|---|---|
| mpnn2 | **0,774** | -15,11 | 770,6 | 0,73 | 10 | **7** |
| mpnn8 | 0,745 | -14,16 | 713,0 | 0,66 | 7 | 5 |
| mpnn9 | 0,689 | -16,10 | 701,8 | 0,71 | 9 | 6 |
| mpnn7 | 0,648 | -16,10 | 702,2 | 0,75 | 8 | 6 |

Sekwencje:

```
mpnn2  MKEKVEELLWEVQYMEMEIERLKKYADAGDEDAVPKLEKLEKEYEEEAPKKLEEVKKLLEEK
mpnn8  DEEKVEELEWEVQYAEMEIARLQAYADAGDADAVPKLEELKARYEEEGPKLRAEVEAIRKAK
mpnn9  KEKEVEELKWEVQYKKMEIEKLKSYADAGDADAVPKLEKLQAEYEKEGPKLLEKVKKIEEEE
mpnn7  DKEKVEELLWEVQYMEMEIEKLKKYADAGDEDAKPKLEELEKRYKEEGPKKLAEVEEILKNK
```

Wszystkie cztery maja **ten sam motyw `YADAGD` (reszty 25-30) i `PKL`
(35-37)**, i ten sam Trp10 oraz Tyr14. ProteinMPNN, puszczony dwadziescia
razy niezaleznie, zbiegl do tej samej twarzy wiazacej - bo **szkielet mu ja
narzucil**. Powierzchnia kontaktu w tej czworce: 701,8 / 702,2 / 713,0 /
770,6 A^2, czyli **rozrzut 4%**.

To jest ta sama obserwacja, co w NAUCZKI punkt E2, tylko widziana od
strony sekwencji: szkielet decyduje, sekwencja dopowiada szczegoly.

---

## 3. Projekt z drugiego szkieletu: lepsza fizyka, **zle miejsce**

`ts_chagas_g1_l67_s874507_mpnn11`, 67 reszt:

```
MEKLKEAKAKLEEVEKKYKEYKELMYENPPRHNWEKWEEYKKKYEEYKKLYEEIKKEYKKIEEEAAK
```

| miara | wartosc | ocena |
|---|---|---|
| i_pTM model 0 / model 1 | 0,559 / 0,455 | **rowniejszy miedzy modelami** niz mpnn2 |
| dG | **-24,48** | o 62% lepsze niz mpnn2 |
| dSASA | **1027,3** | o 33% wieksze |
| wiazania wodorowe | **4** | zdaje prog (mpnn2 nie) |
| hydrofobowosc | 0,17 | z duzym zapasem |
| reszty celu | 48, 49, 107, 108, 109, 237, 238, 273, 301, 302 | **zero w epitopie** |

**Lepszy pod kazdym wzgledem fizycznym - i bezuzyteczny**, bo siada na
przypadkowej latce po drugiej stronie bialka. Zero pokrycia z epitopem
13G9, zero z miejscem aktywnym, dwie reszty na twarzy ciecia (czyli na
powierzchni, ktora w calym bialku jest sztucznym przekrojem).

**To jest najwazniejsza lekcja z tej trojki plikow:** gdyby patrzec tylko
na dG i dSASA, wybralbym ten projekt. Jest lepszy w kazdej liczbie opisujacej
**jakosc** wiazania i nie wiaze tam, gdzie trzeba. Wielkosci interfejsu
nie wolno czytac bez sprawdzenia, **gdzie** on jest.

---

## 4. Pozostale trafienia

| projekt | i_pTM | dG | dSASA | reszty celu | w epitopie |
|---|---|---|---|---|---|
| g0_l61_s350389_mpnn18 | 0,450 | -11,80 | 660,5 | 119, 248, 249, 281, 283, 311, 312 | **4** |
| g1_l67_s874507_mpnn17 | 0,439 | -21,45 | 946,8 | 48-50, 107, 109, 237, 238, 273, 301, 302 | 0 |
| g1_l67_s874507_mpnn6 | 0,431 | -21,99 | 982,4 | jak wyzej | 0 |

`g0_l61_s350389_mpnn18` jest ciekawy mimo nizszego wyniku: **trafia
w epitop, w tym w Tyr119 i w pare 311/312**, przy zupelnie innym szkielecie
niz rodzina `g0_l62`. Czyli dwa niezalezne szkielety znalazly to samo
miejsce. To slabsza, ale niezalezna wskazowka, ze epitop 13G9 **da sie**
trafic maly wiazka helikalna.

---

## 5. Co zrobic z tym dalej, gdyby kiedys byly pieniadze albo okazja

1. **Zamowic do pomiaru nalezy mpnn2, mpnn8, mpnn9, mpnn7 i mpnn18** -
   piec projektow, dwa niezalezne szkielety, wszystkie na epitopie 13G9.
   Nie mpnn11 i rodzine, mimo lepszej fizyki.
2. **Czego szukac:** wiazania z TS **i** zahamowania przenoszenia kwasu
   sialowego. 13G9 pokazuje, ze blokada z tego miejsca dziala, ale nasza
   latka jest mniejsza - moze wiazac bez hamowania.
3. **Czego brakuje i jak to naprawic:** powierzchni. Kierunek to **dluzszy
   binder na szkielecie rodziny `g0_l62`** (nie na `g1_l67` - zle miejsce),
   albo dodanie drugiego elementu kontaktowego do istniejacej wiazki.
   To pierwsza rzecz, ktora bym policzyl, gdyby projekt kiedys wrocil.
4. **Koszt pomiaru:** minimum 20 bialek x 199 USD = 3 980 USD w Adaptyv
   (3 184 USD ze znizka za publiczne udostepnienie), 3-4 tygodnie.
   Dostaje sie krzywe kinetyki BLI/SPR, klasyfikacje wiaze/nie wiaze
   i wydajnosc ekspresji.

---

## 6. Skala odniesienia, zeby nie oszukiwac sie w przyszlosci

Zmierzone **nasza wlasna funkcja**, na tych samych nastawach:

| bialko | dG | dSASA | SC | reszty | co to jest |
|---|---|---|---|---|---|
| **LCB1** (7JZU) | -67,26 | 1879,4 | 0,72 | 20 | de novo, dziala, nanomolowy |
| **13G9** (1MS4) | -40,48 | 1750,2 | 0,56 | - | przeciwcialo, KD 0,72 nM |
| nasz najlepszy | -15,11 | 770,6 | 0,73 | 10 | przewidywanie |

LCB1 w AF2: **i_pTM 0,846 (model 0) / 0,177 (model 1)** w trybie multimer,
oraz **0,102 / 0,073** w trybie AF2-ptm. Ta druga para to powod, dla ktorego
caly nasz wczesniejszy wyrok "zero trafien na 140" byl niewazny
(NAUCZKI, A2).
