# Lessons: this project's mistakes and what follows from them

English rendering of [`NAUCZKI.md`](NAUCZKI.md), which is the original and the
authority where the two differ. Every number here is traceable to a dated note
in `notatki/`.

Format of each entry: **believed → measured → lesson**, with what it cost.

---

## A. Errors that changed results

### A1. Wrong control: an antibody where a de novo binder was needed

**Believed:** 13G9 (a known answer, KD 0.72 nM) was run through the pipeline,
scored pLDDT 0.345, and the metric was declared useless because it could not
recognise even a known answer.

**Measured:** AF2 with an empty MSA **by construction** does not fold an
antibody variable domain — antibodies need germline context. The control said
nothing about how the pipeline scores *our* binders, which are small de novo
helical bundles.

**Lesson:** a control must be **the same kind of molecule** as the thing being
scored. The right control is **LCB1** (Cao et al., *Science* 2020, 7JZU,
55 residues, de novo, measured affinity). Notes 29, 35.

### A2. A memory optimisation deleted the only measurement that meant anything

**Believed:** `MULTIMER = False` was a minor technical decision to fit a T4.

**Measured:** in AF2-ptm mode the filter gave LCB1 **i_pTM 0.10** — *lower than
it gave our own designs* (median 0.145). Switching to multimer moved LCB1 to
**0.85** while our designs stayed at 0.20. The filter had not been strict, it
had been **blind**. This invalidated an earlier verdict of "0 hits out of 140".

**Lesson — the most important one in the project:** *an engineering compromise
can quietly become a scientific error.* If something is changed to fit in
memory, in time or in a quota, record it as a change to the method and run the
control **after** the change, not before. Note 35.

### A3. Numbering

**Believed:** residue numbering in the PDB file and in the 1MS4 paper are the
same thing.

**Measured:** the target trimmed to 30–380 was renumbered to 1–351 — a 29-residue
shift. One run penalised residues that **not one of 87 structures touched**.
17 h of TPU wasted.

**Lesson:** record the numbering offset for every target in exactly one place
and compute everything through it. Note 34.

### A4. A queue ordered by a blind metric

**Believed:** computing 140 sequences in descending order of the old monomer
score means "best first".

**Measured:** the old score predicts the new one poorly (r = +0.45) and its whole
range (0.131–0.250) is noise. **16 of the 20 sequences of the backbone that later
produced 4 of 5 hits sat unprocessed at the end of the queue**, because the
monomer could not see them — exactly as it could not see LCB1. Reordering by
backbone produced **three new hits in the first hour**, against one in the
preceding 67 sequences.

**Lesson:** before sorting a queue, check that the metric being sorted on
correlates with what is being looked for at all. Note 38.

---

## B. Statistical errors

### B1. Wrong test: a median where the tail is what matters

**Believed:** Mann–Whitney across backbones gave p = 0.0001, so "backbone
predicts better" was settled.

**Measured:** Mann–Whitney compares **centres** of distributions. Across all 140
sequences the backbone median predicts hits not at all: backbones ranked by
median give hits 1, 0, 0, 0, 0, **4**, 0. The winning backbone has the **sixth of
seven** medians. The predictive quantity is **spread**: standard deviation ranks
the backbones exactly in hit order (0.233 → 4 hits; 0.104 → 1; 0.077 → 0 but
max 0.45; ≤ 0.034 → flat and nothing).

**Lesson:** match the statistic to the question. "Will this backbone yield an
exceptional design" is a question about the **tail**, not the centre.
Notes 38 (with correction), 40.

### B2. An apparent effect that a repeat killed

**Believed:** in the first run a penalty on the wrong face gave 0 trajectories
of 7, and no penalty 2 of 6. The direction matched what was already believed,
so it sounded credible.

**Measured:** Fisher on that run gave **p = 0.19** — nothing. A second run with
bit-identical settings came out **the other way**: penalty 1/7, no penalty 0/8.
Together 1/14 vs 2/14, **p = 1.00**. There is no effect.

**Lesson:** **agreement with your own hypothesis is not evidence** — it is a
reason for more caution, not less. Without the second run a plausible-sounding
false conclusion would be sitting in the notes. Note 39.

### B3. A threshold that filters nothing

`dSASA >= 1` in BindCraft's filters passes **every** contact — our interfaces are
660–1030 Å². A 1 Å² threshold excludes nothing. When reading a filter list,
check which thresholds actually bind.

---

## C. Errors of direction

### C1. A bigger interface is not better if it is in the wrong place

**Believed:** backbone `g1_l67_s874507` has a 36 % larger interface and better
dG, so the direction is longer binders and wider-faced backbones.

**Measured:** `g1_l67_s874507` sits on residues 48, 49, 50, 107, 109, 237, 238,
273, 301, 302 — **zero overlap with the 13G9 epitope**. It binds an arbitrary
patch on the other side of the protein. The `g0_l62_s655780` family has a
smaller interface but **7 of 10 contacts inside the epitope, including Tyr119** —
the residue whose immobilisation is 13G9's mechanism.

**Lesson:** **site identity beats interface size.** Before praising a design for
its physics, compute *where* it sits. That is cheap (4.5 Å contacts on a relaxed
structure) and decisive.

### C2. A project with no path to measurement

Chagas was **not the subject of any of the five Proteinbase challenges**. From
day one this project had no way for anyone to measure its result, and commercial
validation costs a **minimum of 3 184 USD**.

**Lesson:** before computing anything, answer **"who will measure this, and
how"**. If the answer is "nobody", it is a project for learning the method, not
for making a drug — and that should be said out loud at the start, not after
four weeks.

---

## D. Errors made by the assistant

Recorded because without them the list is dishonest.

1. **An effect was "discovered" as new** that had already been found and written
   up two weeks earlier in this author's own methodology document. Reading one's
   own earlier work would have ordered the queue by backbone from the first
   sequence, and three hits would have appeared hours sooner.
2. **The project was justified as "an entry to a challenge that reaches a lab"** —
   after the submission window had closed, and for a disease that had never
   featured in any challenge.
3. **Validation cost was quoted as "99 USD per protein".** The real floor is
   **20 proteins × 199 USD = 3 980 USD**. The advertised unit price was repeated
   without checking the minimum order size.
4. **134 CSV rows were counted as "132 of 140 sequences"** — they were 67
   sequences × 2 models.
5. **Two contradictory correlations were reported** (r = +0.45 and r = −0.03),
   because one parsing took the first row instead of the maximum over two models.
6. **A wrong submission deadline was quoted**, and a "challenge 6" referred to
   when there were five.

---

## E. Things that held up

Not everything was an error. These survived testing:

1. **Backbone governs.** Hits: 4/20 on one backbone against 1/120 on the rest,
   Fisher **p = 0.0014**. The same pattern on a second target (KRAS): 158 of 161
   discriminating designs on one backbone, against 0/62, 0/47, 0/41 on three
   others. **Two independent targets, two different success criteria, one
   pattern** — that is replication, not repetition.
2. **Interface size is a property of the backbone, not the sequence.** Four
   sequences on one backbone: 701.8 / 702.2 / 713.0 / 770.6 Å² (4 % spread).
   Three on another: 946.8 / 982.4 / 1027.3. **A 176 Å² gap between backbones,
   no overlap** — and on a *physical* measurement, not a prediction.
3. **Rosetta recognises a real binder.** Relaxed LCB1: dG −67.26, dSASA 1879,
   SC 0.72 — above antibody 13G9 (−40.48 / 1750 / 0.56). Half the pipeline works
   and has a reference scale.
4. **Repetition as a habit.** Two TPU runs with identical settings saved a false
   conclusion from being written down (B2).

---

## F. A hypothesis tested and falsified — which is good news

**Believed** (notes 42, 43): BindCraft's validation filter rejects real de novo
binders. Measured **with BindCraft's own code** on four binders with crystals and
measured affinity (LCB1, LCB3, BINDI, HB36.3; three targets; papers from 2011,
2014, 2020): in the default AF2-ptm mode **none of the four passed**, i_pTM
0.10–0.20 against a 0.50 threshold. Four consistent results, positive control
passed. It looked like a finished GitHub issue.

**Measured:** low i_pTM does not mean "the filter cannot see the interface". It
means **"AF2 put the binder somewhere else"**. RMSD against crystal:

| binder | mode | i_pTM | binder RMSD |
|---|---|---|---|
| LCB1 | multimer | 0.846 | **0.83 Å** |
| LCB1 | ptm | 0.102 | **41.67 Å** |
| LCB3 | ptm | 0.126 | 20.91 Å |
| LCB3 | multimer | 0.234 | 34.21 Å |

i_pTM tracks the pose almost exactly. **The filter is correct** — it rejects
badly predicted complexes. Nothing to report upstream.

**Lesson, a sharper form of B2:** four consistent numbers *of the same kind* do
not confirm a hypothesis — least of all a hypothesis about an absence. **One
number of a different kind** settled it: distance from the crystal. *Before
adding a fifth case to the same measurement, look for a measurement that could
kill the hypothesis.* Note 44.

---

## G1–G8. A second hypothesis tested and falsified, and what generalises

**G1. Pose agreement does not predict binding.** Hypothesis: binder RMSD between
two AF2 models separates binders from non-binders better than i_pTM. Tested on
120 lab-measured PD-L1 designs (60 bind / 60 do not), thresholds registered
**before** computing. Result: **AUC 0.562, p = 0.122** — indistinguishable from a
coin flip. Three of four pre-registered kill conditions met. *Registering the
threshold first is what prevented writing "comparable to i_pTM", which would have
been true and completely misleading, since both are useless.*

**G2. Spread of a metric on your own data does not show the metric measures
anything.** Pose agreement looked strong because on our Chagas designs it ranged
from 1.6 to 48 Å. On 120 measured designs the same metric has **median 0.54 Å**
and **64 % below 1 Å** — it is essentially constant. The spread seen on our data
was not a signal about binding; it was a symptom of our designs being bad. *Check
your metric's distribution on data you did not produce.*

**G3. Protein size beats structural metrics.** On the same 120 designs, the only
statistically significant quantity was **binder length (AUC 0.600–0.614,
p = 0.029)**; molecular weight gave 0.612; Boltz-2 i_pTM 0.587; our AF2 i_pTM
0.593; esmfold pLDDT 0.498. The conclusion drawn is the weaker, safer one:
*structure-model metrics are so weak on this sample that plain protein size is
comparable to them.*

**G4. My own statistically significant result did not replicate.** The length
effect (p = 0.029) checked the next day across all 13 Proteinbase targets:
+6.5 % in favour of longer, but **Wilcoxon p = 0.339**, with inconsistent
direction. p = 0.03 at n = 120 on one sample is *a suspicion, not a result* —
especially when it is the only thing that "came out", which is exactly when it is
most likely to have come out by chance.

**G5. Before blaming a stage, measure what went in as well as what came out.**
Helicity of **AF2 poses** was measured and the backbones declared bad. Measuring
the backbones themselves put 5 of 7 inside the band of measured proteins. The
defect was in the sequence: the same backbone gives a pose of 0.845 for one MPNN
sequence and 0.345 for another. *A bad number at the end does not say which stage
produced it — measure the same quantity before and after.*

**G6. Count independent samples, not files.** 140 designs are **7 backbones ×
20 MPNN sequences**. MPNN does not change the backbone, so any backbone-geometry
metric has 7 values in that pool, not 140. *Ask what the unit of independence is,
and group by it before computing anything.*

**G7. Before treating a threshold as a verdict, test the threshold on measured
data.** The whole Chagas pool was two steps from being written off for i_pTM 0.14
against BindCraft's 0.5. Checking the threshold itself on 120 measured PD-L1
designs: **it passes 89 % of everything, and 4 of the 13 it rejects are real
binders** (Fisher p = 0.24). The positive control LCB1 also fails the filter set.
*A threshold inherited from a tool, however canonical, is a hypothesis.*

**G8. Compute from what you already have before ordering more.** The most
important result of one day came out of a file that had been sitting on disk for
four days, written to compute something else entirely. *Review the columns you
already have; record everything a model returns anyway.*

---

## G9–G24. Operational lessons

**G9 — run the positive control on day one.** One run on a published, easy target
(PD-L1, 12 trajectories, 4.5 h of a free T4) settled in an afternoon what twenty
metrics computed on our own pool had not settled in three weeks: whether the tool
works at all. It does — eight accepted designs under default filters, while our
target gave zero. Until that control existed, every bad result had two
explanations (broken pipeline or hard target) and no number computed on our own
pool could separate them.

**G10 — a speed measurement is valid only at its own size.** TPU-over-T4 speedup
measured at a 413-residue target: 13.85× per iteration. At 115 residues the same
pair gives **1.6–2.2×** per trajectory, because the non-accelerated part (MPNN
and validation on CPU, XLA compilation, I/O) starts to dominate. A forecast of
~100 trajectories produced 11. *Record a speedup together with the size it was
measured at; budget by the time of a whole unit of work, not an iteration.*

**G11 — measure the property you blame for failure on something that works.**
"Our target's pocket is too small (85 Å³ against a literature 200–1000 Å³)" was
written as a probable cause of zero accepted designs. The number was right, the
comparison was from a paper, the conclusion was invented: the same detector on
PD-L1 — which gave 12 accepted designs — finds **one** pocket of **37 Å³**, less
than half the size, and its working hotspot is not in it at all. Cost: two
minutes of CPU, available from the moment the control finished. *A reference
point comes from your own positive control, not from a review.*

**G12 — a gate comparing variants to each other cannot catch a defect common to
all of them.** A run passed four gates, including the strongest ("settings files
differ **only** in hotspot") — and died after 0.03 h on `KeyError: 'lengths'`,
because three files all equally missing that key do differ only in hotspot. Every
gate tested **internal consistency**; none tested **absolute validity**. The
offending line could have been executed locally on CPU in 3 seconds. *Add one
gate "each variant matches a template that has already passed", and one that
reproduces the consumer's line that can fail.*

**G13 — measure the physical quantity instead of arguing about what a model says
about it.** Three weeks of argument about whether i_pTM scores our designs
correctly were settled by counting **how many target residues the binder touches
at all** — one KD-tree query, 5 Å, seconds of CPU, on files weeks old. PD-L1:
19–46 residues (even rejected designs: 24.3). Ours: 3.5–6.0. Our binders were not
mis-scored; they were not touching the protein. *No argument about a metric can
show that, because the metric summarises an interface that was not there.*

**G14 — do not read proof of absence from a truncated list, and suspect a silent
process of waiting on stdin.** `kaggle kernels delete` without `-y` waits for
confirmation; with output piped through `sed` the prompt is invisible, and it hung
for 50 minutes looking exactly like an unresponsive service. Worse, earlier: a
kernel list checked with `head -12` did not contain the kernel, which was
reported as gone. It was on line thirteen. *Absence is proven by a full list plus
a filter, never by output truncated to a screen.*

**G15 — a test written for the last failure does not protect against the next.**
After a comment ate `"lengths"`, a local simulation was added that extracted, by
regex, **exactly the fragment that had broken** — and not one line further. The
gates sat directly below it and never ran locally. Two days later the run died on
a gate: written for three arms, run on one, it rejected an empty difference list.
Again after ~40 h of queue. Three failures in a row had the same shape: code that
**never ran locally** ran on a machine you pay for and wait for. *Execute the
whole unit the remote machine will execute; assert that no hard-coded remote path
survived substitution. A gate always has two edge cases: zero and one.*

**G16 — WITHDRAWN.** It described a phenomenon that did not exist: i_pTM 0.14 was
read from design-loop log lines, i.e. intermediate iterations, sometimes of a
trajectory cut in half. BindCraft writes final scores to `trajectory_stats.csv`,
where the same trajectories have a median of **0.73**. The lesson is kept as a
withdrawal rather than deleted.

**G17 — agreement on a quantity that the error cannot affect is not
confirmation.** Contact-residue counts matched the notebook's analysis exactly on
eight designs — 21, 23, 22, 31, 20, 27, 19, 20 — and the whole analysis was
declared verified. But a residue-*identity* error does not change a residue
*count*. *Ask whether the compared number would change if you made the error you
are looking for. If not, it is not a test.* Identity is checked on identity: a
known residue of known type, or an assertion that the map agrees ≥ 99 %.

**G18 — check that the model did what it was told, not just whether the result is
good.** Eight trajectories on a nominated hotspot; contacts, pLDDT, Rg, i_pTM and
dG all measured and compared against a control. The simplest thing went
unchecked: **whether the binder binds the site it was told to**. It did not —
mean contact centre 18.9 Å away, hotspot touched 0 times of 8. *The first
measurement in any experiment with a specified target, site or constraint is
whether the specification took effect.*

**G19 — a "global" fix covers only what its pattern describes.** After a fifth
failure, a builder-wide sweep replaced every matching loop and asserted that none
remained — using **the same pattern** for both, so the assertion confirmed the
pattern's reach, not the code's correctness. *A fix and the assertion that checks
it must not share a pattern. Count all occurrences of the name independently and
compare.*

**G20 — the answer is sometimes in your own older note; look there before
inventing a new route.** A note recommended tightening the contact radius to
10 Å. A radius of **8 Å** — tighter still — had **already been measured** in an
earlier note: the binder finished 24.6 Å from the hotspot.

**G21 — check which numbering the program reads your input in.** After correcting
our own scripts' numbering confusion, nobody had asked the remaining question: in
which numbering does BindCraft read the *hotspot* we hand it? If it read the
renumbered form, "209" would mean residue 238.

**G22 — measure what actually takes the space before deleting results.** 35 GB
free looked like a run-output problem: five directories of 5.2 GB. Measurement
showed each Kaggle archive contained a copy of the AlphaFold2 weights (5.33 GB).
*Weights and caches are public and recoverable; results are not.* Second rule,
about exFAT: this drive has a 512 kB allocation block, so trees of small files
inflate 4–50×.

**G23 — a parameter changed to fit the hardware is an experimental variable;
test it on the control before launching a pair.** A controlled pair ran with
binder length cut from 100 to 65 to fit memory. Both arms produced zero completed
trajectories, so the experiment measured nothing — the control itself had failed.
One trajectory at length 65 on the control arm (~1 h) would have saved 8.5 h of
compute and three days of queue. *A control that fails is not a control.*

**G24 — a meter must reproduce an old number before it touches a new one.** A
self-test was added to an evaluation script: before scoring new data, reproduce
the numbers already published about an older run. It failed three times — twice
for invented definitions, and once because the published reference value
**"18.9 Å" turned out to be an arithmetic mean while every note called it a
median** (the median is 19.8 Å). The canonical tool had been printing 19.8 beside
a hard-coded label reading 18.9 for a week. An hour later the same self-test found
the **identical mistake in a note written that same morning**, hours before this
lesson was written up. *Describing a mistake does not prevent repeating it,
because the mistake comes from copying a number faster than recomputing it. Only
code that refuses to run until it reproduces the number from the files helped.*
Note 73.
