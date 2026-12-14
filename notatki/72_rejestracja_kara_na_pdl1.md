# 72. Rejestracja: czy kara w ogóle STERUJE — test na PD-L1

**Zapisane 14.12 przed jakimkolwiek obliczeniem.** Bieg na GPU T4 ×2,
kernel `aquari5/pdl1-kara`, budownik `buduj_pdl1_kara.py`.

## Po co ten bieg

Nota 71: droga C na Chagasie nic nie orzekła, bo obie karty padły na zwijaniu
przy długości 65 wymuszonej pamięcią T4. Przy długości 100 cel + binder to
451 reszt = 11,45 GiB, a ściana na darmowym T4 to ~10 GiB (żądania 10,83 i
12,92 GiB w kampanii 5 skończyły się OOM). Obcięcie celu dokłada świeżej
twarzy cięcia, czyli zlewu, do którego binder właśnie uciekł. **Chagasa na
darmowym T4 nie da się dokończyć.**

Ale pytanie, które droga C zadaje, nie jest pytaniem o Chagasa:

> Czy kara `zakazane_reszty` potrafi **przestawić** bindera na wybrane
> miejsce, czy tylko **wypchnąć** go z ukaranego?

To da się rozstrzygnąć tam, gdzie rurociąg działa i jest szybki. PD-L1:
115 reszt, binder 100 → 215 reszt = 2,60 GiB, trajektoria ~40 min na T4
(zmierzone, nota 57). W sesji 11 h to ~16 prób na kartę przy wskaźniku
ukończeń 23/23 z obu kontroli. **n ≈ 15 na ramię zamiast n ≈ 2.**

## Co już zmierzone

Na **23 strukturach** kontroli PD-L1 (12 z GPU + 11 z TPU), styk = ciężki
atom < 5 Å, naturalne miejsce siadania to 21 reszt obecnych w ≥ 50 %
struktur:

```
51 A 52 A 54 I 56 Y 58 E 61 D 63 N 66 Q 68 V 69 H 73 D
113 R 115 M 116 I 117 S 118 Y 119 G 120 G 121 A 122 D 123 Y
```

Rdzeń w **23/23**: 54, 56, 58, 68, 69, 115, 117, 121, 123. Hotspot 56 dotknięty
w 23 na 23 — tam binder chce siadać i tam siada.

## Układ: ten sam problem co w Chagasie, tylko szybki

Hotspot przestawiony na miejsce, którego binder **nie wybiera sam**:
**Glu31 / Tyr32 / Gly33**, wybrane po danych, nie po przeczuciu.

| | wartość | po co |
|---|---|---|
| odległość naturalnego miejsca od środka hotspotu | **20,8 Å** | tyle samo co płat w Chagasie (19–21 Å) |
| najbliższe CA naturalnego miejsca od CA hotspotu | 19,9 Å | kara nie dosięga bindera na hotspocie |
| część wspólna hotspotu i płata | **pusta** | kara mierzy jedno pytanie, nie dwa |
| kotwica aromatyczna | Tyr32 | jak Tyr209 w Chagasie |

## Para kontrolowana

| | karta g0 | karta g1 |
|---|---|---|
| cel | PD-L1, reszty 18–132 | to samo |
| hotspot | 31,32,33 | 31,32,33 |
| promień kontaktu | 20 Å | 20 Å |
| **kara za naturalne miejsce** | **brak** | **21 reszt, waga 2,0, próg 12 Å** |
| długość bindera | 100 | 100 |
| ziarna | wspólne, wymuszone | wspólne, wymuszone |

Karty różnią się **wyłącznie** karą — sprawdzane bramką na plikach
`advanced_*.json`, nie na zmiennych. Waga i próg **nietknięte wobec noty 70**,
żeby porównanie z Chagasem było jeden do jednego i żeby nie wprowadzać nowej
stałej do kalibracji.

## Kalibracja — zmierzona, nie zgadnięta

Kara liczy się na CA: `relu(próg − najbliższy_CA_bindera)`, uśredniona po
resztach zakazanych. Binder osadzony na powierzchni ma CA ~8 Å nad nią.

| gdzie siedzi binder | kara × waga 2,0 przy progu 12 Å |
|---|---|
| **na hotspocie 31/32/33** | **0,00** — darmowa |
| **na naturalnym miejscu** | **~8,0** — rząd `i_con` (5–6) |

Rozdział ostrzejszy niż w Chagasie (tam 0,3 wobec 5,7), bo naturalne miejsce
jest dalej od hotspotu i liczniejsze (21 reszt wobec 14).

## WARUNKI (przed obliczeniem)

* **M1 kara STERUJE** — na g1 mediana odległości środka styku od hotspotu
  **≤ 10 Å** ORAZ **≥ 50 %** projektów dotyka reszty 31/32/33, a na g0 żadne
  z dwojga → kara jest narzędziem celowania. Wtedy porażka drogi C na
  Chagasie jest własnością **tamtego miejsca**, a nie dźwigni, i droga C
  zasługuje na płatny sprzęt (A6000, 48 GB, ~0,46 USD/h).
* **M2 kara TYLKO ODPYCHA** — na g1 liczba reszt naturalnego miejsca w styku
  spada **≥ 2-krotnie** wobec g0, ale mediana odległości od hotspotu **nie
  maleje** (zostaje ≥ g0 albo rośnie) → kara wypycha i nie przestawia.
  Wynik Chagasa (19,2 → 32,7 Å, na twarz cięcia) jest wtedy **ogólnym
  zachowaniem mechanizmu**, nie właściwością Tyr209. **To jest końcowy wyrok
  na drogę C** i zamyka pytanie bez kupowania sprzętu.
* **M3 kara NISZCZY JAKOŚĆ** — `Accepted` na g1 = 0 przy ≥ 1 na g0 → na łatwym
  celu z działającym rurociągiem kara i tak psuje projekty.
* **M4 sam hotspot WYSTARCZA** — na g0 mediana **≤ 10 Å** ORAZ **≥ 50 %**
  dotyka → na PD-L1 nie ma patologii do naprawiania, więc M1 i M2 tracą
  odniesienie. **Zapisane z góry, żeby nie przeinterpretować tego po fakcie**
  jako sukcesu kary.

### Klauzula mocy

Przy **< 5** ukończonych trajektoriach na którejkolwiek karcie wynik jest
NIEDOMIERZONY i nie orzekam ani M1, ani M2. Spodziewane ~15, więc to
formalność — ale to dokładnie ta klauzula uratowała uczciwość noty 71
i zostaje.

### Ryzyko zapisane z góry

Kara może **zabić zwijanie** — tak było przy zacisku 10 Å / n=3 / waga 2,0.
Jeśli g1 ma **0** ukończonych trajektorii przy ≥ 5 na g0, wynik brzmi
„kara zabija zwijanie", a **nie** „kara nie steruje".

### Zastrzeżenie wobec Chagasa

PD-L1 to inny, łatwiejszy cel: 115 reszt wobec 351, nieprzycięty, bez twarzy
cięcia, i bez zasadowego płata dającego i_pAE 0,23–0,33. Wynik przenosi się
na Chagasa **jako własność dźwigni**, nie jako przewidywanie dla Tyr209.
Hotspot 31/32/33 nie jest też miejscem wiązania PD-1 — to ma być miejsce
trudne, nie biologicznie sensowne.

## Czego ten bieg na pewno nie da

Nie powie, że którykolwiek z tych projektów wiąże. Nota 56 stoi: na 120
zmierzonych projektach PD-L1 i_pTM nie przewiduje wiązania. Tu i_pTM mierzy
sprawność przyrządu, nie szansę wiązania.

## Wartości wyjściowe, zmierzone lokalnie przed biegiem

Symulacja komórek konfiguracji, celu, ustawień i analizy (`sprawdz_pdl1kara.py`)
na **12 strukturach** kontroli PD-L1 z GPU, ocenionych względem **nowego**
hotspotu 31/32/33:

| | wartość |
|---|---|
| mediana odległości środka styku od hotspotu 31/32/33 | **27,9 Å** |
| zakres | 26,7–29,1 Å |
| dotyka reszty 31/32/33 | **0 z 12** |
| mediana reszt naturalnego miejsca w styku | **19 z 21** |

**Czym to jest, a czym nie.** Te struktury powstały przy hotspocie **56**,
więc nie są kartą g0 tego biegu — są odpowiedzią na pytanie „gdzie binder
siada, gdy nikt go nie prowadzi". Patologia Chagasa jest tu odtworzona:
binder siedzi na swoim ulubionym miejscu, ~28 Å od tego, które chcemy.
Karta g0 ma hotspot już przestawiony, więc może podejść bliżej — i po to
właśnie jest.

Ziarna wymuszone, wspólne dla obu kart: **310001–310016**.

Bramka geometryczna liczona **na Kaggle'u, na pliku, który poszedł do
obliczeń**, nie na pomiarze z Maca: najbliższe CA karanego miejsca 19,9 Å od
CA hotspotu i 20,8 Å od jego środka; kara × waga 2,0 wynosi **0,00** na
hotspocie i **8,00** na karanym miejscu. Bieg przerywa się, gdy
`_dsr < 16 Å` albo gdy kara na hotspocie przekroczy 0,5.

## Przebieg

- Push: 14.12 09:40, wersja 1, status QUEUED. Kwota GPU 8,72/30 h (zostaje 21,28 h).
- Czuwak `czuwaj_pdl1kara.sh` odlaczony, log `pdl1kara.log`, wyniki do `wyn_pdl1kara`.
- Bieg rownolegly (droga A, TPU, `skan-hotspotow`) w tym momencie nadal QUEUED,
  38 h 30 min. Pule GPU i TPU sa osobne, wiec ten bieg mu nie szkodzi.
- Usterka znaleziona przy okazji: do `czuwaj_plat.sh` dopisal sie traceback
  z `odlacz.py` (linie 27-31). Wczorajszy czuwak przezyl tylko dlatego, ze
  smiec wyladowal ZA ostatnia komenda. Oba pliki wyczyszczone, wszystkie
  czuwaki przepuszczone przez `bash -n`.
- 14.12 17:13 nadal QUEUED, 7,55 h w kolejce (wczorajszy bieg GPU czekal 7 h 52 min,
  wiec to jest dokladnie w normie — nie ma przeslanki, ze cos sie zacielo).
- TERMIN: praca z bialkami konczy sie 15.12 okolo poludnia. Bieg ma GODZIN_MAX = 11,0 h,
  do tego ~0,5 h na pobranie i ocene. Ostatni moment startu na pelny bieg: 15.12 00:30.
  Jesli start wypadnie pozniej, bieg policzy mniej trajektorii, niz zalozono (n < 14),
  i wtedy obowiazuje klauzula mocy z tej noty: przy < 5 ukonczonych na ktorymkolwiek
  ramieniu NIE orzekam ani M1, ani M2. Nie wolno tego obejsc obnizeniem progu po fakcie.
- Skrypt niezaleznego przeliczenia analizy napisany ZANIM wyniki przyszly:
  03_kontrole/pdl1_kara/sprawdz_niezaleznie.py (cKDTree, ta sama definicja styku,
  kontrola mapowania numeracji po typach reszt >= 99 %). Porownanie z liczbami
  notatnika przez --oczekiwane, zeby nie dalo sie dopasowac wyniku do oczekiwan.

## Sprostowanie punktu odniesienia (14.12 19:40, przed wynikami)

Miernik do oceny tego biegu dostał samotest (nauczka G24): zanim dotknie nowych
danych, przelicza 12 struktur `Accepted` obu kontroli PD-L1 i porównuje się
z punktem odniesienia zapisanym wyżej w tej nocie. **Nie zgodził się na dwóch
liczbach z czterech.** Przeliczone z plików:

| wielkość | zapisane wyżej | przeliczone |
|---|---|---|
| n struktur | 12 | 12 ✓ |
| odległość od hotspotu | „mediana **27,9 Å**" | **średnia** 27,87 → 27,9; mediana **27,95 → 28,0** |
| dotyka hotspotu | 0/12 | 0/12 ✓ |
| reszty naturalnego miejsca | „mediana **19** z 21" | mediana **18,0**; średnia 17,9; maksimum 20 |

Zakres 26,7–29,1 Å zgadza się co do cyfry, więc pojedyncze pomiary były dobre —
błędne są agregaty. Pierwszy to **ta sama pomyłka co w notatce 73**: średnia
nazwana medianą. Popełniłem ją dziś rano, kilka godzin przed tym, jak opisałem
ją jako nauczkę G24 na cudzym — własnym sprzed tygodnia — przykładzie. Drugi,
„19 z 21", nie jest ani medianą, ani średnią; to zwykła pomyłka przy
przepisywaniu.

**Co to zmienia w warunkach.** Dla M1, M3 i M4 nic: podstawa to ~28 Å przy progu
10 Å, margines jest ogromny i 0,1 Å go nie rusza. Rusza **M2**, bo M2 mówi
o spadku kontaktów naturalnego miejsca **≥ 2×**. Podstawą jest mediana 18,0,
więc próg dla ramienia g1 wynosi **≤ 9,0 reszt**, nie ≤ 9,5. To zaostrza
warunek, czyli idzie w stronę bezpieczną — trudniej orzec M2.

Wartości wyżej zostają niepoprawione, żeby nie zacierać śladu; obowiązuje to
sprostowanie. Miernik ma teraz w kodzie wartości **przeliczone z plików**,
nie przepisane z notatki, i odmawia oceny biegu, póki ich nie odtworzy.
- START: 14.12 20:23 (RUNNING), po 10,7 h w kolejce. Kwota GPU 8,79/30 h.
  `GODZIN_MAX = 11,0` liczy samą pętlę BindCrafta, instalacja (~0,4 h) idzie
  przed nią, więc koniec obliczeń około 07:50, z analizą około 08:10 —
  przed terminem (15.12 południe). Pule GPU i TPU są rozdzielne, więc ten bieg
  i droga A na TPU liczą się równolegle, nie konkurują o kwotę.
