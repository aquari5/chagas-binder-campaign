# 06. Zwijanie nie wychodzi: hotspoty za szerokie

Data: 10 XI 2026, log z biegu kontrolnego na Kaggle (Antoni wkleil surowy log).

## Co mowi log

Obie pierwsze trajektorie **padly tak samo**:

```
[g1] 50 models [1] ... loss 12.67 ... plddt 0.52 ptm 0.79 i_ptm 0.10 rg 8.87
[g1] Initial trajectory pLDDT too low to continue: 0.52
[g1] Trajectory starting confidence low, skipping analysis and MPNN optimisation
[g1] Starting trajectory took: 0 hours, 59 minutes, 26 seconds

[g0] Initial trajectory pLDDT too low to continue: 0.59
[g0] Starting trajectory took: 1 hours, 0 minutes, 6 seconds
```

Prog **nie jest nastawa**: `colabdesign_utils.py:103` ma na twardo
`if initial_plddt > 0.65`. Nie da sie go rozluznic plikiem ustawien.

Bramka strzela **po** calych 50 krokach etapu 1, wiec kazda odrzucona
trajektoria kosztuje **pelna godzine**.

## Ale bieg NIE jest zmarnowany

`colabdesign_utils.py:179-181`:

```python
### save trajectory PDB
final_plddt = get_best_plddt(af_model, length)
af_model.save_pdb(model_pdb_path)
```

Zapis PDB jest **po** bramkach i **bezwarunkowy**. Czyli trajektorie odrzucone
ida na dysk, a komorka 10 notatnika pakuje takze `LowConfidence` i `Clashing`.
Glowne pytanie biegu — gdzie binder siada, na epitopie czy na twarzy ciecia —
**dostanie odpowiedz z 16 plikow**, nawet jesli zaden nie przejdzie filtrow.

## Dlaczego nie zwija sie — zmierzone, nie zgadniete

W logu widac dwie rzeczy naraz:

- `rg` (promien bezwladnosci) spada z **41,9 do 2,9** — binder sie zapada
  w kulke zamiast ulozyc wzdluz powierzchni,
- `i_ptm` stoi na **0,10-0,21** przez cale 50 krokow — styk nigdy nie staje
  sie pewny.

Czyli optymalizator obniza strate przez zapadanie sie, nie przez zrobienie
styku. Porownalem rozstaw hotspotow z wyzwaniem 5, gdzie zwijanie dzialalo:

| bieg | hotspoty | srednica chmury | najdalsza para | zwijanie |
|---|---|---|---|---|
| wyzwanie 5 (Kaggle) | 304-309 (peptyd) | **13,6 A** | 12,5 A | **dzialalo** |
| Chagas (ten bieg) | 117,127,199,200,201 | **25,5 A** | 19,6 A | **pada** |

Binder 70-75 reszt zakrywa powierzchnie o srednicy ~30 A. Zestaw 25,5 A kaze
mu rozciagnac sie niemal na cala te szerokosc **i jednoczesnie** zwinac sie
pewnie. Dostaje sprzeczne zadanie i wybiera kulke.

To jest ten sam rodzaj bledu co zacisniecie kontaktow w wyzwaniu 5
("pLDDT too low: 0.35-0.59 na wszystkich trajektoriach") — tylko tam zaciskalem
nastawy kontaktu, a tu rozciagnalem geometrie.

## Poprawka: dwa WASKIE zestawy zamiast jednego szerokiego

| zestaw | reszty | srednica | uwaga |
|---|---|---|---|
| **A** | 199,200,201 | **5,3 A** | klaster trzech lizyn, bardzo zwarty |
| **B** | 117,127 | **13,1 A** | tyle samo co w wyzwaniu 5 |
| odrzucone | caly epitop (19 reszt) | 31,1 A | bez sensu dla bindera |

Oba mieszcza sie pod 15 A, czyli w zakresie, w ktorym zwijanie u nas dzialalo.
`a6000_start.sh` puszcza je **po kolei** (jedna karta 48 GB nie zmiesci dwoch
procesow po 28,6 GiB), kazdy z polowa budzetu godzin, do osobnych katalogow.
Logika nastaw sprawdzona na sucho dla obu zestawow.

## Drobniejsze obserwacje z logu

- `PJRT_Api already exists for device type cuda` — jax rejestruje wtyczke
  cuda12 i cuda13 dwa razy. **Nieszkodliwe**: dalej w logu
  `urzadzenia JAX: [CudaDevice(id=0), CudaDevice(id=1)]`, obie karty widziane.
- `Tesla T41: gpu` to zlepek nazwy i numeru, nie model karty.
- Ostrzezenia o `matplotlib 3.8.4` kontra `mne`/`pointpats` — nieszkodliwe,
  trzymamy `matplotlib<3.9` celowo.
- `cel 341 reszt + binder do 75 = 416 -> 9.7 GiB` i **zadnego OOM**. Prawo
  pamieci z wyzwania 5 potwierdzilo sie trzeci raz, tym razem przy 9,7 z ~10 GiB.
- `rozluzniono progow rozwojowych: 6` — latka na filtry weszla.
- Model **1 jest systematycznie gorszy na styku** niz model 0
  (`i_ptm` 0,11-0,12 kontra 0,17-0,21). Przy `sample_models: True` polowa
  krokow idzie przez slabszy model. Warte sprawdzenia osobno.

## Co z biegiem

Zostaje. Zatrzymanie commitu nie zapisuje wyniku, a tak dostaniemy 16 szkieletow
do pytania o miejsce wiazania plus `failure_csv` z rozkladem przyczyn odrzucen.
Kwoty zostanie ~14 h do sobotniego resetu.
