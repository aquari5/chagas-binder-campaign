# 65. Sprostowanie: błąd numeracji w notatkach 60 i 62

Data: 10.12.2026. Znalezione przy sprawdzaniu tropu z epitopem 13G9.

## Błąd

**BindCraft przenumerowuje łańcuch celu na 1…351.** Plik `cel_akt.pdb` ma
numerację **30…380**. Przesunięcie 29, te same typy reszt w tej samej
kolejności.

Moje skrypty (`kontakty.py` i analizy w notatkach 60 i 62) czytały numery
z plików projektów i porównywały je **wprost** z listami w numeracji
`cel_akt.pdb`: twarzą cięcia, centrum aktywnym, hotspotem, epitopem.
Wszystkie te identyfikacje były przesunięte o 29 reszt.

Komórka 12 notatnika robiła to **poprawnie** — wyznacza mapę dopasowaniem
typów reszt i ma o tym komentarz w nagłówku. Nie zauważyłem tego, bo
porównałem swoje liczby kontaktów z jej liczbami, zobaczyłem zgodność co do
sztuki (21, 23, 22, 31, 20, 27, 19, 20) i uznałem całość za potwierdzoną.
Liczba kontaktów **nie zależy od numeracji**, więc ta zgodność nie mówiła
nic o resztach.

## Co się NIE zmienia

**Wszystkie wnioski główne stoją.** Liczba reszt celu w kontakcie jest
niezależna od numeracji, a to na niej opierają się notatki 60 i 62:

| | mediana kontaktów (przeliczone) |
|---|---|
| TYR209 bieg 1 | **21,5** |
| chagas zakazA | 8,0 |
| chagas zakazB | 3,0 |
| chagas bezkary | 4,0 |
| chagas 20 Å | 5,0 |

Wyrok **T1 spełniony** (mediana 21,5 wobec progu 15) jest nietknięty. Tak samo
porównanie z PD-L1 (19–46) i pomiary pLDDT bindera oraz Rg, które też nie
zależą od numeracji celu.

## Co się zmienia — notatka 62 (Tyr209)

| twierdzenie | było (błędnie) | **jest** |
|---|---|---|
| kontakt z twarzą cięcia | 3,7 % | **3,5 %** |
| kontakt z centrum aktywnym | **0,0 %** | **4,5 %** |
| reszty hotspotu w styku | 0,9 / 3 | **0,0 / 3** |
| reszty epitopu 13G9 w styku | 1,6 | **6,8** |

Dwie poprawki są istotne:

**Centrum aktywne nie jest 0,0 %.** Bindery dotykają go średnio w 4,5 %
kontaktów. Zdanie z notatki 62 „kontakt z resztami katalitycznymi wynosi
0,0 % w każdej z ośmiu struktur" jest **nieprawdziwe** i je wycofuję.
Nie zmienia to wniosku, że Tyr209 nie jest miejscem katalitycznym i że
bieg nie daje inhibitora — 4,5 % to styk marginalny, nie zajęcie kieszeni.

**Binder nie dotyka wskazanego hotspotu w ogóle: 0,0 z 3.** Pisałem 0,9 z 3.
Wniosek jest więc mocniejszy, nie słabszy: hotspot zadziałał **wyłącznie**
jako kierunek dla optymalizatora, a powstały interfejs leży obok niego.

## Co się zmienia — notatka 60 (kara za twarz cięcia)

| grupa | było (błędnie) | **jest** |
|---|---|---|
| zakaz A (z karą) | 5,2 % | **0,0 %** |
| zakaz B (z karą) | 1,6 % | **0,0 %** |
| bez kary | 11,5 % | **11,5 %** |
| 20 Å (bez kary) | 13,5 % | **3,5 %** |
| g0 (bez kary) | 41,7 % | **WYCOFANE** |

Wniosek „kara działa" **wzmacnia się**: z karą jest dokładnie **0,0 %**
kontaktów na twarzy cięcia, bez kary 3,5–11,5 %. Zbieżność 11,5 % w obu
rachunkach jest przypadkiem.

**Datum 41,7 % wycofuję w całości.** Biegi `wyn_szerokie/g0` i `wyn_waskie/g1`
użyły **innego celu**: łańcuch A ma tam **341 reszt**, czyli
`cel_kaggle.pdb`, a nie 351-resztowy `cel_akt.pdb`. Ich reszt nie da się
odnieść do naszych list w ogóle, a nie tylko z przesunięciem. Dopasowanie
typów reszt odrzuciło wszystkie 7 struktur i dzięki temu to wyszło.

## Trop z epitopem 13G9 — zamknięty jako nierozstrzygnięty

Z poprawną numeracją bindery Tyr209 dotykają epitopu 13G9 średnio **6,8**
reszty (stare biegi: 2,3–4,3), a reszty **171** dotyka **8 z 8** projektów.
Wyglądało to na trafienie w epitop prawdziwego przeciwciała o KD 0,72 nM.

Model zerowy: 20 000 losowych płatów powierzchniowych po 22 reszty
(mediana styku binderów).

| | |
|---|---|
| reszt epitopu w losowym płacie | średnia 1,72, mediana 0, 95. centyl 11 |
| płatów losowych z ≥ 1 resztą epitopu | 33,5 % |
| płatów losowych z ≥ 3 resztami | 22,5 % |
| **P(losowy płat ≥ 6,8)** | **0,093** |

Wzbogacenie 4× wobec średniej, ale **p = 0,093** przy n = 8 z jednego miejsca.
Epitop 13G9 to 19 reszt tworzących spory ciągły płat, więc binder lądujący
w tej okolicy trafia w niego często przez przypadek. **Nie twierdzę, że
bindery celują w epitop 13G9.** Wycofuję to, co napisałem o tym w rozmowie
przed sprawdzeniem.

## Poprawione narzędzie

`kontakty2.py` (w `04_ocena/kontakty/`) wyznacza mapę numeracji dopasowaniem
typów reszt, wymaga zgodności ≥ 99 % i **pomija plik**, gdy jej nie ma,
raportując liczbę pominiętych. Stary `kontakty.py` liczy tylko liczbę
kontaktów — jej numeracja nie dotyczy — i tylko do tego wolno go używać.
