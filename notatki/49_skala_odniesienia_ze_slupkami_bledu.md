# Skala odniesienia ze slupkami bledu. mpnn8 jest nieodroznialny od 13G9

Data: **26 XI 2026**. Skrypt: `~/bialka-env/chagas/szum_skali_odniesienia.py`,
wynik: `~/bialka-env/chagas/czolowka_pozy_af2/szum_odniesienia/wynik.json`.

Notatka 48: relaksacja ma szum 2-3,3 kcal. Ale **liczby odniesienia tez
byly policzone raz** - caly projekt porownywal sie z dwiema cyframi bez
slupkow bledu. Tu po 4 niezalezne relaksacje obu.

## Wynik: wszystko po 4 powtorzeniach

| bialko | dG | dSASA | SC | hb | unsat |
|---|---|---|---|---|---|
| **LCB1** (de novo, dziala) | **-69,84 +- 3,07** | 1919,8 +- 29,3 | 0,69-0,72 | 10-11 | 4-5 |
| **mpnn8** (nasz) | **-41,07 +- 3,33** | 1839,6 +- 85,4 | 0,56-0,61 | 8-10 | 1-3 |
| **13G9** (KD 0,72 nM) | **-38,34 +- 1,44** | 1809,0 +- 56,8 | 0,49-0,56 | 10-13 | 1-3 |
| mpnn2 (nasz) | -32,25 +- 1,92 | 1858,8 +- 61,9 | 0,52-0,58 | 5-7 | 3-6 |

Welch t na dG:

| porownanie | t | df | wniosek |
|---|---|---|---|
| **mpnn8 vs 13G9** | **-1,51** | 4,1 | **roznica nieistotna** |
| mpnn8 vs LCB1 | +12,71 | 6,0 | roznica istotna |
| mpnn8 vs mpnn2 | -4,59 | 4,8 | roznica istotna |
| 13G9 vs LCB1 | +18,60 | 4,3 | roznica istotna |

## Trzy wnioski

**1. Energia i powierzchnia interfejsu mpnn8 sa statystycznie
nieodroznialne od prawdziwego przeciwciala neutralizujacego.**
dG -41,07 +- 3,33 wobec -38,34 +- 1,44 (t = -1,51, nieistotne), dSASA
1839,6 +- 85,4 wobec 1809,0 +- 56,8. Punktowo nasza wartosc jest nawet
**nizsza** (lepsza) od sredniej 13G9. Przy 12 miesiacach pracy na laptopie
bez karty graficznej to najdalej, dokad ten projekt doszedl.

**2. LCB1 zostaje w innej lidze.** -69,84 wobec -41,07, t = 12,7.
Roznica ~29 kcal, zakresy nie zachodza nawet blisko. Czyli skala ma dwa
poziomy: "przeciwcialo neutralizujace" (-38) i "najlepszy znany binder
de novo" (-70). My jestesmy na pierwszym, nie na drugim.

**3. Pierwotna liczba 13G9 (-40,48) byla NAJLEPSZA z czterech.**
Zakres wyszedl -40,48..-37,35, a my przez caly projekt porownywalismy sie
z gorna skrajnoscia rozkladu. Dokladnie ten blad, ktory szum powoduje przy
jednym pomiarze: liczba, ktora zakotwiczyla cala ocene projektu, lezala na
brzegu wlasnego rozkladu.

Zmienia to tez zdanie "przylegamy lepiej niz przeciwcialo": SC 13G9 po
4 powtorzeniach to **0,49-0,56**, a mpnn8 **0,56-0,61**. Czyli tym razem
przewaga jest realna, choc zakresy sie stykaja.

## Czego to nie dowodzi - i to jest powazne zastrzezenie

**Porownujemy strukture PRZEWIDZIANA z dwiema strukturami DOSWIADCZALNYMI.**

13G9 i LCB1 to krysztaly - mierzone, z niedoskonalosciami, jakie ma
prawdziwe bialko. mpnn8 to poza z AF2, ktora przeszla FastRelax.
Model moze dac interfejs **wyidealizowany**: zbyt gladki, zbyt dobrze
upakowany, bo nie ma w nim nic, czego model nie umial przewidziec.
Rosetta ocenia wtedy cos, co nie istnieje.

To nie jest zastrzezenie formalne - to najprawdopodobniejsze wyjasnienie
tego, dlaczego nasza liczba wyszla tak dobrze. Rozstrzygnac moze tylko
pomiar.

Pozostale zastrzezenia:

- **dG z Rosetty nie przelicza sie na KD.** 13G9 ma zmierzone 0,72 nM;
  z naszego dG nie wynika zadna wartosc powinowactwa.
- Poza mpnn8 pochodzi z modelu o wyzszym i_pTM. Jego **dwa modele zgadzaja
  sie co do 1,6 A** (najlepiej w calej osmiorce - notatka 47), co jest
  najmocniejszym argumentem za tym, ze ta poza nie jest przypadkowa.
  Ale krysztalu nie mamy.
- `unsat` i liczba wiazan wodorowych wahaja sie tak mocno (notatka 48),
  ze nie powinny wchodzic do porownan.

## Stan projektu po tej notatce

Najlepszy projekt (`g0_l62_s655780_mpnn8`, 62 reszty):

- interfejs **nieodroznialny od przeciwciala neutralizujacego** pod
  wzgledem energii i powierzchni, z lepszym dopasowaniem ksztaltu;
- siada na **epitopie 13G9** (8 reszt, w tym Tyr119, 121, 311, 312)
  i dotyka Asp59 z miejsca aktywnego;
- **oba modele AF2 zgadzaja sie co do 1,6 A** - najlepiej okreslona poza
  z calej osmiorki;
- i nie zostal zmierzony przez nikogo, bo nie ma na to 3 184 USD.

Patrz tez: 48 (szum relaksacji), 47 (cala czolowka, ranking), 46, 45, 44.
