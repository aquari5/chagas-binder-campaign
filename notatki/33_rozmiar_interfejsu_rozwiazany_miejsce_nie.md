> **KALIBRACJA BLEDNA — patrz notatka 36.** Dystanse 8-10 A policzono na
> resztach w numeracji trajektorii; kara dostala te same liczby jako numery
> PDB, czyli inne reszty. Zmierzony czlon wyszedl 0,0-0,7, nie ~4,8.

> **UNIEWAZNIONE 21 XI 2026 — patrz notatka 34.** Wszystkie liczby o
> miejscu w tej notatce liczono na numeracji trajektorii zamiast PDB.
> Poprawnie: bindery trafiaja w epitop. Czesc o kosztach, czasach i skali
> 13G9 zostaje w mocy.

# 33. Binder 232 reszty: rozmiar interfejsu dogoniliśmy w 97 %, miejsce nie

**Data:** 20 XI 2026. Modal, **L40S**, jedna trajektoria pomiarowa,
**1,13 h i 2,63 USD**. Budżet: zostaje ~12,4 z 15 USD.

## Koszt — zmierzony, nie szacowany

| | moje szacowanie | **pomiar** |
|---|---|---|
| trajektoria 232 reszty | 1,2 h | **1,13 h** |
| koszt | ~2,8 USD | **2,63 USD** |
| iteracja (586 reszt) | — | ~29 s |

Dla porównania: T4 robił 68 s/iterację przy 416 resztach, czyli przy 586
potrzebowałby ~135 s. **L40S jest tu ~4,6x szybsza od T4.**
Stawka: 1,95 (L40S) + 4 × 0,0473 (CPU) + 24 × 0,008 (RAM) = **2,33 USD/h**.

## Wynik: trzy osie, jedną właśnie dogoniliśmy

Przez cały projekt bindery miały 55–73 reszty — nie z nauki, a z sufitu
pamięci. Tu po raz pierwszy **232 reszty**, czyli tyle, ile prawdziwy Fv z 13G9.

| | 13G9 (KD 0,72 nM) | **nasz 232-resztowy** | nasz najlepszy 62-resztowy |
|---|---|---|---|
| reszt celu w styku | 19 | **21** | 6–12 |
| **dSASA** | **1750 Å²** | **1706 Å² (97 %)** | 530–1270 |
| dG | −40,5 | −24,98 (62 %) | −27,3 |
| dopasowanie kształtu | 0,56 | 0,49 | 0,71 |
| **i_pTM** | — | **0,17** | 0,15–0,21 |

**Rozmiar interfejsu przestał być problemem.** 21 reszt w styku i 1706 Å²
to praktycznie interfejs przeciwciała. Dłuższy binder zrobił dokładnie to,
czego się po nim oczekiwało.

**I_pTM nie drgnęło.** 0,17 przy 1706 Å², tak samo jak 0,17 przy 530 Å².
To jest wynik: **i_pTM nie jest ograniczone rozmiarem interfejsu.**
Możemy zakopać tyle powierzchni, co przeciwciało, i AF2 nadal nie wierzy
w to wiązanie.

## Miejsce: dalej nie tam, i promień 8 Å tego nie zmienił

    HOTSPOTY w styku:   []
    epitop (19 reszt):  [171]   <- jedna, i to ta odstająca
    szczelina:          [219, 250, 252, 253, 254, 282, 283]  <- cala
    min dystans do hotspotu:   24,6 A
    srodek bindera od epitopu: 45,0 A

I to jest najważniejsza obserwacja tego biegu: **`inter_contact_distance`
był ustawiony na 8 Å, a binder skończył 24,6 Å od hotspotów.**

Czyli więź **nie jest wymuszeniem**, tylko składnikiem straty — a optymalizator
wymienił ją na niższą stratę całkowitą, bo szczelina 219/252/282 jest bardziej
atrakcyjna. Zwężanie promienia **nie ustawia miejsca**; przy 20 Å binder
spełniał więź palcem i wiązał gdzie indziej (notatka 30), a przy 8 Å po prostu
więzi nie spełnia.

To częściowo wyprzedza bieg na TPU. Zastrzeżenie: tam binder ma 62 reszty,
więc ma mniej swobody, i n = 1 to nie wynik. Ale kierunek jest niepokojący.

## MPNN po raz drugi doszedł do końca

20 sekwencji z tej trajektorii, walidacja AF2 na dwóch modelach, wszystkie
odrzucone: **pLDDT 9/20, i_pTM 20/20, i_pAE 20/20**. Cały etap zajął
5 min 39 s, czyli jest tani.

## Co z tego wynika dla następnego kroku

Trzy osie rozdzieliły się czysto:

1. **rozmiar interfejsu — zrobione** (97 % przeciwciała przy 232 resztach),
2. **miejsce — nie poddaje się więzi na hotspoty** przy żadnym promieniu,
3. **i_pTM — nie zależy od rozmiaru**, więc nie naprawi go ani dłuższy
   binder, ani większy interfejs.

Na (2) zostaje dźwignia, którą świadomie odłożyłem w notatce 30: **kara za
kontakt ze szczeliną** (nasza łatka `zakazane_reszty` w `BindCraft_mac`,
z walidacją numeracji, która przerywa przy niezgodności). Skoro przyciąganie
szczeliny wygrywa z nagrodą za hotspoty, trzeba uczynić szczelinę **kosztowną**,
a nie epitop atrakcyjniejszym. To jest teraz pierwszy kandydat, nie drugi.

Na (3) nie mam jeszcze pomysłu opartego na pomiarze — i uczciwie: dopóki nasza
miara nie rozpoznaje prawdziwego przeciwciała (notatka 29), nie wiem nawet,
czy 0,17 to wyrok.

Powiązane: [30] (więź spełnialna palcem), [29] (skala 13G9), [28] (paratop),
[13] (pełny enzym — nie ten cel, ale ten sam wolumin).

---

# DOPISEK: latka na kare za szczeline DZIALA, ale jest 4x za slaba

Przetestowalem ja lokalnie, zanim wydalem na nia slot albo dolary.

**Mechanicznie w porzadku:** zwraca dokladnie reszty 219/250/252/253/254/282/283
(numeracja sie zgadza), dopisuje czlon `zakaz` do wag straty i pojawia sie
w logu po iteracji.

**Ale kalibracja jest z innego projektu.** Formula to
`waga x srednia relu(prog - min dystans CA)`, domyslnie waga 0,5 i prog 12 A.
Policzylem, ile ta kara **faktycznie** wyszlaby na naszych strukturach,
ktore w szczeline wpadly:

| struktura | dystanse CA do szczeliny | czlon straty |
|---|---|---|
| Modal 232 reszty | 8,0–10,3 A (wszystkie 7) | **1,42** |
| 1_l62_s655780 | 8,9–17,2 | 0,84 |
| 1_l62_s931809 | 10,6–16,5 | 0,37 |
| pozostale cztery | 11,8–25,6 | **0,00–0,01** |

A `i_con` wnosi do straty **5–6**. Czyli kara przy domyslnych nastawach jest
**czterokrotnie do dziesieciokrotnie za slaba, zeby cokolwiek przewazyc** —
i na czterech z siedmiu struktur wynosi praktycznie zero, bo `relu` zeruje
sie powyzej 12 A, a nasze bindery siadaja tam dopiero po tym, jak sie
zblizyly.

Dwie przyczyny: `.mean()` po siedmiu resztach rozcienia wynik, a prog 12 A
jest zaledwie powyzej rzeczywistych dystansow CA (8–10 A).

Zeby kara byla rzedu `i_con`, trzeba prog **14–16 A** przy wadze **1,0–1,5**.
Komentarz w kodzie ostrzega, zeby kara „nie wygrywala z hotspotami" — ale
notatka 30 i ten bieg pokazaly, ze **czlon hotspotow i tak nie kontroluje
miejsca**, wiec to ostrzezenie straclo podstawe.

**Wniosek: to wymaga przeszukania nastaw, nie jednego strzalu.** Przy 2,63 USD
za trajektorie na Modalu nie stac nas na sweep. Przy 7 minutach na TPU — stac.
Czyli kolejnosc jest taka: najpierw niech TPU udowodni, ze liczy, potem sweep
kary tam, a Modal zostaje na to, czego TPU nie uniesie (dlugie bindery).
