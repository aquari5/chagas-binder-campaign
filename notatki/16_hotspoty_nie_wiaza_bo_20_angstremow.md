# 16. Dlaczego hotspoty nie działają: tolerancja kontaktu to 20 Å

15 XI 2026. Z pary `ts-chagas-para` + `-para-2` (26 trajektorii, 22 struktury,
22,28 h kwoty, zgodnie z przewidywaniem 21,1 h).

## Werdykt pary: waga i_ptm NIE działa

Kryterium było zapisane przed biegiem (notatka 14) i nie było ruszane.

| karta | weights_iptm | n | utrzymanie | mediana |
|---|---|---|---|---|
| g0 | 0,05 | 3 | 0,55 · 0,56 · 0,57 | **0,56** |
| g1 | **3,0** | 4 | 0,29 · 0,43 · 0,53 · 0,57 | **0,48** |

Różnica −0,07, p = 0,914. Karta odniesienia wypadła **lepiej** niż badana.
Podniesienie wagi i_ptm dwudziestokrotnie nie utrzymuje interfejsu.

Szczegół wart zapamiętania: `g1_l57_s931809` miała najwyższy szczyt w całym
biegu (0,68) i najgorsze utrzymanie (0,29). **Wyższy szczyt zapada się
mocniej** — co przemawia przeciw temu, żeby po prostu podnieść wagę jeszcze
bardziej (6,25).

Zero przyjętych projektów z 26 trajektorii; wszystkie 80 sekwencji MPNN padło
na bazowych filtrach AF2.

## Co się poprawiło: przeprojektowanie celu zadziałało

Twarz cięcia zebrała **14 % projektów (3 z 22)** wobec 38 % (9 z 24) na
poprzednim celu. Różnica bierze się z tego, że `cel_akt.pdb` został przycięty
tak, żeby blizna miała zero reszt wspólnych z epitopem i kieszenią (notatka 08).
Świadomy wybór miejsca cięcia działa.

## Główne odkrycie: binder szuka najgłębszej szczeliny, nie hotspotów

Agregacja kontaktów po 22 strukturach: reszta **219 dotykana w 13 z 22** (59 %),
282 w 10, 283 w 8, 220 i 252 po 7. To nie jest rozkład przypadkowy.

Reszty 219, 252 i 282 są od siebie o 30 Å, ale ich wspólny środek wypada
**w szczelinie**:

| łata | ściany | centyl | wystawanie |
|---|---|---|---|
| **219, 252, 282** (gdzie binder siada sam) | **181** | **98,1** | 0,62 |
| 59, 119, 312 (gdzie każemy) | 61 | 91,8 | 0,73 |
| cały epitop 13G9 | 1 | 14,0 | 0,95 |

Binder konsekwentnie znajduje **najgłębszą szczelinę na białku** i siada tam.
Łącznie przez wszystkie biegi: **0 z 46 struktur dotknęło epitopu 13G9.**

## Mechanizm: `inter_contact_distance = 20 Å`

Domyślna tolerancja kontaktu między łańcuchami to **20 Å**. Policzone na naszym
celu:

| promień od środka hotspotów | reszt celu (z 351) |
|---|---|
| 5 Å | 2 |
| 10 Å | 10 |
| 14 Å | 48 |
| **20 Å** | **138 — 39 % białka** |

Funkcja straty uznaje „kontakt z hotspotami" za spełniony, gdy binder usiądzie
gdziekolwiek na dwóch piątych powierzchni celu. Hotspoty nie są ignorowane —
one prawie nic nie ograniczają, a w tej swobodzie wygrywa geometria.

To tłumaczy wszystko naraz: zero trafień w epitop mimo hotspotów na epitopie,
lgnięcie do twarzy cięcia na poprzednim celu i do szczeliny 219/252/282 na
obecnym.

## Następny test, jedna zmienna

**`inter_contact_distance` z 20 na 14 Å**, nic więcej.

Uwaga z komentarza w notatniku: zaciśnięcie „10 Å / n=3 / waga 2.0" już raz
zabiło zwijanie — ale to były **trzy zmiany naraz**. 14 Å samo w sobie nie było
próbowane, a zawęża cel z 138 reszt do 48, czyli z 39 % białka do 14 %.

Pomiar „gdzie siadł" działa także na trajektoriach odrzuconych, więc do
pierwszego sygnału nie trzeba przejść bramki — wystarczy kilka struktur na
kartę. Zostało 7,72 h kwoty do 21 XI, co daje jedną sesję ~6,5 h i po
~4 trajektorie na kartę.

## Błąd w automatyce, naprawiony

Zadanie sobotnie wysłało obie sesje poprawnie, ale potem **zabiło samo siebie**:
`launchctl unload` na własnym agencie kończy proces, który go wykonuje. Skrypt
zginął na tej linii, nie skasował plista i nie odpalił czuwaczy — wyniki
trzeba było ściągnąć ręcznie, a agent zostałby na kolejną sobotę. Agent
usunięty. Przy następnym razie: nie wyładowywać się z własnego procesu, tylko
zostawić znacznik na dysku albo skasować sam plist bez `unload`.

---

# UZUPELNIENIE 20 XI: to nie cala prawda, i brakujaca czesc jest wazniejsza

Ta notatka mowi, ze 20 A obejmuje 138 z 351 reszt celu, czyli 39 % bialka,
wiec wiez jest luzna. Notatka 30 pokazuje mocniejsza wersje:

**Wiez nie ogranicza MIEJSCA INTERFEJSU, a tylko polozenie NAJBLIZSZEGO
ATOMU bindera.** Binder ma rozciaglosc 46-66 A, promien wiezi 20 A — wiec
spelnia ja wystawionym palcem, budujac interfejs 30 A dalej. Zmierzone na
szesciu strukturach: wszystkie spelnily 20 A, zadna nie dotknela hotspotow.

Z tego wynika, ze samo zwezanie promienia pomaga dopiero ponizej ~10 A,
a nie przy 14 A.
