# 58. Rejestracja skanu hotspotów — przed obliczeniem

**6 XII 2026, wieczór.** Zapisane **przed** uruchomieniem czegokolwiek, żeby wyrok nie był
dopasowany do wyniku. Wzór: notatki 51 i 55.

## Co znalazłem na powierzchni celu, zanim wybrałem miejsca

Detekcja kieszeni metodą siatkową (LIGSITE, PSP ≥ 6 na 7 kierunków, siatka 1 Å, sonda 3 Å)
na `cel_akt.pdb` (1MS4 łańcuch A, reszty 30–380, 351 reszt):

| kieszeń | objętość | reszt wyścielających | twarz cięcia | epitop 13G9 | centrum aktywne |
|---|---|---|---|---|---|
| **1** | **85 Å³** | 26 | 0 | 5 | **6 z 6** |
| 2 | 33 Å³ | 11 | **8** | 0 | 0 |
| 3 | 28 Å³ | 13 | 0 | 0 | 0 |

Kieszeń 2 odrzucona: 8 z 11 reszt to twarz cięcia, czyli artefakt przycięcia (notatka 37).
Potwierdza to, że zakaz twarzy cięcia był potrzebny i trafnie wycelowany.

**To trzeba zapisać wprost: największa kieszeń tego celu ma 85 Å³.** Typowa kieszeń
„lekowalna" to 200–1000 Å³. Powierzchnia trans-sialidazy jest gładka. To fakt o celu,
niezależny od naszego rurociągu, i był nieznany do dziś.

## Poprawka do tego, co napisałem rano

Twierdziłem, że centrum aktywne nigdy nie było hotspotem, a `59,119,312` miesza odległe
miejsca. **Oba zdania były błędne.** Reszty 59, 119 i 312 wyścielają kieszeń 1, a CA59–CA119
to 7,2 Å — to jest hotspot kieszeni katalitycznej i był użyty w 8 biegach. Sprawdziłem to
dopiero mierząc odległości, po tym jak zapowiedziałem przeciwne.

## Czego naprawdę nie rozdzielono: miejsce od długości

| hotspot | miejsce | n traj. | i_pTM mediana | max | długości |
|---|---|---|---|---|---|
| `59,119,312` | kieszeń 1 (katalityczna) | 4 | **0,21** | 0,29 | 55–65 |
| `117,118,127` | epitop 13G9 (wypukły) | 7 | 0,17 | 0,21 | 62, 225–235 |
| `117,199,200,201,127` | epitop | 1 | 0,17 | 0,17 | 60–75 |
| `199,200,201` | epitop | 1 | 0,15 | 0,15 | 60–75 |
| `56` (PD-L1, kontrola) | — | 23 | **0,78** | 0,89 | **100** |

Kieszeń katalityczna wypada najlepiej z celów Chagas, ale **każdy jej bieg szedł przy
długości 55–65**, a jedyna działająca kontrola szła przy **100**. Międzykwartyl Proteinbase
to 82–129. Miejsce i długość są więc splecione i żaden dotychczasowy bieg ich nie rozdziela.
Długość 55–65 nie była zresztą wyborem, tylko skutkiem bramki pamięci T4.

## Dlaczego TPU, a nie GPU — odwrotnie niż wczoraj

Przy 451 resztach (351 cel + 100 binder), z pomiarów tego projektu:

| | na trajektorię | w 6,4 h |
|---|---|---|
| T4 | ~100 min | **3,8 trajektorii** |
| TPU v5e-8 | ~10,5 min | **37 trajektorii** |

Wczoraj cel miał 115 reszt i TPU dawało tylko 1,6–2,2× (nauczka G10), więc GPU wystarczał.
Tutaj cel jest trzy razy większy i przewaga 13,85× zmierzona przy 413 resztach **obowiązuje**,
bo jesteśmy dokładnie w tym zakresie. 3,8 trajektorii nie porówna trzech miejsc. GPU odpada
nie z braku kwoty, a z arytmetyki.

## Plan biegu

Jeden notatnik TPU, **długość 100 na sztywno** (jedna kompilacja XLA dla wszystkich ramion),
trzy ramiona po kolei, budżet 6,4 h, sufit 8,0 h, ~12 trajektorii na ramię:

- **A `59,119,312`** — kieszeń 1, katalityczna. Najlepsze miejsce dotychczas, pierwszy raz przy
  właściwej długości.
- **B `41,181`** — kieszeń 3. Nietknięta, zero reszt twarzy cięcia, zero epitopu.
- **C `117,118,127`** — epitop 13G9. **Kontrola długości**, nie kandydat: ten hotspot mamy przy
  62 (mediana 0,17), więc jego wynik przy 100 oddziela wpływ miejsca od wpływu długości.

Niezmienne: `cel_akt.pdb`, zakaz twarzy cięcia (65 reszt, waga 2,0, próg 14 Å), **filtry
domyślne, nierozluźnione**, ustawienia autorów (multimer, 2 sekwencje MPNN, próbkowanie modeli),
pusty MSA. Żadna sekwencja nie opuszcza maszyny.

## Warunki, deklarowane teraz

- **A1** — któreś ramię daje ≥ 1 projekt przyjęty filtrami domyślnymi → **miejsce było błędem**,
  mamy kandydata, dalej pracujemy na tym miejscu.
- **A2** — żaden projekt nieprzyjęty, ale któreś ramię ma trajektorię i_pTM ≥ 0,6 → miejsce
  pomaga, brakuje głębokości; zwiększyć liczbę trajektorii na tym jednym ramieniu.
- **B1** — ramię C (epitop przy 100) przeskakuje swoje 0,17 o ≥ 0,15 → **to długość była
  problemem, nie miejsce**; wtedy wnioski o „złym miejscu" są nieuprawnione.
- **C1** — wszystkie trzy ramiona zostają ≤ 0,35 → ani miejsce, ani długość. Przy największej
  kieszeni 85 Å³ **uznaję ten cel za nieodpowiedni dla małych binderów de novo i przestaję
  dokładać obliczenia**. Wniosek do CV brzmi wtedy: zmierzyliśmy, dlaczego nie, i wiemy kiedy
  przestać.
- **D1** — między 0,35 a 0,6 i nic nieprzyjęte → nierozstrzygnięte, żadnego wyroku.

Progi: `1_i_pTM` i `Average_i_pTM` = 0,5 (notatka 55 — raz już pomyliłem to z 0,8 dla pLDDT).

## Czego ten bieg nie rozstrzygnie

Czy cokolwiek wiąże. Notatka 56 stoi: i_pTM nie przewiduje wiązania na zmierzonych danych.
Tu służy wyłącznie jako **miara tego, czy generator w ogóle znajduje rozwiązanie** — tak jak
w kontroli PD-L1.

---

## Dopisek 07.12.2026, 07:20 — pomiar wykonany PRZED wynikami, w trakcie kolejki

Skan stoi w kolejce TPU 13,6 h, zero wyników. W tym czasie zmierzyłem
kieszenie PD-L1 (kontrola pozytywna) **tym samym** detektorem LIGSITE,
tymi samymi parametrami (siatka 1 Å, sonda 3 Å, PSP ≥ 6, próg 25 Å³).

| | PD-L1 (12 przyjętych projektów) | trans-sialidaza (0 przyjętych) |
|---|---|---|
| reszt w celu | 115 | 351 |
| kieszeni ≥ 25 Å³ | **1** | 3 |
| największa kieszeń | **37 Å³** | **85 Å³** |
| suma kieszeni | 37 Å³ | 146 Å³ |
| hotspot w kieszeni? | **NIE** (Tyr56 nie wyściela jedynej kieszeni) | tak (59, 119, 312 wyścielają kieszeń 1) |

### Co to obala

Napisałem wyżej, że największa kieszeń trans-sialidazy ma 85 Å³ wobec
typowych 200–1000 Å³ dla kieszeni lekowych, i potraktowałem to jako
prawdopodobną przyczynę porażki. **To wyjaśnienie jest martwe.** Cel, który
działa, ma kieszeń **ponad dwukrotnie mniejszą** (37 Å³), tylko jedną, a jego
jedyny działający hotspot (Tyr56) nie leży w niej wcale. Trans-sialidaza ma
pod tym względem *lepszą* powierzchnię niż PD-L1. Brak kieszeni nie może
tłumaczyć różnicy 12 : 0.

### Charakter samego hotspotu (rSASA, sąsiedzi w 12 Å, wypukłość względem środka masy)

| cel | reszta | rSASA | sąsiedzi | wypukłość |
|---|---|---|---|---|
| PD-L1 **działa** | Tyr56 | 0,23 | 289 | −2,83 |
| ramię A kieszeń1 | Asp59 | 0,31 | 289 | −0,77 |
| ramię A kieszeń1 | Tyr119 | 0,33 | 217 | −0,15 |
| ramię A kieszeń1 | Trp312 | 0,39 | 252 | +0,22 |
| ramię B kieszeń3 | Asn41 | 0,29 | 273 | −1,25 |
| ramię B kieszeń3 | Val181 | 0,21 | **337** | **−4,93** |
| ramię C epitop | Arg117 | 0,50 | 175 | **+2,93** |
| ramię C epitop | Ser118 | 0,31 | 173 | +1,65 |
| ramię C epitop | Arg127 | **0,76** | **151** | **+3,82** |

Działający hotspot to reszta **umiarkowanie zasłonięta, aromatyczna, na
gęsto obsadzonym płacie powierzchni, lekko wklęsła** — nie dziura i nie
wypustka. Najbliższym odpowiednikiem jest Asp59 (ramię A: identyczna liczba
sąsiadów, podobny rSASA). Val181 w ramieniu B jest prawdopodobnie **zbyt
zakopany** (337 sąsiadów, −4,93). Ramię C jest profilowo **najdalsze** od
tego, co działa: reszty wystające i mocno odsłonięte.

Zastrzeżenie: po stronie działającej to n = 1 reszta. Nie buduję na tym
reguły, tylko odnotowuję, w którą stronę wypadł pomiar.

### Czego to NIE zmienia

Warunki A1/A2/B1/C1/D1 **zostają bez zmian** — zostały zarejestrowane przed
obliczeniem i nie wolno ich teraz naciągać pod nową hipotezę.

### Czego to jednak uczciwie zmienia w interpretacji B1

B1 mówił: skok ramienia C o ≥ 0,15 ⇒ „problemem była długość, nie miejsce".
Po tym pomiarze ta implikacja **nie jest już jednoznaczna**. Ramię C różni
się od ramion A i B nie tylko tym, że jest kontrolą długości — jest też
jedynym ramieniem o profilu wypukłym i mocno odsłoniętym. Skok w C będzie
można przypisać długości **tylko wtedy**, gdy A lub B też podskoczą; jeśli
podskoczy samo C, równie dobrym wyjaśnieniem jest „płaski odsłonięty epitop
bije kieszeń", a tego ten skan nie rozstrzyga. Zapisuję tę dwuznaczność
teraz, przed wynikami, żeby nie dorobić jej później pod wynik.

### Prawdziwy podejrzany, który został

Zostaje różnica, której ten skan nie dotyka: PD-L1 to cały, naturalny
domenowy cel 115 reszt. `cel_akt.pdb` to **wycinek** 351 reszt z 2332,6 Å²
sztucznej wklęsłej twarzy cięcia (notatka 37), której binderowi zabraniamy,
ale którą AF2 nadal *widzi*. Testu „cały 623-resztowy enzym" nie da się
zrobić: prawo pamięci daje 723 reszty → 29,4 GiB, ponad każdą dostępną maszynę.

---

## Dopisek 2 — 07.12.2026, 17:45. Też PRZED wynikami (skan v2 w kolejce)

### Skażenie twarzą cięcia w otoczeniu kontaktowym (20 Å, promień BindCraft)

| ramię | hotspot | dist. do twarzy | reszt w 20 Å | z tego twarz cięcia | **skażenie** |
|---|---|---|---|---|---|
| A kieszeń1 | 59, 119, 312 | 8,7 Å | 157 | 24 | **15,3 %** |
| B kieszeń3 | 41, 181 | 8,9 Å | 200 | 30 | **15,0 %** |
| C epitop | 117, 118, 127 | 10,9 Å | 100 | 6 | **6,0 %** |

### Druga rzecz z tej notatki, którą obalił pomiar

Zarejestrowałem ramię B jako „kieszeń nietknięta, **bez twarzy cięcia**, bez
epitopu". Pierwsza część jest fałszywa. Opierałem ją na tym, że reszty
*wyścielające* kieszeń 3 nie zawierają twarzy cięcia — ale binder nie widzi
wyściółki kieszeni, widzi otoczenie 20 Å, a tam jest 30 reszt twarzy cięcia,
czyli **tyle samo co w ramieniu A**. Ramię B nie jest kontrolą twarzy cięcia
i nigdy nią nie było.

To drugi raz dziś, kiedy twierdzenie z tej notatki pada na pomiarze (wcześniej
historia o zbyt małej kieszeni). Oba razy twierdziłem coś, nie mierząc tej
wielkości, której dotyczyło twierdzenie.

### Co to robi z warunkiem B1

Ramię C jest teraz odmieńcem na **trzech** osiach naraz: jest wypukłe i mocno
odsłonięte, ma **najmniejsze skażenie** (6 % wobec 15 %), i jest jedynym,
które mamy już przy krótkiej długości. Skok w samym C da się wyjaśnić
długością, kształtem **albo** czystością otoczenia. B1 jest praktycznie
nieinterpretowalny, jeśli A i B nie podskoczą razem z C. Zostaje zapisany
bez zmian, ale z tą adnotacją.

### Co to robi z warunkiem C1 — i dlaczego to ograniczam

C1 mówił: wszystkie trzy ramiona ≤ 0,35 ⇒ „cel nieodpowiedni dla małych
binderów de novo, przestać palić obliczenia".

Ten wniosek byłby teraz za szeroki. Trzy ramiona **nie obejmują powierzchni
celu**: dwa mają 15 % skażenia, trzecie jest wypukłe i odsłonięte, a żadne
nie przypomina profilu działającego hotspotu PD-L1 (Tyr56: rSASA 0,23,
320 sąsiadów, lekko wklęsły, aromatyczny). Skan pyta „czy któreś z **tych
trzech** miejsc działa", nie „czy to białko da się wiązać".

**Jestem świadomy, czym jest osłabianie własnego hamulca.** Dokładnie tak
wygląda badacz, który nie chce przestać wydawać. Dlatego ograniczam to
sztywno, teraz, przed wynikiem:

> **C1 zmodyfikowany (zarejestrowany 07.12 17:45, przed wynikami):**
> jeśli wszystkie trzy ramiona ≤ 0,35, strategia „kieszeń albo epitop" jest
> uznana za martwą. Dozwolony jest **dokładnie jeden** dodatkowy bieg — na
> miejscu czystym, opisanym niżej. Jeśli i on da ≤ 0,35, **twardy stop**,
> bez dalszych dopisków i bez kolejnych wyjątków.

### Czyste miejsce, wyliczone, nigdy nietestowane

Przeszukane 114 reszt powierzchniowych (rSASA 0,10–0,55, poza twarzą cięcia).
**15 reszt ma 0,0 % twarzy cięcia w promieniu 20 Å.** Najlepiej dopasowana do
profilu Tyr56 jest Tyr209 (rSASA 0,11, 320 sąsiadów, wklęsłość −0,86).

Najlepsza spójna trójka:

| hotspot | skażenie | reszt w 20 Å | max para | aromatów |
|---|---|---|---|---|
| **Tyr209, Phe219, Phe163** | **0,0 %** | 139 | 11,9 Å | **3 / 3** |

Trzy aromaty, zero twarzy cięcia, zwarty płat. To jedyne miejsce na tym celu
o charakterze działającego hotspotu PD-L1.

### Uczciwe zastrzeżenie biologiczne

Tyr209 **nie jest centrum aktywnym** (35, 59, 230, 245, 314, 342). Binder tam
nie zahamuje enzymu — będzie binderem, nie inhibitorem. Ten bieg nie jest więc
kandydatem na lek. Jest **rozstrzygnięciem diagnostycznym**: oddziela „nasz
potok nie potrafi wiązać tego białka" od „nasz potok nie potrafi wiązać jego
centrum aktywnego". Jeśli Tyr209 zadziała, a kieszeń katalityczna nie, wynikiem
projektu jest zdanie o trudności centrum aktywnego, nie o narzędziu — i to
zdanie jest warte zapisania.
