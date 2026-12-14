# -*- coding: utf-8 -*-
"""Niezalezne przeliczenie analizy biegu pdl1-kara (notatka 72).
Inna implementacja niz notatnik: cKDTree zamiast petli O(n^2).
Ta sama definicja styku: ciezki atom bindera < 5.0 A od ciezkiego atomu celu.
Mapowanie renumeracji: po KOLEJNOSCI reszt lancucha A + kontrola typow >= 99 %.

Uruchomienie:
    python sprawdz_niezaleznie.py
    python sprawdz_niezaleznie.py --oczekiwane g0:19,27.9,0,14 g1:8,9.1,11,13
       (kolejno: mediana reszt naturalnego miejsca, mediana odleglosci A,
        ile struktur dotyka hotspotu, n struktur)
"""
import glob, pathlib, statistics, sys
import numpy as np
from scipy.spatial import cKDTree

W = pathlib.Path.home() / "bialka-env/chagas/wyn_pdl1kara/bialka"

# ---- stale z notatki 72, identyczne z notatnikiem ----
HOT = [31, 32, 33]                       # nowy hotspot, wybrany z danych
MIEJSCE = [51, 52, 54, 56, 58, 61, 63, 66, 68, 69, 73,
           113, 115, 116, 117, 118, 119, 120, 121, 122, 123]   # naturalne miejsce
RDZEN = [54, 56, 58, 68, 69, 115, 117, 121, 123]                # dotyka w 23/23
PROG_STYKU = 5.0

AA3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E",
       "GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F",
       "PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}


def wczytaj(p, lancuch=None):
    """Zwraca: atomy {(lancuch, nr): [(x,y,z)]}, typy {(lancuch, nr): litera},
    kolejnosc numerow lancucha A."""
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


def oceny(sciezki, cel_at, cel_typ, kolej, sr_hot):
    mie, odl, hoty, styki, rdz, nazwy = [], [], [], [], [], []
    for p in sorted(sciezki):
        if pathlib.Path(p).name.startswith("."):      # AppleDouble z exFAT
            continue
        at, typ, kol = wczytaj(p)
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
        w_styku = set()
        for (lan, rn), v in at.items():
            if lan != "A":
                continue
            if drzewo.query_ball_point(np.array(v), PROG_STYKU,
                                       return_length=True).sum() > 0:
                w_styku.add(mapa[rn])
        pk = np.array([q for r in w_styku for q in cel_at[("A", r)]])
        d = float(np.linalg.norm(pk.mean(axis=0) - sr_hot)) if len(pk) else float("nan")
        nm = len(w_styku & set(MIEJSCE)); nh = len(w_styku & set(HOT))
        nr = len(w_styku & set(RDZEN))
        mie.append(nm); odl.append(d); hoty.append(nh)
        styki.append(len(w_styku)); rdz.append(nr); nazwy.append(pathlib.Path(p).name)
        print(f"  {pathlib.Path(p).name:44s} styk {len(w_styku):3d} | miejsca {nm:2d}/21 "
              f"| rdzenia {nr}/9 | hotspot {nh}/3 | {d:5.1f} A")
    if not odl:
        return None
    return dict(n=len(odl), mediana_miejsca=statistics.median(mie),
                mediana_odl=statistics.median(odl),
                srednia_odl=statistics.mean(odl),
                dotyka=sum(1 for h in hoty if h),
                mediana_styku=statistics.median(styki),
                mediana_rdzenia=statistics.median(rdz))


KONTROLE = ["wyn_kontrola_pdl1", "wyn_kontrola_pdl1_gpu"]
# Punkt odniesienia z notatki 72, zmierzony PRZED biegiem na 12 strukturach
# Accepted obu kontroli PD-L1 (4 z TPU + 8 z GPU), ocenionych wzgledem NOWEGO
# hotspotu 31/32/33: mediana 27,9 A, 0/12 dotyka hotspotu, mediana 19 z 21
# reszt naturalnego miejsca w styku.
# SPROSTOWANIE 14.12 (notatka 72, sekcja "Sprostowanie punktu odniesienia"):
# zapisane w nocie "mediana 27,9 A" to SREDNIA (27,87); prawdziwa mediana
# to 27,95 -> 28,0. A "mediana 19 z 21 reszt" nie jest ani mediana (18,0),
# ani srednia (17,9) — to pomylka przy przepisywaniu. Ponizej wartosci
# PRZELICZONE z plikow, nie przepisane z notatki.
ODN = dict(n=12, mediana_odl=27.95, srednia_odl=27.87,
           dotyka=0, mediana_miejsca=18.0)
# Skutek dla warunku M2 (spadek kontaktow miejsca >= 2x): podstawa to 18,0,
# wiec prog dla g1 wynosi <= 9,0 reszt, nie <= 9,5.


def samotest():
    """Nauczka G24: miernik ma odtworzyc stara liczbe, zanim dotknie nowej."""
    baza = pathlib.Path.home() / "bialka-env/chagas"
    cel_at, cel_typ, kolej = wczytaj(baza / KONTROLE[0] / "bialka/cel.pdb", "A")
    sr_hot = np.array([p for r in HOT for p in cel_at[("A", r)]]).mean(axis=0)
    print(f"SAMOTEST na kontrolach PD-L1 | cel {len(kolej)} reszt "
          f"{kolej[0]}-{kolej[-1]}")
    sc = []
    for k in KONTROLE:
        sc += glob.glob(str(baza / k / "bialka/wyniki_*/Accepted/*.pdb"))
    print(f"struktur Accepted znalezionych: {len(sc)}")
    o = oceny(sc, cel_at, cel_typ, kolej, sr_hot)
    if o is None:
        sys.exit("brak struktur — samotest niemozliwy")
    print(f"\n  n={o['n']} | mediana odleglosci {o['mediana_odl']:.1f} A "
          f"| dotyka {o['dotyka']}/{o['n']} | miejsca {o['mediana_miejsca']:.1f}/21")
    print("\n=== czy odtwarzam punkt odniesienia z notatki 72? ===")
    ok = True
    for nazwa, moje, ich, tol in (
            ("n", o["n"], ODN["n"], 0.001),
            ("mediana odleglosci", o["mediana_odl"], ODN["mediana_odl"], 0.06),
            ("srednia odleglosci", o["srednia_odl"], ODN["srednia_odl"], 0.06),
            ("dotyka hotspotu", o["dotyka"], ODN["dotyka"], 0.001),
            ("mediana miejsca", o["mediana_miejsca"], ODN["mediana_miejsca"], 0.51)):
        z = abs(moje - ich) < tol
        ok &= z
        print(f"  {nazwa:20s} moje {moje!r:8} nota 72 {ich!r:8} "
              f"{'OK' if z else 'ROZNICA'}")
    print("\n  MIERNIK ZGODNY Z NOTATKA 72 — mozna nim oceniac bieg pdl1-kara" if ok
          else "\n  UWAGA: miernik NIE odtwarza punktu odniesienia — NIE uzywac")
    return ok


def main():
    if "--kontrola" in sys.argv:
        samotest()
        return
    if not (W / "cel.pdb").exists():
        sys.exit(f"brak {W/'cel.pdb'} — bieg jeszcze nie pobrany")
    cel_at, cel_typ, kolej = wczytaj(W / "cel.pdb", "A")
    hot_xyz = np.array([p for r in HOT for p in cel_at[("A", r)]])
    sr_hot = hot_xyz.mean(axis=0)
    print(f"cel: {len(kolej)} reszt {kolej[0]}-{kolej[-1]} | srodek hotspotu "
          f"({sr_hot[0]:.1f}, {sr_hot[1]:.1f}, {sr_hot[2]:.1f})")
    for r in HOT + MIEJSCE:
        assert ("A", r) in cel_at, f"reszty {r} nie ma w celu — zla numeracja"

    wynik = {}
    for g in (0, 1):
        for etykieta, wzor in (("Accepted", f"wyniki_g{g}/Accepted/*.pdb"),
                               ("Trajectory", f"wyniki_g{g}/Trajectory/*/*.pdb")):
            sc = glob.glob(str(W / wzor))
            print(f"\n=== g{g} / {etykieta} ({len(sc)} plikow) ===")
            if not sc:
                print("  (brak)")
                continue
            o = oceny(sc, cel_at, cel_typ, kolej, sr_hot)
            if o:
                wynik[(g, etykieta)] = o
                print(f"  --- n={o['n']} mediana: styk {o['mediana_styku']:.1f} | "
                      f"miejsca {o['mediana_miejsca']:.1f}/21 | rdzenia "
                      f"{o['mediana_rdzenia']:.1f}/9 | odleglosc {o['mediana_odl']:.1f} A "
                      f"| dotyka hotspotu {o['dotyka']}/{o['n']}")

    # ---- porownanie z notatnikiem, jesli podane ----
    ocz = {}
    for a in sys.argv[1:]:
        if a.startswith("--"):
            continue
        g, reszta = a.split(":")
        ocz[int(g[1])] = [float(x) for x in reszta.split(",")]
    if ocz:
        print("\n=== POROWNANIE Z NOTATNIKIEM (Accepted) ===")
        ok = True
        for g, (m, d, h, n) in ocz.items():
            o = wynik.get((g, "Accepted"))
            if o is None:
                print(f"  g{g}: brak moich wynikow — ROZNICA"); ok = False; continue
            for nazwa, moje, ich, tol in (
                    ("miejsca", o["mediana_miejsca"], m, 0.11),
                    ("odleglosc", o["mediana_odl"], d, 0.11),
                    ("dotyka", o["dotyka"], h, 0.001),
                    ("n", o["n"], n, 0.001)):
                z = abs(moje - ich) < tol
                ok &= z
                print(f"  g{g} {nazwa:10s} moje {moje!r:8} notatnik {ich!r:8} "
                      f"{'OK' if z else 'ROZNICA'}")
        print("\nWSZYSTKO ZGODNE" if ok else "\nUWAGA: SA ROZNICE")
    else:
        print("\n(bez --oczekiwane: tylko moje liczby, brak porownania)")


if __name__ == "__main__":
    main()
