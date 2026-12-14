# De novo binder against *T. cruzi* trans-sialidase — a failed campaign, documented

A six-week solo computational protein-design campaign against the Chagas disease
target **trans-sialidase (TS)**, run on a laptop and free cloud accelerators.

**It did not produce a validated binder.** Nothing here was measured in a wet lab.
What it did produce is a complete, dated record of *why* it failed, including
twenty-four numbered methodological lessons and seventy-three pre-registered
notes — several of which contradict things the author believed at the time, and
two of which correct arithmetic errors found in this repository's own notes.

That record is the artefact. The proteins are not.

---

## Why this is public

Negative results from small computational projects are almost never written
down, so the same mistakes get made privately over and over. Three things here
are worth someone else's time:

1. **Mechanistic findings that are verifiable in source code**, not inferred from
   output — in particular why specifying a "hotspot" in BindCraft does not
   constrain *where* a binder binds (see *Finding 3*).
2. **A catalogue of errors with the measurement that exposed each one** —
   [`LESSONS.md`](LESSONS.md) in English, [`NAUCZKI.md`](NAUCZKI.md) as the
   original. Each entry records what was believed, what was measured, and what
   changed as a result.
3. **Pre-registration applied to a hobby project.** Success and failure
   conditions were written down before each run, including an *undetermined*
   outcome. One run landed on *undetermined* and was reported that way rather
   than reinterpreted ([note 71](notatki/71_wyrok_kara_na_plat.md)).

---

## The target and why it was chosen

Chagas disease: 6–7 million infected, ~10 000 deaths a year, **under 1 % of cases
diagnosed in time.** The two approved drugs do not cure the chronic phase — the
BENEFIT trial (2 854 patients, 5.4 years) showed benznidazole clears the parasite
in 66.2 % vs 33.5 % on placebo (p < 0.001), yet the hard clinical endpoint came
out 27.5 % vs 29.1 % (HR 0.93, p = 0.31). Killing the parasite years later does
not save the heart.

*T. cruzi* cannot synthesise sialic acid, so it steals it: trans-sialidase moves
sialic acid from host glycoproteins onto the parasite surface. Without it the
parasite neither enters cells nor hides from the immune system.

Target structure: **1MS4 chain A, residues 30–380** (351 residues), trimmed to
keep the walls of the catalytic pocket intact.

| site | residues (1MS4) | concavity (percentile) | problem |
|---|---|---|---|
| catalytic pocket | 35, 59, 230, 245, 314, 342 | **98.6** | deep and narrow — a protein binder does not fit |
| 13G9 epitope | 115–128, 171, 199–201, 248, 311, 312 | 14.0 | flat — hard to build a strong interface |

The 13G9 epitope was chosen because **13G9 is a neutralising antibody with
KD 0.72 nM that works by immobilising the mobile Tyr119 loop**, not by plugging
the pocket. So a blockade from that surface is known to work.

---

## Pipeline and resources

**BindCraft** (AF2-backprop hallucination) → **ProteinMPNN** (sequence design) →
**AF2-multimer** (re-validation) → **Rosetta** (interface physics).

MacBook, 16 GiB, no NVIDIA GPU. Free Kaggle TPU (20 h/week) and GPU (30 h/week).
~12 USD of Modal credit. **Zero budget for wet-lab work.**

All AlphaFold2 runs used an **empty MSA**; no design sequence was ever sent to a
public MSA server or BLAST.

---

## Findings

### 1. Backbone, not sequence, decides everything

Hit location, interface size and binding site are all set by the hallucinated
backbone; ProteinMPNN's 20 sequences per backbone move none of them. Measured
three times across two independent targets.

### 2. i_pTM tracks the pose, not confidence

Calibrated against crystal structures of LCB1 and LCB3: **i_pTM 0.846 corresponds
to 0.83 Å from truth; i_pTM 0.102 corresponds to 41.7 Å** — the other side of the
protein. This killed the author's own hypothesis that BindCraft's i_pTM filter
was mis-calibrated. The filter is correct.

### 3. A specified hotspot is a hint, not a constraint

In `colabdesign/af/loss.py::_loss_binder`, the inter-chain contact loss is
computed only against hotspot residues — but BindCraft's default
`inter_contact_distance` is **20.0 Å**, and `get_con_loss` saturates as soon as
`num = 2` binder residues are *probably* within that cutoff.

A binder sitting **19 Å away** satisfies it completely. That is exactly what
happened: eight of eight designs converged on a competing basic patch, median
distance ~19 Å from the nominated hotspot, **0/8 touching it**. The same setting
on PD-L1 hits its hotspot 19/19 times — because PD-L1 has no competing patch to
win the trade.

**Hotspot loss is a summand, not a constraint. The optimiser trades it away.**

### 4. A positive control settles whether the pipeline or the target is at fault

The identical pipeline on PD-L1 produces accepted designs at 4.6 Å from the
hotspot, 19/19 hits, i_pAE 0.15. On this target: 0 accepted, ~19 Å, 0/8.
The failure is **target-specific**, not pipeline-specific. Run the positive
control on day one ([lesson G9](NAUCZKI.md)).

### 5. No computational metric predicted measured binding

Checked twice, independently, against public measured datasets. Our own
hand-built criterion did not work either. This is the finding that most
undermines the rest of the project, and it is reported rather than buried.

### 6. The project never had a measurement path

Chagas was not the subject of any of the five Proteinbase challenges
(EGFR, TNF-α, GLP1R, TfR1, KRAS G12D), and commercial validation costs a minimum
of **20 proteins × 199 USD = 3 980 USD**. The advertised "from 99 USD per
protein" is unreachable at small order sizes. Recognising this *before* spending
more compute was itself a result.

---

## Best design, with its caveat

`ts_chagas_g0_l62_s655780_mpnn8`, 62 residues, helical bundle, i_pTM 0.745.
Its two AF2 models agree on placement to **1.6 Å** — the best of the eight
finalists.

Interface physics on the AF2 validation pose, after **four** FastRelax repeats
(a single measurement carries ±3 kcal):

| metric | **mpnn8** | 13G9 (KD 0.72 nM) | LCB1 (de novo, works) |
|---|---|---|---|
| dG | **−41.07 ± 3.33** | **−38.34 ± 1.44** | −69.84 ± 3.07 |
| dSASA (Å²) | 1839.6 ± 85.4 | 1809.0 ± 56.8 | 1919.8 ± 29.3 |
| shape complementarity | 0.56–0.61 | 0.49–0.56 | 0.69–0.72 |

Energy and buried area are statistically indistinguishable from a real
neutralising antibody (Welch t = −1.51, n.s.).

**Read that result with suspicion.** Our structure is *predicted*; both
references are *crystals*. A predicted interface is plausibly idealised, and
that is the most likely explanation for a number this good. Only measurement
settles it ([note 49](notatki/49_skala_odniesienia_ze_slupkami_bledu.md)).

It does, however, land in the right place: 7 of the 10 contacted target residues
lie in the 13G9 epitope, **including Tyr119 itself** — the residue whose
immobilisation is 13G9's mechanism. The hotspots supplied were 117/118/127; the
binder chose 119, 122, 201, 248, 311, 312 on its own.

---

## What is unfinished

Two runs were still computing when this was written (2026-12-14), with conditions
registered in advance and verdicts therefore **not yet issued**:

| run | question | conditions | finishes |
|---|---|---|---|
| `skan-hotspotow` (TPU) | does tightening `inter_contact_distance` 20 Å → 10 Å stop the drift? | [note 68](notatki/68_rejestracja_promien10.md), W0–W3 | ~04:10 |
| `pdl1-kara` (GPU) | does a repulsion penalty *steer* a binder, or only *repel* it? | [note 72](notatki/72_rejestracja_kara_na_pdl1.md), M1–M4 | ~07:50 |

Both have independent evaluation scripts that **refuse to score new data until
they reproduce the published numbers of an older run** (see `kod/`, and
[`JAK_DOKONCZYC.md`](JAK_DOKONCZYC.md) for exact commands).

---

## The two errors this repository found in itself

Worth stating plainly, because they are the reason the self-test exists.

Writing those evaluation scripts, a self-test was added: before touching new
data, reproduce the numbers already published about an older run. It failed —
twice.

- The reference value **"18.9 Å"**, used in notes 67, 68 and 69 and hard-coded as
  a label in the evaluation tool, is an **arithmetic mean**. Every note calls it
  a median. The median of the same eight values is **19.8 Å**. The tool had been
  printing 19.8 next to a label reading 18.9 for a week.
  ([note 73](notatki/73_sprostowanie_srednia_kontra_mediana.md))
- The same mistake, plus a straight transcription error, in a note written
  **that same morning** — hours before the lesson about it was written up.

Neither changes any verdict; every value sits far from its threshold. What it
changes is the precision of every cross-run comparison, and one condition's
threshold. The lesson drawn ([G24](LESSONS.md)) is narrow and, in hindsight,
obvious: *describing* a mistake does not prevent repeating it, because the
mistake comes from copying a number faster than recomputing it. Only code that
**refuses to run** until it reproduces the number from the files actually helped.

---

## Repository layout

| path | contents |
|---|---|
| [`PODSUMOWANIE.md`](PODSUMOWANIE.md) | project summary and state (Polish) |
| [`LESSONS.md`](LESSONS.md) | **the mistakes catalogue, English** — 24 numbered lessons |
| [`NAUCZKI.md`](NAUCZKI.md) | the same catalogue in the original Polish (the authority where they differ) |
| [`NAJLEPSZE_BIALKA.md`](NAJLEPSZE_BIALKA.md) | the finalist designs: sequences, sites, mechanism |
| [`JAK_DOKONCZYC.md`](JAK_DOKONCZYC.md) | how to finish the two open runs (Polish; operational, with exact commands) |
| `notatki/` | 73 dated notes — the source of every number above |
| `kod/` | notebook builders, evaluation and verification scripts |
| `dane/` | target definition and key result tables |

**On language.** This README and [`LESSONS.md`](LESSONS.md) — the two documents
anyone is actually likely to read — are in English. The 73 dated notes are in
Polish and are left untranslated on purpose: they were written as the work
happened, and a translated lab notebook stops being a record and becomes a
presentation of one. Where the English and Polish texts disagree, the Polish is
the original and wins.

---

## How this was made

The project was **directed by Antoni Klimczak**: choosing the disease and the
molecular target, picking which of the two attack sites to go after, deciding
what to run and in what order, imposing the rule that conditions get written
down before a computation starts, pushing back on conclusions that rested on
unverified assumptions, and calling the project's limits out loud — including the
finding that it never had a path to measurement at all.

The **code, the analyses and the first drafts of the notes were written by an AI
assistant** (Claude, Anthropic) working under that direction, in a conversational
loop over roughly six weeks. Where this README says "measured", the measurement
was executed by the assistant and specified, questioned or overruled by the
author.

This split is stated because a catalogue of mistakes is only useful if the reader
knows whose mistakes they were. Section D of [`LESSONS.md`](LESSONS.md) records
errors made by the assistant specifically — invented justifications, a
mis-stated cost, miscounted rows, two contradictory correlations — and several of
them surfaced because the author asked what a claim actually rested on. Both
kinds are in the list; neither is attributed to the other.

The commit history is published under the author's account alone. The assistant
is a tool and is not listed as a contributor.

---

## Licence

Code: MIT. Text, notes and figures: CC BY 4.0.

Structures 1MS4, PD-L1 and the LCB1/LCB3 references come from the PDB.
BindCraft, ProteinMPNN, ColabDesign and AlphaFold2 belong to their authors
under their own licences.
