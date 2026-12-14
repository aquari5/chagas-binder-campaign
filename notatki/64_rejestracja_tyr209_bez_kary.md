# 64. Rejestracja: Tyr209 bez kary. Dobicie reszty kwoty TPU.

Data: 10.12.2026. **Zapisane przed obliczeniem.** Decyzja Antoniego: wydać
nadwyżkę kwoty TPU przed odnowieniem 12.12, bo przepadnie.

## Co doprowadziło do tego biegu

Bieg 1 (notatka 62) spełnił T1: mediana 21,5 kontaktu, bindery zwarte
(pLDDT 81, Rg 13,8 Å). Ale **0 projektów przyjętych**: wszystkie 160 próbek
MPNN (20 na trajektorię × 8) oblały **bazowe filtry AF2** na etapie walidacji,
więc punktowanie interfejsu nawet się nie uruchomiło.

Sprawdziłem dwie hipotezy przed wyborem tego biegu.

**Hipoteza recykli — odrzucona.** Bieg projektował z 1 recyklem, a walidował
z 3, co mogłoby tłumaczyć rozjazd. Ale `num_recycles_design = 1` i
`num_recycles_validation = 3` to **domyślne ustawienia autorów BindCraft**,
identyczne w kontroli PD-L1, która dała 12 przyjętych projektów. Nie jest to
więc nasz błąd ani różnica między celami.

**Jedyne, co nas różni od autorów.** Porównanie naszego `advanced_tyr209.json`
z `default_4stage_multimer.json` pole po polu daje tylko:

| pole | autorzy | nasz bieg |
|---|---|---|
| `zakazane_reszty` | brak | **65 reszt twarzy cięcia** |
| `waga_zakazu` | brak | **2,0** |
| `prog_zakazu_A` | brak | **14,0** |
| `max_trajectories` | brak | 46 (limit czasu) |
| `save_design_*` | True | False (oszczędność miejsca) |
| `dalphaball_path`, `dssp_path` | puste | ścieżki |

Poza ścieżkami i wyłączonymi wykresami **jedyne odstępstwo merytoryczne to
nasza własna kara za twarz cięcia**. I ma ona cechę, która czyni ją głównym
podejrzanym: działa w funkcji straty **projektowania**, ale **nie istnieje
podczas walidacji**. Projekt jest więc optymalizowany pod ograniczenie, o
którym walidacja nic nie wie, i ląduje tam, gdzie nieograniczony AF2 go nie
chce. Kara była w biegu 1 aktywna — 3,7 % kontaktów i tak wypadło na twarzy
cięcia, więc nie była to funkcja zerowa.

## Co biegnie

Wszystko jak w biegu 1 (cel `cel_akt.pdb`, hotspot 209/219/163, długość 100,
multimer, filtry domyślne 218, omit C) z **jedną zmianą**:

> **kara za twarz cięcia WYŁĄCZONA.** Bieg jest wtedy w 100 % na ustawieniach
> autorów, zero odstępstw merytorycznych.

Budżet: ~3,6 h pracy, żeby zmieścić się w nadwyżce ~4,5–5,3 h razem z
kompilacją XLA (24 min). To da około 4 trajektorii.

Porównanie jest **sparowane**: to samo miejsce, te same ustawienia, kara
włączona (n = 8, bieg 1, gotowe) wobec kary wyłączonej (n ≈ 4, ten bieg).

## Warunki, zapisane teraz

- **U1 — kara była blokadą.** ≥ 1 projekt przyjęty (`Accepted`).
  ⇒ mamy kandydata, a kara, choć poprawna geometrycznie, psuła walidację.
- **U2 — częściowy postęp.** 0 przyjętych, ale ≥ 1 próbka przeszła bazowe
  filtry AF2 (punktowanie interfejsu w ogóle się uruchomiło).
  ⇒ kara jest częścią problemu, nie całym.
- **U3 — kara nie jest blokadą.** 0 przyjętych i 0 próbek przez bazowe filtry,
  czyli dokładnie jak w biegu 1.
  ⇒ przeszkoda leży gdzie indziej. Wtedy wiemy, że przy właściwym miejscu i
  czystych ustawieniach autorów ten cel daje interfejs, ale nie daje projektu
  przechodzącego filtry — i to jest końcowy wynik projektu do opisania.

## Zastrzeżenie, które musi być sprawdzone przy KAŻDYM przyjętym projekcie

Bez kary binder może osiąść na sztucznej twarzy cięcia: notatka 60 podaje
11,5–41,7 % kontaktów bez kary wobec 1,6–5,2 % z karą. **Każdy projekt
przyjęty w tym biegu należy zmierzyć skryptem `kontakty.py` i jeśli siedzi
na twarzy cięcia, jest artefaktem przyciętego celu, nie binderem.** Próg
dyskwalifikacji: > 10 % kontaktów na twarzy cięcia. Zapisane teraz, żeby
nie dorobić go później pod wynik.

Tyr209 nadal **nie jest centrum aktywnym** — nawet U1 nie daje inhibitora.
