# -*- coding: utf-8 -*-
"""Niezalezne przeliczenie biegu tyr209p10 (droga A, cutoff 10 A) — notatka 68.

DEFINICJA ODLEGLOSCI — PRZYPIETA DO ocen_bieg.py, NIE WYMYSLONA TUTAJ.
Pierwsza wersja tego skryptu liczyla srodek styku ze WSZYSTKICH ciezkich atomow
i mierzyla do srodka ciezkosci hotspotu. Samotest na biegu 1 dal 20,6 A zamiast
18,9 A z notatki 67 — czyli progi W1/W0 (8 A, 12 A) byly skalibrowane na innej
definicji. Odtworzona z ocen_bieg.py (linie 45-46):
    srodek styku = srednia wspolrzednych CA reszt celu w styku
    odleglosc    = MINIMUM z odleglosci tego srodka do CA pojedynczej reszty
                   hotspotu (nie do srodka ciezkosci hotspotu)
Wariant B (srodki ciezkosci ciezkich atomow) liczony obok, tylko informacyjnie,
zeby bylo widac, czy wyrok zalezy od wyboru definicji.

POZOSTALE ZRODLA, przypiete przed danymi:
  * zbior mierzony dla W1/W0 = Trajectory/Relaxed/*.pdb (ukonczone trajektorie;
    w biegu 1 ten zbior, liczba wierszy trajectory_stats.csv i glob ocen_bieg.py
    daly te sama osmnastke — sprawdzone na plikach)
  * n dla klauzuli mocy      = liczba wierszy trajectory_stats.csv
  * i_pAE dla W2             = kolumna i_pAE w trajectory_stats.csv, MEDIANA
    (mediana tej kolumny w biegu 1 = 0,330 — dokladnie liczba z notatki 68)
  * Accepted dla W3          = wiersze final_design_stats.csv

Styk: ciezki atom bindera < 5,0 A od ciezkiego atomu celu.

Uruchomienie:
    python sprawdz_niezaleznie.py              # bieg p10
    python sprawdz_niezaleznie.py --kontrola   # samotest na biegu 1: ma dac 18,9 A, 0/8
"""
import csv, glob, pathlib, statistics, sys
import numpy as np
from scipy.spatial import cKDTree

HOT = [209, 219, 163]
PROG_STYKU = 5.0

# --- progi z notatki 68, zapisane przed obliczeniem ---
W1_ODL, W1_UDZIAL = 8.0, 0.50
W2_IPAE = 0.25
W0_ODL = 12.0
N_MIN = 3

ODNIESIENIE = {"bieg 1 (cutoff 20 A)": (8, 18.9, 0, 0.330),
               "PD-L1 (kontrola dodatnia)": (19, 4.6, 19, 0.15)}
# UWAGA: liczby 18,9 i 4,6 w notatkach 67-68 to SREDNIE, mimo ze nazwane
# "mediana". Wyrok ponizej idzie wedlug MEDIANY, bo tak brzmi warunek W1/W0,
# a progi 8/12 A wziely sie z fizyki interfejsu, nie z tej liczby. Obie
# statystyki sa drukowane, zeby bylo widac, czy wyrok od tego zalezy.

AA3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E",
       "GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F",
       "PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}


def wczytaj(p, lancuch=None):
    """atomy {(lancuch, nr): [(x,y,z)]}, typy, kolejnosc numerow A, CA {nr: (x,y,z)}"""
    at, typ, kol, ca = {}, {}, [], {}
    for l in open(p):
        if not l.startswith("ATOM") or l[76:78].strip() == "H":
            continue
        lan, r = l[21], int(l[22:26])
        if lancuch is not None and lan != lancuch:
            continue
        xyz = (float(l[30:38]), float(l[38:46]), float(l[46:54]))
        k = (lan, r)
        if k not in at:
            at[k] = []
            typ[k] = AA3.get(l[17:20].strip(), "X")
            if lan == "A":
                kol.append(r)
        at[k].append(xyz)
        if l[12:16].strip() == "CA" and lan == "A":
            ca[r] = xyz
    return at, typ, kol, ca


def zmierz(sciezki, cel_at, cel_typ, kolej, cel_ca, sr_hot_ciezkie):
    odl, odlB, hoty, styki = [], [], [], []
    for p in sorted(sciezki):
        if pathlib.Path(p).name.startswith("."):
            continue
        at, typ, kol, _ = wczytaj(p)
        assert len(kol) == len(kolej), f"{p}: {len(kol)} reszt celu != {len(kolej)}"
        mapa = dict(zip(kol, kolej))
        zg = sum(1 for rn in kol
                 if typ[("A", rn)] == cel_typ[("A", mapa[rn])]) / len(kol)
        assert zg >= 0.99, f"{p}: zgodnosc typow tylko {zg:.2%} — mapowanie zle"
        bind = np.array([x for (lan, _), v in at.items() if lan != "A" for x in v])
        if not len(bind):
            print(f"  POMIJAM {pathlib.Path(p).name}: brak bindera")
            continue
        drzewo = cKDTree(bind)
        kon = {mapa[rn] for (lan, rn), v in at.items() if lan == "A"
               and drzewo.query_ball_point(np.array(v), PROG_STYKU,
                                           return_length=True).sum() > 0}
        if not kon:
            print(f"  POMIJAM {pathlib.Path(p).name}: brak styku")
            continue
        # --- definicja przypieta do ocen_bieg.py ---
        sr = np.mean([cel_ca[r] for r in kon if r in cel_ca], axis=0)
        d = min(float(np.linalg.norm(sr - np.array(cel_ca[h]))) for h in HOT if h in cel_ca)
        # --- wariant B, tylko informacyjnie ---
        pk = np.array([q for r in kon for q in cel_at[("A", r)]])
        dB = float(np.linalg.norm(pk.mean(axis=0) - sr_hot_ciezkie))
        nh = len(kon & set(HOT))
        odl.append(d); odlB.append(dB); hoty.append(nh); styki.append(len(kon))
        print(f"  {pathlib.Path(p).name:40s} styk {len(kon):3d} reszt "
              f"| hotspot {nh}/3 | {d:5.1f} A (war.B {dB:5.1f})")
    return odl, odlB, hoty, styki


def main():
    kontrola = "--kontrola" in sys.argv
    baza = pathlib.Path.home() / "bialka-env/chagas" / (
        "wyn_tyr209_bieg1" if kontrola else "wyn_tyr209p10")
    kat = [p for p in glob.glob(str(baza / "bialka/wyniki_*"))
           if not pathlib.Path(p).name.startswith(".")]
    if not kat:
        sys.exit(f"brak katalogu wynikow w {baza} — bieg jeszcze nie pobrany")
    kat = pathlib.Path(sorted(kat)[0])
    print(f"{'SAMOTEST NA BIEGU 1' if kontrola else 'BIEG p10 (droga A)'}: {kat}")

    cel_at, cel_typ, kolej, cel_ca = wczytaj(baza / "bialka/cel.pdb", "A")
    for r in HOT:
        assert ("A", r) in cel_at and r in cel_ca, f"reszty {r} nie ma w celu"
    sr_hot_ciezkie = np.array([p for r in HOT for p in cel_at[("A", r)]]).mean(axis=0)
    print(f"cel: {len(kolej)} reszt {kolej[0]}-{kolej[-1]} | CA hotspotu: "
          + ", ".join(f"{h}" for h in HOT))

    print("\n=== Trajectory/Relaxed (zbior mierzony dla W1/W0) ===")
    odl, odlB, hoty, styki = zmierz(
        glob.glob(str(kat / "Trajectory/Relaxed/*.pdb")),
        cel_at, cel_typ, kolej, cel_ca, sr_hot_ciezkie)
    for pod in ("LowConfidence", "Clashing"):
        s = [p for p in glob.glob(str(kat / f"Trajectory/{pod}/*.pdb"))
             if not pathlib.Path(p).name.startswith(".")]
        if s:
            print(f"\n=== Trajectory/{pod}: {len(s)} struktur "
                  f"(OPIS, nie wchodzi do W1/W0) ===")
            zmierz(s, cel_at, cel_typ, kolej, cel_ca, sr_hot_ciezkie)

    def wiersze(nazwa):
        f = kat / nazwa
        return list(csv.DictReader(open(f))) if f.exists() else []
    tr, fin = wiersze("trajectory_stats.csv"), wiersze("final_design_stats.csv")
    ipae = [float(x["i_pAE"]) for x in tr if x.get("i_pAE")]

    print("\n=== LICZBY ===")
    print(f"  ukonczonych trajektorii (trajectory_stats.csv): {len(tr)}")
    print(f"  struktur w Trajectory/Relaxed:                  {len(odl)}")
    if len(tr) != len(odl):
        print("  UWAGA: te dwie liczby sie roznia — sprawdzic recznie")
    print(f"  Accepted (final_design_stats.csv):              {len(fin)}")
    if not odl:
        sys.exit("\nbrak ukonczonych trajektorii — nie ma czego orzekac")
    m_odl, m_odlB = statistics.median(odl), statistics.median(odlB)
    udzial = sum(1 for h in hoty if h) / len(hoty)
    m_ipae = statistics.median(ipae) if ipae else float("nan")
    print(f"  SREDNIA odleglosci (tak liczona jest liczba 18,9 z noty 67): "
          f"{statistics.mean(odl):.1f} A")
    print(f"  MEDIANA odleglosci (tak brzmia warunki W1/W0):   {m_odl:.1f} A"
          f"   [zakres {min(odl):.1f}-{max(odl):.1f}]")
    print(f"  mediana wariantu B (srodki ciezkie):            {m_odlB:.1f} A")
    print(f"  dotyka >= 1 reszty hotspotu:                    "
          f"{sum(1 for h in hoty if h)}/{len(hoty)} = {udzial:.0%}")
    print(f"  mediana i_pAE:                                  {m_ipae:.3f}")
    print(f"  mediana rozmiaru styku:                         "
          f"{statistics.median(styki):.1f} reszt celu")

    print("\n=== ODNIESIENIA ===")
    for k, (n, d, h, ip) in ODNIESIENIE.items():
        print(f"  {k:28s} n={n:2d} | {d:4.1f} A | dotyka {h}/{n} | i_pAE {ip}")

    if kontrola:
        print("\n=== SAMOTEST: czy odtwarzam notatke 67 (18,9 A, 0/8, i_pAE 0,330)? ===")
        # UWAGA: 18,9 A z notatki 67 to SREDNIA ARYTMETYCZNA, nie mediana —
        # ustalone 14.12 samotestem (notatka 73). Mediana tych samych 8 wartosci
        # to 19,8 A. Samotest sprawdza OBIE, zeby przypiac miernik do danych,
        # a nie do etykiety.
        spr = [("srednia odleglosci", statistics.mean(odl), 18.93, 0.05),
               ("mediana odleglosci", m_odl, 19.76, 0.05),
               ("dotyka hotspotu", sum(1 for h in hoty if h), 0, 0.001),
               ("n", len(odl), 8, 0.001),
               ("mediana i_pAE", m_ipae, 0.330, 0.002)]
        ok = True
        for nazwa, moje, ich, tol in spr:
            z = abs(moje - ich) < tol
            ok &= z
            print(f"  {nazwa:20s} moje {moje!r:8} notatka {ich!r:8} "
                  f"{'OK' if z else 'ROZNICA'}")
        print("\n  MIERNIK ZGODNY Z NOTATKA 67 — mozna nim oceniac p10" if ok
              else "\n  UWAGA: miernik NIE odtwarza biegu 1 — NIE uzywac do oceny p10")
        return

    print("\n=== WYROK wg notatki 68 (progi zapisane przed obliczeniem) ===")
    if len(tr) < N_MIN:
        print(f"  NIEDOMIERZONE: {len(tr)} < {N_MIN} ukonczonych trajektorii.")
        print("  Zgodnie z notatka 68 NIE orzekam ani W1, ani W0.")
    else:
        w1 = m_odl <= W1_ODL and udzial >= W1_UDZIAL
        w0 = m_odl > W0_ODL
        print(f"  W1 (<= {W1_ODL} A i >= 50 % dotyka): {'SPELNIONY' if w1 else 'niespelniony'}")
        print(f"  W0 (> {W0_ODL} A):                   {'SPELNIONY' if w0 else 'niespelniony'}")
        if not w1 and not w0:
            print(f"  MIEDZY PROGAMI ({W1_ODL} < {m_odl:.1f} <= {W0_ODL} A): notatka 68 "
                  "nie przewiduje wyroku w tym zakresie.")
            print("  Opisac jako czesciowe zadzialanie, NIE naciagac na W1 ani W0.")
    print(f"  W2 (mediana i_pAE <= {W2_IPAE}): "
          f"{'SPELNIONY' if m_ipae <= W2_IPAE else 'niespelniony'} ({m_ipae:.3f})")
    print(f"  W3 (>= 1 Accepted):              "
          f"{'SPELNIONY' if len(fin) >= 1 else 'niespelniony'} ({len(fin)})")


if __name__ == "__main__":
    main()
