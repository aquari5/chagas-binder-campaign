# Jak przyciąć cel — cztery próby, trzy błędne

*10 XI 2026. Pytanie brzmiało prosto: czy da się zmniejszyć 623-resztowy
enzym, żeby zmieścił się na darmowym GPU. Odpowiedź zajęła cztery podejścia,
bo trzy pierwsze były złe i każde z innego powodu.*

---

## Dlaczego w ogóle przycinać

BindCraft wymaga **minimum 32 GB pamięci GPU**. Kaggle daje dwa T4 po 16 GB,
i to **osobno** — nie sumują się. Autorzy BindCrafta piszą wprost:
*„zawsze przycinaj cel do najmniejszego możliwego rozmiaru"*.

Czyli standardowa praktyka całej dziedziny to przycinać. To jest ciekawe samo
w sobie, bo zaraz zobaczymy, co przycinanie robi.

## Próba 1: kula wokół epitopu — ZŁA

Wybieram wszystko w promieniu R od epitopu.

| promień | reszt | nowo odsłonięta hydrofobowość |
|---|---|---|
| 16 Å | 217 | 1186 Å² |
| 20 Å | 284 | 1649 Å² |
| 26 Å | 384 | 968 Å² |
| 30 Å | 440 | 767 Å² |

**Każdy promień otwiera rdzeń.** To jest β-propeller — nie da się z niego
wyciąć kawałka, nie przecinając środka.

## Próba 2: sama warstwa powierzchniowa — ZŁA

Zamiast bryły, tylko reszty wystawione na zewnątrz. Najlepszy wariant:
58 reszt, 330 Å² sztucznej powierzchni. Ale **307 z tych 330 Å² leży bliżej
niż 10 Å od epitopu** — czyli dokładnie tam, gdzie projektujemy.

## Próba 3: kula 16 Å jako pilot — ZŁA Z INNEGO POWODU

Zbudowałem i obejrzałem: **217 reszt w 23 kawałkach łańcucha**, w tym
pojedyncze reszty 7, 13, 29, 263, 265, 467, 580. To nie jest białko, to jest
szrapnel. Usunąłem plik, żeby nikt go przez przypadek nie użył.

## Próba 4: domena katalityczna 1–380 — DOBRA

Wcześniej **sam to odrzuciłem** w notatce 01, pisząc, że styk domen leży
3,0 Å od epitopu. To była prawda, ale źle odczytana.

Zmierzyłem jeszcze raz, pytając wprost: **czy domena lektynowa sąsiaduje
z epitopem?**

| strefa wokół epitopu | reszt z domeny lektynowej |
|---|---|
| 8 Å | **0** |
| 10 Å | **0** |
| 12 Å | 2 (reszty 471, 473) |

**Najbliższa reszta lektyny jest 10,4 Å od epitopu, i leży POD nim** — kąt
22° względem kierunku w głąb białka. Czyli białko siadające na epitopie
wystaje na zewnątrz, a lektyna jest pod spodem i nie zawadza.

To, co mierzyłem wcześniej jako „3,0 Å", to były reszty **domeny
katalitycznej** dotykające lektyny — a nie sama lektyna. Epitop siedzi nad
stykiem domen, ale sam styk jest schowany.

### Co kosztuje to cięcie

Twarz cięcia to **1127 Å²** sztucznej powierzchni — ale **tylko 141 Å²
z tego leży bliżej niż 10 Å od epitopu** (7 reszt). Reszta, 986 Å², jest po
drugiej stronie, wokół reszt 325–328, 297, 267, 380.

Dla porównania: sam epitop ma 870 Å². Czyli sztuczna powierzchnia przy
miejscu projektowania jest **mała względem celu**.

---

## Co z tego wynika i jak to kontrolujemy

Cel: **`cel_projekt.pdb`, reszty 1–380, jeden ciągły kawałek**, epitop
kompletny, hotspoty obecne.

Twarz cięcia jest **wypisana co do reszty** w `cel_projekt.json`. Zasada:

> Projekt, którego powierzchnia kontaktu zahacza o twarz cięcia, jest
> odrzucony — a **liczba takich projektów jest wynikiem**, nie odpadem.

Bo to jest bezpośredni pomiar naszej własnej hipotezy z notatki 37:
**czy projektowanie ląduje tam, gdzie łatwo, zamiast tam, gdzie ważne.**
Tu po raz pierwszy mamy sztuczną łatwą powierzchnię o znanym położeniu
i znanej wielkości, obok prawdziwego celu. To jest kontrola, jakiej
w wyzwaniu 5 nie mieliśmy.

I każdy projekt przechodzi potem przez **pełny enzym** (`cel_glowny.pdb`),
gdzie tej twarzy nie ma.

## Rachunek za GPU, uczciwie

| opcja | pamięć | koszt | co da |
|---|---|---|---|
| Kaggle T4 | 16 GB | 0 zł | **spróbować; może nie zmieścić** |
| Colab Pro | A100 40 GB | ~10 USD/mies. | ~18 h A100 — pilot |
| Colab Pro+ | A100 40 GB | ~50 USD/mies. | ~110 h — prawdziwa kampania |

BindCraft potrzebuje „co najmniej kilkuset trajektorii", a dla trudnych
celów kilku tysięcy. **18 godzin A100 to pilot, nie kampania.** Nie będę
udawać, że 10 dolarów załatwia sprawę.

Kolejność: **najpierw darmowy Kaggle**, żeby sprawdzić, czy potok w ogóle
chodzi i czy 380 reszt się mieści. Pieniądze dopiero wtedy, gdy wiadomo,
że jest co liczyć.
