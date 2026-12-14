# 17. Zacisk 14 Å nie zabija zwijania. Reszta nierozstrzygnięta — z mojej winy

15 XI 2026, 20:01. `ts-chagas-zacisk`, 6 h, 1,61 h kwoty zostało do 21 XI.

## Co sprawdzaliśmy

Notatka 16: `inter_contact_distance` = 20 Å obejmuje 138 z 351 reszt celu
(39 % białka), więc „kontakt z hotspotami" jest spełniony niemal wszędzie.
Karta 0 dostała domyślne 20 Å, karta 1 — **14 Å** (48 reszt, 14 % białka).
Nic więcej się nie różniło.

## Wynik 1: zacisk NIE zabija zwijania

To był główny strach, bo „10 Å / n=3 / waga 2.0" raz już zwijanie zabiło.

| karta | bramka Initial | wartości |
|---|---|---|
| g0, 20 Å | 1 z 4 | przeszła 0,73 · obiały 0,59 · 0,37 · 0,45 |
| g1, **14 Å** | 1 z 5 | przeszła **0,82** · obiały 0,46 · 0,51 · 0,36 · 0,51 |

Odsetki nierozróżnialne, a najwyższe pLDDT w całym biegu (0,82) padło na karcie
zaciśniętej. Czyli tamta wcześniejsza porażka wynikała z pozostałych dwóch
zmian, nie z samej odległości. **14 Å jest bezpieczne.**

## Wynik 2: sterowania nie widać, ale test był słaby

| karta | n | kontaktów z hotspotami | z epitopem | ze szczeliną 219/252/282 |
|---|---|---|---|---|
| 20 Å | 4 | **0** | **0** | 2 |
| 14 Å | 4 | **0** | **0** | 8 |

Zero w obie strony. Ale te osiem struktur ma łącznie 0–7 reszt kontaktu każda,
czyli bindery w ogóle nigdzie porządnie nie siadły — to nie jest pomiar
sterowania, tylko pomiar na szumie.

## Dlaczego test był słaby: mój błąd w budżecie

Wszystkie 8 zapisanych struktur pochodzi z trajektorii **odrzuconych** przez
bramkę. Obie karty miały po jednej trajektorii, która bramkę **przeszła**
(0,73 i 0,82) — i obie zostały ucięte przez klamrę `GODZIN_MAX = 6.0`
w trakcie, nie zapisując struktury.

To jest **dokładnie ta sama pomyłka co w notatce 11**, gdzie dwugodzinna klamra
zabiła najlepszą trajektorię projektu. Zapisałem wtedy regułę: „klamra czasowa
nie może ucinać trajektorii w locie; budżet ma być wielokrotnością ~2,5 h".
Ustawiłem 6,0 h, co nie jest wielokrotnością 2,5 h, więc ostatnia trajektoria
na każdej karcie musiała zostać przerwana.

Przy 7,72 h kwoty poprawnym budżetem było **5,0 h** (dwie pełne trajektorie na
kartę) albo 7,5 h (trzy). 6,0 h było najgorszym możliwym wyborem w tym
przedziale.

## Bilans wszystkich biegów

54 struktury, **0 kontaktów z epitopem 13G9**, 0 przyjętych projektów.
Sprawdzone i odrzucone: wąskie hotspoty, pełny enzym, `weights_iptm` 3,0.
Sprawdzone i bezpieczne, ale nierozstrzygnięte: `inter_contact_distance` 14 Å.

## Co trzeba zrobić, żeby to rozstrzygnąć

Powtórzyć porównanie 20 Å kontra 14 Å w pełnej sesji (11 h, `GODZIN_MAX`
będący wielokrotnością 2,5 h — czyli **10,0 h**), co daje po ~4 pełne
trajektorie na kartę i struktury z trajektorii, które przeszły bramkę.

Kwoty na to nie ma do 21 XI. To jest pierwsza rzecz, przy której pomoc
z cudzego limitu ma sens, bo pytanie jest dobrze postawione, a nastawa
bezpieczna.

## Dopisek 16 XI: co jednak da sie wyczytac z osmiu urwanych struktur

Bieg urwalem zlym budzetem, ale osiem zapisanych trajektorii (4 na ramie,
wszystkie LowConfidence/Clashing — zadna nie przeszla bramki) lezy w
`wyn_zacisk/`. Przeklasyfikowalem je za darmo. **To nie rozstrzyga niczego**,
n = 4 na ramie i same struktury oblane na bramce, ale dwie rzeczy widac.

**Pierwsza: epitop 13G9 ma zero styku w obu ramionach.** Bilans dorzuca
8 struktur do licznika, ktory stoi teraz na **0 z 54+**.

**Druga, i ta jest ciekawsza: zacisk do 14 A NIE sciagnal binderow na
hotspoty.** Reszty celu w styku (prog 5 A na ciezkich atomach):

| struktura | ramie | reszt w styku | w rabku kieszeni | numery |
|---|---|---|---|---|
| g0_l56 | 20 A | 0 | 0 | bez styku |
| g0_l57 | 20 A | 3 | **0** | 250, 279, 282 |
| g0_l59 | 20 A | 0 | 0 | bez styku |
| g0_l60 | 20 A | 1 | **0** | 306 |
| g1_l61 | 14 A | 2 | **0** | 250, 252 |
| g1_l56 | 14 A | 4 | **0** | 29, 30, 90, 219 |
| g1_l59 | 14 A | 7 | **0** | 172, 219, 253, 254, 282, 283, 333 |
| g1_l64 | 14 A | 0 | 0 | bez styku |

Hotspoty tego biegu to 59, 119, 312. **Zadna z osmiu struktur nie dotknela
ani jednej reszty rabka kieszeni**, mimo ze o to prosilismy. Wracaja za to
250, 252, 282, 219 — ta sama szczelina, ktora wygrywa od notatki 09.

Mozliwe wytlumaczenia, nierozdzielone:
1. Zacisk dziala, ale 14 A to nadal za szeroko (48 z 351 reszt, 14 %).
2. Zacisk dziala, lecz te struktury oblaly bramke tak wczesnie, ze interfejs
   nie zdazyl sie uformowac — 1-7 reszt w styku to otarcie, nie wiazanie.
3. Geometria szczeliny 219/252/282 jest tak silna, ze zadna waga jej nie
   przewazy, i trzeba fizycznie zaslonic to miejsce albo przyciac cel inaczej.

Wytlumaczenie 2 jest najprawdopodobniejsze i wlasnie dlatego powtorka musi
miec budzet na trajektorie idace do konca. Dlatego powtorka to 4 trajektorie
na karte i 10 h zegara, nie 5 i 6 h.

## Dopisek 17 XI: czy szczeline da sie fizycznie odciac od epitopu

Wytlumaczenie 3 powyzej (geometria szczeliny wygrywa z kazda waga) ma
oczywiste lekarstwo: zabrac szczeline z celu. Sprawdzilem na `cel_akt.pdb`,
czy to w ogole mozliwe geometrycznie. **Jest.**

Odleglosci srodkow:

    epitop <-> szczelina  21,2 A
    epitop <-> kieszen    17,4 A
    szczelina <-> kieszen 14,0 A

Powloka o promieniu R od srodka epitopu (reszta wchodzi, jesli ma atom w R):

| R | reszt | epitopu | szczeliny | kieszeni |
|---|---|---|---|---|
| 14 A | 47 | 15/16 | **0** | 4 |
| 16 A | 65 | 15/16 | 1 (219) | 6 |
| 18 A | 92 | **16/16** | 1 (219) | 9 |
| 20 A | 109 | 16/16 | 2 | 11 |
| 22 A | 138 | 16/16 | 5 | 13 |

Czyli **przy 14 A dostajemy 47 reszt, 15 z 16 reszt epitopu i ani jednej
reszty szczeliny**, a przy 18 A caly epitop i tylko 219.

**Ale to nie jest darmowe i nie robimy tego teraz.** Wyciecie 47-92 reszt
z bialka o 351 resztach tworzy twarz ciecia, ktora jest wieksza niz sam
epitop — a twarz ciecia to nasz najlepiej udokumentowany artefakt
(38 % projektow siada na powierzchni, ktorej w prawdziwym enzymie nie ma,
notatka 09). Zamienilibysmy jednego konkurenta epitopu na gorszego.

Dlatego kolejnosc jest taka: najpierw zacisk 20 vs 14 (ten pomiar mowi,
czy winna jest szerokosc wiezow, czy geometria), i tylko jesli 14 A tez
oblieje — wracamy do ciecia, z policzona wczesniej powierzchnia blizny.

---

# KOREKTA 18 XI 2026: tytul tej notatki jest NIEUPRAWNIONY

Powtorka na koncie siostry (notatka 21) dorzucila po 4 trajektorie na ramie,
tym razem **bez ucinania zegarem**. Po zsumowaniu obu biegow bramka 1 wyglada
tak:

| | przeszlo bramke 1 |
|---|---|
| 20 A | 3 z 8 (38 %) |
| **14 A** | **1 z 9 (11 %)** |

Fisher dokladny, dwustronny: **p = 0,29** — czyli roznica NIE jest istotna,
ale kierunek jest przeciwny do tego, co napisalem wyzej. Zdanie
**„14 A jest bezpieczne"** opieralo sie na 1/5 wobec 1/4 z biegu, ktory sam
uciąłem, i na tym, ze najwyzsze pLDDT biegu (0,82) padlo na karcie
zacisnietej. Jedna wartosc szczytowa nie jest odsetkiem. Dzisiejsze dane nie
pozwalaja twierdzic, ze 14 A jest bezpieczne — ani ze szkodzi. **Nie wiemy**,
i tak to trzeba zapisac.

Tytul zostawiam niezmieniony, zeby bylo widac, co twierdzilem i kiedy to
upadlo.
