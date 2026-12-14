# 51. Rejestracja testu zgodnosci pozy — zapisane PRZED wynikiem

Data: 2026-11-30, przed uruchomieniem przewidywan.

Powod tego pliku: nauczka z notatki 44. Teza o filtrze BindCraftu upadla,
bo dolozylem do niej czwarty pomiar tego samego typu, zamiast poszukac
pomiaru, ktory moze ja zabic. Tutaj progi i kontrole sa zapisane, zanim
zobaczylem jakikolwiek wynik, zeby nie bylo mozliwosci dopasowania ich
po fakcie.

## Teza

Zgodnosc pozy — RMSD bindera miedzy dwoma modelami AF2 po nalozeniu na
cel — oddziela zmierzone bindery od niebinderow W OBREBIE JEDNEGO CELU
lepiej niz i_pTM.

Podstawa: notatka 44 (i_pTM sledzi poze, nie pewnosc) i 46 (nasze
projekty maja dwie rozne poze; rozbieznosc 1,6-48 A). Jesli niski i_pTM
znaczy "modele nie zgadzaja sie, GDZIE", to bezposredni pomiar tej
niezgody powinien byc lepszym sygnalem niz liczba, ktora go tylko
odzwierciedla.

## Miara pierwszorzedowa

AUC z ujemnego RMSD miedzy modelem 0 i 1, w obrebie celu pd-l1,
w rodzinie metod synthidbio.

## Poprzeczka

0,65 — najlepsza miara obliczeniowa w calym zbiorze Proteinbase
w obrebie celu (notatka 50: shape complementarity Boltz-2 0,653;
boltz2_iptm 0,632). Komparator wewnetrzny: i_pTM policzone na tej
samej probce, tymi samymi modelami.

## Probka — ustalona przed przewidywaniami

60 wiazacych + 60 niewiazacych, cel pd-l1, rodzina synthidbio
(ProteinMPNN na rodzicach AlphaProteo, badanie znakowania wodnego).
Wybor deterministyczny: sortowanie po sha256(id), pierwsze 60 z kazdej
klasy. Powod wyboru tej rodziny: jedna metoda projektowania, jeden
zestaw rodzicow, jeden cel — to usuwa druga warstwe paradoksu Simpsona
(mieszanie metod wewnatrz celu), ktorej w notatce 50 nie sprawdzilem.

## Przewidywanie

AF2 multimer, modele 0 i 1, PUSTE MSA, liczba recykli z nastaw
BindCraftu (default_4stage_multimer), cel jako szablon: 3BIK lancuch A
(domena zewnatrzkomorkowa PD-L1, 212 reszt).

## Co ZABIJE teze

1. AUC <= 0,60. Wtedy kryterium nie jest lepsze od i_pTM i trzeba to
   napisac wprost.
2. AUC dlugosci bindera samej w sobie >= AUC zgodnosci pozy. Wtedy
   mierzymy dlugosc, nie poze.
3. Korelacja |r| > 0,9 miedzy RMSD a i_pTM. Wtedy to nie nowe
   kryterium, tylko i_pTM w innych jednostkach.
4. Rozpad AUC w obrebie pojedynczej metody (trzy podrodziny synthidbio
   maja po 75-90 projektow, wiec da sie to sprawdzic).

## Czego ten test NIE pokaze

- Nie pokaze, czy kryterium dziala na innych celach. pd-l1 to jeden cel
  o jednym typie epitopu; replikacja na trem2 lub human-vegf110 to
  osobny bieg.
- Nie pokaze zaleznosci od sily wiazania. Etykieta jest dwuwartosciowa.
- Nie rozstrzyga, czy zgodnosc pozy wnosi cos PONAD i_pTM; na to
  trzeba regresji z dwoma czynnikami, a przy n=120 bedzie slaba.
- Blad AUC przy 60 na klase to okolo 0,06. Rozroznienie 0,65 od 0,72
  bedzie poza zasiegiem tej probki.

---

## Dopisek: poprzeczka na TEJ SAMEJ probce

Dopisane 2026-11-30, w trakcie biegu, PRZED poznaniem wyniku testu
(policzone z gotowych kolumn Proteinbase, nie z moich przewidywan).

Poprzeczka 0,65 z notatki 50 to srednia wazona z osmiu celow. Wlasciwy
komparator to AUC istniejacych miar na tych samych 120 projektach:

| miara | n | AUC | blad |
|---|---|---|---|
| boltz2_min_ipsae | 117 | **0,642** | 0,063 |
| boltz2_ipsae | 117 | 0,635 | 0,064 |
| shape complementarity Boltz-2 | 117 | 0,631 | 0,064 |
| **masa czasteczkowa** | 120 | **0,612** | 0,063 |
| proteinmpnn_seq_recovery | 120 | 0,601 | 0,063 |
| **dlugosc bindera** | 120 | **0,600** | 0,063 |
| esmfold2_ptm | 120 | 0,600 | 0,063 |
| proteinmpnn_score (odwrocony) | 120 | 0,604 | 0,063 |
| **boltz2_iptm** | 117 | **0,587** | 0,065 |
| boltz2_plddt | 117 | 0,558 | 0,066 |
| boltz2_complex_iplddt | 117 | 0,519 | 0,066 |
| **esmfold_plddt** | 120 | **0,498** | 0,065 |

Dwie rzeczy warte zapisania osobno:

1. **Masa czasteczkowa (0,612) bije i_pTM (0,587).** Na tej probce
   przewidywanie wiazania z samej masy bialka jest lepsze niz z miary
   styku najnowszego modelu. Dlugosc sekwencji daje 0,600.
2. **esmfold_plddt daje 0,498**, czyli dokladnie rzut moneta. W notatce
   50 ta sama kolumna dawala 0,720 na calym zbiorze. To ten sam paradoks
   Simpsona, tylko policzony na jednym celu i jednej rodzinie metod.

To **zaostrza** warunek nr 2 z rejestracji: kryterium zgodnosci pozy
musi pobic nie tylko 0,642, ale takze 0,612 masy czasteczkowej. Jesli
wyjdzie miedzy 0,60 a 0,64, to znaczy "tyle samo, ile daje waga bialka"
i trzeba tak to nazwac.

---

## Dopisek 2: trzecia warstwa zmylki — sprawdzona, PRZED wynikiem

Dopisane 2026-12-01, bieg w toku, wynik testu nieznany.

Notatka 50 zlapala paradoks Simpsona na poziomie celu. Dopisek 1 pokazal
go na poziomie rodziny metod (esmfold_plddt 0,720 -> 0,498). Pytanie
trzeciego poziomu: czy trzy podrodziny synthidbio roznia sie odsetkiem
binderow? Jesli tak, podrodzina byla by kolejna zmylka.

| podrodzina | n | wiaze | odsetek |
|---|---|---|---|
| proteinmpnn-distortionary | 90 | 61 | 0,678 |
| proteinmpnn-no-watermark | 75 | 52 | 0,693 |
| proteinmpnn-non-distortionary | 90 | 62 | 0,689 |
| **alphaproteo-parent** | **15** | **15** | **1,000** |

Trzy podrodziny ProteinMPNN sa nieodroznialne (0,678-0,693). Tej zmylki
NIE MA i proba jest pod tym wzgledem czysta.

Ale czwarta pozycja jest zmylka i trzeba ja usunac z analizy:
**alphaproteo-parent to 15 rodzicow, z ktorych wiaze 15/15.** To nie
przeprojektowania, to oryginalne, juz zwalidowane bindery AlphaProteo.
W mojej probce wpadly 4 z nich — wszystkie do klasy wiazacej, zero do
niewiazacej. Jesli AF2 zgadza sie co do nich lepiej (a prawdopodobnie
tak, bo to bialka, ktore naprawde dzialaja), to podniosa AUC bez zadnego
zwiazku z moim kryterium.

**Zobowiazanie: wynik bedzie podany w dwoch wersjach** — na calej probce
120 i po usunieciu 4 rodzicow (56 wiazacych + 60 niewiazacych). Jesli te
dwie liczby beda sie roznic o wiecej niz 0,02, wiazaca jest wersja BEZ
rodzicow, bo tylko ona porownuje przeprojektowania z przeprojektowaniami.
