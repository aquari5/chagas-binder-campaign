# Nauczki: bledy tego projektu i co z nich wynika

Stan na **25 XI 2026**. To jest najcenniejsza rzecz, jaka z tego projektu
zostala - wiecej warta niz same bialka, bo dziala na kazdym nastepnym celu.
Kazdy punkt: **co myslelismy -> co bylo prawda -> jak to wyszlo -> co to
kosztowalo**.

---

## A. Bledy, ktore zmienily wyniki

### A1. Zla kontrola: przeciwcialo tam, gdzie trzeba bylo bindera de novo

**Myslelismy:** puscilismy przez rurociag przeciwcialo 13G9 (znana
odpowiedz, KD 0,72 nM), dostalismy pLDDT 0,345 i uznali, ze **nasza miara
nie rozpoznaje nawet znanej odpowiedzi**, czyli jest bezuzyteczna.

**Prawda:** AF2 z pusta MSA **z zalozenia** nie zwija domeny zmiennej
przeciwciala - przeciwciala wymagaja kontekstu linii germinalnej.
Kontrola nie mowila nic o tym, jak rurociag ocenia **nasze** bindery,
bo nasze to male wiazki helikalne de novo.

**Nauczka:** kontrola musi byc **tego samego rodzaju czasteczka**, co to,
co oceniasz. Wlasciwa kontrola to **LCB1** (Cao i in., *Science* 2020,
7JZU, 55 reszt, de novo, zmierzone powinowactwo).

Notatki: 29, 35.

### A2. Oszczednosc pamieci skasowala jedyny pomiar, ktory cos znaczyl

**Myslelismy:** `MULTIMER = False` to drobna decyzja techniczna, zeby
zmiescic sie w pamieci karty T4.

**Prawda:** w trybie AF2-ptm nasz filtr dal LCB1 **i_pTM 0,10**, czyli
**mniej, niz dawal naszym wlasnym projektom** (mediana 0,145). Po
przejsciu na multimer LCB1 skoczyl na **0,85**, a nasze projekty zostaly
na 0,20. Filtr nie byl surowy - **byl slepy**. To uniewaznilo wczesniejszy
wyrok "0 trafien na 140".

**Nauczka, najwazniejsza w calym projekcie:** **kompromis inzynierski
potrafi po cichu stac sie bledem naukowym.** Jesli zmieniasz cos, zeby sie
zmiescic w pamieci, w czasie albo w limicie - zapisz to jako zmiane
w metodzie i puść kontrole **po** zmianie, nie przed.

Notatka: 35.

### A3. Numeracja

**Myslelismy:** numeracja reszt w pliku PDB i w pracy o 1MS4 to to samo.

**Prawda:** cel przyciety do 30-380 zostal przenumerowany na 1-351.
Przesuniecie 29 reszt. Bieg `kara-szczelina` karal reszty, ktorych **ani
jedna z 87 struktur nie dotykala** - 17 h TPU w kosz.

**Nauczka:** przy kazdym celu zapisac przesuniecie numeracji w jednym
miejscu (u nas `cele/cel_akt.json`) i liczyc wszystko przez nie.

Notatka: 34.

### A4. Kolejka ustawiona slepa miara

**Myslelismy:** policzymy 140 sekwencji w kolejnosci malejacego starego
wyniku monomerowego, czyli "najlepsze pierwsze".

**Prawda:** stary wynik przewiduje nowy slabo (r = +0,45) i caly jego
zakres (0,131-0,250) to pasmo szumu. **16 z 20 sekwencji szkieletu,
ktory dal potem 4 z 5 trafien, lezalo nieprzeliczone na koncu kolejki**,
bo monomer ich nie widzial - tak jak nie widzial LCB1.

Po przestawieniu kolejnosci na "po szkielecie": **trzy nowe trafienia
w pierwszej godzinie**, wobec jednego w poprzednich 67 sekwencjach.

**Nauczka:** jesli sortujesz kolejke, sprawdz najpierw, czy miara,
po ktorej sortujesz, w ogole koreluje z tym, czego szukasz.

Notatka: 38.

---

## B. Bledy statystyczne

### B1. Zly test: mediana tam, gdzie liczy sie ogon

**Myslelismy:** Mann-Whitney na wynikach po szkieletach pokazal
p = 0,0001, wiec "szkielet przewiduje lepiej" jest ustalone.

**Prawda:** Mann-Whitney porownuje **srodki rozkladow**. Na pelnych 140
sekwencjach mediana szkieletu **nie przewiduje trafien wcale**: szkielety
ustawione po medianie od najwyzszej daja trafienia 1, 0, 0, 0, 0, **4**, 0.
Zwycieski szkielet ma **szosta z siedmiu median**.

Wlasciwa miara to **rozrzut**: odchylenie standardowe ustawia szkielety
dokladnie w kolejnosci trafien (0,233 -> 4 trafienia; 0,104 -> 1;
0,077 -> 0 ale max 0,45; dalej <= 0,034 -> plasko i nic).

**Nauczka:** dobierz statystyke do pytania. "Czy ten szkielet da
wyjatkowy projekt" to pytanie o **ogon rozkladu**, nie o jego srodek.

Notatki: 38 (ze sprostowaniem), 40.

### B2. Pozorny efekt, ktory zabila powtorka

**Myslelismy:** w pierwszym biegu kara za niewlasciwa twarz dala 0 trajektorii
na 7, a brak kary 2 na 6. Kierunek zgadzal sie z tym, co juz wiedzielismy
(notatka 27), wiec brzmialo wiarygodnie.

**Prawda:** Fisher na tym biegu dawal **p = 0,19**, czyli nic. Drugi bieg,
z nastawami identycznymi bit w bit, dal **odwrotnie**: kara 1/7, brak kary
0/8. Razem 1/14 vs 2/14, **p = 1,00**. Efektu nie ma.

**Nauczka:** **zgodnosc z wlasna hipoteza nie jest dowodem** - jest
powodem do wiekszej ostroznosci, nie mniejszej. Gdyby drugiego biegu nie
bylo, w notatkach stalby fałszywy wniosek, ktory brzmialby sensownie.

Notatka: 39.

### B3. Prog, ktory nie filtruje

`dSASA >= 1` w filtrach BindCraftu przechodzi **kazdy** kontakt - nasze
interfejsy maja 660-1030 A^2. Prog o wartosci 1 A^2 nie wyklucza niczego.
Przy czytaniu listy filtrow trzeba sprawdzic, ktore progi w ogole wiaza.

---

## C. Bledy merytoryczne o kierunku

### C1. Wiekszy interfejs nie znaczy lepszy, jesli jest w zlym miejscu

**Myslelismy** (notatka 41, wczoraj): szkielet `g1_l67_s874507` ma o 36%
wiekszy interfejs i lepsze dG, wiec kierunek to **dluzsze bindery
i szkielety o wiekszej twarzy**.

**Prawda** (policzone dzis): `g1_l67_s874507` siada na resztach 48, 49, 50,
107, 109, 237, 238, 273, 301, 302 - **zero pokrycia z epitopem 13G9**.
Wiaze przypadkowa latke na drugiej stronie bialka. Rodzina
`g0_l62_s655780` ma mniejszy interfejs, ale **7 z 10 kontaktow w epitopie,
w tym Tyr119** - reszte, ktorej unieruchomienie jest mechanizmem 13G9.

**Nauczka:** **tozsamosc miejsca bije wielkosc interfejsu.** Zanim
pochwalisz projekt za fizyke, policz, **gdzie** siada. To jest tanie
(kontakty 4,5 A na zrelaksowanej strukturze) i rozstrzyga.

### C2. Projekt bez drogi do pomiaru

Choroba Chagasa **nie byla tematem zadnego z pieciu wyzwan Proteinbase**.
Ten projekt od pierwszego dnia nie mial sposobu, zeby ktokolwiek
zmierzyl jego wynik, a wycena laboratorium to **minimum 3 184 USD**.

**Nauczka:** zanim zaczniesz liczyc, odpowiedz na pytanie **"kto i jak
to zmierzy"**. Jesli odpowiedz jest "nikt", to jest projekt do nauki
metody, nie do leku - i trzeba to nazwac na glos na poczatku, nie po
czterech tygodniach.

---

## D. Bledy, ktore popelnil asystent (Claude)

Zapisane, bo bez nich lista jest nieuczciwa.

1. **"Odkrylem" efekt szkieletu jako nowosc** - a byl juz znaleziony
   i **zgloszony** dwa tygodnie wczesniej jako wniosek 0.1 metodyki KRAS
   (`Bialka 5/05_zgloszenie/FINAL/methodology.md`). Gdybym przeczytal
   wlasna wczesniejsza prace, kolejka byla ustawiona po szkieletach od
   pierwszej sekwencji i trzy trafienia wyszlyby kilka godzin wczesniej.
   **Nauczka: przeczytaj wlasne notatki przed "odkryciem".**
2. **Uzasadnialem projekt jako "zgloszenie do wyzwania, ktore trafia do
   laboratorium"** - po zamknieciu okna zgloszen i dla choroby, ktorej
   w wyzwaniach nigdy nie bylo.
3. **Podalem koszt walidacji jako "99 USD za bialko"** - prawdziwa podloga
   to **20 bialek x 199 USD = 3 980 USD**. Reklamowa cene jednostkowa
   podalem bez sprawdzenia minimalnej wielkosci zamowienia.
4. **Policzylem 134 wiersze CSV jako "132 ze 140 sekwencji"** - bylo to
   67 sekwencji po dwa modele.
5. **Podalem dwie sprzeczne korelacje** (r = +0,45 i r = -0,03), bo w jednym
   parsowaniu bralem pierwszy wiersz zamiast maksimum z dwoch modeli.
6. **Podalem zly termin zgloszenia** (8 XI zamiast 9 XI 23:59 AoE)
   i mowilem o "wyzwaniu 6", gdy wyzwan bylo piec.

---

## E. Rzeczy, ktore sie potwierdzily

Nie wszystko bylo bledem. To przeszlo probe:

1. **Szkielet rzadzi.** Trafienia: 4/20 na jednym szkielecie wobec 1/120
   na pozostalych, Fisher **p = 0,0014**. W KRAS-ie to samo: 158 ze 161
   projektow rozrozniajacych peptyd na jednym szkielecie, przeciw 0/62,
   0/47, 0/41 na trzech innych. **Dwa niezalezne cele, dwa rozne kryteria
   sukcesu, ten sam wzor** - to replikacja, nie powtorzenie.
2. **Wielkosc interfejsu jest wlasnoscia szkieletu, nie sekwencji.**
   Cztery rozne sekwencje na jednym szkielecie: 701,8 / 702,2 / 713,0 /
   770,6 A^2 (rozrzut 4%). Trzy na innym: 946,8 / 982,4 / 1027,3.
   **Odstep miedzy szkieletami 176 A^2, bez zachodzenia.** Na mierze
   **fizycznej**, nie na przewidywaniu - to mocniejszy argument niz
   punkty wyzej.
3. **Rosetta rozpoznaje prawdziwy binder.** LCB1 zrelaksowany: dG -67,26,
   dSASA 1879, SC 0,72 - wyzej niz przeciwcialo 13G9 (-40,48 / 1750 / 0,56).
   Czyli polowa rurociagu dziala i ma skale odniesienia.
4. **Powtorka jako nawyk.** Dwa biegi TPU z identycznymi nastawami
   uratowaly nas od zapisania fałszywego wniosku (B2). Warto.

---

## F. Teza, ktora sprawdzilem i ktora upadla (i to jest dobra wiadomosc)

**Myslelismy** (notatki 42 i 43): filtr walidacyjny BindCraftu odrzuca
prawdziwe bindery de novo. Zmierzone **ich wlasnym kodem** na czterech
binderach z krystalem i zmierzonym powinowactwem (LCB1, LCB3, BINDI,
HB36.3; trzy rozne cele, prace z 2011, 2014 i 2020): w ich domyslnym
trybie AF2-ptm **zaden z czterech nie przeszedl**, i_pTM 0,10-0,20 przy
progu 0,50. Cztery zgodne wyniki, kontrola pozytywna zdana (BINDI
w multimerze: piec modeli, i_pTM 0,90-0,91, przeszedl wszystko).
Brzmialo jak gotowe zgloszenie na GitHuba.

**Prawda:** niski i_pTM nie znaczy "filtr nie widzi styku". Znaczy
**"AF2 postawil binder w innym miejscu"**. RMSD wzgledem krystalu:

| binder | tryb | i_pTM | RMSD bindera |
|---|---|---|---|
| LCB1 | multimer | 0,846 | **0,83 A** |
| LCB1 | ptm | 0,102 | **41,67 A** |
| LCB3 | ptm | 0,126 | 20,91 A |
| LCB3 | multimer | 0,234 | 34,21 A |

i_pTM sledzi poze niemal idealnie. **Filtr dziala prawidlowo** - odrzuca
zle przewidziane kompleksy. Zgloszenie odpada; nie ma czego zglaszac.

**Nauczka, ostrzejsza wersja punktu B2:** cztery zgodne liczby TEJ SAMEJ
natury nie potwierdzaja tezy - zwlaszcza tezy o braku czegos ("filtr nie
widzi"). Rozstrzygnela **jedna liczba innego rodzaju**: odleglosc od
krystalu. **Zanim dolozysz piaty przypadek do tej samej miary, poszukaj
pomiaru, ktory moze teze ZABIC.**

Dobra wiadomosc jest taka, ze ten test byl zaplanowany **przed**
zgloszeniem. Koszt bledu: kilka godzin obliczen. Gdyby wyszlo po
zgloszeniu, kosztowaloby wiarygodnosc.

Pelny rozbior: **notatka 44**. Liczby: notatki 42 i 43 (z wycofaniem
u gory).

---

## G. Druga teza, ktora sprawdzilem i ktora upadla (1 XII 2026)

### G1. Zgodnosc pozy nie przewiduje wiazania

Teza: RMSD bindera miedzy dwoma modelami AF2 oddziela bindery od
niebinderow lepiej niz i_pTM. Podstawa byla mocna — notatka 44 pokazala,
ze i_pTM sledzi poze, wiec bezposredni pomiar niezgody powinien byc
lepszy niz liczba, ktora go odzwierciedla.

Test: 120 projektow PD-L1 zmierzonych w laboratorium (Proteinbase),
60 wiaze / 60 nie, 240 przewidywan AF2. Progi zapisane PRZED
obliczeniami (notatka 51).

Wynik: **AUC 0,562, p = 0,122.** Nie do odrozienia od rzutu moneta.
Trzy z czterech zarejestrowanych warunkow zabicia tezy spelnione.
Pelne liczby w notatce 52.

**Co zrobilem dobrze:** zapisalem progi i kontrole przed wynikiem.
Gdybym tego nie zrobil, zobaczylbym 0,562 obok i_pTM 0,593 i napisalbym
"porownywalne z i_pTM" — co jest prawda i zupelnie myli, bo oba sa
bezuzyteczne. Zapisany warunek "AUC <= 0,60 zabija teze" nie dawal
miejsca na taka interpretacje.

### G2. Rozrzut miary na WLASNYCH danych nie dowodzi, ze miara cos mierzy

To jest nauczka ogolniejsza i wazniejsza od samego upadku tezy.

Zgodnosc pozy wygladala na silne kryterium, bo na naszych projektach
chagasowych zmieniala sie od 1,6 do 48 A. Taki rozrzut sam w sobie robi
wrazenie sygnalu.

Na 120 zmierzonych projektach ta sama miara ma **mediane 0,54 A** i
**64% projektow ponizej 1 A**. Jest praktycznie stala. Nie mozna
rozdzielac klas miara, ktora nie ma rozrzutu.

Czyli: rozrzut, ktory u nas widzialem, nie byl sygnalem o wiazaniu.
Byl objawem tego, ze nasze projekty sa zle. Mierzylem wlasna porazke
i bralem ja za kryterium.

**Jak stosowac:** zanim uznasz rozrzut swojej miary za sygnal, sprawdz
jej rozklad na danych, ktorych nie wyprodukowales. Jesli tam jest
stala, to u ciebie mierzy twoj wlasny stan, nie zjawisko.

### G3. Rozmiar bialka bije miary struktury

Na tej samej probce 120 projektow jedyna miara istotna statystycznie to
**dlugosc bindera (AUC 0,600-0,614, p = 0,029)**. Masa czasteczkowa daje
0,612. i_pTM z Boltz-2 daje 0,587, moje i_pTM z AF2 daje 0,593,
esmfold_plddt daje 0,498.

Nie wyciagam z tego wniosku, ze "dlugosc przewiduje wiazanie" — przy
n=120 i p=0,029 to slaby wynik, ktory moze byc swoistoscia tej rodziny
projektow. Wyciagam wniosek slabszy i pewniejszy: **miary oparte na
modelach struktury sa na tej probce tak slabe, ze zwykly rozmiar bialka
jest z nimi porownywalny.** To zgadza sie z notatka 50 (nic nie
przekracza AUC 0,65) i z odsetkami trafien w zawodach (3-14%).

### G4. Moj wlasny wynik istotny statystycznie nie zreplikowal sie (2 XII 2026)

W notatce 52 napisalem, ze dlugosc bindera to jedyna miara istotna
statystycznie (p = 0,029) i ze jest jedynym predyktorem wiazania na
tej probce. Sprawdzilem to nastepnego dnia na 13 celach calego
Proteinbase: roznica +6,5% na korzysc dluzszych, ale **Wilcoxon
p = 0,339**, a kierunek niespojny (il7r i sars-cov-2-rbd odwrotnie
niz trem2).

Czyli p = 0,029 przy n=120 bylo swoistoscia probki. Zdazylem to
opisac w notatce 52 jako wynik, zanim sprawdzilem.

**Jak stosowac:** p = 0,03 przy n=120 i jednej probce to nie wynik,
to podejrzenie. Zanim wpisze taka liczbe do notatki jako fakt,
sprawdzam ja na drugim, niezaleznym kroju danych — zwlaszcza gdy jest
to jedyna miara, ktora "wyszla", bo wtedy jest najbardziej podejrzana
o to, ze wyszla przypadkiem.

### G5. Zanim obwinisz projekt, sprawdz, co z niego wyszlo, a co do niego weszlo

Notatka 53 zmierzyla helikalnosc **poz AF2** i na tej podstawie
orzekla, ze nasze szkielety sa zle. Nastepnego dnia zmierzylem same
szkielety: 5 z 7 lezy w pasmie zmierzonych bialek. Defektem byla
sekwencja, nie szkielet — ten sam szkielet daje poze 0,845 dla jednej
sekwencji MPNN i 0,345 dla innej.

Mialem te dane caly czas na dysku. Nie zmierzylem wejscia, bo
mierzenie wyjscia dalo wynik, ktory pasowal do opowiesci.

**Jak stosowac:** potok ma etapy. Zla liczba na koncu nie mowi,
na ktorym etapie powstala. Przed przypisaniem winy ktoremukolwiek
etapowi mierze **to samo** przed i po nim. Roznica wskazuje etap;
sama wartosc na wyjsciu nie wskazuje nic.

### G6. Policz, ile masz naprawde niezaleznych probek, nie ile masz plikow

Pula 140 projektow to **7 szkieletow po 20 sekwencji MPNN**. MPNN nie
zmienia szkieletu, wiec kazda miara liczona z geometrii szkieletu ma
w tej puli 7 wartosci, nie 140. Statystyka na 140 wierszach, ktore sa
7 grupami po 20, to statystyka na n=7.

**Jak stosowac:** przed kazda korelacja i kazdym testem pytam, co jest
jednostka niezaleznosci — i grupuje po niej, zanim policze cokolwiek.
To ten sam blad, ktory w notatce 52 wyszedl jako paradoks Simpsona,
tylko widziany z drugiej strony.

### G7. Zanim uznasz prog za wyrok, sprawdz prog na zmierzonych danych

5 XII bylem dwa kroki od napisania, ze cala pula Chagas jest bezwartosciowa,
bo ma i_pTM 0,14 wobec progu 0,5, czyli wlasnego filtra BindCrafta.
Sprawdzilem najpierw sam prog na 120 zmierzonych projektach PD-L1:
**przepuszcza 89 % wszystkiego, a z 13 odrzuconych 4 to prawdziwe bindery**
(Fisher p = 0,24). Samo i_pTM daje AUC 0,593 (p = 0,079) i nie przechodzi
poprawki Bonferroniego. Prog nie byl wyrokiem, byl sitem bez dziur.

Dodatkowo: pozytywna kontrola potoku, LCB1 (zmierzony binder RBD o sub-nM
KD), tez nie zdaje tego zestawu filtrow.

**Jak stosowac:** prog odziedziczony po narzedziu, choćby najbardziej
kanoniczny i uzywany przez cale pole, to hipoteza, nie fakt. Jesli mam dane
zmierzone, sprawdzam na nich sam prog, zanim orzeknę nim cokolwiek o swojej
pracy. Jesli nie mam, mowie wprost, ze prog jest nieskalibrowany.

### G8. Policz z tego, co masz, zanim zamowisz nowe obliczenia

Wynik notatki 56 — najwazniejszy tego dnia — wyszedl z pliku lezacego na
dysku od czterech dni. Ten sam plik powstal po to, zeby policzyc RMSD;
i_pTM, pTM, pLDDT, pAE, kontakty i pokrycie zapisalem w nim mimochodem
i nie spojrzalem na nie. Notatki 53, 54 i 56 w calosci wyszly z juz
policzonych struktur, za zero kosztu.

**Jak stosowac:** przed uruchomieniem czegokolwiek robie przeglad kolumn,
ktore JUZ mam, i pytam, na jakie pytanie kazda z nich odpowiada. Zapisuje
w wynikach wszystko, co model i tak zwraca, nawet gdy pytanie dnia tego
nie potrzebuje — to jest najtanszy mozliwy zaklad.

## G9 — pozytywną kontrolę puszcza się pierwszego dnia

Jeden bieg na opublikowanym, łatwym celu (PD-L1, 12 trajektorii, 4,5 h darmowej karty T4)
rozstrzygnął to, czego dwadzieścia miar liczonych na własnej puli nie rozstrzygnęło przez
trzy tygodnie: czy narzędzie w ogóle działa. Odpowiedź — działa, osiem przyjętych projektów
przy filtrach domyślnych, podczas gdy nasz cel dawał zero.

Dopóki tej kontroli nie było, każdy zły wynik miał dwa wyjaśnienia (zepsuty rurociąg albo
trudny cel) i żadna liczba policzona na samej puli nie umiała ich rozdzielić. Kontrola
rozdziela je jednym porównaniem.

**Jak stosować:** zanim zacznie się mierzyć własne wyniki, trzeba mieć na tym samym kodzie
jeden cel, o którym z literatury wiadomo, że się udaje. Bez niego nie wiadomo, czy mierzy
się swoją pracę, czy swój przyrząd. Patrz [[57_kontrola_pdl1_wyrok_warunek_A]].

## G10 — pomiar prędkości obowiązuje tylko przy swoim rozmiarze

Przewagę TPU nad T4 zmierzyliśmy przy celu 413-resztowym: 13,85× na iterację. Przy celu
115-resztowym ta sama para maszyn daje **1,6–2,2×** na trajektorię. Na tej podstawie
zapowiedziałem ~100 trajektorii; wyszło 11.

Dlaczego: mniejszy cel to mniej pracy na iterację, więc część, której akcelerator nie
przyspiesza (ProteinMPNN i walidacja na CPU, kompilacja XLA, wejście-wyjście), zaczyna
dominować czas trajektorii.

**Jak stosować:** współczynnik przyspieszenia zapisuje się razem z rozmiarem, przy którym
go zmierzono, i nie przenosi się na inny rozmiar bez ponownego pomiaru. Przy planowaniu
budżetu czasu liczy się czas *całej jednostki pracy*, nie czas iteracji.
Patrz [[57_kontrola_pdl1_wyrok_warunek_A]].

## G11 — właściwość, którą obwiniasz o porażkę, zmierz na tym, co działa

Napisałem w notatce 58, że cel ma za małą kieszeń (85 Å³ wobec „typowych
200–1000 Å³ dla kieszeni lekowych") i że to prawdopodobna przyczyna zera
przyjętych projektów. Liczba była poprawna, porównanie wzięte z literatury,
wniosek — zmyślony. Wystarczyło puścić ten sam detektor na PD-L1, czyli na
cel, który u nas dał 12 przyjętych projektów na dwóch maszynach: ma **jedną**
kieszeń **37 Å³**, ponad dwa razy mniejszą, a jego działający hotspot nie leży
w niej wcale.

Pomiar kosztował dwie minuty na CPU i był możliwy od chwili, gdy kontrola
PD-L1 skończyła biec. Zrobiłem go dopiero wtedy, gdy nie miałem co robić,
czekając w kolejce.

**Zasada:** diagnoza „nasz cel ma za mało X" nie jest diagnozą, dopóki nie
zmierzysz X na celu, który działa, tym samym narzędziem i tymi samymi
parametrami. Bez tego porównujesz swoją liczbę z cudzym akapitem, a to zawsze
da się naciągnąć pod dowolny wniosek. Punkt odniesienia bierze się z własnej
kontroli pozytywnej, nie z przeglądu.

**Powiązane:** G9 (kontrola pozytywna rozstrzyga w jednym biegu to, czego
dwadzieścia metryk nie rozstrzygnie w trzy tygodnie) — ta sama kontrola, raz
użyta jako wyrok, drugi raz jako linijka.

## G12 — bramka porównująca warianty między sobą nie złapie wady wspólnej wszystkim

Skan hotspotów przeszedł cztery bramki przed wysłaniem, w tym tę najmocniejszą:
„pliki ustawień różnią się **wyłącznie** hotspotem". Przeszedł ją wzorowo,
bo trzy pliki, którym jednakowo brakowało klucza `"lengths"`, różnią się
wyłącznie hotspotem. Bieg padł po 0,03 h na `KeyError: 'lengths'`, po 16 h
kolejki TPU i 0,55 h kwoty.

Wszystkie bramki badały **spójność wewnętrzną**: ramię wobec ramienia, filtry
wobec domyślnych. Żadna nie badała **ważności bezwzględnej**: czy ten plik ma
pola, których wymaga program, który go przeczyta. A wzorzec leżał na dysku —
`settings_pdl1.json` z kontroli, która przeszła.

**Zasada:** do każdego zestawu bramek „warianty są zgodne ze sobą" dołóż jedną
bramkę „każdy wariant jest zgodny z wzorcem, który już raz przeszedł", i jedną
„odtwórz linijkę kodu konsumenta, która może paść". Jeśli masz udany bieg,
masz wzorzec — porównuj do niego, nie tylko do siebie.

Dodatkowo: tę jedną linijkę (`np.arange(min(d["lengths"]), max(d["lengths"])+1)`)
dało się wykonać lokalnie na CPU w 3 sekundy. Zamiast tego zapłaciłem 16 h
kolejki, żeby zdalna maszyna wykonała ją za mnie i zgłosiła wyjątek.

**Powiązane:** G11 (punkt odniesienia bierz z własnej kontroli pozytywnej, nie
z cudzego akapitu) — ta sama kontrola PD-L1 trzeci raz jako wzorzec: raz wyrok,
raz linijka, raz lista wymaganych pól.

## G13 — zmierz wielkość fizyczną, zamiast kłócić się o to, co mówi o niej model

Trzy tygodnie trwała dyskusja, czy i_pTM dobrze ocenia nasze projekty: czy brać
minimum czy maksimum po modelach, czy progi są dobre, czy AUC 0,593 na danych
laboratoryjnych coś znaczy. Rozstrzygnęło to policzenie, **ilu reszt celu
binder w ogóle dotyka** — jedno zapytanie drzewa KD, 5 Å, kilka sekund na CPU,
na plikach leżących na dysku od tygodni.

Odpowiedź: PD-L1 19–46 reszt (nawet projekty odrzucone: 24,3), nasze 3,5–6,0.
Nasze bindery nie były źle ocenione. One nie dotykały białka. Żaden spór o
metrykę nie mógł tego pokazać, bo metryka streszcza interfejs, którego nie było.

**Zasada:** kiedy kłócisz się o wartość wyuczonej oceny, sprawdź najpierw, czy
wielkość fizyczna, którą ta ocena ma streszczać, w ogóle istnieje. Licz
odległości, kontakty, powierzchnie — rzeczy, które da się policzyć bez modelu
i bez karty graficznej. Jeśli ich nie ma, spór o metrykę jest sporem o nic.

**Powiązane:** G11 (punkt odniesienia z własnej kontroli pozytywnej) — bez
liczb z PD-L1 „4–6 reszt" nie znaczyłoby nic; G9 (kontrola pozytywna jako
wyrok). Ta sama kontrola czwarty raz jako przyrząd pomiarowy.

## G14 — nie czytaj dowodu z obciętej listy, a cichy proces może czekać na stdin

Usuwałem kernel z Kaggle. `kaggle kernels delete` bez `-y` czeka na
potwierdzenie ze stdin, a przy wyjściu przepuszczonym przez `sed` nie widać
nawet pytania — proces wisiał 50 minut i wyglądał dokładnie jak „zdalna usługa
nie odpowiada". Zdiagnozowałem to dopiero z `--help`.

Gorszy błąd był wcześniej: sprawdziłem listę kerneli przez `head -12`, nie
znalazłem usuwanego i powiedziałem Antoniemu, że zniknął. Istniał — stał
w trzynastym wierszu. Dowód „czegoś nie ma" wymaga **pełnego** zbioru
(`--page-size 100` i `grep`), nigdy wyniku obciętego do ekranu. Brak wpisu
w obciętej liście nie jest brakiem wpisu.

**Zasada:** na nieobecność dowodem jest tylko pełna lista plus filtr. A proces,
który milczy i nie kończy się, najpierw podejrzewaj o czekanie na wejście —
sprawdź `--help` pod kątem flagi nieinteraktywnej, zanim uznasz to za awarię
po drugiej stronie.

## G15 — test napisany pod ostatnią awarię nie chroni przed następną

Po tym, jak komentarz zjadł `"lengths"` (notatka 59), dodałem lokalną
symulację komórki 10. Wyciągałem z niej wyrażeniem regularnym **dokładnie ten
fragment, który wtedy zepsułem** — pętlę zapisu ustawień — i ani linijki
dalej. Bramki stały bezpośrednio pod tą pętlą i nigdy się lokalnie nie
wykonały. Dwa dni później bieg padł właśnie na bramce: napisana dla trzech
ramion, uruchomiona na jednym, odrzuciła pustą listę różnic. Znowu po ~40 h
kolejki, znowu za 0,56 h kwoty.

Trzy awarie pod rząd miały ten sam kształt: kod, który **u mnie nigdy się nie
wykonał**, wykonał się na maszynie, za którą się płaci i na którą się czeka.

**Zasada:** nie testuj fragmentu, który ostatnio padł — wykonaj **całą
jednostkę**, którą zdalna maszyna wykona. Jeśli stoją na drodze twarde
ścieżki, podmień je i **sprawdź asercją, że po podmianie żadna nie została**;
jeśli stoi sprzęt, podmień backend. Kryterium jest proste: twój lokalny test
ma wypisać to samo, co wypisze maszyna zdalna. Jeśli wypisuje mniej, nie
testujesz biegu, tylko swoje wspomnienie poprzedniego błędu.

Dodatkowo: bramka zawsze ma dwa przypadki brzegowe — zero i jeden. Bramka
porównująca warianty musi wiedzieć, co zrobić, gdy wariant jest jeden
(wtedy nie ma czego porównywać: sprawdza się wartość bezwzględną wobec
konfiguracji).

**Powiązane:** G12 (bramka porównująca warianty nie złapie wady wspólnej
wszystkim) — ta sama bramka, drugi raz źle: raz za słaba, raz za ostra.

## G16 — WYCOFANA 11.12.2026

Brzmiała: „kontakt i pewność interfejsu mogą się rozjechać". Opisywała
zjawisko, którego **nie było**. Podstawą było i_pTM 0,14 odczytane z linii
logu pętli projektowania — czyli z pośrednich iteracji optymalizacji, czasem
z trajektorii uciętej w połowie. BindCraft zapisuje punktację końcową
w `trajectory_stats.csv`, gdzie te same trajektorie mają medianę **0,73**
(zakres 0,37–0,85), wobec 0,77 u PD-L1. Kontakt i pewność szły razem,
tak jak zakładałem na początku.

Zostaje z tego jedna nauczka, ale inna: **wynik czytaj z pliku wynikowego
programu, nie z jego logu postępu.** Log pętli optymalizacyjnej pokazuje
stan w trakcie, nie rezultat. W tym samym katalogu leżały cztery pliki CSV
(`trajectory_stats`, `mpnn_design_stats`, `final_design_stats`, `failure_csv`),
których nie otworzyłem, bo log wydawał się wystarczający. `failure_csv.csv`
od razu pokazał, że wzór porażek jest identyczny jak u PD-L1 — czyli że nic
nie jest jakościowo zepsute. Trzy tygodnie wcześniej zaoszczędziłoby to
kilka biegów.

Szczegóły: notatka 66.


## G17 — zgodność na wielkości niezależnej od błędu nie jest potwierdzeniem

Liczyłem reszty, których dotyka binder, i porównałem swoje wyniki z tym, co
wypisała komórka analityczna notatnika: 21, 23, 22, 31, 20, 27, 19, 20 —
zgodność co do sztuki na ośmiu projektach. Uznałem całą analizę za
potwierdzoną i zapisałem na jej podstawie procenty twarzy cięcia, centrum
aktywnego i epitopu w dwóch notatkach.

Liczba kontaktów **nie zależy od numeracji reszt**. A ja miałem numerację
przesuniętą o 29, bo BindCraft przenumerowuje cel na 1…N, a nasze listy są
w numeracji pliku źródłowego. Ta sama komórka, z którą się zgadzałem, miała
mapę numeracji wyznaczaną dopasowaniem typów reszt i komentarz o tym w
nagłówku. Przeczytałem go dopiero, gdy wynik przestał się zgadzać.

**Zasada:** zgoda dwóch rachunków potwierdza tylko to, na co oba są czułe.
Zanim uznasz analizę za sprawdzoną, zapytaj, czy porównywana liczba **zmieni
się**, gdy popełnisz błąd, którego szukasz. Jeśli nie — to nie test.
Identyfikację reszt sprawdza się na identyfikacji reszt: jedna znana reszta
o znanym typie albo asercja, że mapa pokrywa się w ≥ 99 %.

**Powiązane:** G15 (wykonaj całą jednostkę) — tu zawiodło coś innego: nie
brak wykonania, a test mierzący nie to, co trzeba.

## G18 — sprawdź, czy model robi to, co mu kazałeś, a nie tylko czy wynik jest dobry

Osiem trajektorii na hotspocie Tyr209/Phe219/Phe163. Mierzyłem kontakty,
pLDDT, Rg, i_pTM, dG — wszystko porównywałem z kontrolą. Nie sprawdziłem
najprostszej rzeczy: **czy binder w ogóle wiąże miejsce, które wskazałem.**

Nie wiązał. Środek styku wypadał średnio **18,9 Å** od hotspotu, a hotspotu
nie dotykał **żaden** z ośmiu projektów. Kontrola PD-L1, przy identycznym
ustawieniu, siada na swojej reszcie 56 w **19 z 19** przypadków, średnio 4,6 Å
od niej. Jedno zapytanie o odległość, pięć minut, i cała interpretacja
poprzednich dwóch tygodni dostaje inny sens: optymalizowaliśmy jakość wiązania
**w innym miejscu niż to badane**.

Co to maskowało: wszystkie metryki jakości były „prawie dobre", bo binder
faktycznie wiązał — tylko płat o złej chemii (zasadowy, netto +14,8 pp),
co dawało interfejs jonowy, słaby dG na jednostkę powierzchni i i_pAE 0,33
przy progu 0,35. Diagnozowałem więc „czemu wiązanie jest słabe", mając
pod ręką odpowiedź „bo to nie to wiązanie".

**Zasada:** przy każdym eksperymencie ze wskazanym celem, miejscem,
ograniczeniem czy parametrem — pierwszym pomiarem jest **czy wskazanie
zadziałało**, a nie jak dobry jest wynik. Odległość od zadanego miejsca,
liczba trafionych reszt, udział przypadków zgodnych z zadaniem. Dopiero potem
metryki jakości. Kontrola pozytywna daje przy tym wzorzec, jak wygląda
„posłuchało" (tu: 19/19 i 4,6 Å).

**Powiązane:** G9 i G11 (kontrola pozytywna jako wyrok i jako linijka) — ta
sama kontrola po raz piąty, tym razem jako wzorzec posłuszeństwa modelu.

## G19 — „globalna" poprawka obejmuje tylko to, co opisuje jej wzorzec

Po piątej awarii na rozpakowaniu `RAMIONA` przestałem łatać komórka po
komórce i dodałem do budownika przegląd **wszystkich** komórek: popraw każdą
pętlę, a na koniec przerwij, jeśli została choć jedna stara. Nazwałem to
poprawką systemową.

Szósta awaria przyszła z komórki 13, z **wyrażenia listowego**:

```python
istn = [f"wyniki_{n}" for n, _ in RAMIONA if ...]
```

Mój wzorzec to `for\s+(...)\s+in\s+RAMIONA\s*:` — wymagał **dwukropka**.
Wyrażenie listowe dwukropka nie ma. Asercja „nie została żadna stara pętla"
przeszła, bo szukała tego samego wzorca, którym poprawiałem: nie widziała
przypadku, więc potwierdzała, że go nie ma.

**Zasada:** poprawka i sprawdzająca ją asercja nie mogą używać **tego samego**
wzorca — inaczej asercja potwierdza zasięg wzorca, nie poprawność kodu. Licz
osobno **wszystkie** wystąpienia nazwy (`RAMIONA`), porównaj z liczbą
dopasowań wzorca i przerwij, gdy się nie zgadzają. A gdy wzorzec dotyczy
składni języka, wypisz wszystkie jej formy: `for` instrukcyjny, wyrażenie
listowe, zbiorowe, słownikowe, generator, `async for`.

**Powiązane:** G12 (bramka porównująca warianty nie widzi wady wspólnej),
G17 (zgodność na wielkości niezależnej od błędu nie jest potwierdzeniem) —
trzecia odmiana tego samego: **test o zasięgu węższym niż to, co bada.**

## G20. Odpowiedź bywa we własnej starszej notatce — szukaj tam, zanim wymyślisz nową drogę

Notatka 67 postawiła wybór: **(A)** zacisnąć promień kontaktu, **(B)** celować
w płat, który binder i tak wybiera. Rekomendowała A. Tymczasem:

* promień **8 Å** — ostrzejszy niż rozważane 10 Å — był **już zmierzony**
  w notatce 33: binder skończył 24,6 Å od hotspotu;
* ta sama notatka 33 nazwała dźwignię, której nie było ani w A, ani w B:
  *„trzeba uczynić szczelinę kosztowną, a nie epitop atrakcyjniejszym"* —
  i mechanizm (`zakazane_reszty`) od tamtej pory działa w każdym biegu,
  tyle że nałożony na twarz cięcia, nie na płat ucieczki.

Czyli: rejestrując drogę A powtarzałem test, który raz przegrał, a pomijałem
wniosek, który sam wcześniej zapisałem. Rozpoznanie przyszło dopiero przy
czytaniu notatki 33 w innej sprawie (szacowanie czasu T4).

**Reguła:** zanim zarejestrujesz nową drogę, przejrzyj własne notatki pod
kątem *tej samej zmiennej*, a nie tego samego miejsca czy biegu. Grep po
nazwie nastawy (`inter_contact_distance`, `promien`) kosztuje sekundę
i w tym wypadku zmieniłby zarejestrowaną rekomendację.

**Powiązane:** G11 (mierz właściwość na tym, co działa), G13 (mierz wielkość
fizyczną zamiast spierać się o metrykę).

## G21. Sprawdź, w jakiej numeracji program czyta to, co mu podajesz

Po korekcie z notatki 65 (moje skrypty myliły numerację BindCraftu 1..351
z numeracją `cel_akt.pdb` 30..380) pozostało pytanie, którego nikt nie zadał:
a w jakiej numeracji BindCraft czyta **hotspot**, który mu podajemy? Gdyby
czytał w numeracji przenumerowanej, „209" znaczyłoby resztę 238 — a ta leży
dokładnie w środku płata 200–250, na który bindery uciekają. Cała diagnoza
notatki 67 byłaby wtedy artefaktem.

Sprawdzone wykonaniem, nie lekturą: `prep_pos("209,219,163", **pdb["idx"])`
zwraca indeksy 179/189/133, a typy reszt w tych pozycjach to **Y, F, F** —
czyli Tyr209, Phe219, Phe163 w numeracji pliku. Hotspot jest czytany
w numeracji **oryginalnej**. Diagnoza stoi.

**Reguła:** po znalezieniu jednego błędu numeracji wypisz **wszystkie** miejsca,
w których numer reszty przekracza granicę programu — w obie strony — i sprawdź
każde osobno. Korekta jednego kierunku nie mówi nic o drugim.

**Powiązane:** G17 (zgodność na wielkości nieczułej na szukany błąd to nie
potwierdzenie), G19 (poprawka i jej asercja nie mogą dzielić wzorca).

## G22. „Zmierz, co naprawdę zajmuje miejsce, zanim zaczniesz kasować wyniki"

Dysk Maca miał 35 GB wolnego i wyglądało to na problem z wynikami biegów:
pięć katalogów po 5,2 GB każdy. Odruch podpowiadał kasować stare biegi.

Pomiar pokazał co innego. W każdej paczce ściągniętej z Kaggle siedziała
kopia wag AlphaFold2 (`BindCraft/params`, 5,33 GB), bo notebook pakował całe
`/kaggle/working`. Nauka w tych katalogach ważyła 0,25–4,9 MB. MD5 potwierdziło,
że to bajt w bajt te same pliki co kopia lokalna. Skasowanie pięciu duplikatów
dało 26 GB i **nie tknęło ani jednego wyniku**.

Druga część to cache'e modeli poza projektem: ESMFold v1 16 GB
(`~/.cache/huggingface`), Boltz-2 7,6 GB (`~/.boltz`, w tym `mols.tar` obok
własnego rozpakowania, czyli dubel sam w sobie). Razem z nieużywaną mambą
i dwoma martwymi środowiskami: 58 GB odzyskane, zero utraconych danych.

**Zasada:** zanim skasujesz cokolwiek, co jest wynikiem pracy, zmierz
`du -sh` w głąb i sprawdź `md5` podejrzanie równych rozmiarów. Największe
żarłoki to prawie zawsze pobrane wagi modeli i cache'e, a nie wyniki.
Wagi są publiczne i do odzyskania, wyniki nie.

**Druga zasada, o dysku exFAT:** MSI DATAMAG ma blok alokacji 512 kB.
Plik 116-bajtowy zajmuje na nim pół megabajta. Drzewo 4802 plików ważące
1,17 GB zajmowało 5,1 GB; po spakowaniu w `.tar.gz` — 331 MB, czyli 15 razy
mniej. Drobnicę na ten dysk pakować w archiwa; luzem trzymać tylko to,
co trzeba przeglądać.

## G23. Parametr zmieniony pod sprzęt jest zmienną eksperymentu — sprawdź go na kontroli, zanim puścisz parę

Bieg `tyr209-plat` (droga C, kara za płat) miał bramkę metodologiczną bez
zarzutu: karty różniły się **wyłącznie** karą, sprawdzone na plikach
`advanced_*.json`, ziarna wspólne i wymuszone, 218 filtrów domyślnych. I był
bezwartościowy, bo **obie** karty dały 0 ukończonych trajektorii z 5.

Przyczyna nie miała nic wspólnego z pytaniem, które bieg zadawał. Binder
skrócono ze 100 do 65 reszt, bo na T4 mieści się 416 reszt, a 351 (cel) + 100
to 451. Przy 65 trajektoria nie dochodzi do progu ufności: pLDDT 0,43–0,64
zamiast 0,72–0,87 z biegu 3 na tym samym celu. Osiem i pół godziny liczenia
i trzy doby czekania w kolejce poszły na zmierzenie czegoś, czego nikt nie
pytał: że ten binder jest za krótki.

Nota 70 **zapisała** to zastrzeżenie z góry — i rozumowała, że krótszy binder
ma mniej swobody na wędrowanie, więc działa w stronę hipotezy. Rozumowanie
było w złym kierunku: krótszy binder nie wędruje mniej, tylko się nie składa.
Zastrzeżenie zapisane to nie jest zastrzeżenie sprawdzone.

Koszt sprawdzenia był śmieszny wobec kosztu niesprawdzenia: **jedna
trajektoria g0 przy długości 65** — około godziny na T4, w tej samej kolejce,
bez drugiej karty. Dałaby pLDDT 0,43 i wiadomo byłoby od razu, że pary nie
ma sensu puszczać, a kolejkę trzeba oddać TPU.

Zasada: jeśli sprzęt wymusza zmianę parametru, ten parametr przestaje być
tłem i staje się zmienną. Zanim pójdzie para kontrolowana, **jedna
trajektoria samej kontroli na nowej wartości**. Dotyczy długości bindera,
rozmiaru celu, liczby recykli, precyzji — wszystkiego, co się zmienia
„tylko po to, żeby się zmieściło".

Drugi wniosek, tańszy: kontrola, która sama padła, nie jest kontrolą. Zanim
orzeczesz cokolwiek o ramieniu badanym, sprawdź, czy ramię odniesienia w ogóle
wyprodukowało wynik. Tu akurat rejestracja to przewidziała i zablokowała
orzeczenie — dlatego P1 i P0 pozostają nieorzeczone zamiast zostać orzeczone
fałszywie. To jedyna rzecz, która w tym biegu uratowała uczciwość wyniku.

## G24. Miernik ma odtworzyć starą liczbę, zanim dotknie nowej

**Co się stało.** Do oceny biegu p10 napisałem niezależny miernik i dołożyłem mu
samotest: zanim policzy cokolwiek na nowych danych, ma odtworzyć liczby biegu 1
z notatki 67. Nie odtworzył — trzy razy pod rząd. Za pierwszym razem dlatego, że
wymyśliłem własną definicję odległości (środki ciężkości wszystkich ciężkich
atomów) zamiast odtworzyć tę z `ocen_bieg.py` (środek z CA, minimum do CA
pojedynczej reszty hotspotu). Za drugim — bo zakres już się zgadzał co do cyfry,
13,3–23,0 Å, ale agregat nie. Za trzecim okazało się, że zapisane „18,9 Å"
to **średnia**, choć wszystkie trzy notatki nazywają ją medianą; mediana tych
samych ośmiu wartości to 19,8 Å. Kanoniczne `ocen_bieg.py` drukowało medianę
i w tej samej linii dopisywało etykietę `(bieg1: 18,9)` — przeczyło samo sobie
od tygodnia.

**Dlaczego to ważne.** Liczba odniesienia nie żyje w notatce, tylko w etykietach,
tabelach i zdaniach porównawczych, które się kopiuje dalej. Raz policzona
średnią, potem nazwana medianą, przeszła do notatki 67, do warunków W1/W0
notatki 68 i do wyroku notatki 69, gdzie posłużyła do porównania ze świeżo
policzoną medianą biegu 3 — i do tego liczoną na innym zbiorze (10 struktur,
z czego 4 bramek nie przeszły, kontra 8 ukończonych). Dwie niezgodności
w jednym zdaniu. Tu nic to nie zmieniło, bo wszystkie wartości leżą daleko
powyżej progu, ale przy progu 12 Å i wyniku 19,8 kontra 18,9 to już byłoby
pytanie, czy wyrok zapadł po danych, czy po literówce w etykiecie.

**Jak stosować.** Każdy miernik, którym mam oceniać nowy bieg, dostaje tryb
`--kontrola`: przelicza stary bieg i porównuje się z liczbami, które o tym biegu
zapisano. Dopóki nie zgadza się na **wszystkich** wielkościach, nie wolno nim
oceniać nowych danych — i tak właśnie zachowuje się miernik p10, który odmawia
oceny, póki nie odtworzy pięciu liczb biegu 1. Nie wystarczy zgodność zakresu:
zakres może się zgadzać przy zupełnie innej statystyce zbiorczej. I nie wolno
sprawdzać definicji po nazwie w notatce — tylko po kodzie, który tę liczbę
wyprodukował. Szczegóły: notatka 73.

**Dopisek z tego samego wieczoru.** Ten sam samotest, puszczony godzinę później
na drugim mierniku, znalazł **identyczną pomyłkę w notatce 72** — tej, którą
napisałem dziś rano, kilka godzin przed spisaniem tej nauczki. Znowu średnia
nazwana medianą (27,87 nazwane „mediana 27,9"), plus druga liczba przepisana
zupełnie źle („mediana 19 z 21" przy prawdziwej medianie 18,0). Czyli: opisanie
błędu w nauczce nie chroni przed powtórzeniem go, bo błąd nie bierze się
z niewiedzy, tylko z tego, że liczbę przepisuje się szybciej, niż przelicza.
Chroni dopiero **kod, który odmawia działania**, póki nie odtworzy liczby
z plików. Dlatego oba mierniki mają `--kontrola` i oba kończą pracę komunikatem
„NIE uzywac", gdy się nie zgodzą — to jest ta jedyna rzecz, która zadziałała
dwa razy pod rząd.
