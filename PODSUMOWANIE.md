# Podsumowanie projektu: binder przeciw trans-sialidazie T. cruzi

Stan na **25 XI 2026**. Pisane po domknieciu obliczen, zeby wynik nie
zginal razem z pamiecia sesji. Trzy pliki trzymaja calosc:

- **PODSUMOWANIE.md** (ten) - co robilismy, co wyszlo, gdzie stoimy
- **NAUCZKI.md** - bledy i wnioski metodyczne, czyli najcenniejsza rzecz
- **NAJLEPSZE_BIALKA.md** - konkretne projekty: sekwencje, miejsce, mechanizm
- `notatki/01..41` - dziennik dzien po dniu, zrodlo wszystkich liczb

---

## 1. Choroba i cel

**Choroba Chagasa**, pasozyt *Trypanosoma cruzi*. 6-7 mln zarazonych,
~10 000 zgonow rocznie, **ponizej 1% dostaje rozpoznanie na czas**, ~70%
zarazonych nie wie o tym. Konczy sie kardiomiopatia i niewydolnoscia serca.

**Istniejace leki (benznidazol, nifurtimoks) nie leczą fazy przewleklej.**
Badanie BENEFIT (2 854 pacjentow, 5,4 roku): benznidazol wyczyscil pasozyta
u 66,2% wobec 33,5% w placebo (p < 0,001), ale **twardy wynik kliniczny
27,5% vs 29,1%, HR 0,93, p = 0,31**. Zabicie pasozyta po latach nie ratuje
serca. Do tego 40-50% pacjentow ma skutki uboczne, lek jest teratogenny,
a kuracja trwa 40-80 dni. **Czyli potrzeba nowego leku jest realna.**

**Cel czasteczkowy: trans-sialidaza (TS).** Pasozyt nie umie sam
syntetyzowac kwasu sialowego, wiec **krada go gospodarzowi** - TS przenosi
kwas sialowy z bialek gospodarza na wlasna powierzchnie. Bez tego pasozyt
nie wchodzi do komorek i jest widoczny dla ukladu odpornosciowego.
TS jest tez bezposrednio toksyczna dla serca i ukladu nerwowego.

**Struktura:** 1MS4 lancuch A, reszty 30-380 (351 reszt) - przyciete tak,
zeby zachowac sciany kieszeni katalitycznej. Pelny opis w
`~/bialka-env/chagas/cele/cel_akt.json`.

**Dwa mozliwe miejsca ataku:**

| miejsce | reszty (1MS4) | wkleslosc (centyl) | problem |
|---|---|---|---|
| kieszen katalityczna | 35, 59, 230, 245, 314, 342 | **98,6** | gleboka i waska - binder bialkowy sie nie zmiesci |
| epitop 13G9 | 115-128, 171, 199-201, 248, 311, 312 | 14,0 | plaski - trudno zrobic mocny interfejs |

**Dlaczego epitop 13G9 to dobry cel:** 13G9 to przeciwcialo neutralizujace
o KD 0,72 nM. Jego epitop otacza **ruchliwa petle Tyr119**, ktorej nie
widac w szesciu strukturach krystalicznych - jest za ruchoma. 13G9 dziala
przez **unieruchomienie tej petli**, nie przez zatkanie kieszeni. Czyli
istnieje dowod, ze blokada z tego miejsca dziala.

---

## 2. Co zrobilismy

Rurociag: **BindCraft** (projektowanie szkieletu przez AF2 backprop) ->
**ProteinMPNN** (sekwencje na szkielet) -> **AF2 multimer** (walidacja) ->
**Rosetta** (fizyka interfejsu).

Zasoby: MacBook 16 GiB (bez GPU NVIDIA), darmowe TPU na Kaggle, ~12 USD
na Modalu. **Zero pieniedzy na mokre doswiadczenia.**

Liczby na koniec:

- **7 szkieletow** przeszlo przez bramke trajektorii
- **140 sekwencji** (20 na szkielet) z ProteinMPNN
- **140 predykcji AF2 multimer**, po 2 modele = 280 predykcji, ~6 min kazda
- **5 projektow** przebilo i_pTM 0,50
- **8 czolowych** przepuszczonych przez Rosette z FastRelax
- **14 h TPU** na osobny eksperyment (kara za niewlasciwa twarz) - zero wyniku
- **0 projektow** przeszlo **wszystkie** filtry BindCraftu

---

## 3. Co wyszlo

### Najlepszy projekt

`ts_chagas_g0_l62_s655780_mpnn8`, 62 reszty, wiazka helikalna.
i_pTM 0,745, a przede wszystkim: **jego dwa modele AF2 stawiaja go w tym
samym miejscu z dokladnoscia 1,6 A** - najlepiej z calej osmiorki
(notatka 47). Sekwencja i szczegoly w **NAJLEPSZE_BIALKA.md**.

Fizyka interfejsu na pozie z walidacji AF2, po **4 powtorzeniach**
relaksacji (pojedynczy pomiar niesie +-3 kcal - notatka 48):

| miara | **mpnn8** | 13G9 (KD 0,72 nM) | LCB1 (de novo, dziala) |
|---|---|---|---|
| dG | **-41,07 +- 3,33** | **-38,34 +- 1,44** | -69,84 +- 3,07 |
| dSASA (A^2) | 1839,6 +- 85,4 | 1809,0 +- 56,8 | 1919,8 +- 29,3 |
| dopasowanie SC | 0,56-0,61 | 0,49-0,56 | 0,69-0,72 |

**Energia i powierzchnia sa statystycznie nieodroznialne od prawdziwego
przeciwciala neutralizujacego** (Welch t = -1,51, nieistotne), przy
nieco lepszym dopasowaniu ksztaltu. LCB1 zostaje o ~29 kcal przed nami
i to roznica istotna.

**Zastrzezenie:** nasza struktura jest **przewidziana**, a dwie
odniesienia to **krysztaly**. Model moze dac interfejs wyidealizowany -
to najprawdopodobniejsze wyjasnienie tak dobrego wyniku. Rozstrzygnie
tylko pomiar. Notatka 49.

### Trafia we wlasciwe miejsce

Policzone kontakty (4,5 A) na zrelaksowanych strukturach: **7 z 10 reszt
celu, ktorych dotyka nasz najlepszy projekt, lezy w epitopie 13G9**,
i **jedna z nich to Tyr119** - dokladnie ta reszta, ktorej unieruchomienie
jest mechanizmem dzialania 13G9. To nie byl przypadek hotspotu: hotspoty
podawalismy jako 117/118/127, a binder sam wybral 119, 122, 201, 248,
311, 312.

Drugi szkielet (`g1_l67_s874507`), ktory ma o 36% wiekszy interfejs
i lepsze dG, **siada w zupelnie innym miejscu** - 48, 49, 50, 107, 109,
237, 238, 273, 301, 302, **zero pokrycia z epitopem**. Czyli wiekszy
interfejs nie jest lepszy, jesli jest w niewlasciwym miejscu.

---

## 4. Gdzie stoimy i czego nie ma

**Czego NIE mamy:**

- zadnego pomiaru doswiadczalnego - wszystko to przewidywania
- zadnego projektu przechodzacego pelny zestaw filtrow BindCraftu
- energii i powierzchni na skali prawdziwych binderow (jestesmy na 38-44%)
- drogi do laboratorium: wycena Adaptyv to **minimum 20 bialek x 199 USD
  = 3 980 USD** (3 184 USD ze znizka za publiczne udostepnienie). Reklamowe
  "od 99 USD za bialko" jest nieosiagalne przy malym zamowieniu.

**Czego nie bylo nigdy:** choroba Chagasa **nie byla tematem zadnego
z pieciu wyzwan Proteinbase** (EGFR, TNF-alfa, GLP1R, TfR1, KRAS G12D).
Ten projekt od poczatku nie mial drogi do zmierzenia. Folder
`05_zgloszenie/` jest pusty i taki zostanie.

**Co ma droge:** zgloszenie **KRAS G12D pMHC** z 9 XI 2026 (projekt
`Bialka 5`, folder `05_zgloszenie/FINAL/`): 20 sekwencji, scieżka Open
track, bez oplat. Walidacja do 7 XII, wyniki **na poczatku stycznia 2027**.
Historycznie testowano 2 223 z 25 490 zgloszonych projektow (<9%),
potwierdzonych binderow 215. Czyli szansa na pomiar jest mala, ale
**niezerowa i to jedyna, ktora mamy.**

---

## 5. Co jest naprawde warte czegos

Nie bialka. **Wnioski metodyczne** - zwlaszcza te, ktore powtorzyly sie
na dwoch niezaleznych celach (Chagas i KRAS). Pelna lista w
**NAUCZKI.md**, ale trzy najwazniejsze:

1. **Szkielet, nie sekwencja, decyduje o wszystkim** - o trafieniach,
   o wielkosci interfejsu, o miejscu wiazania. Zmierzone trzy razy,
   na dwoch celach.
2. **Mediana szkieletu nie przewiduje trafien - przewiduje je rozrzut.**
   Nasz zwycieski szkielet ma szosta z siedmiu median.
3. **i_pTM sledzi POZE, nie pewnosc.** Zmierzone na LCB1 i LCB3 wzgledem
   krystalu: i_pTM 0,846 to 0,83 A od prawdy, a 0,102 to **41,7 A**, czyli
   inna strona bialka. Dzieki temu wiadomo, co znaczy wynik naszych
   projektow - i dzieki temu upadla teza, ze filtr BindCraftu jest zle
   wykalibrowany (NAUCZKI punkt F, notatka 44). Filtr dziala prawidlowo.

---

## 6. Gdzie co lezy

```
~/bialka-env/chagas/
  cele/cel_akt.json                       definicja celu, epitop, miejsce aktywne
  walidacja_multimer.csv                  280 wierszy: 140 sekwencji x 2 modele
  walidacja_multimer_szkielet.py          skrypt walidacji (kolejnosc po szkielecie)
  mpnn_szostka/robocze/*.pdb              140 struktur z MPNN
  mpnn_szostka/zrel_multimer/*_rel.pdb    zrelaksowane struktury czolowki
  mpnn_szostka/rosetta_czolowka_multimer.csv   8 czolowych, pelna fizyka
  kontrola_denovo/                        kontrola LCB1 (7JZU) - AF2 i Rosetta
  tpu_zakaz_A/, tpu_zakaz_B/              dwa biegi TPU, eksperyment z kara

/Volumes/MSI DATAMAG/Projekty MSI/Bialka 6/
  PODSUMOWANIE.md  NAUCZKI.md  NAJLEPSZE_BIALKA.md
  notatki/01..41                          dziennik, zrodlo liczb
```

---

# Dopisek 1 XII 2026: zewnetrzna ocena naszych bialek

Po raz pierwszy w tym projekcie porownalismy nasze projekty z bialkami,
ktore ktos **naprawde zmierzyl w laboratorium** (Proteinbase / Adaptyv
Bio: 4280 bialek, 2783 wiazace, 14712 pomiarow BLI/SPR).

## 1. Zadna miara obliczeniowa nie dziala dobrze (notatka 50)

W obrebie jednego celu zadna miara w powszechnym uzyciu nie przekracza
**AUC 0,65**. i_pTM daje 0,59-0,63. To tlumaczy odsetki trafien w
zawodach Adaptyv (EGFR 2,5%, Nipah 9,3%). Nasz caly ranking chagasowy
byl zbudowany na i_pTM, czyli na mierze o zdolnosci rozdzielania ~0,6.

Pooled AUC jest pulapka: esmfold2_ptm daje 0,768 na calym zbiorze i
**0,555** w obrebie celu. Na jednym celu i jednej rodzinie metod
esmfold_plddt spada z 0,720 do **0,498** — czyli do zera wiedzy.

## 2. Nasze wlasne kryterium tez nie dziala (notatka 52)

Zgodnosc pozy miedzy dwoma modelami AF2: **AUC 0,562, p = 0,122**
na 120 zmierzonych projektach PD-L1. Trzy z czterech zarejestrowanych
z gory warunkow zabicia tezy spelnione. Nie jest to miara wiazania.

## 3. Nasze projekty sa gorsze niz 94% tego, co poszlo do pomiaru

To najwazniejsza liczba z tego porownania.

| | mediana RMSD miedzy modelami AF2 | powyzej 20 A |
|---|---|---|
| zmierzone projekty (n=120) | **0,54 A** | **5,8%** |
| nasza czolowka (n=8) | **27,3 A** | **75%** |

Szesc z naszych osmiu projektow jest poza 95. centylem rozkladu
zmierzonych bialek, cztery poza calym rozkladem. **mpnn8 (1,6 A) i
mpnn9 (4,8 A) sa jedynymi dwoma, ktore mieszcza sie w normalnym
zakresie.**

Nie znaczy to, ze mpnn8 wiaze — zadna z miar, ktore mamy, tego nie
powie (punkty 1 i 2). Znaczy, ze **mpnn8 jest jedynym naszym projektem,
ktory nie jest od razu dyskwalifikowany przez niezgodnosc modeli**,
a pozostalych szesciu nie ma sensu rozpatrywac dalej.

## Co z tego wynika praktycznie

- Lista do zamowienia (`05_zgloszenie/do_pomiaru_gdyby_byla_okazja.fasta`)
  powinna byc czytana jako: mpnn8 i mpnn9 — reszta poza zakresem.
- Nie ma sensu dalej ulepszac rankingu istniejacych projektow. Miary,
  ktorymi rankujemy, maja AUC ~0,6; przestawianie kolejnosci takimi
  miarami to szum.
- Jesli cokolwiek ma poprawic te prace, to nie lepszy filtr, a lepsze
  szkielety — takie, przy ktorych dwa modele AF2 sie zgadzaja, bo takie
  sa wszystkie bialka, ktore ktos uznal za warte zamowienia.

## 4. Dopisek 2 XII 2026: drugi, niezalezny dowod na to samo (notatka 53)

Helikalnosc binderow, policzona tym samym kodem na obu zestawach.
Zmierzone projekty PD-L1 leza w waskim pasmie **0,564-0,867**
(90% miedzy 0,70 a 0,87). Nasze:

| projekt | helikalnosc | centyl | zgodnosc poz (centyl) |
|---|---|---|---|
| **mpnn8** | 0,84 | **90,0** | 72,5 |
| mpnn9 | 0,74 | 15,8 | 80,8 |
| mpnn17 | 0,83 | 85,8 | 100,0 |
| mpnn11 | 0,83 | 85,8 | 100,0 |
| mpnn18 | 0,70 | 4,2 | 95,8 |
| mpnn6 | 0,70 | 4,2 | 100,0 |
| mpnn7 | 0,34 | **ponizej rozkladu** | 98,3 |
| **mpnn2** | 0,55 | **ponizej rozkladu** | 100,0 |

Te dwie miary **nie koreluja ze soba** (r = -0,053) — sa niezalezne.
A daja ten sam wynik: **mpnn8 jest jedynym naszym projektem w normie na
obu, a mpnn2 (nasz wieloletni faworyt) jest poza rozkladem na obu.**

Dwie hipotezy wyjasniajace upadly po drodze: dlugosc bindera nie
tlumaczy niezgody poz (r = +0,063), a kartki beta nie ma ani u nas,
ani u nich (0% projektow z nitka >= 0,10 w obu zestawach).

**Zadna z tych miar nie przewiduje wiazania** (helikalnosc AUC 0,533,
p = 0,54; zgodnosc poz AUC 0,562, p = 0,12). To miary normalnosci,
nie skutecznosci.

### Prog, ktory z tego wynika dla nowych projektow

Odrzucac projekty poza pasmem zmierzonych bialek:
**helikalnosc 0,70-0,87, zgodnosc poz < 5 A, dlugosc 95-130 aa.**
Nie dlatego, ze to przewiduje wiazanie — dlatego, ze wszystko, co
ktokolwiek zmierzyl, miescilo sie w tym pasmie, a nasze projekty
w wiekszosci nie.

---

## Stan zewnetrzny, sprawdzony 2 XII 2026 (proteinbase.com)

**Konkurs Anthropic × Adaptyv: wszystkie piec wyzwan ZAMKNIETYCH dla zgloszen.**
Ostatnie (Challenge 5, KRAS G12D pMHC) zamknelo sie 9 XI. Nie ma czego
zglaszac i nie bedzie — konkurs nie otwiera nowych okien.

Harmonogram, ktory zostal:
- **do 7 XII 2026** — walidacja eksperymentalna wybranych projektow w laboratorium
- **poczatek I 2027** — publikacja wynikow na Proteinbase

Czyli **do stycznia nie ma zadnej akcji** po naszej stronie. Nie ma sensu
sprawdzac Proteinbase czesciej niz raz na kilka tygodni.

Piec wyzwan konkursu to bylo: EGFR, TNF-alfa, GLP1R, TfR1, KRAS G12D pMHC.
**Chagas (trans-sialidaza) nie byl wyzwaniem konkursowym** — to nasz wlasny
projekt, rownolegly. Konkursowe bylo wyzwanie 5 (KRAS G12D pMHC).

Klucz Kaggle (`~/.kaggle/access_token`): zgloszenia zamkniete, wiec klucz
jest **niepotrzebny**. Nie wygaszam go sam, bo to zmiana w ustawieniach
konta Antoniego — do zrobienia jednym klikiem na kaggle.com/settings
(Revoke API token). Plik lokalny ma chmod 600 i nigdy nie trafil do zadnego
pliku projektu.

Dla kalibracji oczekiwan — skuteczność wczesniejszych konkursow Adaptyv
(oficjalne liczby ze strony):

| konkurs | testowanych | trafien |
|---|---|---|
| EGFR 1 (2024) | 201 | **2,5%** |
| EGFR 2 (2024/25) | 400 | **14%** |
| Nipah (2025/26) | 1200 | **9,3%** |
| RBX1 (2026) | 322 | **2,8%** |

Mediana okolo 6%. Przy kilku naszych projektach w tescie oczekiwana liczba
trafien jest **znacznie mniejsza od jednego**. To nie pesymizm, to arytmetyka
i tak wyglada ta dziedzina dla wszystkich uczestnikow.

---

## 5 XII 2026: żadna miara obliczeniowa nie przewiduje wiązania (notatki 55–56)

Zestawienie wszystkiego, co sprawdziliśmy na **zmierzonych w laboratorium**
danych — 120 projektów PD-L1 z Proteinbase, 60 wiążących, 60 niewiążących:

| miara | AUC | p | nasze projekty Chagas |
|---|---|---|---|
| pTM max | 0,625 | 0,019 | — |
| liczba kontaktów | 0,613 | 0,032 | — |
| długość bindera | 0,600 | 0,058 | **poza rozkładem** (57–73 aa) |
| **i_pTM max** (filtr BindCrafta) | **0,593** | **0,079** | **poza rozkładem** (0,14 vs 0,87) |
| pLDDT max | 0,569 | 0,195 | — |
| zgodność pozy | 0,562 | 0,244 | **poza rozkładem** |
| helikalność | 0,533 | 0,537 | **poza rozkładem** |
| pokrycie styku | 0,505 | 0,924 | — |

Próg Bonferroniego dla 10 miar to p < 0,005. **Nie przechodzi go żadna.**

Wcześniej, notatka 50: 11 miar z kolumn Proteinbase, **żadna powyżej
AUC 0,65**. Razem: **19 miar, zero predyktorów.**

### Co z tego wynika, powiedziane wprost

1. **Nie da się przewidzieć obliczeniowo, czy zaprojektowane białko się
   zwiąże.** Nie my tego nie umiemy — nikt, bo testowaliśmy miary kanoniczne,
   te same, których używa całe pole, na danych wyprodukowanych przez Google
   DeepMind i zmierzonych przez Adaptyv.
2. **Filtry BindCrafta nie filtrują.** Próg i_pTM ≥ 0,5 przepuszcza 89 %
   zmierzonych projektów, a z 13 odrzuconych 4 wiążą. Pozytywna kontrola
   LCB1 (sub-nM KD) też nie zdaje.
3. **To, co te miary mierzą, to NORMALNOŚĆ, nie skuteczność.** Mówią „to
   wygląda jak projekty, które ludzie wysyłają do pomiaru". Nasza pula
   Chagas nie wygląda — na trzech niezależnych miarach jednocześnie.
4. **Dlatego liczy się liczba prób, nie jakość rankingu.** Skuteczność
   konkursów Adaptyv to 2,5–14 %, mediana ~6 %. Przy 7 szkieletach
   oczekiwana liczba trafień jest znacznie poniżej jednego — i żaden
   lepszy filtr tego nie naprawi, bo lepszego filtra nie ma.

## 6 XII 2026 — pozytywna kontrola PD-L1: rurociąg działa (notatka 57)

Bieg `aquari5/kontrola-pdl1-gpu` na darmowym Kaggle T4×2, dwie niezależne repliki na
rozłącznych ziarnach, 4 h 32 min na kartę, 12 trajektorii. Wyrok wobec warunków
zarejestrowanych w notatce 55 przed obliczeniem: **warunek A**.

| | PD-L1 | Chagas |
|---|---|---|
| i_pTM trajektorii, mediana | **0,79** (0,49–0,89) | **0,18** (0,15–0,29) |
| trajektorie ≥ 0,5 | 11 z 12 | 0 z 7 |
| przyjęte filtrami domyślnymi | **8** | **0** |

Zabezpieczenie: cel 115 reszt (PD-L1), 218 filtrów zero różnych od domyślnych, pliki
`advanced_g0/g1.json` identyczne bajt w bajt, ustawienia autorów nietknięte.

**Co z tego wynika.** Różnicy nie da się już przypisać BindCraftowi, AF2 z pustym MSA,
naszym filtrom ani karcie T4. Trzy tygodnie zdań o „naszej puli" były zdaniami o celu
i wybranym miejscu, nie o narzędziu.

**Czego z tego nie wynika.** Że tamte osiem wiąże. Notatka 56 stoi niewzruszona: na 120
zmierzonych projektach PD-L1 i_pTM nie przewiduje wiązania. i_pTM mierzy tu sprawność
przyrządu, nie szansę wiązania.

**Potwierdzone niezależnie.** Bieg TPU (`aquari5/kontrola-pdl1`, COMPLETE 6 XII 16:47,
6,80 h kwoty) dał na innym sprzęcie i innych ziarnach **tę samą medianę i_pTM: 0,77**
(zakres 0,58–0,86, 11 z 11 trajektorii ≥ 0,5, 4 przyjęte). Razem oba biegi: **23 trajektorie,
wszystkie ≥ 0,49, 12 przyjętych projektów.** Najlepszy projekt całej kontroli jest z TPU:
i_pTM 0,86, pLDDT 0,93, i_pAE 0,17, ΔG −75,0. To powtórzony wynik, nie jednorazowy.

**Pomyłka zapisana (G10).** Zapowiedziałem ~100 trajektorii na TPU, wyszło 11. Przewaga
13,85× była mierzona przy 413 resztach; przy 115 resztach to 1,6–2,2× (20,2 min na
trajektorię wobec 32–45 min na T4), bo MPNN i walidacja idą na CPU tak samo na obu maszynach.

**Następny krok** to miejsce na celu, nie rurociąg: inny hotspot, miejsce poza centrum
aktywnym, albo cel nieprzycięty (623 reszty — ale po pomiarze prędkości, nie po założeniu).

## 14 XII 2026 — droga C (kara za płat): nierozstrzygnięta, bo padła kontrola (notatki 70–71)

Bieg `aquari5/tyr209-plat` na T4×2, para różniąca się **wyłącznie** karą (sprawdzone na
plikach `advanced_*.json`, ziarna wspólne wymuszone, 218 filtrów domyślnych). COMPLETE
14 XII 04:53 po 8,48 h.

**Obie karty dały 0 ukończonych trajektorii z 5.** pLDDT 0,43–0,64 zamiast 0,72–0,87
z biegu 3 na tym samym celu. Zgodnie z klauzulą zapisaną w notatce 70 przed obliczeniem:
P1 i P0 **nieorzeczone**, a kary **nie wolno** oskarżyć o zabicie zwijania, bo karta bez
kary padła tak samo.

**Przyczyna to długość bindera, nie kara.** Skrócono go ze 100 do 65 reszt, żeby zmieścić
się na T4 (416 reszt = 9,74 GiB przy suficie ~10 GiB na alokację; 351 + 100 = 451 się nie
mieści). Sprzęt odpada jako wyjaśnienie: kontrola PD-L1 na tej samej karcie T4 przy długości
100 zwinęła 6 + 6 trajektorii. Cel sprawdzony atomowo — współrzędne identyczne co do bajtu
z biegiem 3. **Droga C nie jest testowalna na T4**: długość, która się mieści, nie zwija się;
długość, która się zwija, nie mieści.

**Pomiar opisowy na 10 odrzuconych strukturach** (nie jest werdyktem, bo pLDDT 0,43–0,64 to
położenie kłębka, nie białka): mechanizm kary działa bezwyjątkowo — reszt płata w styku
mediana 5,0 → **0,0**, zero na 5 z 5 struktur. Ale binder nie poszedł na hotspot, tylko
**dalej**: 19,2 Å → 32,7 Å, na **twarz cięcia**. W biegu 1 kara stała na twarzy i binder
siedział na płacie; teraz odwrotnie. Dwa zlewy wymieniają się miejscami.

Liczby przeliczone niezależnie na Macu inną implementacją (`cKDTree`) — zgodność co do
ostatniej cyfry na 10 pozycjach.

## 14 XII 2026 — droga A ruszyła po 48 h kolejki; dwie liczby odniesienia sprostowane (notatki 73, 72)

Bieg TPU `skan-hotspotow` (droga A, cutoff kontaktu 10 Å zamiast 20 Å) wystartował
14.12 o 19:17 po **48 godzinach** w kolejce — poprzedni rekord tego projektu to
25 h. Limit 8,5 h, więc koniec około 03:45, przed terminem. Bieg GPU `pdl1-kara`
(nota 72) nadal czeka, 9,8 h kolejki.

Przy pisaniu mierników do oceny obu biegów dołożyłem im samotest: zanim dotkną
nowych danych, mają odtworzyć liczby zapisane o biegach wcześniejszych.
**Oba samotesty wykryły błąd.** W notatkach 67–69 liczba odniesienia „18,9 Å"
okazała się średnią, choć wszystkie trzy notatki nazywają ją medianą (mediana to
19,8 Å) — sprostowanie w nocie 73. W nocie 72, napisanej tego samego ranka,
dokładnie ta sama pomyłka plus druga liczba przepisana źle — sprostowanie
dopisane do noty 72. Żaden wydany wyrok się przez to nie zmienia, bo wszystkie
wartości leżą daleko od progów; zmienia się próg warunku M2 (≤ 9,0 zamiast
≤ 9,5 reszt) i dokładność porównań między biegami. Nauczka **G24**.
