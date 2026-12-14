# 60. Nasze bindery nigdy nie dotknęły celu

Data: 07.12.2026, 18:30. Policzone lokalnie na Macu, z plików, które leżały
na dysku od tygodni. Koszt: zero. Skan TPU nadal w kolejce.

## Wynik główny

Miara: liczba reszt celu, których dotyka binder (ciężki atom bindera < 5 Å od
ciężkiego atomu celu). Ta sama miara, ten sam kod, oba cele.

| grupa | n | reszt celu w kontakcie | zakres |
|---|---|---|---|
| **PD-L1 przyjęte** | 4 | **22,8** | 17–27 |
| **PD-L1 odrzucone** | 3 | **24,3** | 22–26 |
| **PD-L1 trajektorie** | 19 | **23,9** | 19–46 |
| chagas z karą (zakaz A) | 7 | **6,0** | — |
| chagas z karą (zakaz B) | 7 | **3,7** | — |
| chagas bez kary | 8 | **4,1** | — |
| chagas wczesne 20 Å | 17 | **5,4** | — |
| chagas wczesne g0 | 6 | **3,5** | — |

Różnica jest cztero- do sześciokrotna. Ale najważniejsze jest to, że u PD-L1
**odrzucone projekty i surowe trajektorie mają interfejs tak samo duży jak
przyjęte** (24,3 i 23,9 wobec 22,8), a najniższa trajektoria PD-L1 to 19 reszt
— powyżej każdej naszej średniej.

**Wniosek: nasze projekty nie są słabymi binderami. Nie są binderami.**
U PD-L1 nawet projekt, który oblał filtry, tworzy prawdziwy interfejs. Nasze
dotykają 4–6 reszt, czyli ledwie muskają białko. Optymalizator nigdy nie
osiągnął kontaktu, a my trzy tygodnie dyskutowaliśmy o tym, czy i_pTM dobrze
je ocenia.

## Zero kontaktu z centrum aktywnym

W **żadnej** z 45 struktur chagas kontakt z resztami centrum aktywnego
(35, 59, 230, 245, 314, 342) nie wyniósł więcej niż **0,0 %** — w każdej
grupie, także w ośmiu biegach, gdzie hotspotem było 59, 119, 312. Centrum
aktywnego nigdy nie dotknęliśmy, nawet źle.

## Kara za twarz cięcia DZIAŁA (pierwsze potwierdzenie na danych)

| | % kontaktów na twarzy cięcia |
|---|---|
| wczesne g0 (bez kary, bez zakazu) | **41,7 %** |
| wczesne 20 Å (bez kary) | 13,5 % |
| bez kary (kontrola z tpu_zakaz_B) | 11,5 % |
| **z karą (zakaz A)** | **5,2 %** |
| **z karą (zakaz B)** | **1,6 %** |

Kara z notatki 37 (65 reszt, waga 2,0, próg 14 Å) obniża kontakt ze sztuczną
powierzchnią 2–7×. Do dziś była uzasadniona tylko geometrią; teraz jest
potwierdzona wynikiem.

Najczęściej dotykane reszty twarzy cięcia: 250 (7 projektów), 272 (5), 31 (3),
332 (3), 308 (2).

## Ustawienie oczyszczone

Podejrzewałem, że sami sobie to zrobiliśmy przez `inter_contact_distance`:
większy promień pozwala optymalizatorowi uznać daleki binder za „w kontakcie".
Sprawdzone: **20,0 Å w obu celach, i to jest wartość domyślna BindCraft.**
Kontrola PD-L1, która dała 12 przyjętych projektów, miała dokładnie tę samą.
Ustawienie nie jest przyczyną.

## Nowy odczyt, rejestrowany PRZED wynikami skanu

Skan mierzy i_pTM na ramię. Po tym pomiarze dokładam drugi odczyt, zapisany
teraz, zanim skan cokolwiek zwrócił:

> **Dla każdego ramienia raportować średnią liczbę reszt celu w kontakcie
> (< 5 Å). Progiem „prawdziwy interfejs" jest ≥ 15 reszt** — to wartość
> poniżej najniższej trajektorii PD-L1 (19), więc próg jest łagodny.
> Ramię, które zostanie przy 4–6 resztach, nie przegrało na punktach;
> ono nie weszło w kontakt, i wtedy jego i_pTM nie mówi nic o miejscu.

## Wyrok o Macu

Zmierzone, nie zgadnięte: **473 s na iterację** przy 451 resztach, JAX na CPU
(wtyczki Metal nie ma, M6 liczy na rdzeniach). Trajektoria BindCraft to ~155
iteracji, więc **20,4 h na jedną trajektorię**. Do projektowania Mac się nie
nadaje — T4 robi to ~12× szybciej, TPU ~100×.

Do czego Mac **się nadaje**: jedno przewidywanie AF2 to jedno przejście, nie
155 iteracji, czyli rzędu 8–30 min przy 451 resztach. Czyli walidacja i
przeliczanie gotowych struktur — tak, projektowanie — nie.

Trzy pierwsze iteracje na Tyr209 dały i_pTM 0,15 / 0,12 / 0,18. PD-L1 w tych
samych iteracjach: 0,07 / 0,10 / 0,28 / 0,37 / 0,56. Kierunek jest zły, ale
to n = 1 trajektoria na obie strony i inne rozmiary celu. **Nie wyciągam z
tego wniosku** i nie zapisuję tego jako przesłanki.

---

## Dopisek 09.12.2026, 17:50 — kontrola własnego wniosku: czy porównywałem porażki z sukcesami?

Zastrzeżenie, które sam sobie postawiłem: w tabeli wyżej grupy chagas pochodzą
z katalogów `Trajectory/**` (głównie `LowConfidence`), a PD-L1 miał też
`Accepted` i `Rejected`. Jeśli PD-L1 nie ma wcale `LowConfidence`, to
porównywałem nasze **porażki** z ich **sukcesami**, a cały wniosek z notatki 60
byłby obciążony.

Sprawdzone: PD-L1 ma `Trajectory/LowConfidence`. Chagas ma **wyłącznie** je —
żaden bieg chagas nie wyprodukował nigdy katalogu `MPNN`, `Accepted` ani
`Rejected`, czyli BindCraft nigdy nawet nie doszedł do etapu MPNN.

### Porównanie w tym samym katalogu

| katalog | n | średnia | mediana | zakres |
|---|---|---|---|---|
| **PD-L1 Trajectory/LowConfidence** | 4 | 23,5 | **24,5** | **19–26** |
| PD-L1 Trajectory/Clashing | 4 | 28,2 | 22,5 | 22–46 |
| PD-L1 Trajectory/Relaxed | 11 | 22,5 | 22,0 | 19–28 |
| PD-L1 Accepted | 4 | 22,8 | 23,5 | 17–27 |
| PD-L1 Rejected | 3 | 24,3 | 25,0 | 22–26 |
| chagas zakazA LowConfidence | 7 | 6,0 | 8,0 | 1–9 |
| chagas zakazB LowConfidence | 6 | 2,8 | 3,0 | 1–5 |
| chagas bezkary LowConfidence | 8 | 4,1 | 4,0 | 2–7 |
| chagas 20A LowConfidence | 14 | 4,9 | 5,5 | 1–13 |

**Zastrzeżenie oddalone, wniosek się wzmacnia.** Porównanie jest teraz
kategoria w kategorię: ta sama nazwa katalogu, ta sama klasa niepowodzenia.
Najgorsza kategoria PD-L1 (`LowConfidence`, 19–26 reszt, mediana 24,5) ma
interfejs **pełny**. Nasza jedyna kategoria ma 1–13, median 3–8.

**Rozkłady się nie nakładają.** Minimum PD-L1 w jakiejkolwiek kategorii to 17
(`Accepted`), a w `LowConfidence` 19. Maksimum chagas to 13 — jeden odstający
przypadek z biegu 20 Å — a typowo ≤ 9. Między 13 a 17 jest puste pole.

### Skutek uboczny: próg T1 trafia w tę pustą przestrzeń

Zarejestrowany w notatce 61 próg „prawdziwy interfejs ≥ 15 reszt" wypada
dokładnie w luce między rozkładami (chagas ≤ 13, PD-L1 ≥ 17). Nie da się go
spełnić przypadkiem przy zachowaniu podobnym do dotychczasowego, ani oblać
przez drobną różnicę przy zachowaniu podobnym do PD-L1. Próg został wybrany
przed tym pomiarem, z jednej liczby (najniższa trajektoria PD-L1 = 19), i
niezależnie wypadł w sensownym miejscu.

---

> **SPROSTOWANE 10.12.2026 — patrz notatka 65.** Procenty twarzy ciecia,
> centrum aktywnego, hotspotu i epitopu w tej notatce liczone byly w zlej
> numeracji (BindCraft przenumerowuje cel na 1...351, pliki zrodlowe maja
> 30...380). **Liczby kontaktow i wszystkie wnioski glowne stoja** — nie
> zaleza od numeracji. Poprawione wartosci reszt: notatka 65.
