# 10. Interfejs POWSTAJE i ginie przy wyostrzaniu sekwencji. Waga i_ptm to 0,05

11 XI 2026, po południem. Z pełnych logów obu zakończonych biegów
(`ts-chagas-bindcraft.log`, `ts-chagas-waskie.log`, razem 2801 linii, 2131
iteracji). W trakcie biegu tych logów nie dało się czytać — CLI zwraca pustkę,
dopóki kernel nie skończy — więc wszystko, co napisałem w notatkach 06–09 na
podstawie obserwacji w trakcie, opierało się na dwóch pierwszych trajektoriach.
Dwie rzeczy okazały się przez to błędne.

## Poprawka 1: bramek jest TRZY, a wąskie hotspoty niczego nie naprawiły

BindCraft sprawdza pewność trzy razy: `Initial` (logity), `Softmax` i
`One-hot`. Notatka 06 traktowała to jako jedną bramkę 0,65.

| bramka | szerokie hotspoty | wąskie hotspoty |
|---|---|---|
| Initial | **5 z 12** przeszło (0,73–0,89) | 6 z 13 (0,72–0,86) |
| Softmax | 5 z 5 | 4 z 5 |
| **One-hot** | **1 z 4** | 2 z 4 |
| udane trajektorie | 1 (final 0,80) | 1 (final 0,70) |
| „za mało kontaktów" | 0 | 1 |

Bieg z szerokimi hotspotami (chmura 25,5 Å) przechodził bramkę zwijania pięć
razy i dał jedną udaną trajektorię. **Twierdzenie z notatek 06–09, że wąskie
hotspoty naprawiły zwijanie, jest nieprawdziwe** — oba biegi są statystycznie
nierozróżnialne. Opierało się na pierwszych dwóch trajektoriach biegu
kontrolnego, które faktycznie padły na bramce, ale były niereprezentatywne.

Wąskim gardłem nie jest pierwsza bramka, lecz **one-hot**: przechodzi ją 1 z 4
i 2 z 4 trajektorii, które do niej dotarły.

## Poprawka 2: i_ptm nie stoi płasko

Pisałem, że i_ptm siedzi na 0,12–0,17. Na pełnej próbie 2131 iteracji:
mediana 0,15, ale **maksimum 0,57**, 70 iteracji powyżej 0,30, 278 powyżej
0,20. Najniższe i_pae to 0,39, nie 0,83. Moja liczba była z końcówek etapu 1
tych trajektorii, które widziałem; trajektorie ucięte na iteracji 50 mają
i_ptm max ~0,20, a te, które poszły dalej, dochodzą do 0,30–0,57.

## Co się naprawdę dzieje

Najlepsza trajektoria, `ts_chagas_g1_l74_s399349` (bieg wąski, karta 1):

| iteracja | soft | i_ptm | i_pae | pLDDT | rg |
|---|---|---|---|---|---|
| 50 (koniec etapu 1) | 0,90 | 0,15 | 0,84 | 0,86 | 5,32 |
| 57 | ~0,1 | 0,20 | 0,75 | 0,91 | 5,29 |
| 63 | ~0,45 | 0,49 | 0,43 | 0,91 | 5,25 |
| **65** | **~0,5** | **0,57** | **0,39** | 0,91 | 5,20 |
| 70 | ~0,7 | 0,23 | 0,70 | 0,92 | 5,24 |
| 75 (koniec soft) | 0,90 | 0,13 | 0,91 | 0,73 | 6,22 |

Szczyt wypada w **etapie 1b („Additional Logits Optimisation")**, gdzie `soft`
narasta od 0,04 do 0,9, czyli sekwencja jest wyostrzana w stronę dyskretnej.
`soft_iterations = 75` w nastawach potwierdza granicę co do iteracji: Stage 2
startuje dokładnie na 76.

Przy szczycie pLDDT i rg stoją nieruszone (0,91 i 5,20), więc to nie jest
artefakt rozpadu bindera — powstaje prawdziwy interfejs, z i_pae 0,39 i i_ptm
praktycznie na progu filtra BindCraftu. **I ginie w ciągu dziesięciu iteracji,
przed etapem 2.** Potem w etapie 2 rg zjeżdża do 1,45–2,21, czyli binder zapada
się w kulkę.

To spina trzy osobne obserwacje w jedną: bramka one-hot zabija najwięcej
trajektorii, wszystkie 40 sekwencji MPNN oblewa `Base AF2 filters` (po których
BindCraft **pomija ocenę interfejsu w Rosetcie** — komunikat
„skipping interface scoring", więc liczby dG i dSASA nigdy nie powstały), a
i_pae wraca do 0,9. Interfejs istnieje w ciągłej reprezentacji sekwencji i nie
przeżywa przejścia na dyskretną.

## Przyczyna: nic w stracie nie trzyma interfejsu

Z `settings_advanced/default_4stage_multimer.json`:

```
weights_iptm        0.05     <- jakosc interfejsu
weights_pae_inter   0.1
weights_rg          0.3      <- zwartosc, 6x wiecej niz interfejs
weights_con_inter   1.0      <- LICZBA kontaktow, 20x wiecej
weights_pae_intra   0.4
```

Optymalizator dba o liczbę kontaktów dwudziestokrotnie bardziej niż o to, czy
interfejs jest pewny, i o zwartość bindera sześciokrotnie bardziej. Trajektoria
`s399349` znalazła i_ptm 0,57 przypadkiem i wyrzuciła je, bo nic jej za to nie
nagradzało. To jest najtańsza dostępna dźwignia i nie była dotąd ruszana:
w komentarzu komórki 7 notatnika zapisano, że próbowano `weights_helicity` i
zaciśnięcia nastaw kontaktu, ale **nie `weights_iptm`**.

## Trzecia pomyłka, mniejsza: MAX_MPNN

Notatnik ustawiał `max_mpnn_sequences = 1` z komentarzem „używamy BindCraftu
jako generatora zrębów". To nie ta liczba: sekwencji powstaje `num_seqs = 20`,
a `max_mpnn_sequences` ogranicza tylko, ile PRZYJĘTYCH idzie dalej. Dlatego
w logu jest mpnn1…mpnn20 przy nastawie „1".

## Czasy, na sobotni budżet

- trajektoria, która pada na pierwszej bramce: **55–61 min** (14 przypadków)
- trajektoria, która idzie dalej: **136–188 min**, średnio 150 min (10 przypadków)
- ocena MPNN po udanej trajektorii: ~18 min

Czyli 30 h po resecie przy dwóch kartach to **60 godzin karty**, co daje
realnie 8–12 trajektorii na kartę, nie dziesiątki. Limit `MAX_TRAJ` trzeba
stawiać na 6–8, nie 2 i nie 40.

## Model 0 kontra model 1, teraz na pełnej próbie

Pary dopasowane sąsiedztwem (każda iteracja modelu 0 kontra średnia iteracji
modelu 1 w odległości ≤2 kroków), 28 odcinków trajektorii:

| miara | model 0 − model 1 | znaki | p |
|---|---|---|---|
| i_pae | **−0,063** (model 0 lepszy) | 50+/909− | 4,8e−205 |
| i_ptm | **+0,041** (model 0 lepszy) | 874+/73− | 4,5e−175 |
| pLDDT | −0,037 (model 0 gorszy) | 204+/724− | 7,2e−69 |

n = 963 pary. Wynik z notatki 08 (n = 32, przepisane ręcznie) potwierdza się
co do znaku i rzędu wielkości. Przy `sample_models: True` połowa kroków idzie
przez model, który systematycznie nie wierzy w interfejs.

## Co z notatek 08 i 09 zostaje w mocy

- **0 z 24 projektów dotknęło epitopu**, 9 z 24 wylądowało na twarzy cięcia.
  To pomiar na strukturach, niezależny od logów.
- Pomiar wklęsłości: epitop 13G9 centyl 14 na przyciętym i 24 na pełnym
  enzymie; kieszeń katalityczna 98,6 i 99,2. Niezależny od biegów.
- Wstrzymanie A6000 zostaje, ale **z innego powodu niż w notatce 08**: nie
  dlatego, że pełny enzym nic nie da, lecz dlatego, że nie ma sensu kupować
  więcej godzin tego samego pipeline'u, dopóki interfejs ginie przy
  wyostrzaniu. To jest wada pipeline'u, nie celu, i dotknie też kieszeni.

## Następny eksperyment

Para biegów różniąca się **dokładnie jedną rzeczą — `weights_iptm`** — na celu
`cel_akt.pdb` (kieszeń katalityczna, centyl 98,6). Reszta nastaw bez zmian,
żeby porównanie było rozstrzygalne; `MAX_TRAJ` 6–8 na kartę; 30 h po resecie
14 XI. Sonda, która leci teraz na resztce kwoty, ma domyślne wagi i budżet 2 h,
więc dojdzie najwyżej do końca etapu soft — czyli dokładnie do okna, w którym
pojawił się szczyt 0,57. To jest użyteczna obserwacja bazowa dla tej pary.
