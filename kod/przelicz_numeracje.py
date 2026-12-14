#!/usr/bin/env python3
"""Przelicza KAZDA strukture projektowa na numeracje celu i liczy trafienia.

POWOD ISTNIENIA. BindCraft zapisuje lancuch A (cel) PRZENUMEROWANY na 1..N.
gdzie_siadly.py porownywal te liczby z epitopem w numeracji PDB (115-312),
czyli porownywal dwa rozne ukiady liczb. Dlatego kazdy bieg zglaszal
"epitop 0". Ten skrypt wyznacza przesuniecie SAM, przez dopasowanie typow
reszt, i odmawia wyniku, jesli dopasowanie nie jest pelne.

Uzycie: przelicz_numeracje.py [katalog_korzen]
"""
import sys, pathlib, collections, hashlib, json

PROG = 5.0
EPITOP = {115,116,117,118,119,121,122,123,124,125,127,128,171,199,200,201,248,311,312}
HOTSPOTY_3OPZ = {117, 118, 127}          # z kompleksu, bieg epitop/promien/kara
HOTSPOTY_STARE = {59, 119, 312}          # wczesniejsze biegi
KORZEN = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else
                      pathlib.Path.home() / "bialka-env/chagas")
CELE = sorted((KORZEN / "cele").glob("cel*.pdb"))


def reszty(p, lancuch=None):
    """resnum -> (typ, [wspolrzedne ciezkich atomow])"""
    d = {}
    for l in pathlib.Path(p).read_text(errors="ignore").splitlines():
        if not l.startswith(("ATOM", "HETATM")):
            continue
        if l[76:78].strip() == "H":
            continue
        if lancuch is not None and l[21] != lancuch:
            continue
        try:
            n = int(l[22:26]); xyz = (float(l[30:38]), float(l[38:46]), float(l[46:54]))
        except ValueError:
            continue
        d.setdefault(n, (l[17:20].strip(), []))[1].append(xyz)
    return d


CELE_R = {p.name: reszty(p) for p in CELE}


def dopasuj(traj_A):
    """Zwraca (nazwa_celu, mapa traj->cel) albo (None, None).

    Nie zalozylem stalego przesuniecia: niektore cele maja dziury w numeracji
    (cel_powloka18 ma 92 reszty rozsiane po 36-342), wiec mapa jest budowana
    po kolejnosci, a potem sprawdzana typ w typ.
    """
    kl = sorted(traj_A)
    typy = [traj_A[k][0] for k in kl]
    naj = (0.0, None, None)
    for nazwa, cel in CELE_R.items():
        ck = sorted(cel)
        if len(ck) != len(kl):
            continue
        zg = sum(1 for a, b in zip(typy, (cel[c][0] for c in ck)) if a == b)
        frakcja = zg / len(kl)
        if frakcja > naj[0]:
            naj = (frakcja, nazwa, dict(zip(kl, ck)))
    if naj[0] < 0.99:
        return None, None, naj[0]
    return naj[1], naj[2], naj[0]


def main():
    pliki = [f for f in KORZEN.rglob("*.pdb")
             if not f.name.startswith("._") and "Traject" in str(f)
             or (f.name.startswith("ts_chagas") and not f.name.startswith("._"))]
    # Te same archiwa sa rozpakowane po dwa razy (bialka/ i roz/). Odsiewam
    # po skrocie tresci, zeby nie liczyc jednej struktury dwukrotnie.
    widziane, unikalne = {}, []
    for f in sorted(pliki):
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        if h in widziane:
            continue
        widziane[h] = f
        unikalne.append(f)

    print(f"plikow znalezionych {len(pliki)}, unikalnych {len(unikalne)}\n")
    naglowek = (f"{'struktura':38} {'cel':16} {'off':>4} {'styk':>4} "
                f"{'EPIT':>4} {'HOT':>3}  reszty epitopu w styku")
    print(naglowek); print("-" * 118)

    traf = odrzut = 0
    hist = collections.Counter()
    wiersze = []
    for f in unikalne:
        A = reszty(f, "A"); B = reszty(f, "B")
        if not A or not B:
            print(f"{f.name[:38]:38} brak jednego z lancuchow"); odrzut += 1; continue
        nazwa, mapa, fr = dopasuj(A)
        if mapa is None:
            print(f"{f.name[:38]:38} CEL NIEROZPOZNANY (najlepsze {fr:.0%})")
            odrzut += 1; continue
        bxyz = [x for _, lst in B.values() for x in lst]
        p2 = PROG * PROG
        licz = collections.Counter()
        for n, (_, lst) in A.items():
            for x in lst:
                if any((x[0]-y[0])**2 + (x[1]-y[1])**2 + (x[2]-y[2])**2 < p2 for y in bxyz):
                    licz[mapa[n]] += 1
        styk = sorted(licz)
        e = [r for r in styk if r in EPITOP]
        h = [r for r in styk if r in HOTSPOTY_3OPZ | HOTSPOTY_STARE]
        off = mapa[min(mapa)] - min(mapa)
        wiersze.append((f, nazwa, styk, e, h))
        if e: traf += 1
        for r in e: hist[r] += 1
        print(f"{f.name[:38]:38} {nazwa:16} {off:+4d} {len(styk):4} "
              f"{len(e):4} {len(h):3}  {e}")

    n = len(wiersze)
    print(f"\n=== {n} struktur policzonych, {odrzut} odrzuconych ===")
    print(f"dotyka epitopu (>=1 reszta):   {traf} / {n}  ({100*traf/max(n,1):.0f} %)")
    moc = [w for w in wiersze if len(w[3]) >= 3]
    print(f"styk NA epitopie (>=3 reszty): {len(moc)} / {n}  ({100*len(moc)/max(n,1):.0f} %)")
    print(f"ma hotspot w styku:            {sum(1 for w in wiersze if w[4])} / {n}")
    print("\nnajczesciej trafiane reszty epitopu:")
    for r, v in hist.most_common():
        print(f"   {r:4}  {v:3} struktur")
    pathlib.Path(KORZEN / "przelicz_numeracje_wynik.json").write_text(json.dumps(
        [{"plik": str(w[0]), "cel": w[1], "styk": w[2], "epitop": w[3], "hotspoty": w[4]}
         for w in wiersze], indent=1))
    print(f"\nzapisane: {KORZEN / 'przelicz_numeracje_wynik.json'}")


if __name__ == "__main__":
    main()
