> **UNIEWAZNIONE 21 XI 2026 — patrz notatka 34.** Wszystkie liczby o
> miejscu w tej notatce liczono na numeracji trajektorii zamiast PDB.
> Poprawnie: bindery trafiaja w epitop. Czesc o kosztach, czasach i skali
> 13G9 zostaje w mocy.

# 30. Więź na hotspoty da się spełnić palcem. Mamy mechanizm 0 na 56

**Data:** 20 XI 2026. Bieg `epitop_zakaz_KR` na koncie siostry, 6 h 18 min,
hotspoty **117, 118, 127** wzięte z kompleksu 3OPZ, para na zakazie K/R.

## Wynik: znowu zero

| | |
|---|---|
| trajektorii | 6 |
| przez wszystkie bramki | 1 |
| **trafień w epitop** | **0 z 6** |
| licznik epitopu | **0 na 56** |

Próg sygnału był ustalony przed danymi na 2 trafienia. Nie został osiągnięty
nawet w połowie. Jedyna trajektoria, która przeszła bramki (ramię z zakazem
K/R), ma dG **−12,65** i dSASA **675 Å²**, czyli **31 %** i **39 %** skali
z 13G9 — gorzej niż nasz poprzedni najlepszy (67 % i 67 %).

## Ale ten bieg dał coś, czego nie miał żaden poprzedni: mechanizm

Po raz pierwszy celowaliśmy w **konkretne** miejsce, więc dało się zmierzyć
**jak** chybiliśmy. Gdzie faktycznie siadły:

| struktura | ramię | reszt w styku | reszty celu | środek bindera od epitopu |
|---|---|---|---|---|
| 0_s655780 | C | 3 | 282, 331, 332 | 34,7 Å |
| 0_s675465 | C | 6 | 29, 90, 92, 93, 172, **282** | 33,6 Å |
| 0_s931809 | C | 1 | **282** | 29,5 Å |
| 1_s675465 | C,K,R | 14 | 1,2,3,5,39,45,46,48,304,306,332,336,337,339 | 35,8 Å |
| 1_s931809 | C,K,R | 4 | 89, 90, 93, **219** | 29,7 Å |
| 1_s655780 | C,K,R | 8 | 29,90,93,218,**219**,220,**254**,**283** | 19,2 Å |

**Zero kontaktów z hotspotami. Zero z epitopem.** Wracają 282, 219, 254, 283 —
ta sama szczelina, co od notatki 09.

A teraz sedno. Minimalna odległość **jakiegokolwiek atomu bindera** od
hotspotu:

| struktura | min. dystans do hotspotu | spełnia 20 Å? | rozciągłość bindera |
|---|---|---|---|
| 1_s931809 | **3,7 Å** | TAK | 55,0 Å |
| 1_s655780 | **4,7 Å** | TAK | 54,2 Å |
| 0_s675465 | **5,7 Å** | TAK | 62,3 Å |
| 0_s931809 | 9,6 Å | TAK | 66,4 Å |
| 0_s655780 | 14,9 Å | TAK | 52,2 Å |
| 1_s675465 | 18,2 Å | TAK | 45,9 Å |

**Wszystkie sześć spełniły więź `inter_contact_distance = 20 Å`** — i mimo to
żadna nie zbudowała interfejsu przy hotspotach. Powód jest geometryczny:
**binder ma rozciągłość 46–66 Å, a promień więzi to 20 Å.** Więź jest więc
spełnialna **wystawionym palcem**, podczas gdy korpus wiąże 30 Å dalej.

To nie jest „więź jest luźna" z notatki 16. To mocniejsze: **więź nie
ogranicza miejsca interfejsu, tylko położenie najbliższego atomu.**

## Co to robi z poprzednimi wnioskami

**Zacisk do 14 Å nie mógł zadziałać** — i teraz wiemy dlaczego. Cztery z tych
sześciu struktur spełniłyby także 14 Å (3,7 · 4,7 · 5,7 · 9,6 Å). Przy
binderze o rozciągłości 50 Å **każdy promień powyżej jakichś 8 Å** da się
spełnić wystającą pętlą. Notatka 21 szukała więc efektu tam, gdzie go
geometrycznie być nie mogło.

**Sprawdziłem, czy to nie błąd numeracji**, bo 0 na 56 wyglądało na zepsutą
więź. Nie jest:

    prosilismy o reszty PDB: [117, 118, 127]
    opt['hotspot'] = [87, 88, 97] -> reszty PDB [117, 118, 127]   ZGODNE
    stare 59,119,312 -> dostalismy [59, 119, 312]                 ZGODNE

ColabDesign mapuje numerację PDB poprawnie. Więź wskazuje właściwe reszty
i jest spełniana — tylko spełnianie jej nic nie znaczy.

## Para na zakazie K/R: nie orzekam

Ramię z zakazem dało jedyną trajektorię przez bramki i dwie struktury
z 14 kontaktami wobec 1–6 w kontroli, ale przy n = 3 na ramię i zerowym
trafieniu w epitop po obu stronach **nie ma czego porównywać**. Pytanie
o chemię zostaje otwarte do czasu, gdy bindery zaczną w ogóle siadać
w okolicy.

## Następny krok wynika wprost z pomiaru

`inter_contact_distance` musi zejść **poniżej 10 Å**, żeby więź ograniczała
**interfejs**, a nie położenie najbliższego atomu. Notatka 16 mówi, że 10 Å
obejmuje 10 reszt celu — czyli dokładnie tyle, ile ma interfejs.

Zastrzeżenie i powód, dlaczego to nie jest powtórka: notatka 17 zapisała, że
„10 Å / n=3 / waga 2.0 zabiło zwijanie", ale tam zmieniono **trzy** rzeczy
naraz. **Sama odległość 10 Å nigdy nie była sprawdzona osobno.**

Druga dźwignia, jeśli to nie wystarczy: nasza łatka `zakazane_reszty` —
kara za kontakt ze szczeliną 219/252/282/283. Atakuje objaw, nie przyczynę,
więc idzie druga.

Powiązane: [16] (20 Å obejmuje 39 % białka — teraz wiemy, że to nie cała
prawda), [21] (zacisk nie mógł zadziałać), [28] (skąd hotspoty), [29] (skala).
