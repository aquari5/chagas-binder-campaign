#!/usr/bin/env python3
"""PRZESTARZALY — UZYWAJ przelicz_numeracje.py

BLAD 21 XI 2026: ten skrypt czytal numery reszt z lancucha A pliku
trajektorii, a BindCraft przenumerowuje cel na 1..N. Epitop w cel.json
jest w numeracji PDB (115-312). Skrypt porownywal wiec dwa rozne uklady
liczb i dlatego KAZDY bieg zglaszal "epitop 0". Po poprawnym przeliczeniu
58 z 87 trajektorii dotyka epitopu.

Zostawiony tylko do odtworzenia starych liczb. Nowe analizy: przelicz_numeracje.py

Gdzie siadl binder: na epitopie, na sztucznej twarzy ciecia, czy gdzie indziej?

To jest glowna liczba obu biegow trans-sialidazy. Dziala i na biegu kontrolnym
(cel przyciety, wiec twarz ciecia ISTNIEJE) i na biegu na pelnym enzymie
(twarz ciecia pusta, wiec zostaje epitop kontra gdzie indziej).

Uzycie:
    gdzie_siadly.py KATALOG_Z_PDB cel.json [--lancuch-celu A]
"""
import sys, json, pathlib, collections

PROG = 5.0          # A - kontakt ciezkich atomow
MIN_KONTAKTOW = 3   # mniej niz tyle to otarcie, nie miejsce wiazania


def wczytaj(p):
    """Zwraca listy: wspolrzedne, lancuch, numer reszty. Pomija wodory."""
    xyz, lan, nr = [], [], []
    for l in pathlib.Path(p).read_text(errors="ignore").splitlines():
        if l.startswith(("ATOM", "HETATM")) and l[76:78].strip() != "H":
            try:
                xyz.append((float(l[30:38]), float(l[38:46]), float(l[46:54])))
            except ValueError:
                continue
            lan.append(l[21])
            nr.append(int(l[22:26]))
    return xyz, lan, nr


def kontakty(p, lancuch_celu):
    """Ile ciezkich atomow binder-cel blizej niz PROG, po resztach celu."""
    xyz, lan, nr = wczytaj(p)
    cel = [(x, n) for x, l, n in zip(xyz, lan, nr) if l == lancuch_celu]
    bin_ = [x for x, l in zip(xyz, lan) if l != lancuch_celu]
    if not cel or not bin_:
        return None
    p2 = PROG * PROG
    licz = collections.Counter()
    for bx, by, bz in bin_:
        for (cx, cy, cz), n in cel:
            d2 = (bx - cx) ** 2 + (by - cy) ** 2 + (bz - cz) ** 2
            if d2 < p2:
                licz[n] += 1
    return licz


def klasa(licz, epitop, twarz):
    """Przypisuje projekt do miejsca o NAJWIEKSZEJ liczbie kontaktow.

    Wazne: nie "czy dotyka epitopu" (prawie kazdy czegos dotyka), tylko
    GDZIE LEZY WIEKSZOSC styku. Inaczej projekt siedzacy na twarzy ciecia
    i otarty o brzeg epitopu policzylby sie jako sukces.
    """
    if licz is None:
        return "BRAK LANCUCHA", {}
    e = sum(v for k, v in licz.items() if k in epitop)
    t = sum(v for k, v in licz.items() if k in twarz)
    i = sum(licz.values()) - e - t
    rozklad = {"epitop": e, "twarz": t, "inne": i}
    if sum(rozklad.values()) < MIN_KONTAKTOW:
        return "BEZ STYKU", rozklad
    # REMIS: przy rownej liczbie kontaktow max() zwracal pierwszy klucz slownika,
    # czyli "epitop" — i struktura z 2 kontaktami epitopu i 2 gdzie indziej
    # wychodzila jako EPITOP. To nie wynik, to kolejnosc kluczy. 18 XI 2026.
    posort = sorted(rozklad.items(), key=lambda kv: -kv[1])
    if len(posort) > 1 and posort[0][1] == posort[1][1]:
        return "NIEROZSTRZYGNIETE", rozklad
    naj = posort[0][0]
    return {"epitop": "EPITOP", "twarz": "TWARZ CIECIA", "inne": "gdzie indziej"}[naj], rozklad


def main():
    if "--wiem-ze-zepsuty" not in sys.argv:
        raise SystemExit(
            "STOP: ten skrypt myli numeracje trajektorii z numeracja PDB.\n"
            "Uzyj przelicz_numeracje.py. Jesli naprawde chcesz odtworzyc\n"
            "stare, bledne liczby: dodaj --wiem-ze-zepsuty")
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    kat = pathlib.Path(sys.argv[1])
    c = json.loads(pathlib.Path(sys.argv[2]).read_text())
    lancuch = sys.argv[sys.argv.index("--lancuch-celu") + 1] if "--lancuch-celu" in sys.argv else "A"

    # Epitop jest w plikach celu pod dwiema nazwami: "epitop" (cel_kaggle)
    # albo "epitop_13G9" (cel_akt). Przyjmujemy kazda, bo inaczej skrypt
    # wywraca sie na nowym celu z KeyError.
    ep = c.get("epitop", c.get("epitop_13G9"))
    if ep is None:
        raise SystemExit("STOP: brak klucza epitop / epitop_13G9 w pliku celu")
    epitop = set(int(x) for x in ep)
    # Twarz ciecia jest w plikach celu pod trzema nazwami (lista albo slownik
    # reszta -> A^2). Przyjmujemy kazda; brak = pelny enzym, czyli twarzy nie ma.
    tw = c.get("twarz_ciecia", c.get("TWARZ_CIECIA", c.get("reszty_twarzy_blisko", [])))
    twarz = set(int(x) for x in (tw.keys() if isinstance(tw, dict) else tw))
    print(f"epitop: {len(epitop)} reszt | twarz ciecia: {len(twarz)} reszt"
          f"{' (pelny enzym - twarzy NIE MA)' if not twarz else ''}")

    # AppleDouble: na exFAT macOS tworzy pliki ._* ktore lapia sie na glob *.pdb
    # i wywalaja parser. Wyzwanie 4, dwa razy.
    pliki = sorted(f for f in kat.rglob("*.pdb") if not f.name.startswith("._"))
    if not pliki:
        print(f"brak plikow pdb w {kat}")
        sys.exit(1)

    tally = collections.Counter()
    wiersze = []
    for f in pliki:
        k, r = klasa(kontakty(f, lancuch), epitop, twarz)
        tally[k] += 1
        wiersze.append((f.name, k, r))

    for nazwa, k, r in wiersze:
        print(f"{nazwa[:58]:58s} {k:14s} e={r.get('epitop',0):5d} "
              f"t={r.get('twarz',0):5d} i={r.get('inne',0):5d}")

    n = len(wiersze)
    print(f"\n=== {n} projektow ===")
    for k, v in tally.most_common():
        print(f"  {k:14s} {v:4d}  ({100*v/n:.0f} %)")
    if twarz:
        print(f"\nTo jest ta liczba: {tally['TWARZ CIECIA']} z {n} projektow wybralo "
              f"powierzchnie, ktorej w pelnym enzymie NIE MA.")


if __name__ == "__main__":
    main()
