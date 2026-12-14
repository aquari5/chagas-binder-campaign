# Filtr ma racje. i_pTM sledzi POZE, nie pewnosc - teza z 42 i 43 upada

Data: **25 XI 2026**, kilkadziesiat minut po notatce 43.
Skrypt: `~/bialka-env/chagas/czy_ptm_dobrze_siada.py`,
wynik: `~/bialka-env/chagas/czy_ptm_dobrze_siada/wynik.json`.

## Pytanie, ktore rozstrzygalo wszystko

Notatki 42 i 43 pokazaly, ze cztery prawdziwe bindery de novo dostaja
w trybie AF2-ptm i_pTM 0,10-0,20 przy progu 0,50. Postawilem z tego teze,
ze **prog jest zle wykalibrowany** - ze filtr "nie widzi" prawdziwych
styków. Byly dwie mozliwosci i nie dalo sie ich rozdzielic bez pomiaru:

- **(a)** AF2-ptm stawia binder **dobrze**, tylko bez pewnosci
  -> filtr wyrzuca poprawne struktury, teza stoi;
- **(b)** AF2-ptm stawia binder **zle**
  -> niski i_pTM jest uczciwy, filtr dziala jak powinien, teza upada.

Zmierzone: RMSD atomow CA bindera **po nalozeniu na CEL** (nie na binder),
wobec struktury krystalicznej.

## Wynik

| binder | tryb | i_pTM | pLDDT | RMSD celu | **RMSD bindera** |
|---|---|---|---|---|---|
| LCB1 | ptm | 0,102 | 0,885 | 0,25 A | **41,67 A** |
| LCB1 | multimer | **0,846** | 0,831 | 0,23 A | **0,83 A** |
| LCB3 | ptm | 0,126 | 0,895 | 0,26 A | **20,91 A** |
| LCB3 | multimer | 0,234 | 0,711 | 0,27 A | **34,21 A** |

RMSD celu 0,23-0,27 A w kazdym przypadku, czyli nalozenie jest poprawne
i liczby dla bindera sa wiarygodne.

## Odpowiedz: **(b)**. Teza upada

i_pTM sledzi poprawnosc pozy niemal idealnie:

```
  0,846  ->   0,83 A   (praktycznie krystal)
  0,234  ->  34,21 A   (zle miejsce)
  0,126  ->  20,91 A   (zle miejsce)
  0,102  ->  41,67 A   (zle miejsce)
```

**Niski i_pTM nie znaczy "model niepewny". Znaczy "model postawil binder
w innym miejscu".** 41,67 A to nie jest niedokladnosc - to jest inna
strona bialka.

Czyli: AF2-ptm **naprawde nie umie zadokowac** LCB1 ani LCB3 z samej
sekwencji, mimo ze pewnie je zwija (pLDDT 0,885 i 0,895 - samo bialko
dobrze, ustawienie wzgledem celu zle). A filtr BindCraftu, odrzucajac te
predykcje, **robi dokladnie to, do czego jest** - wyrzuca zle
przewidziane kompleksy.

## Co z tego zostaje, a co trzeba wycofac

**WYCOFANE** (notatki 42 i 43, poprawione u gory kazdej):

- "prog 0,50 jest stosowany w zlej skali" - nie jest; prog uczciwie
  odzwierciedla poprawnosc ustawienia;
- "filtr odrzuca prawdziwe bindery" - odrzuca **zle predykcje**
  prawdziwych binderow, co jest czym innym i co jest prawidlowe;
- **cala podstawa zgloszenia na GitHuba. Nie ma czego zglaszac.**

**ZOSTAJE** jako fakt o rurociagu, bez pretensji do odkrycia:

- Domyslne nastawy BindCraftu walidują trybem AF2-ptm, a ten tryb nie
  dokuje 4 z 4 testowanych binderow spoza rodowodu AF2. Dla **wlasnych**
  projektow BindCraftu (robionych backpropem przez AF2-multimer) moze
  byc zupelnie wystarczajacy - i nic z naszych danych temu nie przeczy.
- Kontrola pozytywna zdala dwa razy: BINDI przeszedl piec modeli
  multimera z i_pTM 0,90-0,91 (notatka 43), a LCB1 w multimerze dostal
  0,846 przy RMSD 0,83 A. Czyli **gdy AF2 dokuje poprawnie, filtr
  przepuszcza** - i to jest najlepszy dowod, ze filtr dziala.

## Nauczka

Dwa dni temu (notatka 39) zapisalem: *"zgodnosc z wlasna hipoteza nie jest
dowodem"*. Dzis zrobilem to samo w wersji gorszej - zbudowalem teze na
czterech zgodnych liczbach i **byla to teza o braku czegos** ("filtr nie
widzi"), ktorej nie da sie potwierdzic przez dosypywanie kolejnych
przypadkow. Cztery bindery dawaly cztery razy ten sam niski wynik
i wygladalo to coraz mocniej, a rozstrzygniecie dala **jedna liczba
innego rodzaju** - odleglosc od krystalu.

**Nauczka: zanim dolozysz piaty przypadek do tej samej miary, poszukaj
pomiaru, ktory moze teze ZABIC.** Replikacja wzmacnia, ale tylko pomiar
o innej naturze rozstrzyga. Dobrze, ze ten test byl zaplanowany przed
zgloszeniem, a nie po.

Patrz tez: 42 i 43 (z poprawkami), 39 (ta sama nauczka, slabsza wersja),
35 (pierwszy pomiar LCB1).
