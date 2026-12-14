# Jak dokończyć dwa otwarte biegi

Stan na 14.12.2026 wieczorem. Oba biegi liczyły się jeszcze, gdy powstawał ten
zapis, więc wyroków nie ma. Warunki są zarejestrowane **przed** obliczeniem, więc
dokończenie tego nie wymaga żadnej nowej decyzji — tylko wykonania.

## Zasada, której nie wolno obejść

Progi w notatkach 68 i 72 zostały spisane, zanim pojawiły się dane. Jeśli wynik
wypadnie **między** progami albo poniżej progu mocy, **nie wolno przesunąć
progu ani przedefiniować zbioru**, żeby coś orzec. Właściwą odpowiedzią jest
wtedy „nierozstrzygnięte" — dokładnie tak zamknięto bieg z notatki 71. To jedyna
rzecz, która w tym projekcie odróżniała wynik od opowieści o wyniku.

---

## 1. Sprawdzić, czy biegi się skończyły

Czuwaki pobierają wyniki same, gdy kernel zgłosi COMPLETE. Dzienniki:

```bash
tail -3 ~/bialka-env/chagas/tyr209p10.log ~/bialka-env/chagas/pdl1kara.log
```

Jeśli ostatnia linia mówi `COMPLETE`, wyniki leżą w `wyn_tyr209p10/`
i `wyn_pdl1kara/`. Gdyby czuwak padł, pobranie ręczne:

```bash
cd ~/bialka-env/chagas && kaggle kernels output aquari5/skan-hotspotow -p wyn_tyr209p10
```

```bash
cd ~/bialka-env/chagas && kaggle kernels output aquari5/pdl1-kara -p wyn_pdl1kara
```

---

## 2. Najpierw samotest miernika, dopiero potem ocena

Każdy miernik ma tryb `--kontrola`: przelicza **starszy** bieg i porównuje się
z liczbami, które o nim opublikowano. Dopóki nie zgodzi się na wszystkich
wielkościach, wypisuje „NIE uzywac" i nie wolno nim oceniać nowych danych.
Powód: notatka 73 i nauczka G24.

Droga A (TPU) — ma odtworzyć bieg 1: średnia 18,93 Å, mediana 19,76 Å,
0/8 dotknięć, n = 8, i_pAE 0,330:

```bash
cd ~/bialka-env/chagas && source ~/bialka-env/.venv/bin/activate && python3 -I sprawdz_niezaleznie_p10.py --kontrola
```

PD-L1 (GPU) — ma odtworzyć punkt odniesienia z notatki 72: n = 12,
mediana 27,95 Å, średnia 27,87 Å, 0/12 dotknięć, mediana 18,0 z 21 reszt:

```bash
cd ~/bialka-env/chagas && source ~/bialka-env/.venv/bin/activate && python3 -I sprawdz_niezaleznie_pdl1.py --kontrola
```

---

## 3. Ocena

Po przejściu samotestu, bez argumentu `--kontrola`:

```bash
cd ~/bialka-env/chagas && source ~/bialka-env/.venv/bin/activate && python3 -I sprawdz_niezaleznie_p10.py
```

```bash
cd ~/bialka-env/chagas && source ~/bialka-env/.venv/bin/activate && python3 -I sprawdz_niezaleznie_pdl1.py
```

Miernik drogi A **sam wypisuje wyrok** według progów z notatki 68, łącznie
z odmową orzekania przy zbyt małej liczbie ukończonych trajektorii. Miernik
PD-L1 wypisuje liczby; warunki M1–M4 są w notatce 72 i trzeba je przyłożyć
ręcznie.

Dla porównania z poprzednimi biegami służy kanoniczne narzędzie:

```bash
cd ~/bialka-env/chagas && source ~/bialka-env/.venv/bin/activate && python3 -I ocen_bieg.py wyn_tyr209p10 tyr209p10 209,219,163
```

---

## 4. Warunki, skrótowo

### Droga A, notatka 68 — czy zacieśnienie progu kontaktu z 20 Å do 10 Å zatrzyma odpływanie

| warunek | próg | znaczenie |
|---|---|---|
| **W1** | mediana ≤ 8 Å **oraz** ≥ 50 % dotyka hotspotu | wskazanie zadziałało; miejsce jest sterowalne |
| **W2** | mediana i_pAE ≤ 0,25 | interfejs ma margines do progu filtra 0,35 |
| **W3** | ≥ 1 projekt `Accepted` | jest kandydat |
| **W0** | mediana > 12 Å | wskazanie nie działa; droga A zamknięta, zostaje droga B |
| moc | < 3 ukończone trajektorie | **nierozstrzygnięte**, nie orzekać ani W1, ani W0 |

Odniesienia: bieg 1 (próg 20 Å) mediana 19,8 Å, 0/8 dotknięć, i_pAE 0,330.
Kontrola dodatnia PD-L1: 4,6 Å, 19/19, i_pAE 0,15.

Wynik **między 8 a 12 Å** nie ma przewidzianego wyroku. Opisać jako częściowe
zadziałanie i tak to zostawić.

### PD-L1, notatka 72 — czy kara steruje, czy tylko odpycha

Para kontrolowana: ramię g0 bez kary, g1 z karą, poza tym identyczne, wspólne
ziarna 310001–310016.

| warunek | próg | znaczenie |
|---|---|---|
| **M1** | g1: mediana ≤ 10 Å **oraz** ≥ 50 % dotyka 31/32/33, przy g0 bez obu | kara **steruje**; porażka Chagasa jest swoista dla miejsca, a droga C zasługuje na płatny sprzęt |
| **M2** | g1: kontakty naturalnego miejsca spadają ≥ 2× (czyli ≤ 9,0 reszt), ale mediana odległości **nie** maleje | kara **tylko odpycha** → **końcowy wyrok na drogę C**, bez kupowania sprzętu |
| **M3** | `Accepted` na g1 = 0 przy ≥ 1 na g0 | kara niszczy jakość |
| **M4** | g0: mediana ≤ 10 Å **oraz** ≥ 50 % dotyka | sam hotspot wystarcza; nie ma patologii do naprawiania, M1 i M2 tracą odniesienie |
| moc | < 5 ukończonych na którymkolwiek ramieniu | **nierozstrzygnięte**, nie orzekać ani M1, ani M2 |

Dodatkowo: jeśli g1 = 0 ukończonych przy g0 ≥ 5, to znaczy „kara zabija
zwijanie", a **nie** „kara nie steruje". To dwie różne rzeczy i nie wolno ich
mylić — na tym poległ bieg z notatki 71.

Punkt odniesienia (12 struktur kontroli PD-L1 ocenionych względem nowego
hotspotu 31/32/33): mediana 27,95 Å, 0/12 dotyka, mediana 18,0 z 21 reszt
naturalnego miejsca w styku.

---

## 5. Co zrobić z wynikiem

1. Dopisać do notatki 68 albo 72, w sekcji „Przebieg": datę końca, liczbę
   ukończonych trajektorii i surowe liczby. Bez interpretacji.
2. Napisać osobną notatkę z wyrokiem (kolejny numer), która **cytuje warunek
   z rejestracji** i mówi, czy jest spełniony. Wzór: notatka 71 — łącznie
   z tym, jak wygląda uczciwe „nierozstrzygnięte".
3. Dopisać wpis z datą do `PODSUMOWANIE.md`.
4. Jeśli coś się po drodze zepsuło albo zaskoczyło — dopisać nauczkę do
   `NAUCZKI.md` z pomiarem, który to pokazał. Nauczka bez pomiaru to opinia.

## 6. Sprzątanie po biegach

Czuwaki chodzą w pętli co 5 minut i nie kończą się same po pobraniu:

```bash
pkill -f "czuwaj_pdl1kara.sh|czuwaj_tyr209p10.sh"
```

Kwota Kaggle odnawia się 19.12. Token do Kaggle nie jest już potrzebny do
niczego — do odwołania jednym kliknięciem na kaggle.com/settings.
