# 11. Sonda kieszeni: i_ptm 0,71 na pierwszej trajektorii. Wklęsłość przewidziana z geometrii

11 XI 2026, 13:29. `ts-chagas-kieszen`, COMPLETE, 2 h budżetu, kwota po biegu
0,84 h z 30 — do resetu 14 XI nic więcej nie pobiegnie.

## Wynik

Karta 0, hotspoty **59,119,312** (rąbek kieszeni katalitycznej, 61 ścian,
centyl 91,8; Asp59 katalityczny, Tyr119 i Trp312 z epitopu 13G9):

| iteracja | i_ptm | i_pae | i_con | pLDDT | rg |
|---|---|---|---|---|---|
| 30 | 0,30 | 0,61 | 4,32 | 0,85 | 3,93 |
| 50 (bramka 0,86) | 0,18 | 0,75 | 4,99 | 0,83 | 4,18 |
| 59 | 0,53 | 0,37 | 3,26 | 0,89 | 4,02 |
| 63 | 0,62 | 0,31 | 2,97 | 0,92 | 4,04 |
| **64** | **0,71** | **0,23** | 2,62 | **0,93** | 4,02 |
| **66** | **0,71** | **0,23** | 2,63 | 0,93 | 3,99 |
| 75 (koniec soft) | 0,13 | 0,89 | 5,37 | 0,57 | 7,61 |

Porównanie z 24 trajektoriami na wypukłym epitopie:

| | wypukły epitop (24 traj.) | rąbek kieszeni (1 traj.) |
|---|---|---|
| i_ptm w etapie 1 | 0,15 (mediana) | **0,30 już na iteracji 30** |
| i_ptm maksimum | 0,57 (najlepsza z 24) | **0,71 na pierwszej** |
| i_pae minimum | 0,39 | **0,23** |
| rg przy szczycie | 5,20 | 4,00 |

**Pomiar wklęsłości sprawdził się prospektywnie.** Przewidywanie powstało
z samej geometrii, przed biegiem, i zostało zapisane w notatce 08: rąbek
kieszeni ma 61 ścian wobec 7 dla `199,200,201`. Wynik potwierdza je na
pierwszej trajektorii, a nie po przeszukaniu.

Karta 1, hotspoty **58,59,362** (sama kieszeń, bez reszt epitopu, 41 ścian):
dwie trajektorie, oba razy bramka oblana (0,42 i 0,61), i_ptm max 0,39, rg na
początku 13–23 (binder nie chciał się zwinąć). Czyli **rąbek pokrywający się
z epitopem jest lepszy niż wnętrze kieszeni** — i to jest ta sama łata, którą
rozpoznaje przeciwciało 13G9.

## Upadek się powtórzył, identycznie

Szczyt na iteracji 64–66, zero na 75, czyli dokładnie na końcu rampy `soft`.
To jest ten sam mechanizm co w notatce 10 i to samo wyjaśnienie:
`weights_iptm = 0,05` wobec `weights_con_inter = 1,0`. Zwróć uwagę na `i_con`:
przy szczycie spada do 2,62, czyli interfejs ma MNIEJ kontaktów, ale lepszych.
Strata, w której liczba kontaktów waży dwudziestokrotnie więcej niż ich jakość,
musi taki stan zepsuć.

Czyli oba wnioski są prawdziwe i niezależne: wklęsłość decyduje, **jak dobry
interfejs jest w ogóle osiągalny**, a wagi straty decydują, **czy zostanie
utrzymany**.

## Mój błąd: ubiłem najlepszą trajektorię projektu

Klamra `GODZIN_MAX = 2.0` wysłała SIGTERM w środku etapu 2 karty 0 (kod −15).
BindCraft zapisuje PDB po etapach, więc **najlepsza trajektoria, jaką ten
projekt miał, nie zapisała ani jednej struktury.** Zostały tylko dwie struktury
z odrzuconych trajektorii karty 1.

Reguła: klamra czasowa nie może ucinać trajektorii w locie. Albo budżet jest
wielokrotnością ~2,5 h (tyle trwa trajektoria idąca do końca, notatka 10), albo
limit ma przestać WYSTAWIAĆ nowe trajektorie, a nie zabijać bieżącą.

## Dwa błędy w narzędziach, naprawione

1. **`czuwaj_kernel.sh` miał zaszyty `cel_kaggle.json`.** Sonda biegła na
   `cel_akt.pdb`, którego twarz cięcia to 65 innych reszt, więc klasyfikacja
   policzyła blizny ze złego celu (85 reszt) i jej liczby były nieważne. Cel
   jest teraz czwartym argumentem.
2. **`gdzie_siadly.py` czytał tylko klucz `epitop`.** `cel_akt.json` ma
   `epitop_13G9`, więc skrypt wywracał się na KeyError. Przyjmuje teraz oba
   i zgłasza jawny błąd, gdy nie ma żadnego.

Po poprawce: dwie struktury karty 1, `e = 0`, oba „gdzie indziej".

## Zastrzeżenie do notatki 10

Sprawdziłem, czy różnica między modelem 0 i 1 zależy od tego, czy interfejs
istnieje. W reżimie bez interfejsu efekt się odtwarza (n = 40, i_ptm +0,049,
znaki 33+/7−). W reżimie z interfejsem wyszło odwrotnie, ale **n = 4, więc to
nie jest dowód, tylko wskazówka**. Zdanie z notatki 10 obowiązuje tam, gdzie
zostało zmierzone — a to jest przytłaczająca większość iteracji.

## Plan na sobotę, 14 XI 01:00 CET, 30 h

Para biegów różniąca się **wyłącznie `weights_iptm`**, obie karty na tych
samych hotspotach `59,119,312` (karta 1 sondy pokazała, że `58,59,362` jest
gorsza, więc nie ma po co jej powtarzać):

- karta 0: `weights_iptm = 0,05` (domyślne) — odniesienie
- karta 1: `weights_iptm` podniesione; wartość do ustalenia tak, żeby ten
  składnik był porównywalny z `weights_con_inter = 1,0`
- cel `cel_akt.pdb`, `MAX_TRAJ` 6–8 na kartę (z notatki 10: 150 min na
  trajektorię idącą do końca, 60 godzin karty w 30 h)
- klamra czasowa poprawiona, żeby nie ucinać trajektorii w locie
