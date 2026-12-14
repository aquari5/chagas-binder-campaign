#!/usr/bin/env python
"""Ocena biegu BindCraft: kontakty, i_pAE, trafienie hotspotu, odleglosc od hotspotu.
Uzycie: ocen_bieg.py <katalog_wyniku> <nazwa_ramienia> <hotspot_csv>
Numeracja celu wykrywana dopasowaniem typow reszt (nauczka G17).
Wartosci jakosci czytane z trajectory_stats.csv, NIE z logu (nauczka G16)."""
import sys, csv, glob, json, collections
import numpy as np
from Bio.PDB import PDBParser
from scipy.spatial import cKDTree

KAT, RAMIE, HOTS = sys.argv[1], sys.argv[2], sys.argv[3]
HOT = {int(x) for x in HOTS.split(",")}
B = "/Users/antoni/bialka-env/chagas/"
TW = set(json.load(open(B + "cele/cel_akt.json"))["twarz_ciecia"])
AKT = {35, 59, 230, 245, 314, 342}
P = PDBParser(QUIET=True)
C = P.get_structure("c", B + "cele/cel_akt.pdb")[0]
CEL = [(r.id[1], r.get_resname()) for r in C.get_residues() if "CA" in r]
NUM = [n for n, _ in CEL]
ca = {r.id[1]: r["CA"].coord for r in C.get_residues() if "CA" in r}

print(f"=== {KAT} / ramie {RAMIE} / hotspot {sorted(HOT)} ===\n")
nk, odl, traf, twp = [], [], 0, []
pliki = sorted(x for x in glob.glob(f"{KAT}/**/wyniki_{RAMIE}/Trajectory/**/*.pdb", recursive=True)
               if "/._" not in x)
_uniq = {}
for _p in pliki:
    _uniq.setdefault(_p.rsplit("/", 1)[-1], _p)
if len(_uniq) != len(pliki):
    print(f"UWAGA: {len(pliki)-len(_uniq)} duplikatow nazw (archiwum rozpakowane wielokrotnie) - pomijam")
pliki = sorted(_uniq.values())
print(f"{'projekt':34} {'styk':>5} {'hotspot':>8} {'dist':>7} {'twarz%':>7}")
for p in pliki:
    m = P.get_structure("x", p)[0]; ch = {c.id: c for c in m}
    if "A" not in ch or "B" not in ch: continue
    rr = [(r.id[1], r.get_resname()) for r in ch["A"] if "CA" in r]
    if len(rr) != len(CEL):
        print(f"{p.split('/')[-1][:34]:34}  NUMERACJA NIE PASUJE — pomijam"); continue
    mp = {rr[i][0]: NUM[i] for i in range(len(rr))}
    at = [(a.coord, a.get_parent().id[1]) for a in ch["A"].get_atoms() if a.element != "H"]
    bn = np.array([a.coord for a in ch["B"].get_atoms() if a.element != "H"])
    t = cKDTree(np.array([x[0] for x in at]))
    kon = {mp[at[i][1]] for ids in t.query_ball_point(bn, 5.0) for i in ids if at[i][1] in mp}
    if not kon: continue
    sr = np.mean([ca[r] for r in kon if r in ca], axis=0)
    d = min(np.linalg.norm(sr - ca[h]) for h in HOT if h in ca)
    h = len(kon & HOT); traf += 1 if h else 0
    nk.append(len(kon)); odl.append(d); twp.append(100 * len(kon & TW) / len(kon))
    print(f"{p.split('/')[-1][:34]:34} {len(kon):5d} {h:6d}/{len(HOT)} {d:6.1f}A {twp[-1]:6.1f}%")

st = glob.glob(f"{KAT}/**/wyniki_{RAMIE}/trajectory_stats.csv", recursive=True)
ipae = ipt = dg = None
if st:
    r = list(csv.DictReader(open(st[0])))
    f = lambda k: sorted(float(w[k]) for w in r if w.get(k))
    ipae, ipt, dg = f("i_pAE"), f("i_pTM"), f("dG")
    print(f"\ntrajectory_stats.csv: {len(r)} trajektorii przez bramki")
    print(f"  i_pAE : {[f'{x:.2f}' for x in ipae]}")
    print(f"  i_pTM : {[f'{x:.2f}' for x in ipt]}")
    print(f"  dG    : {[f'{x:.1f}' for x in dg]}")

acc = sorted({x.rsplit("/", 1)[-1]: x for x in
              glob.glob(f"{KAT}/**/wyniki_{RAMIE}/Accepted/*.pdb", recursive=True)
              if "/._" not in x}.values())
fc = glob.glob(f"{KAT}/**/wyniki_{RAMIE}/failure_csv.csv", recursive=True)
print("\n=== PODSUMOWANIE ===")
if nk:
    print(f"  struktur: {len(nk)} | mediana kontaktow {np.median(nk):.1f}")
    print(f"  mediana odleglosci od hotspotu: {np.median(odl):.1f} A  "
          f"(bieg1 mediana 19,8)")
    # SPROSTOWANIE 14.12 (notatka 73): dawna etykieta mowila "bieg1: 18,9",
    # ale 18,9 to SREDNIA tych samych 8 wartosci, a ta linia drukuje MEDIANE.
    # Porownywanie wydruku z etykieta mieszalo dwie statystyki.
    print(f"  srednia odleglosci od hotspotu: {np.mean(odl):.1f} A  "
          f"(bieg1 srednia 18,9 — to jest ta liczba z notatek 67-69)")
    print(f"  projektow dotykajacych hotspotu: {traf}/{len(nk)} = {100*traf/len(nk):.0f}%  (PD-L1: 100%)")
    print(f"  twarz ciecia: {np.mean(twp):.1f}%")
if ipae:
    print(f"  mediana i_pAE: {np.median(ipae):.2f}  (prog 0,35 | PD-L1 0,15 | bieg1 0,33)")
    print(f"  mediana i_pTM: {np.median(ipt):.2f}  (PD-L1 0,77 | bieg1 0,73)")
    print(f"  najlepsze dG: {min(dg):.1f}  (13G9 = -40,5)")
print(f"  projektow Accepted: {len(acc)}")
if fc:
    w = list(csv.DictReader(open(fc[0])))
    if w:
        z = sorted(((k, int(v)) for k, v in w[0].items() if v and v.isdigit() and int(v) > 0),
                   key=lambda x: -x[1])
        print(f"  odrzucenia: {', '.join(f'{k} {v}' for k, v in z[:5])}")
