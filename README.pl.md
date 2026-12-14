# Binder de novo przeciw trans-sialidazie *T. cruzi* — kampania, która się nie udała, opisana

Sześciotygodniowa, jednoosobowa kampania projektowania białek przeciw celowi
choroby Chagasa — **trans-sialidazie (TS)** — prowadzona na laptopie i darmowych
akceleratorach w chmurze.

**Nie powstał zwalidowany binder.** Nic tutaj nie zostało zmierzone w mokrym
laboratorium. Powstał natomiast kompletny, datowany zapis tego, **dlaczego** się
nie udało: dwadzieścia cztery ponumerowane nauczki metodyczne i siedemdziesiąt
trzy notatki rejestrowane przed obliczeniem — z czego kilka przeczy temu, w co
autor wtedy wierzył, a dwie prostują błędy rachunkowe znalezione we własnych
notatkach tego repozytorium.

Ten zapis jest produktem. Białka nie są.

---

## Po co to publicznie

Negatywne wyniki małych projektów obliczeniowych prawie nigdy nie są spisywane,
więc te same błędy popełnia się prywatnie, po wielokroć. Trzy rzeczy są tu warte
czyjegoś czasu:

1. **Ustalenia mechanistyczne sprawdzalne w kodzie źródłowym**, a nie
   wywnioskowane z wyjścia — przede wszystkim dlaczego wskazanie „hotspotu"
   w BindCrafcie **nie wymusza** miejsca wiązania (ustalenie 3).
2. **Katalog błędów wraz z pomiarem, który każdy z nich zdemaskował** —
   [`NAUCZKI.md`](NAUCZKI.md) w oryginale, [`LESSONS.md`](LESSONS.md) po
   angielsku. Każdy wpis mówi, w co wierzono, co zmierzono i co się przez to
   zmieniło.
3. **Rejestracja warunków przed obliczeniem, w projekcie hobbystycznym.**
   Warunki sukcesu i porażki spisywano przed każdym biegiem — razem z wynikiem
   **nierozstrzygniętym**. Jeden bieg wyszedł nierozstrzygnięty i tak został
   zgłoszony, zamiast zostać przeinterpretowany
   ([notatka 71](notatki/71_wyrok_kara_na_plat.md)).

---

## Cel i dlaczego akurat on

Choroba Chagasa: 6–7 mln zarażonych, ~10 000 zgonów rocznie, **poniżej 1 %
rozpoznań na czas**. Dwa zarejestrowane leki nie leczą fazy przewlekłej —
badanie BENEFIT (2 854 pacjentów, 5,4 roku) pokazało, że benznidazol czyści
pasożyta u 66,2 % wobec 33,5 % na placebo (p < 0,001), a twardy wynik kliniczny
wyszedł 27,5 % wobec 29,1 % (HR 0,93, p = 0,31). Zabicie pasożyta po latach nie
ratuje serca.

*T. cruzi* nie umie syntetyzować kwasu sialowego, więc go **kradnie**:
trans-sialidaza przenosi kwas sialowy z glikoprotein gospodarza na powierzchnię
pasożyta. Bez tego pasożyt ani nie wchodzi do komórek, ani nie ukrywa się przed
układem odpornościowym.

Cel: **1MS4 łańcuch A, reszty 30–380** (351 reszt), przycięte tak, by zachować
ściany kieszeni katalitycznej.

| miejsce | reszty (1MS4) | wklęsłość (centyl) | problem |
|---|---|---|---|
| kieszeń katalityczna | 35, 59, 230, 245, 314, 342 | **98,6** | głęboka i wąska — binder białkowy się nie zmieści |
| epitop 13G9 | 115–128, 171, 199–201, 248, 311, 312 | 14,0 | płaski — trudno o mocny interfejs |

Epitop 13G9 wybrano, bo **13G9 to przeciwciało neutralizujące o KD 0,72 nM,
które działa przez unieruchomienie ruchliwej pętli Tyr119**, a nie przez zatkanie
kieszeni. Istnieje więc dowód, że blokada z tej powierzchni działa.

---

## Rurociąg i zasoby

**BindCraft** (halucynacja przez backprop AF2) → **ProteinMPNN** (sekwencje) →
**AF2-multimer** (walidacja) → **Rosetta** (fizyka interfejsu).

MacBook, 16 GiB, bez karty NVIDIA. Darmowa kwota Kaggle: TPU 20 h/tydzień,
GPU 30 h/tydzień. ~12 USD kredytu na Modalu. **Zero budżetu na mokrą walidację.**

Wszystkie biegi AF2 szły z **pustym MSA**; żadna zaprojektowana sekwencja nie
trafiła do publicznego serwera MSA ani do BLAST-a.

---

## Ustalenia

### 1. O wszystkim decyduje szkielet, nie sekwencja

Miejsce wiązania, wielkość interfejsu i trafienia ustala zhalucynowany szkielet;
dwadzieścia sekwencji ProteinMPNN na szkielet nie rusza żadnej z tych rzeczy.
Zmierzone trzy razy, na dwóch niezależnych celach.

### 2. i_pTM śledzi pozę, nie pewność

Wykalibrowane na kryształach LCB1 i LCB3: **i_pTM 0,846 to 0,83 Å od prawdy,
a i_pTM 0,102 to 41,7 Å** — druga strona białka. To obaliło własną tezę autora,
że filtr i_pTM BindCraftu jest źle wykalibrowany. Filtr działa prawidłowo.

### 3. Wskazany hotspot to podpowiedź, nie ograniczenie

W `colabdesign/af/loss.py::_loss_binder` strata kontaktu międzyłańcuchowego liczy
się wyłącznie względem reszt hotspotu — ale domyślne
`inter_contact_distance` BindCraftu to **20,0 Å**, a `get_con_loss` nasyca się,
gdy tylko `num = 2` reszty bindera są *prawdopodobnie* bliżej niż ten próg.

Binder siedzący **19 Å dalej** spełnia ten warunek w całości. Dokładnie to się
stało: osiem z ośmiu projektów zbiegło się na konkurencyjnym zasadowym płacie,
mediana ~19 Å od wskazanego hotspotu, **0 z 8 go dotyka**. To samo ustawienie na
PD-L1 trafia w hotspot 19 razy na 19 — bo PD-L1 nie ma konkurencyjnego płata,
który wygrałby ten handel.

**Strata hotspotu jest składnikiem sumy, nie ograniczeniem. Optymalizator ją
wymienia na coś innego.**

### 4. Kontrola dodatnia rozstrzyga, czy winny jest rurociąg, czy cel

Ten sam rurociąg na PD-L1 daje przyjęte projekty 4,6 Å od hotspotu, 19/19
trafień, i_pAE 0,15. Na tym celu: 0 przyjętych, ~19 Å, 0/8. Porażka jest
**swoista dla celu**, nie dla rurociągu. Kontrolę dodatnią puszcza się
pierwszego dnia ([nauczka G9](NAUCZKI.md)).

### 5. Żadna miara obliczeniowa nie przewidziała zmierzonego wiązania

Sprawdzone dwa razy, niezależnie, na publicznych zbiorach z pomiarami. Własne,
ręcznie zbudowane kryterium też nie zadziałało. To ustalenie podkopuje resztę
projektu najmocniej ze wszystkich — i dlatego jest zgłoszone, a nie schowane.

### 6. Ten projekt nigdy nie miał drogi do pomiaru

Chagas nie był tematem żadnego z pięciu wyzwań Proteinbase (EGFR, TNF-α, GLP1R,
TfR1, KRAS G12D), a komercyjna walidacja kosztuje minimum
**20 białek × 199 USD = 3 980 USD**. Reklamowe „od 99 USD za białko" jest
nieosiągalne przy małym zamówieniu. Rozpoznanie tego **zanim** poszło więcej
obliczeń samo w sobie było wynikiem.

---

## Najlepszy projekt i zastrzeżenie do niego

`ts_chagas_g0_l62_s655780_mpnn8`, 62 reszty, wiązka helikalna, i_pTM 0,745.
Jego dwa modele AF2 zgadzają się co do umiejscowienia z dokładnością **1,6 Å** —
najlepiej z całej ósemki finalistów.

Fizyka interfejsu na pozie z walidacji AF2, po **czterech** powtórzeniach
FastRelax (pojedynczy pomiar niesie ±3 kcal):

| miara | **mpnn8** | 13G9 (KD 0,72 nM) | LCB1 (de novo, działa) |
|---|---|---|---|
| dG | **−41,07 ± 3,33** | **−38,34 ± 1,44** | −69,84 ± 3,07 |
| dSASA (Å²) | 1839,6 ± 85,4 | 1809,0 ± 56,8 | 1919,8 ± 29,3 |
| dopasowanie kształtu | 0,56–0,61 | 0,49–0,56 | 0,69–0,72 |

Energia i zakryta powierzchnia są statystycznie nieodróżnialne od prawdziwego
przeciwciała neutralizującego (Welch t = −1,51, nieistotne).

**Ten wynik należy czytać podejrzliwie.** Nasza struktura jest *przewidziana*,
a oba odniesienia to *kryształy*. Przewidziany interfejs bywa wyidealizowany
i to jest najprawdopodobniejsze wyjaśnienie tak dobrej liczby. Rozstrzygnie
wyłącznie pomiar ([notatka 49](notatki/49_skala_odniesienia_ze_slupkami_bledu.md)).

Siada za to we właściwym miejscu: 7 z 10 dotykanych reszt celu leży w epitopie
13G9, **w tym sama Tyr119** — reszta, której unieruchomienie jest mechanizmem
działania 13G9. Podawane hotspoty to 117/118/127; binder sam wybrał 119, 122,
201, 248, 311, 312.

---

## Czego nie dokończono

Dwa biegi liczyły się jeszcze w chwili pisania (14.12.2026), z warunkami
zarejestrowanymi wcześniej, więc **bez wyroku**:

| bieg | pytanie | warunki | koniec |
|---|---|---|---|
| `skan-hotspotow` (TPU) | czy zacieśnienie `inter_contact_distance` z 20 Å do 10 Å zatrzyma odpływanie? | [notatka 68](notatki/68_rejestracja_promien10.md), W0–W3 | ~04:10 |
| `pdl1-kara` (GPU) | czy kara odpychająca **steruje** binderem, czy tylko go **odpycha**? | [notatka 72](notatki/72_rejestracja_kara_na_pdl1.md), M1–M4 | ~07:50 |

Oba mają niezależne skrypty oceny, które **odmawiają liczenia nowych danych,
dopóki nie odtworzą opublikowanych liczb starszego biegu** (katalog `kod/`,
dokładne polecenia w [`JAK_DOKONCZYC.md`](JAK_DOKONCZYC.md)).

---

## Dwa błędy, które to repozytorium znalazło samo u siebie

Warto powiedzieć wprost, bo to z ich powodu samotest w ogóle istnieje.

Przy pisaniu tych skryptów oceny dołożono samotest: zanim dotkną nowych danych,
mają odtworzyć liczby już opublikowane o starszym biegu. Nie odtworzyły —
dwa razy.

- Liczba odniesienia **„18,9 Å"**, użyta w notatkach 67, 68 i 69 oraz zakodowana
  jako etykieta w narzędziu oceny, jest **średnią arytmetyczną**. Wszystkie trzy
  notatki nazywają ją medianą. Mediana tych samych ośmiu wartości to **19,8 Å**.
  Narzędzie od tygodnia drukowało 19,8 obok etykiety mówiącej 18,9.
  ([notatka 73](notatki/73_sprostowanie_srednia_kontra_mediana.md))
- Ta sama pomyłka, plus zwykły błąd przepisania, w notatce pisanej **tego samego
  ranka** — kilka godzin przed spisaniem nauczki o niej.

Żaden wyrok się przez to nie zmienia; wszystkie wartości leżą daleko od swoich
progów. Zmienia się dokładność każdego porównania między biegami i próg jednego
warunku. Wyciągnięta nauczka ([G24](NAUCZKI.md)) jest wąska i z perspektywy
czasu oczywista: *opisanie* błędu nie chroni przed jego powtórzeniem, bo błąd
nie bierze się z niewiedzy, tylko z tego, że liczbę przepisuje się szybciej, niż
przelicza. Pomógł dopiero kod, który **odmawia działania**, póki nie odtworzy
liczby z plików.

---

## Co gdzie leży

| ścieżka | zawartość |
|---|---|
| [`PODSUMOWANIE.md`](PODSUMOWANIE.md) | podsumowanie i stan projektu |
| [`NAUCZKI.md`](NAUCZKI.md) | **katalog błędów** — 24 ponumerowane nauczki (oryginał) |
| [`LESSONS.md`](LESSONS.md) | ten sam katalog po angielsku |
| [`NAJLEPSZE_BIALKA.md`](NAJLEPSZE_BIALKA.md) | projekty finałowe: sekwencje, miejsca, mechanizm |
| [`JAK_DOKONCZYC.md`](JAK_DOKONCZYC.md) | jak dokończyć dwa otwarte biegi |
| `notatki/` | 73 datowane notatki — źródło każdej liczby powyżej |
| `kod/` | budowniki notatników, skrypty oceny i weryfikacji |
| `dane/` | definicja celu i kluczowe tabele wyników |

**O języku.** Wejściem jest [`README.md`](README.md) po angielsku, a katalog
nauczek ma angielską wersję [`LESSONS.md`](LESSONS.md) — bo to te dwa pliki
ktokolwiek faktycznie przeczyta, a po polsku byłyby nieczytelne dla większości
odbiorców. Siedemdziesiąt trzy notatki zostają po polsku celowo: były pisane na
bieżąco, a przetłumaczony dziennik laboratoryjny przestaje być zapisem i staje
się prezentacją zapisu. Przy rozbieżności obowiązuje wersja polska.

---

## Jak to powstało

Projektem **kierował Antoni Klimczak**: wybór choroby i celu molekularnego,
decyzja, które z dwóch miejsc ataku wziąć, ustalanie co i w jakiej kolejności
liczyć, narzucenie zasady, że warunki spisuje się przed obliczeniem,
kwestionowanie wniosków opartych na niesprawdzonych założeniach i nazywanie
ograniczeń projektu na głos — łącznie z ustaleniem, że nigdy nie miał on drogi
do pomiaru.

**Kod, analizy i pierwsze wersje notatek pisał asystent AI** (Claude, Anthropic)
pracujący pod tym kierunkiem, w pętli rozmowy przez około sześć tygodni. Tam,
gdzie w tym pliku stoi „zmierzone", pomiar wykonał asystent, a zamówił,
zakwestionował albo odrzucił go autor.

Ten podział jest nazwany wprost, bo katalog błędów ma wartość tylko wtedy, gdy
czytelnik wie, czyje to były błędy. Sekcja D w [`NAUCZKI.md`](NAUCZKI.md)
zapisuje błędy popełnione **przez asystenta** — zmyślone uzasadnienia, zaniżony
koszt walidacji, źle policzone wiersze, dwie sprzeczne korelacje — a część z nich
wyszła na jaw dlatego, że autor zapytał, na czym właściwie opiera się dana teza.
Oba rodzaje są na liście i żaden nie jest przypisany drugiemu.

Historia commitów jest publikowana wyłącznie z konta autora. Asystent jest
narzędziem i nie figuruje jako współtwórca.

---

## Licencja

Kod: MIT. Tekst, notatki i rysunki: CC BY 4.0.

Struktury 1MS4, PD-L1 oraz odniesienia LCB1/LCB3 pochodzą z PDB.
BindCraft, ProteinMPNN, ColabDesign i AlphaFold2 należą do swoich autorów,
na ich własnych licencjach.
