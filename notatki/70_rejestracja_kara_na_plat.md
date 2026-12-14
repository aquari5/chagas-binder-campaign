# 70. Rejestracja: kara za płat ucieczki (droga C)

**Zapisane 13.12 przed jakimkolwiek obliczeniem.** Bieg na GPU T4 x2,
kernel `aquari5/tyr209-plat`, notatnik `kaggle_tyr209plat/tyr209plat.ipynb`,
budownik `buduj_tyr209_plat.py`, symulacja lokalna `sprawdz_plat.py`.

## Co już zmierzone

Notatka 67: przy hotspocie Tyr209 i promieniu 20 Å **żaden** z 8 projektów
biegu 1 i z 10 projektów biegu 3 nie dotknął reszty hotspotu. Środek styku
wypadał 18,9–21,2 Å dalej, zawsze na tym samym płacie: Lys200/Gln202/Arg249
(8/8), dalej Phe226, Tyr248, Arg311, Trp312, Tyr119, Ser122. Kontrola PD-L1
przy **identycznym** ustawieniu trafia swoją resztę 56 w 19 z 19, środek
styku 4,6 Å.

Płat jest zasadowy (netto +14,8 pp) → interfejs jonowy → i_pAE 0,23–0,33
przy progu filtra 0,35 → 0 przyjętych projektów w 280 próbkach MPNN.

## Dlaczego nie zaciskanie promienia

To już zmierzone, przy wartości **ostrzejszej** niż droga A: notatka 33,
`inter_contact_distance` = 8 Å, binder skończył **24,6 Å** od hotspotów.
Więź na hotspot jest składnikiem sumy strat, nie ograniczeniem — optymalizator
wymienia ją na niższą stratę całkowitą. Zastrzeżenie, które notatka 67 sama
stawia: tamten bieg miał hotspot 117/118/127 i długość 62, więc nie jest
testem tej hipotezy przy właściwym miejscu. Droga A (promień 10 Å) stoi
w kolejce TPU i **nie jest tym biegiem ruszana**.

Notatka 33 wskazała natomiast drugą dźwignię, której dotąd nie użyliśmy na
tym płacie: *„Skoro przyciąganie szczeliny wygrywa z nagrodą za hotspoty,
trzeba uczynić szczelinę kosztowną, a nie epitop atrakcyjniejszym."*
Mechanizm mamy — łatka `zakazane_reszty`, używana dotąd na twarz cięcia.
To jest **droga C** i jest nowa wobec A i B z notatki 67.

## Para kontrolowana

| | karta g0 | karta g1 |
|---|---|---|
| hotspot | 209,219,163 | 209,219,163 |
| promień kontaktu | 20 Å | 20 Å |
| **kara za płat** | **brak** | **14 reszt, waga 2,0, próg 12 Å** |
| ziarna | wspólne, wymuszone | wspólne, wymuszone |
| długość bindera | 65 | 65 |

Karta g0 to **replika biegu 3** (notatka 69: kara wyłączona) na innym
sprzęcie. Karty różnią się **wyłącznie** karą — sprawdzane bramką na
plikach `advanced_*.json`, nie na zmiennych.

Zakazany płat (numeracja `cel_akt.pdb`): 119, 122, 200, 201, 202, 225, 226,
227, 247, 248, 249, 281, 311, 312. **Rozłączny z twarzą cięcia** (65 reszt) —
sprawdzone, część wspólna pusta — więc kara mierzy jedno pytanie, nie dwa.

## Kalibracja progu — zmierzona, nie zgadnięta

Kara liczy się na CA: `relu(próg − najbliższy_CA_bindera)`, uśredniona po
resztach zakazanych. Zmierzone na `cel_akt.pdb`: **CA każdej z 14 reszt płata
stoi ≥ 18 Å od CA Tyr209** (najbliższa reszcie hotspotu: ≥ 16 Å).

* binder osadzony **na Tyr209** (CA ~8 Å nad powierzchnią) → od najbliższego
  CA płata ≥ ~10 Å → kara ≈ 0,3 po wadze. Praktycznie darmowy.
* binder osadzony **na płacie** (CA–CA ~8 Å przy wielu resztach) → ≈ 5,7
  po wadze, czyli rząd `i_con` (5–6). Kara ma równoważyć, nie przygniatać.

Próg 12 Å, a nie 14 jak przy twarzy cięcia, właśnie z tego rachunku: przy
14 Å do czterech reszt płata mogłoby karać bindera siedzącego na hotspocie.

## WARUNKI (przed obliczeniem)

* **P1** na g1 mediana odległości środka styku od hotspotu **≤ 10 Å** ORAZ
  **≥ 50 %** projektów dotyka reszty hotspotu, a na g0 nie → kara ustawia
  miejsce, dźwignia działa
* **P2** na g1 mediana liczby reszt płata w styku spada **≥ 2-krotnie**
  wobec g0 → binder został odepchnięty od płata, nawet jeśli nie poszedł
  na hotspot
* **P3** ≥ 1 projekt `Accepted` na g1 → kandydat
* **P0** mediana odległości na g1 **> 15 Å** przy spadku z P2 → binder ucieka
  z płata, ale **nie** na hotspot: miejsce nie jest sterowalne żadną z trzech
  dróg, i to jest końcowy wynik projektu

### Ryzyko zapisane z góry

Kara może **zabić zwijanie** — tak było przy zacisku 10 Å / n=3 / waga 2,0
(„Initial trajectory pLDDT too low: 0,35–0,59" na wszystkich trajektoriach).
Jeśli g1 ma **0** ukończonych trajektorii przy ≥ 2 na g0, wynik brzmi
„kara zabija zwijanie", a **nie** „kara nie ustawia miejsca". Przy **< 3**
ukończonych trajektoriach na g1 nie orzekam ani P1, ani P0.

### Zastrzeżenie wobec biegów 1–3

Binder ma 65 reszt zamiast 100, a liczy karta T4 zamiast TPU — bo na T4
mieści się 416 reszt (9,74 GiB przy zmierzonym suficie ~10 GiB na alokację).
Dotyczy to **obu kart**, więc wewnątrz biegu się znosi; wobec biegów 1–3
jest to zastrzeżenie, i krótszy binder ma **mniej swobody na wędrowanie**,
czyli działa w stronę hipotezy. Dlatego rozstrzygające jest porównanie
g1 ↔ g0, a nie g1 ↔ bieg 1.

## Wartości wyjściowe, zmierzone lokalnie na prawdziwych strukturach

Symulacja komórki analitycznej na biegach 1 i 3 (`sprawdz_plat.py`):

| | bieg 3 (bez kary) | bieg 1 (kara na twarz) |
|---|---|---|
| n | 6 | 8 |
| mediana reszt w styku | 24,5 | 21,5 |
| **mediana reszt płata w styku** | **10,0** | **12,5** |
| mediana odległości od hotspotu | 21,6 Å | 20,6 Å |
| dotyka hotspotu | 0/6 | 0/8 |

Czyli binder zajmuje **10–12,5 z 14** reszt płata. P2 ma więc co mierzyć.

## Co ten bieg na pewno nie da

Tyr209 nie jest centrum aktywnym. Żaden wynik nie daje inhibitora enzymu.

## Przebieg

- Push: 13.12 12:19. Kolejka GPU: 7 h 52 min.
- START: 13.12 20:11 (RUNNING, kwota GPU 0,04/30 h).
- Sufit biegu 11 h -> spodziewany koniec 14.12 ok. 07:11.
- Bieg rownolegly (droga A, TPU, skan-hotspotow) w tym momencie nadal QUEUED, 24 h 01 min.
- KONIEC: 14.12 04:53 (COMPLETE). Obliczenia 8,48 h, kwota GPU 8,72/30 h.
- Wynik: 0 ukonczonych trajektorii na OBU kartach. Wyrok w nocie 71
  (nierozstrzygniete: P1 i P0 nieorzeczone zgodnie z klauzula powyzej).
