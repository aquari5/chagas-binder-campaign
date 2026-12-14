# -*- coding: utf-8 -*-
"""Buduje notatnik GPU (T4 x2): CZY KARA STERUJE — test na PD-L1, notatka 72.

PO CO. Nota 71: droga C na Chagasie nic nie orzekla, bo przy dlugosci 65
(wymuszonej pamiecia T4) obie karty daly 0 ukonczonych trajektorii. Przy
dlugosci 100 cel+binder to 451 reszt = 11,45 GiB, a sciana T4 to ~10 GiB.
Chagasa na darmowym T4 dokonczyc sie nie da.

Pytanie drogi C nie jest jednak pytaniem o Chagasa: czy kara `zakazane_reszty`
potrafi PRZESTAWIC bindera na wybrane miejsce, czy tylko WYPCHNAC go
z ukaranego. To rozstrzyga sie tam, gdzie rurociag dziala i jest szybki.
PD-L1: 115 + 100 = 215 reszt = 2,60 GiB, trajektoria ~45 min na T4
(zmierzone, nota 57), wskaznik ukonczen 23/23 w obu kontrolach.
W sesji 11 h to ~14 prob na karte zamiast ~4.

UKLAD. Hotspot przestawiony na miejsce, ktorego binder NIE wybiera sam:
Glu31/Tyr32/Gly33, wybrane po danych (23 struktury kontroli). Naturalne
miejsce siadania (21 reszt, styk w >= 50 % struktur) jest 20,8 A od srodka
hotspotu - tyle samo co plat w Chagasie (19-21 A). To ten sam problem,
tylko szybki.

ZRODLO: kaggle_tyr209plat/tyr209plat.ipynb - notatnik, ktorego WSZYSTKIE
bramki przeszly na Kaggle'u 13-14.12 (latka kary zalozona, pliki
advanced_*.json rozne tylko kluczami kary, 218 filtrow domyslnych).
Zmieniamy w nim cel, hotspot, liste kary i dlugosc. Nic wiecej.
"""
import base64, json, pathlib, re

KAT = pathlib.Path.home() / "bialka-env/chagas"
ZR = KAT / "kaggle_tyr209plat/tyr209plat.ipynb"
WYJKAT = KAT / "kaggle_pdl1_kara"; WYJKAT.mkdir(exist_ok=True)
WYJ = WYJKAT / "pdl1kara.ipynb"
CEL_ZR = KAT / "wyn_kontrola_pdl1_gpu/bialka/cel.pdb"   # PDL1.pdb autorow BindCrafta
nb = json.load(open(ZR))
zmiany = []

# Naturalne miejsce siadania: styk (ciezki atom < 5 A) w >= 50 % z 23 struktur
# kontroli PD-L1 (12 GPU + 11 TPU). Numeracja PDL1.pdb (18-132).
MIEJSCE = [51, 52, 54, 56, 58, 61, 63, 66, 68, 69, 73,
           113, 115, 116, 117, 118, 119, 120, 121, 122, 123]
HOT = [31, 32, 33]
SEEDY = list(range(310001, 310017))        # 16 ziaren, wspolne dla obu kart

# ---------- 0. rozpakowanie owijek ze zrodla ----------
_roz = 0
for c in nb["cells"]:
    s = "".join(c["source"])
    m = re.search(r'_src = base64\.b64decode\("([^"]+)"\)', s)
    if m:
        c["source"] = base64.b64decode(m.group(1)).decode().splitlines(keepends=True)
        _roz += 1
if _roz != 2:
    raise SystemExit(f"STOP: rozpakowalem {_roz} owijek, oczekiwalem 2")
zmiany.append(f"rozpakowane {_roz} owijki ze zrodla")

# ---------- 1. naglowek ----------
nb["cells"][0]["source"] = '''# CZY KARA STERUJE, CZY TYLKO ODPYCHA — test na PD-L1 (notatka 72)

**Warunki zapisane przed obliczeniem.** Para rozni sie **wylacznie** kara.

Nota 71: droga C na Chagasie nic nie orzekla, bo przy dlugosci 65 obie karty
daly 0 ukonczonych trajektorii. Dlugosc 100 na tym celu to 11,45 GiB wobec
sciany ~10 GiB na darmowym T4. Pytanie przenosimy tam, gdzie rurociag dziala
i jest szybki.

| | karta g0 | karta g1 |
|---|---|---|
| cel | PD-L1, reszty 18-132 | to samo |
| hotspot | 31,32,33 | 31,32,33 |
| promien kontaktu | 20 A | 20 A |
| **kara za naturalne miejsce** | **brak** | **21 reszt, waga 2,0, prog 12 A** |
| dlugosc bindera | 100 | 100 |
| ziarna | wspolne, wymuszone | wspolne, wymuszone |

Hotspot Glu31/Tyr32/Gly33 wybrany po danych: na 23 strukturach kontroli
binder siada na 21 resztach wokol Tyr56, a hotspot 56 dotyka w 23/23.
Nowy hotspot lezy 20,8 A od srodka tamtego miejsca - tyle samo, co plat
ucieczki w Chagasie (19-21 A).

**WARUNKI**
* **M1 kara STERUJE** - g1: mediana odleglosci <= 10 A ORAZ >= 50 % dotyka
  31/32/33, a g0 zadne z dwojga
* **M2 kara TYLKO ODPYCHA** - g1: reszt naturalnego miejsca w styku spada
  >= 2x, ale mediana odleglosci NIE maleje -> koncowy wyrok na droge C
* **M3 kara NISZCZY JAKOSC** - Accepted na g1 = 0 przy >= 1 na g0
* **M4 sam hotspot WYSTARCZA** - g0: mediana <= 10 A ORAZ >= 50 % dotyka
  -> nie ma patologii do naprawiania, M1 i M2 traca odniesienie

Przy **< 5** ukonczonych trajektoriach na ktorejkolwiek karcie wynik jest
NIEDOMIERZONY i nie orzekam ani M1, ani M2.

Jesli g1 ma **0** ukonczonych przy >= 5 na g0, wynik brzmi "kara zabija
zwijanie", a **nie** "kara nie steruje".

Czego to nie da: nie powie, ze ktorykolwiek projekt wiaze. Nota 56 stoi.
'''.splitlines(keepends=True)
zmiany.append("0: naglowek z rejestracja")

# ---------- 2. KONFIGURACJA ----------
nb["cells"][1]["source"] = f'''# ===== KONFIGURACJA: CZY KARA STERUJE (notatka 72) =====
# Hotspot przestawiony na miejsce, ktorego binder NIE wybiera sam. Wybrane
# po danych: 23 struktury kontroli PD-L1, styk ciezki atom < 5 A.
HOTSPOTY_KARTY = {{0: "31,32,33", 1: "31,32,33"}}
ODLEGLOSC = 20.0              # domyslne autorow, TO SAMO na obu kartach

# NATURALNE MIEJSCE SIADANIA (nota 72): reszty w styku w >= 50 % z 23 struktur
# kontroli (12 GPU + 11 TPU). Rdzen w 23/23: 54, 56, 58, 68, 69, 115, 117,
# 121, 123. Numeracja PDL1.pdb (18-132).
PLAT_UCIECZKI = {MIEJSCE!r}

# JEDYNA roznica miedzy kartami: czy naturalne miejsce jest kosztowne.
# Waga i prog NIETKNIETE wobec noty 70 — porownanie z Chagasem ma byc 1:1.
KARA_KARTY = {{0: None, 1: {{"waga": 2.0, "prog_A": 12.0}}}}

# Ziarna WSPOLNE dla obu kart: para ma byc parowana trajektoria w trajektorie.
SEEDY = {SEEDY!r}
DLUGOSCI = [100, 100]         # 115 + 100 = 215 reszt -> 2,60 GiB na karte
MAX_TRAJ   = 16               # klamra; realnie decyduje zegar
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

# Do analizy. Numeracja PDL1.pdb.
HOTSPOTY = "31,32,33"
TWARZ_CIECIA = []             # PD-L1 NIE jest przyciety: nie ma sztucznej
                              # powierzchni, do ktorej binder mialby uciec.
                              # To jest wlasnie roznica wobec Chagasa.
SKALA_13G9 = {{"dG": -40.5, "dSASA": 1750.0, "SC": 0.56, "hbonds": 10}}

# ===== RACHUNEK PAMIECI PRZED INSTALACJA =====
_K = 12.92 / 479 ** 2         # zmierzone na T4: zadania 10,83 i 12,92 GiB -> OOM
_CEL = 115                    # PDL1.pdb, reszty 18-132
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
if len(SEEDY) < MAX_TRAJ:
    raise SystemExit(f"STOP: {{len(SEEDY)}} ziaren na {{MAX_TRAJ}} trajektorii")
if len(set(SEEDY)) != len(SEEDY):
    raise SystemExit("STOP: ziarna sie powtarzaja")
_hot = [int(x) for x in HOTSPOTY_KARTY[0].split(",")]
if set(_hot) & set(PLAT_UCIECZKI):
    raise SystemExit(f"STOP: hotspot {{sorted(set(_hot) & set(PLAT_UCIECZKI))}} lezy "
                     f"w karanym miejscu — kara odpychalaby od celu")
print(f"para kontrolowana: rozni sie TYLKO kara = {{KARA_KARTY}}")
print(f"karane miejsce: {{len(PLAT_UCIECZKI)}} reszt, rozlaczne z hotspotem {{_hot}}")
print(f"promien {{ODLEGLOSC}} A na obu | dlugosc {{DLUGOSCI[0]}} | ziaren {{len(SEEDY)}}")
'''.splitlines(keepends=True)
zmiany.append("1: konfiguracja PD-L1, hotspot 31/32/33, kara na 21 reszt")

# ---------- 3. CEL: PD-L1 zamiast cel_akt.pdb + BRAMKA GEOMETRYCZNA ----------
pdb = CEL_ZR.read_bytes()
_reszty = sorted({int(l[22:26]) for l in pdb.decode().splitlines()
                  if l.startswith("ATOM")})
if len(_reszty) != 115:
    raise SystemExit(f"STOP: cel ma {len(_reszty)} reszt, oczekuje 115")
for r in HOT + MIEJSCE:
    if r not in _reszty:
        raise SystemExit(f"STOP: reszty {r} nie ma w celu")
nb["cells"][2]["source"] = f'''# ===== CEL wbudowany: PDL1.pdb autorow BindCrafta =====
import base64, os, math
os.makedirs("/kaggle/working/bialka", exist_ok=True)
CEL_B64 = """{base64.b64encode(pdb).decode()}"""
open("/kaggle/working/bialka/cel.pdb","wb").write(base64.b64decode(CEL_B64))
_L = [l for l in open("/kaggle/working/bialka/cel.pdb") if l.startswith("ATOM")]
_R = {{int(l[22:26]) for l in _L}}
print(f"cel: {{len(_R)}} reszt, {{len(_L)}} atomow")
assert len(_R) == 115, f"oczekuje 115 reszt, jest {{len(_R)}}"

_brak = [x for x in {(HOT + MIEJSCE)!r} if x not in _R]
assert not _brak, f"BRAK RESZT: {{_brak}}"
print(f"hotspot {HOT!r} i karane miejsce ({len(MIEJSCE)} reszt) — wszystkie obecne")

# ===== BRAMKA GEOMETRYCZNA: kara NIE MOZE siegac bindera na hotspocie =====
# Liczona TU, na pliku, ktory poszedl do obliczen — nie na pomiarze z Maca.
_ca = {{}}
_ciez = {{}}
for l in _L:
    if l[76:78].strip() == "H":
        continue
    r = int(l[22:26]); p = (float(l[30:38]), float(l[38:46]), float(l[46:54]))
    _ciez.setdefault(r, []).append(p)
    if l[12:16].strip() == "CA":
        _ca[r] = p
_hc = [sum(p[i] for r in {HOT!r} for p in _ciez[r]) / sum(len(_ciez[r]) for r in {HOT!r})
       for i in range(3)]
_dmin = min(math.dist(_ca[n], _ca[h]) for n in {MIEJSCE!r} for h in {HOT!r})
_dsr = min(math.dist(_ca[n], _hc) for n in {MIEJSCE!r})
print(f"najblizsze CA karanego miejsca od CA hotspotu: {{_dmin:.1f}} A")
print(f"najblizsze CA karanego miejsca od srodka hotspotu: {{_dsr:.1f}} A")
# Binder osadzony na hotspocie ma CA ~8 A nad powierzchnia. Przy progu 12 A
# kara go nie dosiega, dopoki najblizsze CA karanego miejsca jest > 20 A.
_kara_na_hot = 2.0 * sum(max(0.0, 12.0 - (math.dist(_ca[n], _hc) - 8.0))
                         for n in {MIEJSCE!r}) / len({MIEJSCE!r})
print(f"kara x waga 2,0 gdy binder siedzi NA HOTSPOCIE: {{_kara_na_hot:.2f}}")
print(f"kara x waga 2,0 gdy siedzi NA KARANYM MIEJSCU:  {{2.0 * (12.0 - 8.0):.2f}}")
assert _dsr >= 16.0, f"STOP: karane miejsce {{_dsr:.1f}} A od hotspotu, za blisko"
assert _kara_na_hot <= 0.5, f"STOP: kara {{_kara_na_hot:.2f}} dosiega hotspotu"
print("bramka geometryczna: kara jest darmowa na hotspocie, kosztowna na miejscu")
'''.splitlines(keepends=True)
zmiany.append(f"2: cel PDL1.pdb ({len(pdb)} B, 115 reszt) + bramka geometryczna")

# ---------- 4. ANALIZA: nazwy i warunki pod ten bieg ----------
s11 = "".join(nb["cells"][11]["source"])
if "GDZIE SIADLY" not in s11:
    raise SystemExit("STOP: komorka 11 to nie analiza")
_pary = [
    ("# ===== GDZIE SIADLY: hotspot czy plat ucieczki? =====",
     "# ===== GDZIE SIADLY: nowy hotspot czy naturalne miejsce? ====="),
    ('kara {\'BRAK (odniesienie)\' if kara is None else kara}',
     'kara {\'BRAK (odniesienie)\' if kara is None else kara}'),
    ('| platu {len(wp):2d} | twarzy {len(wt):2d} | "',
     '| miejsca {len(wp):2d} | "'),
    ('f"srodek styku {d:5.1f} A od hotspotu")',
     'f"srodek styku {d:5.1f} A od hotspotu")'),
    ('f"platu {statistics.median(platy):.1f} | odleglosc {statistics.median(odl):.1f} A | "',
     'f"miejsca {statistics.median(platy):.1f} | odleglosc {statistics.median(odl):.1f} A | "'),
    ('print("P1: g1 mediana <= 10 A ORAZ >= 50 % dotyka hotspotu, a g0 nie")',
     'print("M1 STERUJE:  g1 mediana <= 10 A ORAZ >= 50 % dotyka 31/32/33, a g0 zadne")'),
    ('print("P2: g1 mediana reszt platu w styku spada >= 2x wobec g0")',
     'print("M2 ODPYCHA:  g1 reszt miejsca spada >= 2x, ale mediana odleglosci NIE maleje")'),
    ('print("P0: g1 mediana > 15 A przy spadku z P2 -> miejsce niesterowalne")',
     'print("M3 PSUJE:    Accepted na g1 = 0 przy >= 1 na g0")\n'
     'print("M4 HOTSPOT WYSTARCZA: g0 mediana <= 10 A ORAZ >= 50 % dotyka")'),
    ('print("Przy < 3 ukonczonych trajektoriach na g1 nie orzekam ani P1, ani P0.")',
     'print("Przy < 5 ukonczonych na ktorejkolwiek karcie nie orzekam ani M1, ani M2.")'),
]
for stare, nowe in _pary:
    if stare not in s11:
        raise SystemExit(f"STOP: w komorce 11 nie ma wzorca: {stare[:60]!r}")
    s11 = s11.replace(stare, nowe)
if "wt = sorted(w_styku & set(TWARZ_CIECIA))" not in s11:
    raise SystemExit("STOP: nie znalazlem liczenia twarzy ciecia")
nb["cells"][11]["source"] = s11.splitlines(keepends=True)
zmiany.append("11: analiza liczy nowy hotspot i naturalne miejsce, warunki M1-M4")

# ---------- 5. nazwa paczki ----------
_npak = 0
for c in nb["cells"]:
    s = "".join(c["source"])
    if "wyniki_tyr209plat.tar.gz" in s:
        c["source"] = s.replace("wyniki_tyr209plat.tar.gz",
                                "wyniki_pdl1kara.tar.gz").splitlines(keepends=True)
        _npak += 1
if _npak != 1:
    raise SystemExit(f"STOP: nazwe paczki znalazlem w {_npak} komorkach, oczekiwalem 1")
zmiany.append("nazwa paczki: wyniki_pdl1kara.tar.gz")

# ---------- 6. ODPORNOSC: blad analizy albo pakowania NIE przewraca biegu ----------
_ODP = ("GDZIE SIADLY:", "CO ZEBRAC: pakujemy WSZYSTKO")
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
    "id": "aquari5/pdl1-kara", "title": "pdl1 kara",
    "code_file": "pdl1kara.ipynb", "language": "python",
    "kernel_type": "notebook", "is_private": True,
    "enable_gpu": True, "enable_tpu": False, "enable_internet": True,
    "dataset_sources": [], "competition_sources": [], "kernel_sources": [],
}, indent=1))
print(f"\nzapisane: {WYJ}  ({WYJ.stat().st_size/1024:.0f} KiB, {len(nb['cells'])} komorek)")
for z in zmiany:
    print("  -", z)
