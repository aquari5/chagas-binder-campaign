# 56. i_pTM — miara, na której stoi całe pole — też nie przewiduje wiązania

Data: 5 XII 2026. Koszt obliczeniowy: **zero**. Wszystkie liczby były
w `zgodnosc_pozy_pd-l1/wynik.json` od 1 XII; po prostu policzyłem z nich
coś innego niż RMSD.

## Dlaczego to w ogóle sprawdziłem

Dziś rano odkryłem, że wszystkie 7 szkieletów Chagas ma i_pTM trajektorii
**0,15–0,29**, a walidacja AF2 nie przekracza progu 0,5 w 273 z 279
predykcji. Byłem dwa kroki od napisania wyroku: „nasza pula jest bezwartościowa,
bo nie przechodzi progu i_pTM ≥ 0,5, czyli własnego filtra BindCrafta".

Zanim to napisałem, zadałem pytanie, które nauczka G5 każe zadawać:
**a czy ten próg w ogóle coś znaczy?** Mam 120 zmierzonych w laboratorium
projektów PD-L1 i mam dla nich i_pTM z dwóch modeli AF2. Można sprawdzić.

## Wynik

120 projektów PD-L1 ze Proteinbase (60 wiąże, 60 nie wiąże), AF2-multimer
z pustym MSA, dwa modele. Dziesięć miar, próg Bonferroniego **p < 0,005**:

| miara | AUC | p | istotna? |
|---|---|---|---|
| pTM max | 0,625 | 0,019 | nominalnie |
| liczba kontaktów | 0,613 | 0,032 | nominalnie |
| pAE min | 0,604 | 0,051 | nie |
| długość bindera | 0,600 | 0,058 | nie |
| **i_pTM max** | **0,593** | **0,079** | **nie** |
| pLDDT max | 0,569 | 0,195 | nie |
| zgodność pozy | 0,562 | 0,244 | nie |
| i_pTM średnie | 0,549 | 0,357 | nie |
| i_pTM min | 0,539 | 0,466 | nie |
| pokrycie styku | 0,505 | 0,924 | nie |

**Żadna z dziesięciu nie przechodzi poprawki na wielokrotne testowanie.**
Najlepsza, pTM max, to pewność samego monomeru, nie styku — i siedzi na
p = 0,019, czyli powyżej progu 0,005 dla dziesięciu testów.

Wszystkie 120 projektów to jedna rodzina metod (synthidbio), więc warstwa 1
i warstwa 2 z notatki 52 pokrywają się tutaj — paradoksu Simpsona nie ma
gdzie szukać. Bez 4 rodziców AlphaProteo (zadeklarowane w notatce 51)
liczby zmieniają się o 0,01.

## A teraz rzecz najważniejsza praktycznie

Próg filtra BindCrafta, i_pTM ≥ 0,5, zastosowany do zmierzonych danych:

| | ile | z nich wiąże |
|---|---|---|
| **zdaje** próg | 107 z 120 (89 %) | 56 (52 %) |
| **pada** na progu | 13 z 120 (11 %) | **4 (31 %)** |

Fisher p = 0,24, iloraz szans 2,47.

**Filtr przepuszcza 89 % wszystkiego i nie rozdziela wiążących od
niewiążących.** Co więcej, z 13 odrzuconych projektów **4 to prawdziwe,
zmierzone bindery.** Filtr, na którym opiera się cała ta dziedzina, na
zmierzonych danych kosztuje więcej fałszywych odrzuceń niż daje korzyści.

To spójne z pozytywną kontrolą z notatki 55: LCB1, binder RBD o sub-nM KD,
dostaje w naszym potoku 0,85 i 0,18 i **nie zdaje** zestawu filtrów.

## Co to robi z wyrokiem na naszą pulę Chagas

**Odwołuje wyrok, który miałem napisać.** i_pTM 0,14 na naszych projektach
NIE jest dowodem, że się nie zwiążą — bo ta miara nie ma mocy przewidywania.

Zostaje natomiast to samo, co pokazały zgodność pozy i helikalność:
zmierzone projekty PD-L1 mają medianę i_pTM max **0,87**, nasze **0,14**.
Jesteśmy poza rozkładem. Znowu. Trzecia niezależna miara, ten sam wyrok.

**Wzór jest teraz jednoznaczny i obejmuje wszystko, co policzyliśmy:**

| miara | AUC na zmierzonych | nasze projekty |
|---|---|---|
| zgodność pozy (notatka 52) | 0,562 | poza rozkładem |
| helikalność (notatka 53) | 0,533 | poza rozkładem |
| i_pTM (ta notatka) | 0,593 | poza rozkładem |
| 11 miar Proteinbase (notatka 50) | ≤ 0,65 | — |

**Każda miara obliczeniowa, jaką mamy — włącznie z kanonicznymi — mówi
wyłącznie, czy projekt wygląda jak to, co ludzie wysyłają do pomiaru.
Żadna nie mówi, czy się zwiąże.** I każda zgodnie orzeka, że nasza pula
Chagas nie wygląda.

## Przypis do notatki 53

Długość bindera wychodzi tu znowu nominalnie (AUC 0,600–0,614,
p = 0,033–0,058) — ta sama miara, którą 2 XII poprawiłem, bo nie
zreplikowała się na 13 celach (Wilcoxon p = 0,339). To ładne potwierdzenie,
że tamta poprawka była słuszna: w tej jednej próbce efekt wraca, i gdybym
nie sprawdził go wcześniej na innych celach, teraz zapisałbym go po raz
drugi jako wynik. Zostaje podejrzeniem.
