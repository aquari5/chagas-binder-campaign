# Budowa celu — trans-sialidaza T. cruzi

*10 XI 2026. Projekt „Białka 6". Cztery rzeczy wyszły inaczej, niż zakładałem,
i trzy z nich zmieniły decyzje.*

---

## 1. 1S0I był złym szablonem

Wczoraj mierzyłem epitop na 1S0I, bo ma 1,6 Å. Sprawdzając rekordy SEQADV
okazało się, że **1S0I i 1S0J mają znokautowany Asp59** — to katalityczna
reszta, wyłączona po to, żeby złapać substrat w miejscu aktywnym.

**Leży 3,6 Å od epitopu.** Projektowanie na niej znaczyłoby projektowanie
na powierzchni, której w prawdziwym enzymie nie ma.

Przejrzałem wszystkie 13 struktur T. cruzi. Tylko pięć ma jednocześnie
kompletny epitop, uporządkowaną pętlę Tyr119 i dziki Asp59.

**Wybrany: 1MS4** (apo, 2,21 Å, bez liganda). Do kontroli krzyżowej:
1MR5 (druga forma krystaliczna) i 3B69 (1,67 Å, ligand usunięty).

## 2. W większości struktur pętla Tyr119 jest NIEWIDOCZNA

To jest najciekawsze odkrycie dnia. W 1MS3, 1MS9, 1MS1, 1MS5, 1MS8, 2AH2
**brakuje części reszt epitopu, a Tyr119 nie ma łańcucha bocznego w ogóle.**

Czyli ta pętla jest w krysztale **nieuporządkowana** — za ruchliwa, żeby
ją zobaczyć. To nie jest wada danych. To jest bezpośrednie potwierdzenie
mechanizmu z literatury: **pętla jest ruchoma, a przeciwciało ją
unieruchamia.**

## 3. POPRAWKA do wczorajszego wniosku

Napisałem wczoraj, że pętla nie zmienia konformacji (0,77 Å). **Liczyłem to
na 1MS3, czyli na strukturze, w której tej pętli nie ma.** Porównanie objęło
tylko te reszty, które były obecne wszędzie — a więc pomijało dokładnie to,
co miało być sprawdzone.

Przeliczone na strukturach, w których pętla JEST:

| struktura | stan | rdzeń | pętla (CA) | łańcuchy boczne epitopu |
|---|---|---|---|---|
| 3B69 | odniesienie | — | — | — |
| 1MR5 | apo | 0,63 Å | 0,57 Å | 2,03 Å |
| 1MS4 | apo | 0,52 Å | 0,38 Å | 1,99 Å |
| **3OPZ** | **z przeciwciałem** | 0,50 Å | **0,66 Å** | **2,06 Å** |

**Wniosek się utrzymuje, ale z lepszego powodu.** Szkielet pętli nie rusza
się wcale. Łańcuchy boczne rozrzucone są o ~2 Å — ale struktura
z przeciwciałem **nie odstaje bardziej niż dwie struktury apo odstają od
siebie**. Czyli to jest zwykły rozrzut między kryształami, a nie przebudowa.

**Przeciwciało nie przerabia epitopu. Projektowanie na wolnym enzymie jest
uprawnione.**

## 4. NIE WOLNO przycinać celu

Chciałem wyciąć samą domenę katalityczną (1–380), żeby potanieć obliczenia.
Najczystsze cięcie wypada na reszcie 380 — i wtedy:

- **odsłania się 18 reszt hydrofobowych**, dotąd schowanych w styku domen
- **styk leży 3,0 Å od epitopu**

Czyli przycięcie stworzyłoby sztuczną, lepką łatę tuż obok miejsca, w które
celujemy. Projekty lądowałyby na niej zamiast na epitopie — **czyli dokładnie
ten błąd, o którym jest cała nasza hipoteza z notatki 37.** Omal nie
wbudowałem go we własny cel.

**Decyzja: cały enzym, 623 reszty.** Drożej, ale uczciwie.

---

## Co jest gotowe

```
~/bialka-env/chagas/cele/
  cel_glowny.pdb     1MS4, apo 2,21 A        <- do projektowania
  cel_kontrola.pdb   1MR5, apo 2,25 A        <- kontrola krzyzowa
  cel_wysoka_r.pdb   3B69, 1,67 A            <- kontrola krzyzowa
  cel.json           epitop, hotspoty, ostrzezenia
```

**Hotspoty** (54 % powierzchni zakrywanej przez przeciwciało):
Arg117, Lys199, Lys200, Lys201, Arg127

## Wskazówka projektowa, która z tego wynika

Epitop niosą **długie, giętkie lizyny i argininy**, a ich położenie waha się
o ~2 Å między strukturami. Projektowanie pod dokładną geometrię mostków
solnych byłoby budowaniem na piasku.

**Celować w szkielet i w ogólną komplementarność ładunku, nie w konkretne
pary atomów.**

## Uwaga, którą trzeba nieść dalej

Reszta 58 to **Phe, a dziko jest Asn** — i tak jest we **wszystkich**
strukturach tego enzymu, bo cała rodzina struktur pochodzi z jednego
konstruktu. Leży 3,5 Å od epitopu, więc zaprojektowane białko może jej
dotknąć. Przy walidacji eksperymentalnej trzeba wiedzieć, czy białko
produkowane do pomiaru ma Phe czy Asn w tym miejscu.
