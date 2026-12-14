# 68. Rejestracja: droga A — zmusić binder do Tyr209 promieniem 10 Å

Data: 11.12.2026. **Zapisane przed obliczeniem.** Decyzja Antoniego: droga A
z notatki 67.

## Mechanizm, potwierdzony w kodzie (nie założony)

`colabdesign/af/loss.py`, `_loss_binder`:

```python
if "hotspot" in opt:
    target_id = zeros.at[opt["hotspot"]].set(mask[opt["hotspot"]])
    i_con_loss = get_con_loss(inputs, outputs, opt["i_con"],
                              mask_1d=target_id, mask_1b=binder_id)
```

Przy podanym hotspocie strata kontaktu międzycząsteczkowego (`i_con`) liczy się
**wyłącznie** względem reszt hotspotu. Jej parametry ustawia BindCraft:

| | wartość domyślna autorów |
|---|---|
| `inter_contact_distance` (cutoff) | **20,0 Å** |
| `inter_contact_number` (num) | 2 |
| `weights_con_inter` | 1,0 |
| (dla porównania) `intra_contact_distance` | 14,0 Å |

`get_con_loss` z `binary=False` czyta z distogramu miękkie prawdopodobieństwo,
że odległość CB–CB jest mniejsza od cutoffu, i bierze `min_k` najlepszych
`num = 2` partnerów na każdą resztę hotspotu. **Przy cutoffie 20 Å strata
nasyca się, gdy tylko dwie reszty bindera są prawdopodobnie w 20 Å od
hotspotu** — a to spełnia binder siedzący 19 Å dalej, co dokładnie
zaobserwowaliśmy (notatka 67: środek styku 18,9 Å, 0/8 dotknięć hotspotu).

Hotspot jest więc przy 20 Å **podpowiedzią kierunku, nie ograniczeniem
miejsca**. U PD-L1 to nie szkodzi (19/19 trafień, 4,6 Å), bo tam nie ma
konkurencyjnego płata, który by wygrywał.

## Co biegnie

Dokładnie konfiguracja biegu 1 (notatka 62) z **jedną** zmianą:

> `inter_contact_distance`: **20,0 Å → 10,0 Å**

Wszystko inne bez zmian: cel `cel_akt.pdb`, hotspot 209/219/163, długość 100,
multimer, filtry domyślne 218, omit C, **kara za twarz cięcia WŁĄCZONA**
(65 reszt, waga 2,0, próg 14 Å).

Kara zostaje włączona celowo: bieg 1 (n = 8) jest jedyną porządnie
scharakteryzowaną linią odniesienia, a porównanie ma być
**jednozmiennowe**. Pytanie o karę rozstrzyga osobno bieg 3, który stoi
w kolejce.

Dlaczego 10 Å: rzeczywiste odległości CB–CB na interfejsie to typowo 6–12 Å.
14 Å (wartość, której autorzy używają dla kontaktów wewnątrz bindera) nadal
pozwalałaby na ~13 Å odpływu. 8 Å groziłoby tym, że żadna trajektoria nie
spełni warunku. Listopadowa próba z 8 Å (`advanced_8A.json` w `wyn_tpu_nasz`)
nie jest testem tej hipotezy: miała hotspot 117/118/127, długość 62 i nie dała
ani jednej struktury.

Budżet: 7,5 h pracy, sufit sesji 8,5 h.

## Warunki, zapisane teraz

Odniesienia: PD-L1 19/19 trafień, środek styku 4,6 Å, i_pAE 0,15.
Bieg 1: 0/8 trafień, 18,9 Å, i_pAE 0,33 (próg filtra 0,35).

- **W1 — wskazanie zadziałało.** Mediana odległości środka styku od hotspotu
  **≤ 8 Å** i **≥ 50 %** projektów dotyka co najmniej jednej reszty hotspotu.
  ⇒ cutoff 20 Å był przyczyną odpływania; miejsce jest sterowalne.
- **W2 — i_pAE z marginesem.** Mediana i_pAE **≤ 0,25**.
  ⇒ chemia otoczenia Tyr209 (netto −1,3 pp, 50 % hydrofobowych) daje interfejs
  lepiej przewidywalny niż zasadowy płat, i MPNN ma z czego skorzystać.
- **W3 — projekt przyjęty.** ≥ 1 `Accepted` pod domyślnymi filtrami.
  ⇒ kandydat.
- **W0 — wskazanie nie działa.** Mediana odległości nadal **> 12 Å**.
  ⇒ cutoff nie był przyczyną. Odpływanie jest napędzane siłą preferencji celu,
  nie luzem w stracie. Wtedy droga A jest zamknięta i zostaje droga B
  (celować wprost w Lys200/Gln202/Arg249), ze świadomością, że ten płat jest
  zasadowy i prawdopodobnie da i_pAE bez marginesu.

**Ryzyko, zapisane z góry:** zacieśnienie cutoffu może sprawić, że trajektorie
będą masowo odrzucane na wczesnych etapach i bieg da bardzo mało struktur
(tak jak bieg 2 dał jedną). Jeśli liczba ukończonych trajektorii spadnie
poniżej 3, wynik jest **niedomierzony** i nie orzekam ani W1, ani W0.

## Kolejność

Bieg 3 (bez kary, warunki U1–U3 z notatki 64) stoi w kolejce i ma 7,5 h
budżetu. Kaggle dopuszcza jedną sesję TPU, więc ten bieg idzie **po nim**.
Kwota 20 h po odnowieniu 12.12 wystarcza na oba (2 × ~8 h).

## Przebieg

- Push 12.12 19:09. W kolejce TPU **48 godzin** — poprzedni rekord tego projektu
  to 25 h 19 min.
- START: 14.12 19:17 (RUNNING). Limit w notatniku `GODZIN_MAX = 8,5`, więc
  obliczenia skończą się około 15.12 03:45, z zapasem przed terminem (południe).
  Kwota TPU 8,37/20 h w chwili startu, bieg 8,5 h mieści się w pozostałych 11,63 h.
- Miernik do oceny napisany i **sprawdzony na biegu 1, zanim przyszły nowe dane**:
  `03_kontrole/tyr209_p10/sprawdz_niezaleznie.py --kontrola` odtwarza pięć liczb
  biegu 1 (średnia 18,93 Å, mediana 19,76 Å, 0/8 dotknięć, n = 8, i_pAE 0,330).
  Przy tej okazji wyszło, że zapisane „18,9 Å" to średnia, nie mediana —
  **sprostowanie w notatce 73**, nauczka G24. Wyrok pójdzie wedle mediany, bo tak
  brzmi warunek W1/W0, na zbiorze `Trajectory/Relaxed` (ukończone trajektorie).
