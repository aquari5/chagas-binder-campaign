# 37. Multimer działa i daje i_pTM 0,90 — ale binder leży w rowie, który sami zrobiliśmy

**Data:** 22 XI 2026. Bieg `multimer62` na Modalu (L40S), zatrzymany
świadomie po **1 trajektorii i 3,69 USD** z sufitu 6,99.

## Liczby, które wyglądają na przełom

Jedna trajektoria, końcowe pLDDT **0,91**, 38 reszt bindera w interfejsie,
15 sekwencji z MPNN. Wszystkie 15 przeszło bramki AF2 — czego **nie zrobiła
żadna z 87 wcześniejszych trajektorii**:

| | te projekty | próg BindCraftu | 13G9 | LCB1 |
|---|---|---|---|---|
| pLDDT | 0,84–0,89 | ≥ 0,80 | — | — |
| **i_pTM** | **0,86–0,90** | ≥ 0,50 | — | — |
| i_pAE | 0,17–0,22 | ≤ 0,35 | — | — |
| dopasowanie kształtu | 0,68–0,71 | ≥ 0,60 | 0,56 | 0,72 |
| dG | **−110** | — | −40,5 | −67,3 |
| dSASA | **3400–3570** | — | 1750 | 1879 |
| hydrofobowość powierzchni | **0,36–0,44** | **≤ 0,35** | 0,28 | 0,28 |

Odpadły wyłącznie na **hydrofobowości powierzchni**, o 0,01–0,09.

## Dlaczego to jednak nie jest binder

dSASA 3400 Å² przy binderze 64-resztowym było zbyt dobre, żeby w nie
uwierzyć — 64 reszty mają w sumie jakieś 4000–4500 Å² powierzchni. Więc
sprawdziłem, **które reszty celu** są w styku, zanim cokolwiek ogłosiłem:

    47 reszt celu w styku (13G9 ma 19)
      NA TWARZY CIECIA:      26  (55 %)
      z epitopu 13G9:         6  (13 %)   [117, 118, 119, 122, 311, 312]
      z miejsca aktywnego:    0
    srodek bindera: 22,8 A od epitopu, 16,6 A od miejsca aktywnego

Lista twarzy cięcia jest z `cele/cel_akt.json` — reszty, którym SASA wzrosła
o > 5 Å² po przycięciu enzymu do 30–380, razem **2332,6 Å²** sztucznej
powierzchni.

**Ponad połowa tego interfejsu to powierzchnia, której na prawdziwym enzymie
NIE MA.** Binder położył się w rowie, który stworzyło nasze własne cięcie —
i stąd wszystkie trzy „wspaniałe" liczby: dSASA dwa razy większe od
przeciwciała, dG −110, i hydrofobowość 0,44, bo ten rów odsłania rdzeń
białka. Filtr hydrofobowości BindCraftu **złapał to poprawnie.**

Epitop jest dotknięty tylko rąbkiem: 6 reszt z 47 kontaktów, w tym hotspoty
117 i 118. Środek bindera stoi 22,8 Å od środka epitopu.

## Czego to NIE podważa

- **Tryb multimer działa.** Trajektoria udana w 24 min, 15 sekwencji przez
  bramki AF2 — w monomerze 0 na 87 trajektorii (z poprawką: dwie trajektorie
  monomerowe przeszły bramki trajektorii, ale żadna nie dała sekwencji przez
  bramki AF2). To zostaje.
- **Dane na woluminie Modala zapisują się na bieżąco.** Sprawdzone: 15
  wierszy CSV było na woluminie przed `VOL.commit()`. Moje wczorajsze
  ostrzeżenie, że przerwanie biegu traci wszystko, **było błędne** —
  i dlatego mogłem ten bieg zatrzymać bez straty.

## Co to zmienia: problemem jest CEL, nie projekt

Nie da się tego naprawić po stronie projektowania. Dopóki cel ma 2332 Å²
sztucznego rowu, optymalizator będzie go wybierał, bo to największa i
najbardziej wklęsła powierzchnia w całej strukturze.

Trzy drogi, w kolejności kosztu:

1. **Zakazać twarzy cięcia** — nasza łatka `zakazane_reszty`, ale tym razem
   z listą, która ma sens: 65 reszt z `twarz_ciecia` w `cel_akt.json`.
   Binder prowalnie je zajmuje (26 z 47 kontaktów), więc człon kary **będzie
   niezerowy** — w przeciwieństwie do biegu z notatki 36. Darmowe, na TPU,
   zostaje 12,48 h kwoty.
2. **Pełny enzym** (623 reszty). Przy binderze 64 to 687 reszt: monomer
   26,6 GiB (wchodzi na L40S 48 GB), multimer ~53 GiB (**nie wchodzi**).
   Czyli pełny enzym i multimer wykluczają się na sprzęcie, jaki mamy.
3. **Inne przycięcie** — każde cięcie tworzy twarz, więc to tylko przenosi
   problem, chyba że uda się zakryć ją tak, by nie była wklęsła.

Droga 1 jest pierwsza: darmowa, ma zmierzone uzasadnienie i jest pierwszym
sensownym użyciem łatki, którą już mamy i która już raz nic nie dała, bo
dostała złe reszty.

## Lekcja do rejestru

Liczba za dobra na swój rozmiar jest sygnałem błędu, nie sukcesu. dSASA
3400 Å² przy 64 resztach powinno od razu kazać mi sprawdzić, **gdzie** ten
styk jest — i sprawdziłem, zanim cokolwiek ogłosiłem. To pierwszy raz w tym
projekcie, kiedy zrobiłem to w tej kolejności.

Powiązane: [35] (multimer), [34] (numeracja), [09] (twarz cięcia — wraca po
dwudziestu ośmiu notatkach), [13] (pełny enzym), [36] (kara, zła lista reszt).
