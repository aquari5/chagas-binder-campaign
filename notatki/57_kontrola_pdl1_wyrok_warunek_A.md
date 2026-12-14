# 57. Kontrola PD-L1: warunek A. Rurociąg działa.

**6 XII 2026.** Wyrok wobec warunków zarejestrowanych w notatce 55 **przed** jakimkolwiek
obliczeniem. Zadziałał warunek **A**: rurociąg jest sprawny, a cel był trudny.

Bieg: `aquari5/kontrola-pdl1-gpu`, Kaggle T4×2, dwie niezależne repliki na rozłącznych
ziarnach (101–106 i 201–206), 4 h 32 min na kartę. 12 trajektorii.

## Liczby

| | PD-L1 (kontrola) | Chagas (nasza pula) |
|---|---|---|
| i_pTM trajektorii | 0,49–0,89, mediana **0,79** | 0,15–0,29, mediana **0,18** |
| trajektorie ≥ 0,5 | **11 z 12** | **0 z 7** |
| projekty przyjęte filtrami domyślnymi | **8** | **0** |
| i_pTM walidacji ≥ 0,5 | 8 z 8 przyjętych | 6 z 279 |

Przyjęte projekty, metryki uśrednione po dwóch modelach:

| projekt | i_pTM | pLDDT | i_pAE | ΔG | komplem. kształtu | reszty styku |
|---|---|---|---|---|---|---|
| g0_s102_mpnn2 | 0,81 | 0,93 | 0,18 | −53,9 | 0,73 | 14,5 |
| g0_s102_mpnn3 | 0,80 | 0,93 | 0,19 | −53,4 | 0,71 | 15,0 |
| g0_s106_mpnn3 | 0,80 | 0,88 | 0,21 | −46,8 | 0,68 | 18,5 |
| g0_s105_mpnn9 | 0,74 | 0,91 | 0,21 | −36,1 | 0,65 | 15,0 |
| g0_s105_mpnn3 | 0,73 | 0,90 | 0,22 | −38,3 | 0,64 | 15,0 |
| g1_s203_mpnn1 | 0,73 | 0,88 | 0,26 | −38,0 | 0,69 | 12,0 |
| g1_s203_mpnn5 | 0,73 | 0,90 | 0,24 | −43,2 | 0,69 | 15,0 |
| g0_s106_mpnn1 | 0,72 | 0,83 | 0,28 | −49,4 | 0,65 | 20,0 |

Odrzucenia (g0+g1, zliczenia po kryteriach): i_pAE 150, i_pTM 139, pTM 57, pLDDT 48,
n_InterfaceUnsatHbonds 14, komplementarność kształtu 5. Czyli odrzucało to samo, co u nas
— ale z o rząd wyższego poziomu wyjściowego.

## Czym to jest zabezpieczone

Bramki sprawdzone po biegu, na plikach, które bieg naprawdę zapisał:

- **cel ma 115 reszt** → PD-L1, nie trans-sialidaza.
- **218 filtrów, zero różnych od domyślnych.** Progi `1_i_pTM` i `Average_i_pTM` = 0,5,
  `1_pLDDT` = 0,8. Nic nie rozluźnione.
- `advanced_g0.json` i `advanced_g1.json` **identyczne bajt w bajt**.
- `settings_g0/g1` różnią się wyłącznie nazwą projektu i katalogiem wyjściowym.
- Ustawienia autorów nietknięte: multimer, 2 sekwencje MPNN na trajektorię, próbkowanie modeli.

## Co to przesądza, a czego nie

**Przesądza.** Ten sam kod, ten sam sprzęt, te same filtry i ta sama liczba trajektorii dają
na PD-L1 osiem przyjętych projektów, a na naszym miejscu na trans-sialidazie zero. Różnicy nie
da się już zrzucić na BindCraft, na AF2 z pustym MSA, na nasze filtry ani na T4. Zdania z
notatek 09–54 o naszej puli są zdaniami o **celu i wybranym miejscu**, nie o narzędziu.

**Nie przesądza.** Czy wiążą. Notatka 56 stoi: na 120 zmierzonych w laboratorium projektach
PD-L1 i_pTM nie przewiduje wiązania (AUC 0,593, p = 0,079, żadna z dziesięciu miar nie
przechodzi poprawki Bonferroniego). Osiem przyjętych projektów to osiem projektów podobnych
do tych, które ludzie posyłają do laboratorium — nie osiem cząsteczek, o których wiadomo,
że działają. **i_pTM mierzy tu sprawność przyrządu, nie szansę wiązania.** To jedyny wniosek,
jaki z niego wyciągam.

**Warunku C nie badano.** Potrzebował 50+ trajektorii; ten bieg dał 12. Jest bezprzedmiotowy:
C mówił „rurociąg zepsuty", a A to wyklucza.

## Co dalej

Wąskim gardłem nie jest rurociąg, tylko **wybór miejsca na trans-sialidazie**. Przy 65-resztowym
binderze i wymuszonym zakazie twarzy cięcia (notatka 37) żadna z siedmiu trajektorii nie weszła
nawet do 0,3. Dwa punkty obejmujące pasmo 95–130 reszt też zawiodły (62 aa → 0,2; 230 aa → 0,17),
więc długość to nie to.

Do sprawdzenia, w tej kolejności:
1. **Inny hotspot.** Nasz jest jeden, wybrany z literatury. PD-L1 dostał hotspot 56 i poszło.
2. **Inne miejsce niż centrum aktywne.** Zakaz twarzy cięcia odbiera 65 reszt z 351; być może
   odbiera wraz z artefaktem jedyne wklęsłe miejsce, jakie ten przycięty cel ma.
3. **Cel nieprzycięty.** Artefakt twarzy cięcia bierze się z przycięcia; 623 reszty nie weszły
   w pamięć T4, ale na TPU wejdą.

Bieg TPU (`aquari5/kontrola-pdl1`) wystartował 6 XII i wciąż liczy. Nie wnosi już wyroku —
wnosi tylko ciaśniejszy przedział na to samo.

## Nauczka

→ **G9**: pozytywna kontrola na opublikowanym, łatwym celu rozstrzyga w jednym biegu to, czego
dwadzieścia miar na własnej puli nie rozstrzygnęło przez trzy tygodnie. Należało ją puścić
pierwszego dnia, nie pięćdziesiątego piątego.

---

# Dopisek, 6 XII wieczorem: bieg TPU potwierdza, niezależnie

`aquari5/kontrola-pdl1` skończył się statusem COMPLETE o 16:47, zużył 6,80 h kwoty TPU
(zostało 13,20 h z 20 h do 12 XII). Dozór pobrał wynik sam.

## Powtórzenie, nie dodatek

| | GPU T4×2 | TPU v5e-8 |
|---|---|---|
| trajektorie zapisane | 12 | 11 (z 19 podjętych) |
| i_pTM, mediana | 0,79 | **0,77** |
| i_pTM, zakres | 0,49–0,89 | **0,58–0,86** |
| trajektorie ≥ 0,5 | 11 z 12 | **11 z 11** |
| przyjęte projekty | 8 | **4** |

Inny sprzęt, inne ziarna, osobny notatnik — i ta sama mediana z dokładnością do 0,02.
To nie jedno pomiarowe szczęście, to **powtórzony wynik**. Razem: 23 trajektorie,
wszystkie ≥ 0,49, **12 przyjętych projektów** przy filtrach domyślnych. Na naszym celu:
7 trajektorii, wszystkie ≤ 0,29, zero przyjętych.

Bramki tego biegu sprawdzone tak samo: cel **115 reszt**, **218 filtrów, zero różnych
od domyślnych**, hotspot 56, długość 100.

## Najlepszy projekt całej kontroli jest z TPU

| projekt | i_pTM | pLDDT | i_pAE | ΔG | komplem. |
|---|---|---|---|---|---|
| **ts_pdl1_s237551_mpnn3** | 0,85 | 0,93 | 0,17 | **−75,0** | 0,71 |
| **ts_pdl1_s237551_mpnn1** | **0,86** | 0,93 | **0,17** | −71,3 | 0,72 |
| ts_pdl1_s791075_mpnn2 | 0,71 | 0,90 | 0,27 | −46,8 | 0,69 |
| ts_pdl1_s791075_mpnn1 | 0,70 | 0,91 | 0,27 | −40,8 | 0,72 |

Dwa najlepsze pochodzą z jednej trajektorii (s237551) i biją wszystko z GPU (tam najlepsze
ΔG to −53,9). Przypomnienie z notatki 56: to nadal nie znaczy, że wiążą.

## Pomyłka, którą trzeba zapisać

Zapowiedziałem „~100 trajektorii zamiast 12". Wyszło **11**. Pomyłka wzięła się z przeniesienia
pomiaru prędkości: przewaga TPU **13,85× mierzona była przy 413 resztach**. Przy celu
115-resztowym znika prawie cała:

| | na trajektorię |
|---|---|
| TPU v5e-8 | **20,2 min** (16,7 projektowanie + 3,5 walidacja) |
| GPU T4 | 32–45 min |

To **1,6–2,2×**, nie 13,85×. Mniejszy cel to mniej pracy na iterację, a MPNN i walidacja
idą na CPU tak samo na obu maszynach — więc część nieprzyspieszalna dominuje. Zegar
`GODZIN_PRACY = 6,4` zatrzymał bieg zgodnie z projektem, przy 19 podjętych trajektoriach;
stała `number_of_final_designs = 100` była życzeniem, nie prognozą.

Warunek C (50+ trajektorii) pozostaje niezbadany i bezprzedmiotowy — A go wyklucza.

## Nauczka

→ **G10**: pomiar prędkości obowiązuje tylko przy rozmiarze, przy którym go wykonano.
