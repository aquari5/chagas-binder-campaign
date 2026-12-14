# 69. Wyrok biegu 3 (bez kary): U3, ale kara jednak szkodziła

Data: 12.12.2026. Bieg 7,74 h na TPU, **11 trajektorii rozpoczętych,
6 ukończonych**, 10 struktur, 120 próbek MPNN. Pierwszy bieg, który dostał
pełny budżet i nie został ubity przedwcześnie.

## Warunki z notatki 64

| | |
|---|---|
| projektów `Accepted` | **0** |
| próbek MPNN przez filtry bazowe | **0** z 120 |
| `mpnn_design_stats.csv` | pusty |

> ## WERDYKT: U3 — 0 przyjętych i 0 przez filtry bazowe.
> Zarejestrowany wniosek: **przeszkoda nie leży w naszej karze.**

## Ale metryki trajektorii wyraźnie się poprawiły

| | bieg 1 (z karą) | **bieg 3 (bez kary)** | PD-L1 | próg |
|---|---|---|---|---|
| trajektorii przez bramki | 8 | 6 | 11 | |
| mediana kontaktów | 21,5 | **26,0** | ~22 | |
| **mediana i_pAE** | 0,33 | **0,23** | 0,15 | ≤ 0,35 |
| **mediana i_pTM** | 0,73 | **0,80** | 0,77 | ≥ 0,5 |
| najlepsze dG | −57,6 | **−59,4** | −47,3 | |
| kontakt z twarzą cięcia | ~0,0 % | **7,9 %** | — | |

Pojedyncze i_pAE: 0,16 / 0,20 / 0,21 / 0,26 / 0,27 / 0,75 — **pięć z sześciu
z realnym marginesem** wobec progu 0,35, gdy w biegu 1 mediana leżała na
0,33, czyli 0,02 od progu.

Czyli: **U3 mówi prawdę (kara nie jest blokadą przyjęcia projektów), ale kara
jednak psuła jakość trajektorii.** i_pTM 0,80 przebija teraz PD-L1 (0,77),
a i_pAE zbliżyło się do 0,15. Oba odczyty były zarejestrowane osobno i oba
trzeba podać, bo mówią różne rzeczy.

Cena: kontakt z twarzą cięcia wzrósł z ~0 % do 7,9 % (trzy z dziesięciu
struktur mają 10–18 %). Zgodnie z zastrzeżeniem z notatki 64 każdy przyszły
projekt przyjęty z > 10 % kontaktów na twarzy cięcia jest artefaktem
przyciętego celu. Tu nie ma przyjętych, więc kwestia nie zapadła.

## Co to znaczy razem z notatką 67

Trajektorie są teraz **lepsze od PD-L1 na i_pTM i zbliżone na i_pAE**, a mimo
to 0 z 120 próbek MPNN przechodzi, gdy PD-L1 wypuścił 12. Jakość trajektorii
przestała być wyjaśnieniem.

Zostaje to, co pokazała notatka 67: binder nadal nie wiąże wskazanego
miejsca — **0 z 10 dotknięć hotspotu, mediana odległości 21,2 Å** (bieg 1:
18,9 Å; PD-L1: 4,6 Å, 19/19). Siada na zasadowym płacie
Lys200/Gln202/Arg249, gdzie interfejs wychodzi jonowy, a takiego interfejsu
MPNN nie odtwarza.

Rozkład odrzuceń bez zmian: i_pTM 120, i_pAE 120 — czyli **każda** próbka
oblała oba filtry na etapie walidacji po przepisaniu sekwencji.

## Szósta awaria z mojego kodu

Bieg policzył wszystko i padł w komórce 13:

```
istn = [f"wyniki_{n}" for n, _ in RAMIONA if ...]
ValueError: too many values to unpack (expected 2)
```

Wczoraj dodałem do budownika przegląd **wszystkich** komórek, który poprawia
pętle po `RAMIONA` i przerywa, gdy zostanie stara. Nie objął tego przypadku,
bo moje wyrażenie regularne wymagało **dwukropka** na końcu — a to jest
**wyrażenie listowe**, nie instrukcja `for`. Poprawione: warunek dwukropka
usunięty, podmiana działa na obu formach, asercja obejmuje jedno i drugie.

Szósta awaria tej samej rodziny, szósty raz po policzeniu danych. Koszt
naukowy zerowy, analiza na maszynie nie wykonała się ani razu.

## Stan

Bieg 4 (droga A, notatka 68: promień kontaktu 10 Å) wysłany 12.12 19:09,
QUEUED. Kwota TPU: 8,29 h zużyte, **11,71 h zostało** do 19.12 — wystarcza
na pełny budżet 7,5 h. Dozór PID 4623. Wynik biegu 3 w
`03_kontrole/tyr209_bieg3`.
