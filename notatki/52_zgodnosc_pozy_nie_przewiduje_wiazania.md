# 52. Zgodnosc pozy NIE przewiduje wiazania. Teza z notatki 51 upadla

Data: 2026-12-01. Test zarejestrowany w notatce 51, progi i kontrole
ustalone przed obliczeniami. Trzy z czterech warunkow zabicia tezy
spelnione. Teza upada.

## Co bylo mierzone

120 projektow na PD-L1 z Proteinbase (rodzina synthidbio: ProteinMPNN
na rodzicach AlphaProteo), 60 wiazacych i 60 niewiazacych wedlug pomiaru
BLI/SPR. Kazdy policzony dwoma modelami AF2 multimer, puste MSA, cel
jako szablon (3BIK lancuch A). RMSD bindera miedzy modelami po nalozeniu
na cel. 240 przewidywan, 0 bledow, okolo 6 godzin na Macu.

## Wynik

| miara | AUC (120) | AUC (bez 4 rodzicow) | blad |
|---|---|---|---|
| **zgodnosc pozy (-RMSD)** | **0,562** | **0,558** | 0,065 |
| pokrycie kontaktow | 0,505 | 0,502 | 0,067 |
| i_pTM max | 0,593 | 0,584 | 0,066 |
| i_pTM min | 0,539 | 0,525 | 0,067 |
| pLDDT srednie | 0,538 | 0,533 | 0,067 |
| liczba kontaktow | 0,610 | 0,603 | 0,065 |
| **dlugosc bindera** | **0,600** | **0,614** | 0,065 |

Mann-Whitney dla zgodnosci pozy: **p = 0,122**. Nie da sie odrzucic
rzutu moneta.
Mann-Whitney dla dlugosci bindera: **p = 0,029**. Na tej probce
**jedynym istotnym predyktorem wiazania jest to, jak dlugie jest
bialko.**

## Warunki zabicia tezy z notatki 51

1. **AUC <= 0,60 — SPELNIONY.** 0,562.
2. **AUC dlugosci >= AUC zgodnosci pozy — SPELNIONY.** 0,600 (0,614 bez
   rodzicow) przeciw 0,562 (0,558). Dlugosc bije kryterium w obu
   wersjach, i to ona jest istotna statystycznie, a kryterium nie.
3. Korelacja |r| > 0,9 z i_pTM — NIE spelniony. Pearson z i_pTM_min
   -0,744, Spearman -0,802. Czyli zgodnosc pozy JEST odrebna wielkoscia
   wzgledem i_pTM. Tylko gorsza.
4. **Rozpad w obrebie podrodziny — SPELNIONY.** distortionary 0,579,
   no-watermark 0,662, **non-distortionary 0,416**. Jedna z trzech
   podrodzin idzie w odwrotna strone. Zadnego spojnego sygnalu nie ma.

Regresja z dwoma czynnikami (i_pTM_max + log10 RMSD): wspolczynnik
logarytmu RMSD **+0,071 +- 0,204, p = 0,727**. Zgodnosc pozy nie wnosi
NIC ponad i_pTM, a nominalny znak jest odwrotny do tezy.

Usuniecie 4 rodzicow AlphaProteo zmienilo wynik o 0,004. Zmylka
istniala, ale byla nieszkodliwa.

## DLACZEGO upadla — to jest wazniejsze od samego upadku

Rozklad kryterium na zmierzonych projektach:

| RMSD miedzy modelami | udzial projektow |
|---|---|
| < 1 A | 64% |
| < 2 A | 74% |
| < 5 A | 81% |
| >= 20 A | 5,8% |

Mediana 0,54 A, kwartyle 0,39-2,29 A.

**Kryterium nie ma rozrzutu na prawdziwych projektach.** Dwa modele AF2
niemal zawsze zgadzaja sie co do bialka, ktore ktos uznal za warte
zamowienia — niezaleznie od tego, czy to bialko wiaze. Nie mozna
rozdzielac klas miara, ktora jest praktycznie stala.

To wyjasnia, skad w ogole wzielo sie zludzenie. Na NASZYCH projektach
chagasowych kryterium mialo ogromny rozrzut (1,6-48 A) i wygladalo na
silny sygnal. Ale rozrzut nie bral sie z wiazania — bral sie z tego, ze
nasze projekty sa po prostu zle.

## Druga rzecz, ktora z tego wyszla — o nas, nie o kryterium

Porownanie rozkladow:

| | mediana RMSD | powyzej 20 A |
|---|---|---|
| zmierzone projekty (n=120) | 0,54 A | 5,8% |
| **nasza czolowka chagasowa (n=8)** | **27,3 A** | **75%** |

Centyle naszej osmiorki w rozkladzie zmierzonych projektow:

| nasz projekt | RMSD | centyl |
|---|---|---|
| mpnn8 | 1,6 A | 72,5 |
| mpnn9 | 4,8 A | 80,8 |
| mpnn18 | 23,1 A | 95,8 |
| mpnn7 | 24,5 A | 98,3 |
| mpnn2 | 30,1 A | 100,0 |
| mpnn17 | 43,2 A | 100,0 |
| mpnn6 | 45,3 A | 100,0 |
| mpnn11 | 48,0 A | 100,0 |

**Szesc z naszych osmiu projektow jest poza 95. centylem, cztery poza
calym rozkladem** zmierzonych projektow. Nie "na granicy" — poza
zakresem, w ktorym znajduje sie 94% bialek, ktore ktos uznal za warte
wydania pieniedzy na pomiar.

Tylko mpnn8 (1,6 A) i mpnn9 (4,8 A) mieszcza sie w normalnym zakresie.
To niezaleznie potwierdza wybor mpnn8 z notatki 47 — ale tylko jego, i
nie z powodu, ktory wtedy podalem.

## Co z tego wynika dla projektu

1. Kryterium zgodnosci pozy **nie jest** miara wiazania. Jest miara
   jakosci projektu — wykrywa, ze projekt jest zepsuty, nie ze nie
   wiaze. Jako filtr jakosci ma sens; jako przewidywanie wiazania nie.
2. Poprzeczka 0,65 **nie zostala pobita i nie zblizylem sie do niej.**
3. Dlugosc bindera jako jedyna miara istotna (p = 0,029) to wynik
   smieszny i niewygodny, ale zmierzony. Wraz z masa czasteczkowa
   (AUC 0,612, dopisek do notatki 51) uklada sie to w jedno: **na tej
   probce rozmiar bialka przewiduje wiazanie lepiej niz cokolwiek,
   co liczy modele struktury.**
4. Nasze projekty chagasowe sa pod wzgledem zgodnosci modeli **gorsze
   niz 94% bialek, ktore poszly do pomiaru.** To twarda, zewnetrzna
   ocena naszej pracy i trzeba ja trzymac w PODSUMOWANIE.md.

## Nauczka

Rejestracja przed wynikiem zadzialala. Gdybym liczyl AUC bez
wcześniejszego zapisania progow, zobaczylbym 0,562 przy i_pTM 0,593
i mialbym pokuse napisac "porownywalne z i_pTM". Zapisany warunek
"AUC <= 0,60 zabija teze" nie dawal takiej mozliwosci.

Druga nauczka, mocniejsza: **rozrzut miary na WLASNYCH danych nie jest
dowodem, ze miara cokolwiek mierzy.** Moge miec cos, co u mnie zmienia
sie od 1,6 do 48, a na danych zewnetrznych jest stale. Wtedy to nie
sygnal, tylko objaw stanu moich wlasnych projektow.
