# 26. Walidacja AF2: 0 na 140. Bindery się zwijają, ale nie wiążą

**Data:** 19 XI 2026. Bieg `walidacja_af2` na koncie siostry, **2,66 h**,
280 przewidywań (140 sekwencji × 2 modele), wszystko policzone, nic nie ucięte.

To pierwszy bieg w tym projekcie, który **odpowiedział na swoje pytanie
w całości** — bez ucinania zegarem, bez losowych pułapek, bez moich łatek.

## Wynik

| miara | próg | min | mediana | max | spełnia |
|---|---|---|---|---|---|
| pLDDT | ≥ 0,80 | 0,723 | 0,897 | 0,959 | **267/280 (95 %)** |
| pTM | ≥ 0,55 | 0,806 | 0,824 | 0,836 | **280/280 (100 %)** |
| **i_pTM** | **≥ 0,50** | 0,117 | 0,145 | **0,250** | **0/280 (0 %)** |
| pAE | ≤ 0,35 | 0,661 | 0,773 | 0,813 | **0/280 (0 %)** |
| i_pAE | ≤ 0,35 | 0,766 | 0,892 | 0,934 | **0/280 (0 %)** |

**Zero kandydatów na 140 przechodzi wszystkie progi.** Najlepszy i_pTM w całej
stawce: **0,206** — przy progu 0,50.

Rozkład jest jednoznaczny: **binder zwija się znakomicie i nie wiąże celu.**
pLDDT mediana 0,897 mówi, że to porządne białko. i_pTM 0,145 i i_pAE 0,892
mówią, że AF2 nie wierzy w ten interfejs.

## Moja nadzieja była błędna: MPNN NIE poprawił i_pTM

Pisałem w notatce 23, że nie wolno orzekać z i_pTM trajektorii, bo sekwencja
trajektorii nie jest białkiem, i że po MPNN może być lepiej. **Nie jest.**

| szkielet | i_pTM trajektorii | po MPNN (max) | zmiana |
|---|---|---|---|
| g0_l64_s675465 | **0,29** | 0,170 | **−0,120** |
| g1_l57_s931809 | 0,23 | 0,169 | −0,061 |
| g0_l61_s350389 | 0,18 | 0,141 | −0,039 |
| g0_l63_s329454 | 0,17 | 0,149 | −0,021 |
| g0_l62_s655780 | 0,18 | 0,180 | +0,001 |
| g0_l73_s772034 | 0,15 | 0,163 | +0,013 |
| g1_l67_s874507 | 0,17 | **0,206** | +0,036 |

W czterech z siedmiu przypadków **pogorszyło**, i to najmocniej u tego, który
miał najwyższy i_pTM trajektorii. Przeprojektowanie sekwencji nie ratuje
złego szkieletu — to teraz zmierzone, nie przypuszczane.

## Rosetta kontra AF2: wierzyć AF2

To jest najważniejsza lekcja metodologiczna tego biegu. Notatka 24 mówiła,
że **12 z 14 kandydatów przechodzi wszystkie progi Rosetty** — dG do −27,3,
dSASA do 1270 Å², dopasowanie kształtu do 0,77. AF2 mówi: zero.

Korelacja dG z i_pTM na 140 kandydatach: **r = +0,161**.

Uwaga na znak: dG jest tym lepsze, im **niższe**, a i_pTM im **wyższe**, więc
zgodność dałaby r **ujemne**. Wyszło słabo dodatnie, czyli **brak związku,
jeśli nie lekko w złą stronę**. Najlepszy po Rosetcie (dG −11,37) ma i_pTM
0,183; najlepszy po AF2 (0,206) ma dG −11,20. Ranking Rosetty nie mówi
o wiązaniu nic.

Wytłumaczenie: `FastRelax` dostaje kompleks i wtłacza go w najbliższe
minimum energetyczne, **zakładając, że kompleks istnieje**. AF2 pyta, czy
w ogóle powstanie. Dla projektowania de novo to AF2 koreluje z wynikiem
doświadczalnym — na tym stoi cała praca o BindCrafcie. Liczby Rosetty były
mirażem i nie wolno mi było ogłaszać ich jako „prawdziwych interfejsów".

## Hotspoty: znowu bez różnicy

| hotspoty | n | i_pTM mediana | max |
|---|---|---|---|
| z epitopu | 40 | 0,146 | 0,206 |
| z kieszeni | 100 | 0,144 | 0,180 |

Mediany nierozróżnialne. Trzeci niezależny pomiar mówiący to samo
(notatka 22: p = 1,000).

## Werdykt

**Nie mamy bindera.** I wiemy to teraz z n = 140, nie z n = 1.

Wąskie gardło nie jest w sekwencji, nie w schładzaniu, nie w dyskretyzacji
i nie w wyborze miejsca. Jest w tym, że **etap projektowania nigdy nie
znalazł interfejsu, w który AF2 by uwierzył**: najwyższe i_pTM w historii
projektu to 0,29 w trajektorii i 0,206 po walidacji, przy progu 0,50.

## Dokąd to prowadzi, i to jest mocno umocowane

Z odzyskanego modelu funkcji straty (R² = 1,0000, 2131 iteracji):

| składnik | udział w stracie |
|---|---|
| `i_con` (kontakt z celem) | **48 %** |
| `rg` (zwartość) | 25 % |
| `con` (kontakt własny) | 29 % |
| **`i_ptm`** | **0,4 %** |

Optymalizujemy więc „**bądź blisko celu i bądź zwarty**", a nie „**wiąż
cel**". I dokładnie to dostajemy: 140 sekwencji, które świetnie się zwijają,
siadają obok celu i mają i_pTM 0,15.

`weights_iptm = 3,0` było raz sprawdzone i wypadło gorzej — ale ten test
oblał kryterium, które samo orzekło „nie orzekam", miał małe n i był zrobiony
**przed** odkryciem, że `sample_models = True` losuje model w każdej
iteracji. Zasługuje na powtórkę zrobioną porządnie: `sample_models = False`,
po kilka trajektorii na ramię, kryterium na i_pTM trajektorii.

Powiązane: [24] (liczby Rosetty, które się nie potwierdziły), [23], [22], [25].

---

# OSLABIENIE 20 XI: ta miara nie przeszla kontroli ze znana odpowiedzia

Notatka 29: prawdziwe przeciwcialo 13G9 (KD 0,72 nM) puszczone przez TEN SAM
rurociag dostalo **pLDDT 0,345** — AF2 z pusta MSA nie potrafi zwinac domeny
zmiennej przeciwciala. Jego i_pTM 0,091 jest wiec bezwartosciowe.

Zdanie „**Nie mamy bindera. I wiemy to teraz z n = 140**" bylo postawione za
mocno. Te 140 pomiarow zostaje jako fakt, ale **nie jest wyrokiem**: miara,
ktora nie rozpoznaje znanej odpowiedzi, nie moze skazywac. Co innego zostaje
prawda niezaleznie — nasze projekty nie dotykaja epitopu (0 na 50).

Po stronie Rosetty, po relaksacji i na tej samej skali: nasz najlepszy
projekt ma **67 %** dG i **67 %** dSASA prawdziwego przeciwciala, przy
lepszym dopasowaniu ksztaltu. A samo 13G9 ma SC 0,56, czyli **oblaloby**
prog 0,60 z filtrow BindCraftu.
