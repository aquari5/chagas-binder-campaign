# 66. Sprostowanie i_pTM + bieg 2 bez kary (niedomierzony)

Data: 11.12.2026.

## 1. SPROSTOWANIE: i_pTM w notatce 62 było czytane ze złego miejsca

W notatce 62 napisałem: „i_pTM się nie ruszył: mediana **0,14**" i zbudowałem
na tym wniosek o rozjechaniu się kontaktu i pewności interfejsu (nauczka G16).
**To było błędne.**

Czytałem i_pTM z **linii logu pętli projektowania** — a to wartości
z pośrednich iteracji optymalizacji (`hard 0 soft 0.9`), często z trajektorii
uciętej w połowie. BindCraft zapisuje punktację końcową trajektorii w swoim
własnym pliku `trajectory_stats.csv`, którego nie przeczytałem.

Prawdziwe wartości:

| bieg | n | i_pTM mediana | zakres | dG mediana |
|---|---|---|---|---|
| **PD-L1 (12 przyjętych)** | 11 | **0,77** | 0,58–0,86 | −47,3 |
| **TYR209 bieg 1 (z karą)** | 8 | **0,73** | 0,37–0,85 | ~−30 |
| TYR209 bieg 2 (bez kary) | 1 | 0,70 | — | **−61,4** |

Pojedyncze wartości biegu 1: 0,82 / 0,58 / 0,85 / 0,53 / 0,80 / 0,75 / 0,37 /
0,41 — **pięć z ośmiu powyżej 0,5**.

### Co z tego wynika

**Kontakt i pewność interfejsu NIE rozjechały się.** Trajektorie Tyr209 mają
i_pTM praktycznie taki jak PD-L1 (0,73 wobec 0,77). Nauczka **G16 zostaje
wycofana w całości** — opisywała zjawisko, którego nie było, a jego pozorem
był mój błąd odczytu.

Wniosek T1 z notatki 62 **stoi i jest mocniejszy**: przy właściwym miejscu
trajektorie są dobre nie tylko geometrycznie (21,5 kontaktu), ale też
w ocenie modelu (i_pTM 0,73).

Trzeba też poprawić zdanie z rozmowy, że „model wciąż nie ma zaufania do tego
interfejsu". Ma. Problem leży gdzie indziej — patrz punkt 3.

## 2. Bieg 2 (bez kary): NIEDOMIERZONY, nie wyrok

Warunki U1/U2/U3 z notatki 64 **nie są rozstrzygnięte.**

| | |
|---|---|
| czas | 3,68 h, ubity terminem ramienia (`kod -15`) |
| trajektorii rozpoczętych | 6 |
| **ukończonych** | **1** |
| próbek MPNN | 20 |
| przyjętych | 0 |

Jedna ukończona trajektoria to za mało na jakikolwiek wniosek o karze.
Budżet 3,6 h okazał się zbyt mały: bieg 1 miał 6,82 h i dał 8 trajektorii,
tu wystarczyło na jedną. Pięć pozostałych BindCraft przerwał we wczesnych
etapach.

**Ale ta jedna trajektoria ma najlepsze liczby w całym projekcie:**

| | wartość | wobec przeciwciała 13G9 (KD 0,72 nM) |
|---|---|---|
| dG | **−61,42** | **152 %** |
| dSASA | **2960,26** | **169 %** |
| i_pTM | 0,70 | — |
| SC | 0,55 | 98 % |

Najlepsze dG biegu 1 to −57,6, mediana ~−30. To **przesłanka**, że wyłączenie
kary pomaga — przy n = 1 nic więcej.

## 3. Prawdziwe wąskie gardło, zidentyfikowane z `failure_csv.csv`

Tego pliku też wcześniej nie czytałem. Rozkład odrzuceń:

| filtr | PD-L1 (12 przyjętych) | TYR209 bieg 1 | TYR209 bieg 2 |
|---|---|---|---|
| i_pAE | 175 | 160 | 20 |
| i_pTM | 148 | 158 | 20 |
| pTM | 50 | 0 | 0 |
| pLDDT | 46 | 35 | 9 |
| **razem** | **439** | **353** | **57** |

**Wzór porażek jest taki sam jak u PD-L1.** Nic nie jest jakościowo zepsute:
u PD-L1 439 odrzuceń dało 12 przyjętych (~3 %), u nas 353 odrzucenia dały 0.
To różnica **wskaźnika trafień i liczby próbek**, nie rodzaju awarii.

Wąskim gardłem jest etap **MPNN → ponowna walidacja AF2**, nie trajektoria.
Trajektorie są dobre w obu biegach. Przeprojektowana sekwencja nie odtwarza
interfejsu przy ponownym przewidywaniu.

## 4. Luka pomiarowa

`mpnn_design_stats.csv` jest w obu naszych biegach **pusty**, bo BindCraft
zapisuje tam tylko próbki, które przeszły filtry bazowe. Nie mamy więc żadnych
liczb o tym, **jak blisko** progów były nasze próbki MPNN — log podaje tylko
„Base AF2 filters not passed". U PD-L1 ten plik ma 7 wierszy, wszystkie
z 1_i_pTM ~0,79 i 1_pLDDT ~0,90.

Żeby to zmierzyć, trzeba by zapisywać wartości odrzuconych próbek — zmiana
w kodzie BindCraft, nie w ustawieniach.

## 5. Piąta awaria z mojego kodu

Bieg policzył wszystko i padł w **komórce 13**:

```
Cell In[13], line 5
    for nazwa, _kara in RAMIONA:
ValueError: too many values to unpack (expected 2)
```

Poprawiałem rozpakowanie trójek w komórce 10, potem w komórce 12 (gdzie
pętli było trzy, nie jedna), a komórki 13 nie sprawdziłem w ogóle. Pięć
awarii pod rząd, każda po kilkudziesięciu godzinach kolejki, i **za każdym
razem po policzeniu danych** — więc koszt naukowy zerowy, ale analiza na
maszynie nie wykonała się ani raz.
