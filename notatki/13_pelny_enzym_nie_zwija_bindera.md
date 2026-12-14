# 13. Pełny enzym nie pozwala zwinąć bindera. Wynik negatywny, ale rozstrzygnięty

11 XI 2026, wieczór. Modal, A100 40GB, profil `chagas`. Koszt $12,37 z kredytów,
obciążenie karty $0,00.

## Co sprawdzaliśmy

Pełny enzym (1MS4, 623 reszty) z binderem 60–65, czyli 688 reszt kompleksu
i 26,7 GiB. **To jedyna rzecz, której darmowy T4 na Kaggle nie zrobi** (16 GB),
więc na nią poszły pieniądze. Motyw z notatki 09: na przyciętym celu 9 z 24
projektów wylądowało na sztucznej twarzy cięcia, której w pełnym enzymie nie ma.

## Wynik: 0 z 8

Osiem trajektorii (siedem z serii plus próba dymna), wszystkie oblały pierwszą
bramkę: **0,38 · 0,35 · 0,39 · 0,48 · 0,41 · 0,37 · 0,37 · 0,38**. Na przyciętym
celu bramkę przechodziło 45 %, więc prawdopodobieństwo takiej serii zer to
0,55⁸ = **0,8 %**. To nie jest pech.

I nie jest to subtelne — binder nigdy się nie zwija:

| | pełny enzym (688 reszt) | przycięty (416 reszt) |
|---|---|---|
| `rg` mediana | **14,30** | 5,3 |
| pLDDT mediana / maks | 0,40 / 0,63 | do 0,93 |
| `i_ptm` maks | 0,29 | 0,71 |
| `i_con` min | 5,24 | 2,62 |

Wszystkie 7 zapisanych struktur: **BEZ STYKU**, 0–2 reszty kontaktu. Binder
zostaje rozciągniętym łańcuchem i nie dochodzi do celu. Pomiar „gdzie siada"
nie ma więc na pełnym enzymie czego mierzyć — pytanie z notatki 09 zostaje
otwarte.

## To NIE była wina podniesionej wagi

Krytyczne sprawdzenie, bo seria szła z `weights_iptm = 3,0`, czyli moją zmianą:

| | `rg` start → koniec | pLDDT maks |
|---|---|---|
| próba dymna, `weights_iptm = 0,05` | 16,52 → 11,01 | 0,43 |
| seria, `weights_iptm = 3,0` | 14,95 → 12,35 | 0,44 |

Zachowanie identyczne przy obu wagach. Winien jest rozmiar celu, nie nastawa.

**Konsekwencja: hipoteza `weights_iptm` z notatki 10 pozostaje NIESPRAWDZONA.**
Oba ramiona padły z powodu niezwiązanego z badaną zmienną. Test trzeba powtórzyć
na przyciętym celu, gdzie zwijanie demonstrowalnie działa.

## Czego to uczy o metodzie

README BindCraftu zaleca przycinanie celu „do najmniejszego możliwego rozmiaru"
i traktowaliśmy to jako radę o oszczędności obliczeń. Okazuje się, że to warunek
**działania**, nie wydajności: przy 623 resztach celu optymalizacja nie startuje
w ogóle, przy 351 zwija binder w 45 % przypadków. Granica leży gdzieś pomiędzy
i nie została zmierzona.

Praktycznie: sztuczna twarz cięcia jest ceną, której **nie da się nie zapłacić**
tą metodą. Nie można jej uniknąć przez niecięcie celu. Można ją tylko
projektować — wybierać przycięcie tak, żeby blizna nie sąsiadowała z epitopem
(w `cel_akt.pdb` ma zero reszt wspólnych z epitopem i z kieszenią, notatka 08).

## Rachunek

| | |
|---|---|
| zużyte z kredytów | $12,37 |
| obciążenie karty | **$0,00** |
| zostaje z ~$25 | ~$12,6 |
| koszt trajektorii, pełny enzym | $1,25–1,78, średnio $1,42 |
| wywłaszczenia | 1 na 7 porcji, strata $0,40 |

Licznik na zegarze ściennym pokazał $9,91 wobec realnych ~$6,8 zużytych przez
serię, czyli **zawyża** o jakieś 45 % — łapie też czas oczekiwania na kontener,
w którym nic nie liczy. Dobra strona błędu: sufit zadziała za wcześnie, nie za
późno. Ale do planowania trzeba brać `modal billing summary`, nie licznik.

## Decyzja budżetowa: kredytów Modala nie ruszamy do soboty

Powód jest policzalny i dotyczy **mocy testu**, nie oszczędzania.

Za ~$10 na przyciętym celu Modal da około 11 trajektorii, czyli 5–6 na ramię
pary. Bramkę przechodzi 45 %, więc do etapu 1b — jedynego miejsca, gdzie
pojawia się szczyt i_ptm — dotarłoby **po 2–3 na ramię**. Zjawisko jest zmienne
(0,57 raz, 0,71 raz, zero przy innych), więc trzy obserwacje na ramię nie
odróżnią efektu od szumu.

Kaggle po resecie 14 XI daje 30 h, czyli ~36 trajektorii: **po 7 na ramię
w jednej sesji**, po 14 przy dwóch. To jest test, który rozstrzyga. Kosztuje
dwa dni i zero dolarów.

Dodatkowy warunek brzegowy: po wyczerpaniu kredytów doładowanie to maks
$10–15 do końca miesiąca. Kredyty są więc zasobem rzadkim i muszą iść na
zadanie, którego Kaggle **nie umie**.

### Zadanie zarezerwowane dla Modala: granica rozmiaru celu

Wiemy, że przy 351 resztach celu zwijanie działa w 45 %, a przy 623 nie działa
wcale. Próg leży pomiędzy i nie jest zmierzony. Cel ~460 reszt (powłoka 16 Å
wokół kieszeni, reszty 11–471) to 521 reszt kompleksu i **15,3 GiB — ponad
sufit T4, w zasięgu A100**. Taki cel ma proporcjonalnie mniejszą bliznę
i więcej prawdziwego kontekstu.

Siedem trajektorii za ~$10 wystarczy, żeby odczytać samą bramkę — dokładnie
tak, jak osiem wystarczyło do wykluczenia pełnego enzymu. Ale dopiero **po**
sobocie: jeśli waga nie zadziała, lepszy cel niczego nie uratuje.

## Gotowe na sobotę

`buduj_pare.py` → `kaggle_para/kaggle_ts_para.ipynb`, slug
`aquari5/ts-chagas-para`. Obie karty: hotspoty `59,119,312`, cel `cel_akt.pdb`,
`MAX_TRAJ` 8, `GODZIN_MAX` 11 (sufit sesji Kaggle to 12 h).

Różnica: karta 0 ma `weights_iptm = 0,05`, karta 1 — `3,0`. Notatnik przerywa
bieg, jeśli karty dostaną różne hotspoty albo tę samą wagę. Zwalidowane
lokalnie przez zbudowanie obu słowników nastaw i porównanie kluczy: różnica to
dokładnie `['weights_iptm']`.

## Wysyłka automatyczna w sobotę (launchd)

Reset wypada w sobotę o 01:00 naszego czasu, więc wysyłka idzie sama.
Zwykły proces w tle tego nie przeżyje — zamknięcie sesji albo uśpienie Maca
go ubija — dlatego zadanie siedzi w **launchd** jako agent użytkownika
`com.antoni.chagas-sobota`, odpalany w sobotę o 01:05. Jeśli maszyna wtedy
śpi, launchd odpali je zaraz po wybudzeniu.

`sobota_para.sh` robi po kolei:

1. **Sprawdza, czy kwota faktycznie wróciła** — odpytuje co 5 min, maks 3 h,
   i wysyła dopiero, gdy wolne przekroczy 25 h. Wysłanie na ślepo przy
   nieodnowionej kwocie oznaczałoby bieg ubity po kilkunastu minutach, a
   **ubita sesja Kaggle nie zapisuje wyników** (notatka 05). Jeśli kwota nie
   wróci w 3 h, skrypt nic nie wysyła i kończy z komunikatem.
2. Wysyła `aquari5/ts-chagas-para` z kopii notatnika leżącej w `~/bialka-env`,
   **nie na dysku zewnętrznym** — gdyby dysk był odłączony, wysyłka by padła.
3. Po udanym wysłaniu **wyrejestrowuje się z launchd i kasuje własny plist**,
   żeby nie odpalić się w kolejną sobotę.
4. Przekazuje pałeczkę `czuwaj_kernel.sh` z celem `cel_akt.json` jako czwartym
   argumentem — ten błąd (zaszyty stary cel) kosztował już raz nieważną
   klasyfikację sondy.

Sprawdzone na sucho: warunek resetu odróżnia `0.84h` (czeka) od `30.00h`
(wysyła), czuwacz przyjmuje cel z argumentu i loguje kwotę, pliki są na
miejscu. Komórka czyszcząca działa — wyjście sondy waży **1,5 MB** wobec
5,2 GB biegu bez niej, więc pobranie wyników potrwa sekundy, a nie kwadrans.
