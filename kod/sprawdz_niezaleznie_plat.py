# -*- coding: utf-8 -*-
"""Niezalezne przeliczenie komorki 11 biegu plat: inna implementacja
(cKDTree zamiast petli O(n^2)), ta sama definicja styku (ciezki atom < 5 A).
Mapowanie renumeracji: po KOLEJNOSCI reszt lancucha A + kontrola typow."""
import glob, math, pathlib, statistics, sys
import numpy as np
from scipy.spatial import cKDTree

W = pathlib.Path.home() / "bialka-env/chagas/wyn_tyr209plat/bialka"
HOT = [209, 219, 163]
PLAT = [119,122,200,201,202,225,226,227,247,248,249,281,311,312]
AA3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E",
       "GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F",
       "PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}

def wczytaj(p, lancuch=None):
    at, typ, kol = {}, {}, []
    for l in open(p):
        if not l.startswith("ATOM") or l[76:78].strip() == "H":
            continue
        lan, r = l[21], int(l[22:26])
        if lancuch is not None and lan != lancuch:
            continue
        k = (lan, r)
        if k not in at:
            at[k] = []
            typ[k] = AA3.get(l[17:20].strip(), "X")
            if lan == "A":
                kol.append(r)
        at[k].append((float(l[30:38]), float(l[38:46]), float(l[46:54])))
    return at, typ, kol

cel_at, cel_typ, kolej = wczytaj(W / "cel.pdb", "A")
hot_xyz = np.array([p for r in HOT for p in cel_at[("A", r)]])
sr_hot = hot_xyz.mean(axis=0)
print(f"cel: {len(kolej)} reszt {kolej[0]}-{kolej[-1]} | srodek hotspotu "
      f"({sr_hot[0]:.1f}, {sr_hot[1]:.1f}, {sr_hot[2]:.1f})")

wynik = {}
for g in (0, 1):
    platy, odl, hoty, styki = [], [], [], []
    print(f"\n=== g{g} ===")
    for p in sorted(glob.glob(str(W / f"wyniki_g{g}/Trajectory/*/*.pdb"))):
        if pathlib.Path(p).name.startswith("."):
            continue
        at, typ, kol = wczytaj(p)
        assert len(kol) == len(kolej), f"{p}: {len(kol)} != {len(kolej)}"
        mapa = dict(zip(kol, kolej))
        zg = sum(1 for rn in kol if typ[("A", rn)] == cel_typ[("A", mapa[rn])]) / len(kol)
        assert zg >= 0.99, f"{p}: zgodnosc typow {zg:.2%}"
        bind = np.array([x for (lan, _), v in at.items() if lan != "A" for x in v])
        drzewo = cKDTree(bind)
        w_styku = set()
        for (lan, rn), v in at.items():
            if lan != "A":
                continue
            if drzewo.query_ball_point(np.array(v), 5.0, return_length=True).sum() > 0:
                w_styku.add(mapa[rn])
        pk = np.array([q for r in w_styku for q in cel_at[("A", r)]])
        d = float(np.linalg.norm(pk.mean(axis=0) - sr_hot)) if len(pk) else float("nan")
        np_ = len(w_styku & set(PLAT)); nh = len(w_styku & set(HOT))
        platy.append(np_); odl.append(d); hoty.append(nh); styki.append(len(w_styku))
        print(f"  {pathlib.Path(p).name:34s} styk {len(w_styku):3d} | platu {np_:2d} "
              f"| hotspot {nh} | {d:5.1f} A | binder {len(bind)} atomow")
    wynik[g] = (statistics.median(platy), statistics.median(odl),
                sum(1 for h in hoty if h), len(odl), statistics.median(styki))
    print(f"  --- n={len(odl)} mediana: styk {wynik[g][4]:.1f} | platu {wynik[g][0]:.1f} "
          f"| odleglosc {wynik[g][1]:.1f} A | dotyka hotspotu {wynik[g][2]}/{len(odl)}")

print("\n=== POROWNANIE Z NOTATNIKIEM ===")
oczek = {0: (5.0, 19.2, 0, 5, 27.0), 1: (0.0, 32.7, 0, 5, 25.0)}
ok = True
for g in (0, 1):
    for i, nazwa in enumerate(("platu", "odleglosc", "dotyka", "n", "styk")):
        a, b = wynik[g][i], oczek[g][i]
        zgodne = abs(a - b) < 0.11 if isinstance(b, float) else a == b
        ok &= zgodne
        print(f"  g{g} {nazwa:10s} moje {a!r:8} notatnik {b!r:8} {'OK' if zgodne else 'ROZNICA'}")
print("\nWSZYSTKO ZGODNE" if ok else "\nUWAGA: SA ROZNICE")
