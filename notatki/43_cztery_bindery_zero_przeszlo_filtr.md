> # !!! WNIOSEK TEJ NOTATKI ZOSTAL WYCOFANY 25 XI 2026 !!!
>
> Liczby ponizej sa poprawne i powtarzalne. **Wyciagniety z nich wniosek
> byl zly.** Pomiar RMSD (notatka 44) pokazal, ze niski i_pTM nie znaczy
> "filtr nie widzi styku" - znaczy, ze **AF2 postawil binder w zupelnie
> innym miejscu** (LCB1 w trybie ptm: 41,7 A od krystalu). i_pTM uczciwie
> sledzi poprawnosc pozy: 0,846 -> 0,83 A, 0,102 -> 41,7 A.
>
> Czyli **filtr BindCraftu dziala prawidlowo** - odrzuca zle przewidziane
> kompleksy, a nie prawdziwe bindery. Zgloszenie na GitHuba odpada.
> Czytaj **notatke 44**, zanim uzyjesz czegokolwiek stad.

# Cztery prawdziwe bindery de novo, zero przeszlo filtr BindCraftu

Data: **25 XI 2026**. Skrypt: `~/bialka-env/chagas/kontrola_bindcraft_czworka.py`,
wynik: `~/bialka-env/chagas/kontrola_bindcraft_czworka/wynik.json`,
log: `kontrola_czworka.log`. Wolane **ich** funkcje
(`predict_binder_complex`) z **ich** plikami
`default_4stage_multimer.json` i `default_filters.json`.

Notatka 42 zrobila to dla jednego bindera. Tu cztery, zeby to nie byla
anegdota.

## Przypadki

| binder | reszt | cel | reszt celu | zrodlo |
|---|---|---|---|---|
| LCB1 | 55 | RBD SARS-CoV-2 | 193 | 7JZU, Cao i in., *Science* 2020 |
| LCB3 | 64 | RBD SARS-CoV-2 | 194 | 7JZM, Cao i in., *Science* 2020 |
| BINDI | 117 | BHRF1 (EBV) | 156 | 4OYD, Procko i in., *Cell* 2014 |
| HB36.3 | 82 | hemaglutynina H1 1918 | 493 (HA1+HA2) | 3R2X, Fleishman i in., *Science* 2011 |

Trzy rozne cele, trzy rozne prace, 2011-2020. Wszystkie lancuchy
sprawdzone: **zero luk w numeracji, zero nierozpoznanych reszt**.
HB36.3 powstal w 2011, **przed AlphaFoldem** - nie mogl byc, nawet
posrednio, optymalizowany pod ten model.

## Ramie A - ICH DOMYSLNA SCIEZKA (AF2-ptm, modele [0,1])

| binder | pLDDT | pTM | i_pTM | i_pAE | zdal? | na czym odpadl |
|---|---|---|---|---|---|---|
| LCB1 | **0,88** | 0,74 | **0,10** | 0,88 | NIE | i_pTM, i_pAE |
| LCB3 | **0,90** | 0,72 | **0,13** | 0,85 | NIE | i_pTM, i_pAE |
| BINDI | 0,68 | 0,59 | **0,13** | 0,85 | NIE | pLDDT, i_pTM, i_pAE |
| HB36.3 | 0,44 | 0,73 | **0,20** | 0,89 | NIE | pLDDT, i_pTM, i_pAE |

Progi: pLDDT >= 0,80; pTM >= 0,55; i_pTM >= 0,50; i_pAE <= 0,35.
Zaden nie przeszedl. **0 na 4.**

W kazdym przypadku kod przerwal po modelu 1 (`break`) i **usunal
strukture z dysku** - model 2 nigdy nie zostal policzony.

## Ramie B - KONTROLA (AF2-multimer, modele [0..4])

| binder | i_pTM po modelach | zdal? |
|---|---|---|
| LCB1 | **0,85** / 0,18 | NIE - odpadl na modelu 2 |
| LCB3 | 0,23 | NIE - odpadl na modelu 1 |
| **BINDI** | **0,90 / 0,91 / 0,91 / 0,91 / 0,90** | **TAK, wszystkie progi** |
| HB36.3 | 0,17 (pLDDT 0,36) | NIE |

## Trzy wnioski, w kolejnosci waznosci

### 1. Rurociag NIE jest zepsuty - i to dowodzi BINDI

BINDI przeszedl **wszystkie piec modeli multimera** z i_pTM 0,90-0,91,
pLDDT 0,87-0,91 i i_pAE 0,17-0,20, i `pass_af2_filters = True`.
Czyli przygotowanie celu, przypisanie lancuchow, szablony i cala
maszyneria **dzialaja** - kiedy AF2 widzi kompleks, filtr przepuszcza go
z duzym zapasem. **To jest wewnetrzna kontrola pozytywna i ona zdala.**

Bez niej caly ten wynik mozna by zbyc jednym zdaniem: "pewnie zle
zestawiles pliki".

### 2. W ich domyslnym trybie zaden z czterech nie przechodzi

Prog i_pTM 0,50 jest stosowany w trybie AF2-ptm, gdzie cztery kompleksy
o **zmierzonym powinowactwie i strukturze krystalicznej** dostaja
**0,10, 0,13, 0,13 i 0,20**. Rozstep miedzy najlepszym z nich (0,20)
a progiem jest 2,5-krotny.

Najczystsze sa LCB1 i LCB3: **pLDDT 0,88 i 0,90, czyli binder zwija sie
pewnie** - odpadaja wylacznie na miarach interfejsu. To nie jest przypadek
"AF2 nie umie zwinac tego bialka", tylko "AF2-ptm nie widzi tego styku".

### 3. Tryb multimer pomaga, ale nieprzewidywalnie

0,13 -> **0,91** (BINDI, calkowite uratowanie), 0,10 -> **0,85** (LCB1,
jeden model), 0,13 -> 0,23 (LCB3, nic), 0,20 -> 0,17 (HB36.3, nic).
Czyli nie da sie powiedziec "wystarczy walidowac multimerem".

## Osobny watek: zasada "oba modele musza zdac"

LCB1 w trybie multimer: **0,85 na modelu 1 i 0,18 na modelu 2** - ta sama
struktura, ten sam tryb, dwa modele tej samej rodziny, rozstep 4,7x.
Nasz najlepszy projekt chagasowy ma identyczny profil (0,774 / 0,132).
BINDI natomiast jest **stabilny miedzy modelami** (0,90-0,91, rozstep 0,01)
i wlasnie on przechodzi.

Czyli zasada "oba modele" nie jest kaprysem - wyglada na to, ze **wylapuje
rzeczywista pewnosc rozpoznania**. Ale skutek jest taki, ze LCB1 zostaje
odrzucony mimo 0,85 na jednym modelu.

## Czego to NIE dowodzi

Kontrargument, ktory trzeba postawic samemu i ktory **zostaje w mocy**:

> Projekty BindCraftu powstaja przez backprop **przez AF2-multimer**, czyli
> sa z definicji "AF2-kształtne". Walidacja modelem AF2-ptm ma wylapac
> przeuczenie. Zadne z tych czterech bialek nie bylo projektowane AF2 -
> to Rosetta, 2011, 2014 i 2020 - wiec nie maja powodu dobrze wypadac
> w tych modelach.

Czyli **nie wolno powiedziec "filtr odrzuca dobre projekty BindCraftu"**.
Wolno powiedziec, i to jest mocne:

**Prog i_pTM 0,50 w trybie AF2-ptm nie jest testem wiazania. Jest testem
"czy ten kompleks ma kształt, ktory AF2-ptm rozpoznaje". Cztery bindery
o zmierzonym powinowactwie, z trzech niezaleznych prac i trzech roznych
celow, dostaja tam 0,10-0,20 - mimo ze trzy z nich zwijaja sie pewnie,
a jeden z nich (BINDI) w trybie multimer dostaje 0,91.**

Praktyczny skutek dla uzytkownika: instrukcja BindCraftu mowi
*"generate at least a 100 final designs passing all filters"*. Taki zestaw
jest wyselekcjonowany pod **widzialnosc dla AF2-ptm**, a nie pod wiazanie -
i nie zawiera klasy binderow, do ktorej naleza LCB1, LCB3 i HB36.3.

## Zastrzezenia, ktore musza byc w zgloszeniu

1. **n = 4.** Pokazuje, ze to nie przypadek. Nie pokazuje, jaki procent
   prawdziwych binderow filtr odrzuca.
2. **Dwie rozne przyczyny odpadania zmieszane.** LCB1 i LCB3 odpadaja tylko
   na interfejsie (pLDDT wysokie). BINDI w ramieniu A i HB36.3 odpadaja
   **takze na pLDDT** - tam AF2 nie zwinal bindera, i prog pLDDT dziala
   wtedy slusznie. Tych dwoch przypadkow nie wolno liczyc jako "slepy
   filtr interfejsu".
3. **HB36.3 ma 493-resztowy cel** (HA1+HA2) i pLDDT 0,44 - moze to byc
   kwestia rozmiaru i braku MSA, nie samego filtru.
4. Liczby z naszego sprzetu (Mac, M1, pusta MSA, 3 recykle). Zgadzaja sie
   z niezaleznym pomiarem naszym wlasnym skryptem (notatka 35) dla LCB1.

Patrz tez: 42 (to samo dla jednego bindera), 35 (pierwszy pomiar),
NAUCZKI punkt F.
