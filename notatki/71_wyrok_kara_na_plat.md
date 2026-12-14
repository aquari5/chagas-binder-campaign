# 71. Wyrok: droga C (kara za płat ucieczki) — NIEROZSTRZYGNIĘTA

**Orzekane wyłącznie wobec warunków zapisanych w nocie 70 przed obliczeniem.**

Bieg `aquari5/tyr209-plat`, GPU T4 ×2. Push 13.12 12:19, kolejka 7 h 52 min,
START 13.12 20:11, COMPLETE 14.12 04:53. Obliczenia 8,48 h, kwota GPU 8,72 h
z 30 h (zostaje 21,28 h do 19.12).

## Bramka metodologiczna: trzymała

Sprawdzone na plikach, nie na zmiennych (wydruk notatnika):

* `settings_g0.json` ↔ `settings_g1.json` różnią się **tylko** nazwą bindera
  i katalogiem wyjściowym. Długość 65, hotspot 209,219,163 na obu.
* `advanced_g0.json` ↔ `advanced_g1.json` różnią się **tylko** trzema kluczami
  kary (`zakazane_reszty` 14 reszt, `waga_zakazu` 2.0, `prog_zakazu_A` 12.0).
* Wszystkie 218 filtrów dokładnie domyślne.
* Ziarna wspólne i wymuszone: 655780, 931809, 675465, 410233, 288107.

Czyli karty różnią się wyłącznie karą. To jest jedyna rzecz, którą ten bieg
zrobił bez zarzutu.

## Wynik surowy: obie karty padły na zwijaniu

| | karta g0 (bez kary) | karta g1 (z karą) |
|---|---|---|
| trajektorie | 5 | 5 |
| **ukończone** | **0** | **0** |
| LowConfidence | 3 | 2 |
| Clashing | 2 | 3 |
| MPNN / Accepted | 0 / 0 | 0 / 0 |

Powody na g0: pLDDT 0,43 (+ ciężkie kolizje), 0,56, 0,64 na jednym gorącym,
0,58 — oraz jedna trajektoria wyłącznie na kolizjach. `trajectory_stats.csv`
są puste na obu kartach (same nagłówki).

## Werdykt co do litery noty 70

* Klauzula **„kara zabija zwijanie"** wymaga 0 ukończonych na g1 **przy ≥ 2 na
  g0**. g0 ma 0 → klauzula **nie strzela**. Kary nie wolno o to oskarżyć.
* Klauzula **„< 3 ukończonych na g1 → nie orzekam ani P1, ani P0"** →
  **P1 i P0 nieorzeczone**. Koniec. Nie ma tu wyniku końcowego projektu,
  choć wzór liczb na niego wygląda (niżej).
* **P3** (≥ 1 `Accepted` na g1) formalnie **niespełniony**, ale bez wartości
  informacyjnej: g0 też ma 0, więc to nie mówi nic o karze.
* **P2** da się policzyć, ale tylko na strukturach, które odpadły na bramce
  ufności. To **opis, nie werdykt** — pLDDT 0,43–0,64 znaczy, że mierzymy
  położenie kłębka, nie białka.

## Wspólna przyczyna: długość bindera, nie kara

Jedyna różnica wobec biegu 3, który na **tym samym celu** dał 6 ukończonych
trajektorii, to długość. Sprzęt odpada jako wyjaśnienie, bo kontrola PD-L1
na **tej samej karcie T4** zwinęła się normalnie.

| | bieg 3 | kontrola PD-L1 GPU | **plat g0** |
|---|---|---|---|
| sprzęt | TPU | T4 ×2 | T4 ×2 |
| cel | `cel_akt.pdb` | PD-L1 | `cel_akt.pdb` |
| hotspot | 209,219,163 | 56 | 209,219,163 |
| **długość** | **100** | **100** | **65** |
| ukończone | 6 | 6 + 6 | **0** |
| pLDDT ukończonych | 0,72–0,87 | — | — |

Cel sprawdzony atomowo, nie po nazwie: 2759 rekordów ATOM, 351 reszt,
numeracja 30–380, MD5 współrzędnych `ATOM[:54]` = `7956632adc0116ff04a1603d692bac1c`
identyczne w biegu 3 i w plat. (Pełne MD5 plików się różnią — kolumny za
pozycją 54, czyli B-factor; współrzędne co do bajtu te same.)

Dlaczego 65: na T4 mieści się 416 reszt (9,74 GiB przy zmierzonym suficie
~10 GiB na alokację). 351 + 100 = 451 → nie mieści się. Z tego wynika rzecz
twarda i warta zapisania:

> **Droga C nie jest testowalna na T4.** Długość, która się na tej karcie
> mieści, nie zwija się na tym celu; długość, która się zwija, nie mieści.
> Potrzebny jest TPU albo mniejszy cel.

Nota 70 to zastrzeżenie **postawiła** („binder ma 65 reszt zamiast 100")
i uznała, że działa w stronę hipotezy, bo krótszy binder ma mniej swobody
na wędrowanie. Rozumowanie było błędne w kierunku, którego nie przewidziało:
krótszy binder nie wędruje mniej, tylko w ogóle się nie składa.

## Pomiar opisowy (NIE jest werdyktem P2)

Na 10 odrzuconych strukturach, styk = ciężki atom < 5 Å:

| | g0 (bez kary) | g1 (z karą) |
|---|---|---|
| reszty płata w styku | 5, 2, 12, 12, 3 → **mediana 5,0** | 0, 0, 0, 0, 0 → **mediana 0,0** |
| odległość środka styku od hotspotu | 15,6–24,4 → **mediana 19,2 Å** | 27,3–34,8 → **mediana 32,7 Å** |
| dotyka reszty hotspotu | 0/5 | 0/5 |
| reszty twarzy cięcia w styku | 0–10 | 7–20 |

Dwie rzeczy naraz:

1. **Mechanizm kary działa bezwyjątkowo.** 5 na 5 struktur ma zero reszt
   płata w styku. Nie „spadek dwukrotny" z P2 — spadek do zera. Łatka
   `zakazane_reszty` robi dokładnie to, co obiecuje.
2. **I nie pomaga.** Binder nie podszedł do hotspotu, tylko **odszedł dalej**:
   19,2 → 32,7 Å. Przeniósł się na **twarz cięcia**, czyli na sztuczną
   powierzchnię po obcięciu białka.

W biegu 1 kara stała na twarzy cięcia i binder siedział na płacie. Teraz kara
stoi na płacie i binder siedzi na twarzy. Dwa zlewy wymieniają się miejscami.
To jest wzór P0 („ucieka z płata, ale nie na hotspot"), ale **P0 nie orzekam**,
bo nota 70 tego zabrania przy zerze ukończonych trajektorii, a pomiar jest
na kłębkach.

Wniosek warunkowy, do sprawdzenia, gdyby był sprzęt: karanie jednego zlewu
przenosi bindera do następnego, a nie na epitop. Droga D byłaby karą na oba
naraz — nie jest zarejestrowana i nie ma na nią czasu przed terminem.

## Weryfikacja liczb

Komórka analityczna notatnika przeliczona **niezależnie** na Macu
(`03_kontrole/tyr209_plat/sprawdz_niezaleznie.py`, inna implementacja: `cKDTree`
zamiast pętli, mapowanie numeracji po kolejności reszt z kontrolą typów
≥ 99 %). Zgodność na wszystkich 10 pozycjach co do ostatniej cyfry.

Dane biegu: `6_chagas/03_kontrole/tyr209_plat/`.
