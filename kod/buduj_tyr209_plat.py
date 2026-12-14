# -*- coding: utf-8 -*-
"""Buduje notatnik GPU (T4 x2): KARA ZA PLAT UCIECZKI — notatka 70.

PO CO. Notatka 67: przy hotspocie Tyr209 i promieniu 20 A zaden z 8 projektow
biegu 1 ani z 10 biegu 3 nie dotknal reszty hotspotu; srodek styku wypadal
18,9-21,2 A dalej, zawsze na TYM SAMYM placie (Lys200/Gln202/Arg249 8/8).
Kontrola PD-L1 przy identycznym ustawieniu trafia swoja reszte 56 w 19/19.

DLACZEGO NIE ZACISKANIE PROMIENIA. Notatka 33 zmierzyla to juz przy 8 A:
binder skonczyl 24,6 A od hotspotu. Wiez na hotspot jest SKLADNIKIEM straty,
nie ograniczeniem — optymalizator ja wymienia. Notatka 33 sama wskazala
dzwignie: uczynic atrakcyjny plat KOSZTOWNYM. Mamy ten mechanizm (latka
`zakazane_reszty`, uzywana dotad na twarz ciecia). To jest droga C.
Droga A (promien 10 A) stoi w kolejce TPU i zostaje bez zmian.

DLACZEGO GPU. Kolejka TPU trzyma bieg 4 od 17 h, kwota GPU (30 h) jest
nietknieta, a pule sa OSOBNE. Na T4 miesci sie 416 reszt (9,74 GiB).

CO SIE ZMIENIA WOBEC BIEGU 3 (odniesienie)
1. Karta g1 ma kare na 14 reszt platu ucieczki; karta g0 nie ma zadnej kary,
   czyli jest DOKLADNA repliką biegu 3 na innym sprzecie. Para, ziarna te same.
2. Binder 65 zamiast 100 i karta zamiast TPU — to dotyczy OBU kart, wiec
   w porownaniu wewnatrz biegu sie znosi. Wobec biegu 3 to zastrzezenie.
3. Prog kary 12 A, nie 14. Zmierzone: CA kazdej reszty platu stoi >= 18 A
   od CA Tyr209, wiec przy 12 A binder osadzony na Tyr209 nie jest karany,
   a osadzony na placie jest (CA-CA ~8 A -> relu 4 na resztę).

ZRODLO: kaggle_promien/promien_20_vs_8.ipynb — notatnik T4 x2, ktory
przepracowal bieg na dwoch kartach rownolegle. Ma juz wbudowany cel_akt.pdb,
ustawienia pamieci JAX i rownolegle uruchomienie po jednym procesie na karte.
"""
import base64, json, pathlib, re

KAT = pathlib.Path.home() / "bialka-env/chagas"
ZR = KAT / "kaggle_promien/promien_20_vs_8.ipynb"
WYJKAT = KAT / "kaggle_tyr209plat"; WYJKAT.mkdir(exist_ok=True)
WYJ = WYJKAT / "tyr209plat.ipynb"
nb = json.load(open(ZR))
zmiany = []

TWARZ = sorted(json.loads((KAT / "cele/cel_akt.json").read_text())["twarz_ciecia"])

# ---------- 0. naglowek / rejestracja ----------
nb["cells"][0]["source"] = '''# TYR209 + KARA ZA PLAT UCIECZKI (notatka 70) — droga C

**Session options:** Accelerator **GPU T4 x2**, Internet **On**.

## Co zmierzone przed tym biegiem

Notatka 67: przy hotspocie Tyr209 i promieniu 20 A **zaden** z 8 projektow
biegu 1 i z 10 projektow biegu 3 nie dotknal reszty hotspotu. Srodek styku
wypadal **18,9-21,2 A** dalej i zawsze na tym samym placie: Lys200/Gln202/Arg249
(8/8), dalej Phe226, Tyr248, Arg311, Trp312, Tyr119, Ser122. Kontrola PD-L1
przy IDENTYCZNYM ustawieniu trafia swoja reszte 56 w **19 z 19**.

Plat jest zasadowy (netto +14,8 pp), wiec interfejs wychodzi jonowy
i **i_pAE ladzie na 0,23-0,33 przy progu filtra 0,35**. Stad 0 projektow
przyjetych w 280 probkach MPNN.

## Dlaczego nie zacisniecie promienia

Notatka 33 zmierzyla to przy **8 A**: binder skonczyl **24,6 A** od hotspotu.
Wiez na hotspot jest skladnikiem sumy strat, nie ograniczeniem — optymalizator
wymienia ja na nizsza strate calkowita. Notatka 33 sama wskazala dzwignie:
**uczynic atrakcyjny plat kosztownym**, zamiast czynic hotspot atrakcyjniejszym.
Droga A (promien 10 A) stoi w kolejce TPU i nie jest tym biegiem ruszana.

## Para kontrolowana

| | karta g0 | karta g1 |
|---|---|---|
| hotspot | 209,219,163 | 209,219,163 |
| promien kontaktu | 20 A | 20 A |
| **kara za plat** | **brak** | **14 reszt, waga 2,0, prog 12 A** |
| ziarna | te same | te same |

Karta g0 jest replika biegu 3 na innym sprzecie. Karty roznia sie **wylacznie**
kara, ziarna sa wymuszone i wspolne, wiec porownanie jest parowane.

## Kalibracja progu — zmierzona, nie zgadnieta

CA kazdej z 14 reszt platu stoi **>= 18 A** od CA Tyr209. Kara liczy sie
na CA jako `relu(prog - najblizszy_CA_bindera)`, usredniona po resztach platu:

* binder osadzony **na Tyr209** (CA ~8 A nad powierzchnia) jest od najblizszego
  CA platu co najmniej ~10 A -> kara ~0,3 po wadze. Praktycznie darmowy.
* binder osadzony **na placie** (CA-CA ~8 A przy wielu resztach) -> ~5,7
  po wadze, czyli rzad `i_con` (5-6). Kara ma rownowazyc, nie przygniatac.

## WARUNKI (zapisane PRZED obliczeniem)

* **P1** na g1 mediana odleglosci srodka styku od hotspotu **<= 10 A** ORAZ
  **>= 50 %** projektow dotyka reszty hotspotu, a na g0 nie -> kara ustawia
  miejsce, dzwignia dziala
* **P2** na g1 mediana liczby reszt platu w styku spada **>= 2-krotnie**
  wobec g0 -> binder zostal odepchniety od platu (nawet jesli nie poszedl
  na hotspot)
* **P3** >= 1 projekt `Accepted` na g1 -> kandydat
* **P0** mediana odleglosci na g1 **> 15 A** przy spadku z P2 -> binder
  ucieka z platu, ale NIE na hotspot: miejsce nie jest sterowalne zadna
  z trzech drog, i to jest koncowy wynik projektu

**RYZYKO zapisane z gory:** kara moze zabic zwijanie (tak bylo przy zacisku
10 A / n=3 / waga 2,0 — "Initial trajectory pLDDT too low" na wszystkich
trajektoriach). Jesli g1 ma **0** ukonczonych trajektorii przy >= 2 na g0,
wynik brzmi "kara zabija zwijanie", a nie "kara nie ustawia miejsca".
Jesli ukonczonych trajektorii na g1 jest **< 3**, nie orzekam ani P1, ani P0.

Tyr209 nadal **nie** jest centrum aktywnym — zaden wynik nie daje inhibitora.
'''.splitlines(keepends=True)
zmiany.append("0: naglowek + rejestracja warunkow P0-P3")

# ---------- 1. konfiguracja ----------
KONF = f'''# ===== KONFIGURACJA: KARA ZA PLAT UCIECZKI (notatka 70) =====
# Hotspot ten sam na OBU kartach — ten, przy ktorym bindery w ogole dotykaja
# celu (notatka 62: 21,5 reszty w styku wobec 3,5-6,0 na starych miejscach).
HOTSPOTY_KARTY = {{0: "209,219,163", 1: "209,219,163"}}
ODLEGLOSC = 20.0              # domyslne autorow, TO SAMO na obu kartach

# PLAT UCIECZKI (notatka 67): reszty, na ktore zbieglo sie 8/8 projektow
# biegu 1 i 10/10 biegu 3. Numeracja cel_akt.pdb (30-380), jak TWARZ_CIECIA.
PLAT_UCIECZKI = [119, 122, 200, 201, 202, 225, 226, 227,
                 247, 248, 249, 281, 311, 312]

# JEDYNA roznica miedzy kartami: czy plat jest kosztowny.
# g0 = brak kary = DOKLADNE warunki biegu 3 (notatka 69), czyli odniesienie.
KARA_KARTY = {{0: None, 1: {{"waga": 2.0, "prog_A": 12.0}}}}

# Ziarna WSPOLNE dla obu kart: para ma byc parowana trajektoria w trajektorie.
SEEDY = [655780, 931809, 675465, 410233, 288107]
DLUGOSCI = [65, 65]           # 351 + 65 = 416 reszt -> 9,74 GiB na karte
MAX_TRAJ   = 5                # klamra; realnie decyduje czas
GODZIN_MAX = 11.0             # sufit sesji GPU to 12 h
KARTY      = [0, 1]
PROJEKTOW  = 100

# ===== USTAWIENIA AUTOROW, te same, na ktorych PD-L1 zadzialal =====
MULTIMER = True               # ich default_4stage_multimer.json
MAX_MPNN = 2                  # ich
PROBKUJ_MODELE = True         # ich sample_models
LUZNE_ROZWOJOWE = False       # filtry DOMYSLNE, nierozluznione
PROG_HYDROFOB = None
PROG_UNSAT = None
ZAKAZ = "C"                   # ich omit_AAs

# Do analizy (komorka 10). Numeracja cel_akt.pdb.
HOTSPOTY = "163,209,219"
TWARZ_CIECIA = {TWARZ}
SKALA_13G9 = {{"dG": -40.5, "dSASA": 1750.0, "SC": 0.56, "hbonds": 10}}

# ===== RACHUNEK PAMIECI PRZED INSTALACJA =====
_K = 12.92 / 479 ** 2         # zmierzone na T4: 446 reszt -> 10,83 GiB; 479 -> 12,92
_CEL = 351                    # cel_akt.pdb, reszty 30-380
_N = _CEL + max(DLUGOSCI)
_SZAC = _K * _N ** 2
print(f"cel {{_CEL}} reszt + binder do {{max(DLUGOSCI)}} = {{_N}} -> {{_SZAC:.2f}} GiB na karte")
if _SZAC > 10.0:
    raise SystemExit(f"STOP: {{_SZAC:.2f}} GiB > 10 GiB. Obniz gorna DLUGOSCI.")

# ===== BRAMKI: para rozni sie WYLACZNIE kara =====
if sorted(HOTSPOTY_KARTY) != sorted(KARTY) or sorted(KARA_KARTY) != sorted(KARTY):
    raise SystemExit("STOP: zestawy nie pasuja do kart")
if len(set(HOTSPOTY_KARTY.values())) != 1:
    raise SystemExit("STOP: karty maja ROZNE hotspoty — para przestaje byc kontrolowana")
if len([k for k in KARA_KARTY.values() if k is None]) != 1:
    raise SystemExit("STOP: dokladnie JEDNA karta ma byc bez kary (odniesienie)")
if len([k for k in KARA_KARTY.values() if k is not None]) != 1:
    raise SystemExit("STOP: dokladnie JEDNA karta ma miec kare")
if len(set(DLUGOSCI)) != 1:
    raise SystemExit("STOP: dlugosc musi byc jedna, inaczej porownanie nie jest parowane")
if not SEEDY:
    raise SystemExit("STOP: brak wymuszonego nasienia — test traci cala sile")
if set(PLAT_UCIECZKI) & set(TWARZ_CIECIA):
    raise SystemExit(f"STOP: plat i twarz ciecia maja wspolne reszty "
                     f"{{sorted(set(PLAT_UCIECZKI) & set(TWARZ_CIECIA))}} — "
                     f"kara mieszalaby dwa pytania")
_hot = [int(x) for x in HOTSPOTY_KARTY[0].split(",")]
if set(_hot) & set(PLAT_UCIECZKI):
    raise SystemExit("STOP: hotspot lezy w zakazanym placie — kara odpychalaby od celu")
print(f"para kontrolowana: rozni sie TYLKO kara = {{KARA_KARTY}}")
print(f"plat {{len(PLAT_UCIECZKI)}} reszt, rozlaczny z twarz ciecia ({{len(TWARZ_CIECIA)}})")
print(f"hotspot {{HOTSPOTY_KARTY[0]}} poza platem | promien {{ODLEGLOSC}} A na obu")
print(f"ziarna wspolne: {{SEEDY}}")
'''
for c in nb["cells"]:
    if "KONFIGURACJA: PROMIEN WIEZI" in "".join(c["source"]):
        c["source"] = KONF.splitlines(keepends=True); break
else:
    raise SystemExit("STOP: nie znalazlem komorki konfiguracji")
zmiany.append("1: konfiguracja pary g0/g1, bramki rozlacznosci platu i twarzy")

# ---------- 2. latka kary: PRZEPISANA Z NOTATNIKA TPU, nie napisana od nowa ----------
# Ta latka przepracowala biegi 1-3. Przepisuje ja bajt w bajt, zamiast pisac
# druga wersje tego samego — G19: dwie kopie rozjechalyby sie po cichu.
_zr2 = json.load(open(KAT / "kaggle_tyr209p10/tyr209p10.ipynb"))
_kara = [c for c in _zr2["cells"] if "def add_zakazane_loss" in "".join(c["source"])]
if len(_kara) != 1:
    raise SystemExit(f"STOP: w notatniku TPU znalazlem {len(_kara)} komorek z latka kary")
_kom_kara = json.loads(json.dumps(_kara[0]))        # gleboka kopia
# Wstawiamy TUZ PRZED komorka ustawien, zeby latka istniala, nim powstana pliki.
_i_ust = [i for i, c in enumerate(nb["cells"])
          if "USTAWIENIA (po jednym zestawie na karte)" in "".join(c["source"])]
if len(_i_ust) != 1:
    raise SystemExit("STOP: nie znalazlem jednej komorki ustawien")
nb["cells"].insert(_i_ust[0], _kom_kara)
zmiany.append(f"wstawiona latka kary z notatnika TPU jako komorka {_i_ust[0]}")

# ---------- 3. ustawienia: kara per karta + bramki ----------
for c in nb["cells"]:
    s = "".join(c["source"])
    if "USTAWIENIA (po jednym zestawie na karte)" not in s:
        continue
    stare = ('    a["inter_contact_distance"] = ODLEGLOSC_KARTY[g] # JEDYNA roznica\n'
             '    a["omit_AAs"] = ZAKAZ                           # to samo na obu')
    if stare not in s:
        raise SystemExit("STOP: nie znalazlem linii z inter_contact_distance w ustawieniach")
    nowe = ('    a["inter_contact_distance"] = ODLEGLOSC         # to samo na obu\n'
            '    a["omit_AAs"] = ZAKAZ                           # to samo na obu\n'
            '    if KARA_KARTY[g] is not None:                   # JEDYNA roznica\n'
            '        a["zakazane_reszty"] = PLAT_UCIECZKI\n'
            '        a["waga_zakazu"] = KARA_KARTY[g]["waga"]\n'
            '        a["prog_zakazu_A"] = KARA_KARTY[g]["prog_A"]')
    s = s.replace(stare, nowe, 1)
    stare2 = '    a["sample_models"] = False                      # bez tego para nie jest para'
    if stare2 not in s:
        raise SystemExit("STOP: nie znalazlem linii sample_models")
    s = s.replace(stare2, '    a["sample_models"] = PROBKUJ_MODELE             # ich default True', 1)
    # Wydruk na koncu komorki mowil o promieniu; teraz rozni je kara.
    s = s.replace(
        'print(f"karta g{g}: hotspoty {HOTSPOTY_KARTY[g]} | inter_contact_distance {ODLEGLOSC_KARTY[g]} A | omit_AAs {ZAKAZ}")',
        'print(f"karta g{g}: hotspoty {HOTSPOTY_KARTY[g]} | promien {ODLEGLOSC} A | kara {KARA_KARTY[g]}")')
    # BRAMKI NA PLIKACH, nie na zmiennych (bieg z 22 XI: wydruk mowil co innego
    # niz pliki). Para ma sie roznic WYLACZNIE kluczami kary.
    s += '''
# ===== BRAMKI NA PLIKACH =====
_adv = {g: json.load(open(pa)) for g, _, pa in ZESTAWY}
_KL_KARY = {"zakazane_reszty", "waga_zakazu", "prog_zakazu_A"}
_bez = [g for g in KARTY if KARA_KARTY[g] is None]
_zkara = [g for g in KARTY if KARA_KARTY[g] is not None]
for g in _bez:
    _ma = _KL_KARY & set(_adv[g])
    if _ma:
        raise SystemExit(f"STOP: karta g{g} ma byc BEZ kary, a ma klucze {sorted(_ma)}")
for g in _zkara:
    _brak = _KL_KARY - set(_adv[g])
    if _brak:
        raise SystemExit(f"STOP: karta g{g} ma miec kare, brakuje {sorted(_brak)}")
    if sorted(_adv[g]["zakazane_reszty"]) != sorted(PLAT_UCIECZKI):
        raise SystemExit(f"STOP: karta g{g} ma inna liste zakazanych niz PLAT_UCIECZKI")
    if _adv[g]["prog_zakazu_A"] != KARA_KARTY[g]["prog_A"]:
        raise SystemExit(f"STOP: karta g{g} ma inny prog niz podany")
print(f"sprawdzone na plikach: bez kary {_bez}, z kara {_zkara} "
      f"({len(PLAT_UCIECZKI)} reszt, prog {KARA_KARTY[_zkara[0]]['prog_A']} A)")
# Poza kluczami kary pliki MUSZA byc identyczne — inaczej para mierzy dwie rzeczy.
_por = [{k: v for k, v in _adv[g].items() if k not in _KL_KARY} for g in KARTY]
_rozne = sorted(k for k in {k for d in _por for k in d}
                if len({json.dumps(d.get(k), sort_keys=True) for d in _por}) != 1)
if _rozne:
    raise SystemExit(f"STOP: karty roznia sie poza kara polami {_rozne}")
print("sprawdzone: advanced_*.json identyczne poza kluczami kary")
# Ustawienia celu: roznic sie moga tylko nazwa i katalog.
_set = [json.load(open(ps)) for _, ps, _ in ZESTAWY]
_WYMAGANE = {"design_path", "binder_name", "starting_pdb", "chains",
             "target_hotspot_residues", "lengths", "number_of_final_designs"}
for g, d1 in zip(KARTY, _set):
    _brak = _WYMAGANE - set(d1)
    if _brak:
        raise SystemExit(f"STOP: g{g} nie ma wymaganych pol {sorted(_brak)}")
    # Odtworz DOKLADNIE linie 94 bindcraft.py: jesli ona padnie, padnie bieg.
    if list(range(min(d1["lengths"]), max(d1["lengths"]) + 1)) != [DLUGOSCI[0]]:
        raise SystemExit(f"STOP: g{g} da inna dlugosc niz [{DLUGOSCI[0]}]")
    if d1["target_hotspot_residues"] != HOTSPOTY_KARTY[g]:
        raise SystemExit(f"STOP: g{g} ma hotspot {d1['target_hotspot_residues']}")
_rs = sorted(k for k in {k for d in _set for k in d}
             if len({json.dumps(d.get(k), sort_keys=True) for d in _set}) != 1)
if _rs != ["binder_name", "design_path"]:
    raise SystemExit(f"STOP: settings_*.json roznia sie polami {_rs}")
print(f"sprawdzone: settings_*.json roznia sie tylko nazwa i katalogiem, "
      f"dlugosc {DLUGOSCI[0]}, hotspot {HOTSPOTY_KARTY[0]}")
# Filtry DOMYSLNE — ten sam warunek, ktory przeszla kontrola PD-L1.
_f = json.load(open(W + "/filters.json"))
_d = json.load(open(BC + "/settings_filters/default_filters.json"))
_roz = [k for k in _d if _f.get(k) != _d[k]]
if _roz:
    raise SystemExit(f"STOP: filtry rozniace sie od domyslnych: {_roz[:5]}")
print(f"sprawdzone: wszystkie {len(_d)} filtrow dokladnie domyslne")
'''
    c["source"] = s.splitlines(keepends=True)
    break
else:
    raise SystemExit("STOP: nie podmieniono komorki ustawien")
zmiany.append("ustawienia: kara per karta, sample_models autorow, bramki na plikach")

# ---------- 4. analiza: JEDNA komorka zamiast dwoch z biegu promieniowego ----------
# Tamte dwie mierzyly epitop i kieszen; tu mierzymy plat i hotspot. Numeracja
# wyprowadzona z cel.pdb i SPRAWDZONA typami reszt (notatka 65: poprzednie
# skrypty porownywaly numeracje BindCraftu 1..351 z lista w numeracji 30-380).
ANALIZA = '''# ===== GDZIE SIADLY: hotspot czy plat ucieczki? =====
import pathlib, math, glob, statistics
W = "/kaggle/working/bialka"
HOT = [int(x) for x in HOTSPOTY_KARTY[0].split(",")]
AA3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E",
       "GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F",
       "PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}

# --- cel w numeracji oryginalnej ---
cel_at, cel_typ, kolej = {}, {}, []
for l in open(f"{W}/cel.pdb"):
    if l.startswith("ATOM") and l[21] == "A" and l[76:78].strip() != "H":
        r = int(l[22:26])
        if r not in cel_at:
            cel_at[r] = []; kolej.append(r); cel_typ[r] = AA3.get(l[17:20].strip(), "X")
        cel_at[r].append((float(l[30:38]), float(l[38:46]), float(l[46:54])))
hotat = [p for r in HOT if r in cel_at for p in cel_at[r]]
srHOT = tuple(sum(p[i] for p in hotat)/len(hotat) for i in range(3))
print(f"cel: {len(kolej)} reszt, numeracja {kolej[0]}-{kolej[-1]}")
print(f"hotspot {HOT} -> srodek {tuple(round(x,1) for x in srHOT)}")

def mapuj(pdb):
    """Zwraca (mapa renumeracja->oryginal, zgodnosc typow). NIE zaklada offsetu."""
    at, typ, kol = {}, {}, []
    for l in open(pdb):
        if not l.startswith("ATOM") or l[76:78].strip() == "H": continue
        r, lan = int(l[22:26]), l[21]
        k = (lan, r)
        if k not in at:
            at[k] = []; typ[k] = AA3.get(l[17:20].strip(), "X")
            if lan == "A": kol.append(r)
        at[k].append((float(l[30:38]), float(l[38:46]), float(l[46:54])))
    if len(kol) != len(kolej): return None, None, None, 0.0
    mapa = dict(zip(kol, kolej))
    zgodne = sum(1 for rn in kol if typ[("A", rn)] == cel_typ[mapa[rn]])
    return at, typ, mapa, zgodne / len(kol)

for g in KARTY:
    kara = KARA_KARTY[g]
    print(f"\\n=== karta g{g}: kara {'BRAK (odniesienie)' if kara is None else kara} ===")
    odl, styki, hoty, platy = [], [], [], []
    pliki = sorted(p for p in glob.glob(f"{W}/wyniki_g{g}/Trajectory/*/*.pdb")
                   if not pathlib.Path(p).name.startswith("."))
    for p in pliki:
        at, typ, mapa, zg = mapuj(p)
        if mapa is None:
            print(f"  {pathlib.Path(p).name[:40]:42s} POMINIETY: inna liczba reszt celu")
            continue
        if zg < 0.99:
            print(f"  {pathlib.Path(p).name[:40]:42s} POMINIETY: zgodnosc typow {zg:.2%}")
            continue
        bxyz = [x for (lan, _), v in at.items() if lan != "A" for x in v]
        if not bxyz: continue
        w_styku = set()
        for (lan, rn), v in at.items():
            if lan != "A": continue
            if any(sum((c[i]-b[i])**2 for i in range(3)) < 25.0 for c in v for b in bxyz):
                w_styku.add(mapa[rn])
        sb = tuple(sum(b[i] for b in bxyz)/len(bxyz) for i in range(3))
        # Srodek STYKU, nie srodek bindera: tak liczy notatka 67.
        sty = [cel_at[r] for r in w_styku if r in cel_at]
        if sty:
            pk = [p2 for v in sty for p2 in v]
            ss = tuple(sum(q[i] for q in pk)/len(pk) for i in range(3))
            d = math.dist(ss, srHOT)
        else:
            d = float("nan")
        wh = sorted(w_styku & set(HOT)); wp = sorted(w_styku & set(PLAT_UCIECZKI))
        wt = sorted(w_styku & set(TWARZ_CIECIA))
        odl.append(d); styki.append(len(w_styku)); hoty.append(len(wh)); platy.append(len(wp))
        print(f"  {pathlib.Path(p).name[:40]:42s} styk {len(w_styku):3d} | "
              f"hotspot {wh if wh else '—'} | platu {len(wp):2d} | twarzy {len(wt):2d} | "
              f"srodek styku {d:5.1f} A od hotspotu")
    if not odl:
        print("  brak struktur"); continue
    print(f"  --- n={len(odl)} | mediana: styk {statistics.median(styki):.1f} | "
          f"platu {statistics.median(platy):.1f} | odleglosc {statistics.median(odl):.1f} A | "
          f"dotyka hotspotu {sum(1 for h in hoty if h)}/{len(hoty)}")
print("\\n=== WARUNKI Z KOMORKI 0 ===")
print("P1: g1 mediana <= 10 A ORAZ >= 50 % dotyka hotspotu, a g0 nie")
print("P2: g1 mediana reszt platu w styku spada >= 2x wobec g0")
print("P0: g1 mediana > 15 A przy spadku z P2 -> miejsce niesterowalne")
print("Przy < 3 ukonczonych trajektoriach na g1 nie orzekam ani P1, ani P0.")
'''

# Zastepuje OBIE komorki analityczne biegu promieniowego jedna.
_ia = [i for i, c in enumerate(nb["cells"])
       if "GDZIE SIE WIAZALY" in "".join(c["source"])
       or "CZY WIEZ USTAWILA INTERFEJS" in "".join(c["source"])]
if len(_ia) != 2:
    raise SystemExit(f"STOP: spodziewalem sie 2 komorek analizy, jest {len(_ia)}")
nb["cells"][_ia[0]]["source"] = ANALIZA.splitlines(keepends=True)
del nb["cells"][_ia[1]]
zmiany.append(f"analiza: dwie komorki ({_ia}) zastapione jedna, z mapa numeracji")

# ---------- 5. nazwa paczki ----------
# Bieg 3 padl na komorce pakujacej, a paczka nazywala sie "wyniki_pmhc" —
# nazwa z zupelnie innego projektu, przepisywana od wielu biegow.
_npak = 0
for c in nb["cells"]:
    s = "".join(c["source"])
    if "wyniki_pmhc.tar.gz" in s:
        c["source"] = s.replace("wyniki_pmhc.tar.gz", "wyniki_tyr209plat.tar.gz").splitlines(keepends=True)
        _npak += 1
if _npak != 1:
    raise SystemExit(f"STOP: nazwe paczki znalazlem w {_npak} komorkach, oczekiwalem 1")
zmiany.append("paczka: wyniki_pmhc.tar.gz -> wyniki_tyr209plat.tar.gz")

# ---------- 6. ODPORNOSC: blad analizy albo pakowania NIE przewraca biegu ----------
# Szesc biegow z rzedu skonczylo sie statusem ERROR, za kazdym razem w komorce
# analitycznej, JUZ PO policzeniu calej nauki. Obliczenia robi komorka
# uruchomienia; analiza i pakowanie to dodatek i nie maja prawa przewracac biegu.
# Zrodlo kodujemy base64, zeby nie ruszac wciec ani cudzyslowow.
_ODP = ("GDZIE SIADLY: hotspot czy plat", "CO ZEBRAC: pakujemy WSZYSTKO")
_owin = 0
for c in nb["cells"]:
    s = "".join(c["source"])
    if not any(m in s for m in _ODP):
        continue
    _b = base64.b64encode(s.encode()).decode()
    c["source"] = (
        '# ODPORNA: blad tej komorki NIE przewraca biegu\n'
        'import base64, traceback\n'
        f'_src = base64.b64decode("{_b}").decode()\n'
        'try:\n'
        '    exec(compile(_src, "komorka_odporna", "exec"), globals())\n'
        'except Exception:\n'
        '    traceback.print_exc()\n'
        '    print("UWAGA: komorka padla, ale WYNIKI SA — patrz Output")\n'
    ).splitlines(keepends=True)
    _owin += 1
if _owin != 2:
    raise SystemExit(f"STOP: owinalem {_owin} komorek, oczekiwalem 2")
zmiany.append("analiza i pakowanie owiniete w przechwytywanie wyjatku")

# ---------- 7. kazda komorka musi sie kompilowac ----------
import py_compile, tempfile
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code":
        continue
    s = "".join(c["source"])
    f = pathlib.Path(tempfile.mkstemp(suffix=".py")[1]); f.write_text(s)
    try:
        py_compile.compile(str(f), cfile=tempfile.mktemp(), doraise=True)
    except Exception as e:
        raise SystemExit(f"STOP: komorka {i} sie nie kompiluje: {e}")
    # Wnetrze owijki tez — inaczej test jest pozorny (G19).
    m = re.search(r'_src = base64\.b64decode\("([^"]+)"\)', s)
    if m:
        w = pathlib.Path(tempfile.mkstemp(suffix=".py")[1])
        w.write_text(base64.b64decode(m.group(1)).decode())
        py_compile.compile(str(w), cfile=tempfile.mktemp(), doraise=True)
        print(f"  komorka {i}: wnetrze owijki kompiluje sie")
print(f"sprawdzone: wszystkie {len(nb['cells'])} komorek sie kompiluja")

# ---------- 8. zapis ----------
json.dump(nb, open(WYJ, "w"), indent=1)
(WYJKAT / "kernel-metadata.json").write_text(json.dumps({
    # UWAGA: budownik NADPISUJE kernel-metadata.json przy kazdej przebudowie.
    # Recznie poprawiony id/title zginie — zmieniac TUTAJ, nie w pliku.
    "id": "aquari5/tyr209-plat", "title": "tyr209 plat",
    "code_file": "tyr209plat.ipynb", "language": "python",
    "kernel_type": "notebook", "is_private": True,
    "enable_gpu": True, "enable_tpu": False, "enable_internet": True,
    "dataset_sources": [], "competition_sources": [], "kernel_sources": [],
}, indent=1))
print(f"\nzapisane: {WYJ}  ({WYJ.stat().st_size/1024:.0f} KiB, {len(nb['cells'])} komorek)")
for z in zmiany:
    print("  -", z)
