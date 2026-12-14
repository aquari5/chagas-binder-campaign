# 21. Powtorka zacisku: 0 przyjetych projektow. Awaria przeniosla sie na trzecia bramke

**Data:** 18 XI 2026. Bieg na koncie siostry, karta T4 x2, oba ramiona naraz,
4 trajektorie na karte, **budzet zadzialal — zadna trajektoria nie zostala
urwana zegarem** (g0 8 h 21 min, g1 4 h 12 min, klamra stala na 10 h).

## Wynik glowny: nic nie przeszlo

    Trajectory/Relaxed   0        MPNN/Relaxed   0        Accepted   0
    Trajectory/LowConfidence   8 (4 + 4)

**Zero przyjetych projektow z osmiu trajektorii, w obu ramionach.** Zaden
binder nie przeszedl wszystkich trzech bramek, wiec ProteinMPNN nie dostal
ani jednej struktury do optymalizacji.

## Bramki, po zsumowaniu z biegiem z 15 XI

Liczby z `failure_csv.csv`, **z poprawka**: ten plik nie liczy trajektorii
urwanych zegarem, a bieg z 15 XI mial jedna taka przy 14 A (przeszla z 0,82).

| | bieg 15 XI | bieg 18 XI | razem |
|---|---|---|---|
| 20 A przeszlo bramke 1 | 1/4 | 2/4 | **3/8 (38 %)** |
| 14 A przeszlo bramke 1 | 1/5 | 0/4 | **1/9 (11 %)** |

**Fisher dokladny, dwustronny: p = 0,29.** Roznica nieistotna. Kierunek jest
przeciwny do nadziei: zacisk nie pomaga, a moze przeszkadzac. Hipoteza
„zwezenie wiezow przestawi bindery na hotspoty" **nie dostala zadnego
wsparcia**, a potencjalny koszt (zwijanie) nie zostal wykluczony.

## Rzecz nowa i chyba wazniejsza: awaria wedruje w glab

Przy 20 A jedna trajektoria przeszla **dwie** bramki i padla na trzeciej:

    Initial  pLDDT 0,74  PRZESZLA
    Softmax  pLDDT 0,69  PRZESZLA
    One-hot  pLDDT 0,39  OBLALA

Druga padla na softmaxie z 0,46. Wczesniej wszystko umieralo na **pierwszej**
bramce. Teraz fold przezywa optymalizacje ciagla i **rozpada sie przy
dyskretyzacji sekwencji** — spadek 0,69 -> 0,39 na przejsciu w one-hot.
To inny tryb awarii niz dotad i wskazuje na etap 3, nie na hotspoty.
`hard_iterations = 5` moze byc po prostu za male, zeby struktura zdazyla sie
przystosowac do dyskretnych aminokwasow.

## Miejsce wiazania: epitop nadal zero

| ramie | n | epitop | twarz ciecia | gdzie indziej | bez styku |
|---|---|---|---|---|---|
| 20 A | 4 | 0 | 1 | 1 | 1 (+1 nierozstrzygniete) |
| 14 A | 4 | 0 | 0 | 3 | 1 |

**Uwaga, zlapany blad w moim wlasnym narzedziu.** `gdzie_siadly.py`
zaklasyfikowal `g0_l62_s458558` jako EPITOP przy 2 kontaktach z epitopem
i 2 gdzie indziej. To byl **remis rozstrzygniety kolejnoscia kluczy slownika**
(`max()` zwracal pierwszy klucz, a „epitop" stal pierwszy). Poprawione:
remis zwraca teraz `NIEROZSTRZYGNIETE`. Gdybym tego nie sprawdzil, ogloszilbym
pierwszy kontakt z epitopem na podstawie dwoch atomow i kolejnosci w slowniku.

Licznik epitopu po tym biegu: **0 prawdziwych trafien na 40 struktur**
(24 z pierwszych biegow + 8 z zacisku 15 XI + 8 z tego).

## i_ptm: kryterium ustalone przed danymi nie moze orzekac

W calym biegu i_ptm chodzi w zakresie **0,11-0,20**. `porownaj_pare.py`
wymaga szczytu >= 0,25, zeby cokolwiek liczyc. **Zaden z osmiu przebiegow
tego progu nie dotknal**, wiec kryterium zwraca „nie orzekam" — zgodnie
z wlasnymi regulami, ustalonymi przed zobaczeniem tych danych.

## Co z tego wynika dla projektu

1. Zacisk odpada jako droga. Dwa biegi, 17 trajektorii, zero przyjetych.
2. **Waskim gardlem nie jest juz wybor miejsca, a samo zwijanie.** Nie ma
   sensu sterowac binderem na epitop, dopoki zaden binder nie przechodzi
   trzech bramek.
3. Nastepne pytanie jest wiec inne: dlaczego pada etap 3. Najtanszy test to
   podniesienie `hard_iterations` z 5 i porownanie na tym samym celu.
4. Plan z notatki 17 (odciecie szczeliny od epitopu) zostaje odlozony — nie
   rozwiaze problemu, ktory siedzi w dyskretyzacji, nie w geometrii.

Powiazane: [17] (korekta tytulu), [16] (20 A obejmuje 39 % bialka),
[14] (kryterium pary), [20] (skad moc).

## Poprawka tego samego dnia: zapadniecie jest w ETAPIE 2, nie na dyskretyzacji

Napisalem wyzej, ze fold „rozpada sie przy dyskretyzacji sekwencji". Po
przeczytaniu logu **iteracja po iteracji** widac, ze to nieprawda. Slad
trajektorii `ts_chagas_g0_l62_s655780`:

| iteracja | etap | plddt | rg | helix |
|---|---|---|---|---|
| 95 | 2 (softmax) | 0,74 | 6,80 | 5,26 |
| 96 | 2 | 0,72 | 6,63 | 5,02 |
| 97 | 2 | 0,69 | 6,49 | 4,79 |
| **98** | **2** | **0,39** | **15,15** | **2,22** |
| 99 | 2 | 0,46 | 24,07 | 2,84 |
| 100-120 | 2 | 0,41-0,49 | 12-24 | 2,1-2,6 |
| 121-125 | 3 (one-hot) | 0,39-0,45 | 13-20 | 2,0-2,4 |

Miedzy iteracja 97 i 98 binder **stracil helisy i rozdmuchal sie**
(rg 6,5 -> 15,2) przy temperaturze 0,25 i nigdy nie wrocil. Bramka one-hot
zglosila 0,39, bo taka byla struktura **dwadziescia trzy iteracje wczesniej**.
Dyskretyzacja nie zepsula niczego — dostala do reki juz zepsuta strukture.

Uwaga dodatkowa: BindCraft zaraportowal „Softmax trajectory pLDDT good,
continuing: 0,69", choc ostatnie iteracje etapu 2 mialy ~0,45. Ta liczba nie
jest wartoscia koncowa, wiec nie wolno jej czytac jako stanu struktury.

**Konsekwencja dla nastepnego testu:** podnoszenie `hard_iterations` nie ma
sensu, bo etap 3 nie jest winowajca. Winowajca jest schladzanie w etapie 2.
Dlatego test to `temporary_iterations` 45 wobec 90, na **wymuszonym nasieniu
655780** i dlugosci 62 — czyli na tej samej trajektorii, ktora sie zapadla.
Ramie kontrolne (45) sprawdza przy okazji, czy zapadniecie jest powtarzalne.

---

# WYJASNIENIE 20 XI: ten test nie mogl zadzialac z przyczyn geometrycznych

Notatka 30 zmierzyla minimalna odleglosc atomow bindera od hotspotow w biegu
epitopowym: **3,7 · 4,7 · 5,7 · 9,6 · 14,9 · 18,2 A**, przy rozciaglosci
binderow **46-66 A**.

Cztery z szesciu spelnilyby takze prog **14 A**. Czyli zacisk z 20 na 14 A
nie zmienil tego, co mial zmienic — przy binderze o rozciaglosci 50 A kazdy
promien powyzej ~8 A da sie spelnic wystajaca petla, podczas gdy korpus wiaze
30 A dalej.

Ten test szukal wiec efektu tam, gdzie go geometrycznie byc nie moglo.
p = 0,29 nie bylo "brakiem istotnosci" — bylo pomiarem niczego.
