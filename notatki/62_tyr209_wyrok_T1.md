# 62. Wyrok Tyr209: T1 spełniony. Miejsce było przyczyną.

Data: 10.12.2026. Bieg `aquari5/skan-hotspotow` (slug myli, treść to Tyr209),
6,82 h na TPU v5e-8, **8 ukończonych trajektorii**, 160 próbek MPNN.
Warunki zarejestrowane w notatce 61 przed obliczeniem.

## Odczyt główny: liczba reszt celu w kontakcie

| projekt | kontakty | twarz cięcia | centrum akt. | hotspot |
|---|---|---|---|---|
| s282511 | 21 | 0,0 % | 0,0 % | 1/3 |
| s31867 | 23 | 8,7 % | 0,0 % | 1/3 |
| s333457 | 22 | 0,0 % | 0,0 % | 0/3 |
| s383847 | **31** | 3,2 % | 0,0 % | 1/3 |
| s405014 | 20 | 5,0 % | 0,0 % | 1/3 |
| s460365 | 27 | 7,4 % | 0,0 % | 1/3 |
| s743878 | 19 | 5,3 % | 0,0 % | 1/3 |
| s802523 | 20 | 0,0 % | 0,0 % | 1/3 |

**Mediana 21,5. Zakres 19–31. Próg T1 to ≥ 15.**

> ## WERDYKT: T1 — interfejs powstał.
> Zarejestrowany wniosek: **przyczyną porażki było miejsce. To białko jest
> wiązalne.**

## Skala zmiany — trzy niezależne miary, nie jedna

| | kontakty (mediana) | pLDDT bindera | Rg bindera |
|---|---|---|---|
| **TYR209 (ten bieg)** | **21,5** | **81,3** (73–89) | **13,8 Å** |
| PD-L1 Trajectory/Relaxed | 22,0 | 87,4 (83–94) | 13,9 Å |
| PD-L1 Accepted | 23,5 | 91,5 (90–93) | 15,2 Å |
| PD-L1 Trajectory/LowConfidence | 24,5 | 46,1 (39–62) | 15,0 Å |
| chagas zakaz A (stare) | 8,0 | 42,9 (39–53) | 19,6 Å |
| chagas 20 Å (stare) | 5,5 | 49,1 (35–74) | 18,0 Å |

Wszystkie dotychczasowe biegi chagas dawały **nieuformowany, rozciągnięty
łańcuch** (pLDDT 43–49, Rg 18–20 Å) ledwie muskający białko. Na Tyr209
powstały **zwarte, dobrze złożone białka** (pLDDT 81, Rg 13,8 Å) z interfejsem
pełnej wielkości — praktycznie nie do odróżnienia od udanych trajektorii
PD-L1 na obu miarach.

Pierwszy raz na tym celu trajektorie w ogóle nie trafiły do `LowConfidence`:
cały katalog to `Relaxed`. Dotychczas było odwrotnie — wyłącznie
`LowConfidence`, nigdy ani jeden katalog `MPNN`, `Accepted` czy `Rejected`.

## Zastrzeżenie, które sam postawiłem i sprawdziłem

Po zobaczeniu mediany 21,5 przy i_pTM 0,14 podejrzewałem artefakt:
nieuformowany łańcuch rozłożony płasko na powierzchni daje wiele kontaktów
bez bycia binderem. **Hipoteza upadła na pomiarze** — pLDDT 81,3 i Rg 13,8 Å
to zwarte, złożone białko, a nie dywan. Odniesieniem jest tu PD-L1
`LowConfidence`: ma tyle samo kontaktów (24,5) przy pLDDT 46 i Rg 15,0, czyli
to on jest przykładem „kontakt bez struktury". Tyr209 do tej kategorii nie
należy.

## Czego ten wynik NIE daje

1. **Zero projektów przyjętych.** 160 próbek MPNN, wszystkie oblały bazowe
   filtry AF2, zero `Accepted`. Nie mamy kandydata, mamy interfejs.
2. **i_pTM się nie ruszył: mediana 0,14** (zakres 0,11–0,22), czyli tyle, co
   we wszystkich poprzednich biegach chagas (0,18). Kontakt i pewność
   interfejsu **rozjechały się**. Zarejestrowałem kontakt jako odczyt główny
   zakładając — na podstawie PD-L1 — że te dwie rzeczy chodzą razem. Tutaj
   nie chodzą, i to jest nowa informacja, nie potwierdzenie mojego założenia.
   Mój wybór odczytu okazał się trafny co do kierunku i niepełny co do treści.
3. **Tyr209 nie jest centrum aktywnym.** Kontakt z resztami 35/59/230/245/
   314/342 wynosi **0,0 %** w każdej z ośmiu struktur. To nie jest inhibitor
   trans-sialidazy ani kandydat na lek na Chagasa, i tak ma być opisywane.
4. **Binder ląduje obok wskazanego hotspotu**, nie na nim: średnio 0,9 z 3
   reszt (209/219/163) w styku. Miejsce zadziałało jako okolica, nie jako
   punkt.
5. **n = 8.** Osiem trajektorii, jedno miejsce, jeden bieg.

## Co to znaczy dla całego projektu

Trzy tygodnie obwiniałem kolejno: filtry, i_pTM, próg akceptacji, minimum
vs maksimum po modelach, T4, wielkość kieszeni. Kontrola PD-L1 (notatka 57)
wykluczyła narzędzie. Notatka 60 pokazała, że bindery nie dotykały białka.
Ten bieg pokazuje, że **przy właściwym miejscu dotykają go dokładnie tak jak
na celu, który działa**. Zmienną sprawczą było miejsce — konkretnie
powierzchnia wolna od sztucznej twarzy cięcia i o profilu zbliżonym do
działającego hotspotu.

Kara za twarz cięcia dalej działa: 3,7 % kontaktów średnio (odniesienie
z notatki 60: 1,6–5,2 % z karą, 11,5–41,7 % bez).

## Awaria techniczna tego biegu (czwarta pod rząd z mojej winy)

Bieg **policzył wszystko** i wywalił się dopiero w komórce 12, analitycznej:

```
Cell In[12], line 46
    for nazwa, kara in RAMIONA:
ValueError: too many values to unpack (expected 2)
```

`RAMIONA` trzyma trójki od czasu skanu. Poprawiłem rozpakowanie w komórce 10
i nie poprawiłem w komórce 12. Dane ocalały (5,4 GB zeszło z Kaggle), więc
koszt naukowy zerowy — ale analiza na maszynie nie wykonała się wcale i
policzyłem wszystko lokalnie. `sprawdz_cal.py` wykonuje całą komórkę 10 i
dlatego nie objął komórki 12. Ta sama lekcja co G15, o jedną komórkę dalej.

Drugie: dozór ma limit `seq 1 130`, czyli ~10,8 h, a kolejka TPU trwa teraz
1–2 dni. Poddał się o 02:56, gdy bieg jeszcze stał w kolejce. Wynik czekał
pobrany ręcznie.

## Stan i kwota

Kwota TPU: bieg zjadł 6,82 h. Odnowienie **12.12**. Kernel w stanie ERROR
(z powodu komórki 12, nie obliczeń). Wynik zachowany jako `wyn_tyr209_bieg1`
i w rekordzie trwałym w `03_kontrole/tyr209_bieg1`.

---

> **SPROSTOWANE 10.12.2026 — patrz notatka 65.** Procenty twarzy ciecia,
> centrum aktywnego, hotspotu i epitopu w tej notatce liczone byly w zlej
> numeracji (BindCraft przenumerowuje cel na 1...351, pliki zrodlowe maja
> 30...380). **Liczby kontaktow i wszystkie wnioski glowne stoja** — nie
> zaleza od numeracji. Poprawione wartosci reszt: notatka 65.

---

> **SPROSTOWANE 11.12.2026 — patrz notatka 66.** Podana tu mediana i_pTM
> **0,14 jest BLEDNA** (czytana z posrednich iteracji petli projektowania).
> Prawdziwa, z `trajectory_stats.csv`, to **0,73** (zakres 0,37-0,85), wobec
> 0,77 u PD-L1. Wniosek o rozjechaniu sie kontaktu i pewnosci interfejsu
> **upada**; wyrok T1 stoi i jest mocniejszy.
