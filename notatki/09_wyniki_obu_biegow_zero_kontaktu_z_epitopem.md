# 09. Oba biegi skończone: 24 trajektorie, zero projektów, zero kontaktu z epitopem

11 XI 2026, przed południem. Zamyka biegi `ts-chagas-bindcraft` (szerokie
hotspoty) i `ts-chagas-waskie` (wąskie, po jednym zestawie na kartę).

## Bilans

Oba doszły do **COMPLETE**, czyli wyniki się zapisały. Kwota: 26,91 h z 30,
zostało 3,09 h do resetu 14 XI 00:00 UTC. Czuwacze padły razem z sesją
o 21:20, więc wyniki ściągnąłem ręcznie rano.

| | szerokie (`bindcraft`) | wąskie (`waskie`) |
|---|---|---|
| hotspoty | 117,199,200,201,127 (25,5 Å) | g0 199,200,201 · g1 117,127 |
| trajektorie | 12 | 12 |
| przez bramkę 0,65 | 1 (g1) | 1 (g0) |
| do MPNN | 1 | 1 |
| **przyjętych projektów** | **0** | **0** |

Na czym padło, z `failure_csv.csv`:

- szerokie g0: `Trajectory_final_pLDDT` 7 — wszystkie na bramce zwijania.
- szerokie g1: bramka 4, potem `pLDDT` 19, `i_pTM` 20, `i_pAE` 20.
- wąskie g0: bramka 3, `Trajectory_Contacts` 1, potem `pLDDT` 20, `i_pTM` 20, `i_pAE` 20.
- wąskie g1: bramka 7, czyli ani jedna trajektoria nie wyszła.

Czyli wąskie hotspoty poprawiły **zwijanie** (g0: 1 z 5 przez bramkę, pLDDT
0,83, kontra 0 z 7 przy szerokich), ale za bramką wszystkie 20 sekwencji MPNN
padło na `i_pTM` i `i_pAE` — tak samo jak przy szerokich. Wąskość była
warunkiem koniecznym zwinięcia i nie ruszyła interfejsu.

## Główna liczba projektu

`gdzie_siadly.py` na 24 strukturach z obu biegów, próg 5 Å, minimum 3 reszty:

| | szerokie | wąskie | razem |
|---|---|---|---|
| **epitop** | **0** | **0** | **0 z 24** |
| twarz cięcia | 5 (42 %) | 4 (33 %) | 9 z 24 (38 %) |
| gdzie indziej | 4 | 6 | 10 z 24 |
| bez styku | 3 | 2 | 5 z 24 |

**W każdym z 24 plików `e = 0`.** Ani jeden projekt nie dotknął epitopu, mimo
że hotspoty wskazywały wyłącznie reszty epitopu. 38 % wylądowało na sztucznej
twarzy cięcia, czyli powierzchni, której w pełnym enzymie nie ma.

### Zastrzeżenie

22 z 24 to trajektorie odrzucone przez bramkę, więc częściowo rozwinięte —
„gdzie siadł" znaczy dla nich mniej niż dla zwiniętego kompleksu. Jedyne dwie
zwinięte (`g1_l67_s874507` ze szerokich, `g0_l73_s772034` z wąskich) wylądowały
**obie na twarzy cięcia**. Liczba 38 % jest więc wskazaniem, nie pomiarem na
czystej próbie; kierunek jest jednak jednoznaczny, bo zera na epitopie nie da
się wytłumaczyć rozwinięciem.

### Zgodność z pomiarem wklęsłości

To spina się z notatką 08 bez dodatkowych założeń: twarz cięcia zajmuje czubki
listy wklęsłości, a epitop centyl 14–24. Binder idzie tam, gdzie ma o co się
zaprzeć, a nie tam, gdzie każą hotspoty. Dwa niezależne pomiary, ta sama
przyczyna.

## Sonda, która już leci: `ts-chagas-kieszen`

Zbudowana przez `buduj_kieszen.py` z notatnika wąskich hotspotów. Cel
`cel_akt.pdb` (1MS4 reszty 30–380, 351 reszt, 416 z binderem 65 → 9,74 GiB).

Hotspoty wybrane z pomiaru, nie z intuicji. Reszty katalityczne Glu230 (7,9 Å²)
i Arg314 (9,2 Å²) **odrzucone jako hotspoty**, bo są schowane w głębi kieszeni
i binder nie ma czym ich dotknąć.

| karta | hotspoty | ściany | centyl | średnica |
|---|---|---|---|---|
| 0 | 59,119,312 | **61** | 91,8 | 11,5 Å |
| 1 | 58,59,362 | 41 | 85,0 | 10,5 Å |

Karta 0 to 61 ścian, czyli praktycznie tyle samo co rowek pMHC, który u nas
działał (60 ścian). Zbieżność, której nie przewidywałem: najlepiej
wyeksponowane reszty wyścielające kieszeń to 119, 311 i 312 — **wszystkie
trzy należą do epitopu 13G9**. Rąbek kieszeni katalitycznej i epitop
przeciwciała to w najbardziej dostępnych pozycjach ta sama powierzchnia. Karta 0
celuje więc jednocześnie w epitop i w kieszeń, plus Asp59 (katalizator
kwasowo-zasadowy); karta 1 w samą kieszeń, bez reszt epitopu — jako kontrola.

Pytanie sondy jest jedno: **czy wklęsłość łaty podnosi i_ptm.** Budżet 2 h
z 3,09 h kwoty, która i tak przepadnie w sobotę; to starcza na ~2 trajektorie
na kartę, czyli na odczyt bramki i i_ptm z etapu 1, nie na zbiór projektów.

## Dwie rzeczy naprawione po drodze

1. **Kategorie nie były rozłączne.** Reszty 119, 311, 312 należą i do kieszeni,
   i do epitopu, a reszta 366 i do kieszeni, i do twarzy cięcia — więc
   klasyfikacja i oczekiwanie z powierzchni liczyłyby je podwójnie.
   Pierwszeństwo dostała twarz cięcia (kontakt tam to projekt stracony), potem
   kieszeń (reszty wspólne ją tworzą), epitop na końcu. Kontrola w notatniku
   przerywa bieg, jeśli zbiory się przetną.
2. **Wyjście biegu ważyło 5,4 GB**, bo wagi AF2 (4,8 GB) lądowały w
   `/kaggle/working/BindCraft/params`. Ściąganie trwało kilkanaście minut.
   Nowy notatnik ma na końcu komórkę, która usuwa wagi i klon repozytorium
   przed zebraniem wyjścia.

## Co zostaje otwarte

- A6000 wstrzymana (notatka 08). Decyzja wraca na stół tylko wtedy, gdy sonda
  pokaże, że wklęsłość podnosi i_ptm — wtedy pełny enzym ma sens, bo kieszeń
  na pełnym enzymie ma 267 ścian wobec 238 na przycięciu.
- Reset kwoty 14 XI 00:00 UTC daje 30 h. To miejsce na pełny bieg na kieszeni
  z prawdziwym limitem trajektorii, a nie sondę.
- `weights_helicity = -1.0` i zaciśnięte nastawy kontaktu **były już próbowane**
  i zabiły zwijanie (komentarz w komórce 7 notatnika wąskich hotspotów), więc
  ta droga jest zamknięta.

---

**POPRAWKA (11 XI, notatka 10).** Pełne logi pokazały, że bramek jest trzy
(Initial, Softmax, One-hot) i że bieg z szerokimi hotspotami przechodził
bramkę zwijania pięć razy. Twierdzenie, że wąskie hotspoty naprawiły zwijanie,
jest nieprawdziwe. i_ptm też nie stoi płasko: maksimum w pełnej próbie to 0,57.
Główna przyczyna porażki to utrata interfejsu przy wyostrzaniu sekwencji
(`weights_iptm` = 0,05 wobec `weights_con_inter` = 1,0), a nie sama geometria
epitopu. Pomiary wklęsłości i „0 z 24 na epitopie" zostają w mocy.
