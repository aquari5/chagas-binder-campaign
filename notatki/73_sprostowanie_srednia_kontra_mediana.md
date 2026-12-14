# 73. Sprostowanie: 18,9 Å to średnia, nie mediana

Data: 14.12.2026, przed przyjściem wyników biegu p10. Znalezione samotestem
miernika, nie przy czytaniu notatek.

## Co się stało

Pisząc miernik do oceny biegu p10 (droga A) dołożyłem samotest: zanim dotknie
nowych danych, ma odtworzyć liczby biegu 1 z notatki 67. Nie odtworzył.
Wychodziło 19,8 Å zamiast zapisanych **18,9 Å**, przy zgodnej reszcie
(n = 8, 0/8 dotknięć hotspotu, i_pAE 0,330 co do trzeciego miejsca).

Dwie poprawki definicji po drodze, obie wymuszone przez samotest:

1. Pierwsza wersja liczyła środek styku ze **wszystkich ciężkich atomów** reszt
   w styku i mierzyła do **środka ciężkości hotspotu** → 20,6 Å.
2. `ocen_bieg.py` (linie 45–46) liczy to inaczej: środek styku ze **współrzędnych
   CA** reszt w styku, a odległość jako **minimum** do CA pojedynczej reszty
   hotspotu. Po przepisaniu na tę definicję zakres wyszedł **13,3–23,0 Å** —
   dokładnie ten z notatki 67. Czyli pojedyncze odległości były już dobre.

Zostawała rozbieżność samego agregatu. Osiem wartości, posortowanych:

```
13,3  14,1  17,7  19,0  20,5  21,2  22,6  23,0
mediana = 19,76        średnia = 18,93
```

**18,9 Å to średnia arytmetyczna.** Potwierdzone drugą drogą: kanoniczne
`ocen_bieg.py` uruchomione dziś na biegu 1 drukuje `mediana odleglosci od
hotspotu: 19.8 A` — i w tej samej linii dopisuje etykietę `(bieg1: 18,9)`.
Narzędzie przeczyło własnej etykiecie i nikt tego nie zauważył, bo nikt nie
porównał wydruku z liczbą zapisaną obok.

## Gdzie ta liczba weszła

- notatka 67, tabela: „środek styku od hotspotu | 4,6 Å | **18,9 Å** (13,3–23,0)"
- notatka 68, odniesienia do warunków W1/W0: „Bieg 1: 0/8 trafień, **18,9 Å**"
- notatka 69, wyrok biegu 3: „**mediana odległości 21,2 Å** (bieg 1: 18,9 Å)"
- `ocen_bieg.py`, zakodowana etykieta w wydruku

W notatce 69 są więc **dwie** niezgodności w jednym zdaniu porównawczym:
mediana biegu 3 zestawiona ze średnią biegu 1, i do tego liczona na innym
zbiorze — 21,2 Å biegu 3 liczy się po **10 strukturach**, z których bramki
przeszło tylko **6** (glob `ocen_bieg.py` łapie też `LowConfidence`), podczas
gdy osiem struktur biegu 1 to wszystko ukończone trajektorie z `Relaxed`.

## Czy to zmienia któryś wyrok

**Nie.** Każda z tych wartości — 18,9 / 19,8 / 21,2 — leży daleko powyżej progu
W0 (12 Å) i bardzo daleko od W1 (8 Å), a dotknięć hotspotu było 0 na 8 i 0 na
10. Wnioski notatek 67 i 69 („binder nie siada na wskazanym miejscu, odpływa na
zasadowy płat") stoją bez zmian. Zmienia się **dokładność porównania**: różnica
bieg 3 kontra bieg 1 to nie 2,3 Å, tylko 1,4 Å przy zestawieniu mediany
z medianą, i część tej różnicy bierze się z tego, że w zbiorze biegu 3 siedzą
cztery struktury, które bramek nie przeszły.

## Decyzja dla biegu p10, zapisana przed wynikami

- Wyrok idzie wedle **mediany**, bo tak dosłownie brzmią warunki W1/W0 w notatce
  68, a progi 8 Å i 12 Å wzięły się z fizyki interfejsu (CB–CB typowo 6–12 Å),
  nie z liczby odniesienia. Średnia drukuje się obok, żeby było widać, czy wyrok
  od wyboru statystyki w ogóle zależy.
- Zbiór mierzony: **`Trajectory/Relaxed`**, czyli ukończone trajektorie — ten sam
  rodzaj zbioru co osiem struktur biegu 1. `LowConfidence` i `Clashing` liczą się
  i drukują osobno, jako opis, i nie wchodzą do W1/W0.
- Odniesienie biegu 1 od teraz: **mediana 19,8 Å, średnia 18,9 Å**, n = 8.

## Co poprawione

- `ocen_bieg.py` drukuje teraz obie statystyki, każdą z własną etykietą.
- `03_kontrole/tyr209_p10/sprawdz_niezaleznie.py` — miernik p10 z samotestem,
  który sprawdza **pięć** wielkości biegu 1 (średnia 18,93, mediana 19,76,
  dotknięcia 0, n = 8, i_pAE 0,330) i odmawia oceny p10, jeśli któraś nie zagra.
- Notatki 67–69 zostają jak były, z tym sprostowaniem jako nadrzędnym: poprawianie
  liczb w starych notatkach po fakcie zacierałoby ślad, że błąd w ogóle był.
