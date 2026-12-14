#!/usr/bin/env python3
"""Blizniak kontroli PD-L1 na GPU (T4 x2) — notatka 55.

PO CO, SKORO JEST JUZ WERSJA TPU. Bo kolejka TPU na Kaggle jest nieprzewidywalna
i mozna na niej siedziec godzinami albo dniami. Kwoty GPU (30 h) i TPU (20 h)
sa OSOBNE, wiec oba biegi nic nie koszutja i odpowiada ten, ktory wystartuje
pierwszy. Jesli wystartuja oba — tym lepiej, bedzie replika na innym sprzecie.

Punkt wyjscia: kaggle_promien/promien_20_vs_8.ipynb — notatnik T4 x2, ktory
przepracowal bieg na dwoch kartach rownolegle.

CO SIE ZMIENIA
1. Cel PDL1.pdb autorow (115 reszt) zamiast cel_akt (351).
2. Hotspot "56", lancuch A, liczba projektow — z ICH settings_target/PDL1.json.
3. OBIE KARTY IDENTYCZNE: to nie jest para porownawcza, a dwie NIEZALEZNE
   REPLIKI tej samej kontroli, z rozlacznymi ziarnami. Dwa razy wiecej
   trajektorii. Bramki w komorce 1 odwrocone: wczesniej wymagaly, zeby karty
   ROZNILY sie promieniem; teraz wymagaja, zeby nie roznily sie niczym.
4. Nastawy ICH, bez naszych trzech odstepstw: multimer True, MPNN 2,
   sample_models True. Filtry DOMYSLNE + kontrola, ze nietkniete.
5. Analizy "gdzie siadly" i "czy wiez ustawila interfejs" wyrzucone — ich
   listy reszt sa z trans-sialidazy.

CZEGO TEN BIEG NIE ROZSTRZYGNIE. Warunku C z notatki 55 ("na 50+
trajektoriach i_pTM ani razu > 0,35"). T4 jest wolniejsze i na multimerze
wejdzie okolo 10-12 trajektorii, nie 50. Rozstrzyga warunki A i B.
"""
import base64, json, pathlib

KAT = pathlib.Path.home() / "bialka-env/chagas"
BC = pathlib.Path.home() / "bialka-env/narzedzia/BindCraft"
ZRODLO = KAT / "kaggle_promien/promien_20_vs_8.ipynb"
WYJKAT = KAT / "kaggle_kontrola_pdl1_gpu"
WYJ = WYJKAT / "kontrola_pdl1_gpu.ipynb"

nb = json.loads(ZRODLO.read_text())
zmiany = []
ICH = json.loads((BC / "settings_target/PDL1.json").read_text())
assert ICH["target_hotspot_residues"] == "56" and ICH["chains"] == "A", ICH

# ---------- 0. naglowek ----------
nb["cells"][0]["source"] = '''# POZYTYWNA KONTROLA POTOKU: PD-L1 na ustawieniach autorow (T4 x2)

**Session options:** Accelerator **GPU T4 x2**, Internet **On**.

Blizniak notatnika TPU. Kwoty GPU i TPU sa osobne, wiec oba biegi sa darmowe
i liczy sie ten, ktory wystartuje pierwszy.

Mierzy JEDNA rzecz: czy nasz potok potrafi zaprojektowac binder celu, ktory
w Proteinbase ma 227 binderow na 392 testowanych. Obie karty to NIEZALEZNE
REPLIKI tej samej kontroli (rozlaczne ziarna), nie para porownawcza.

Warunki zapisane PRZED biegiem w notatce 55:
* **A** >=1 projekt zdaje domyslne filtry -> potok sprawny, cel byl trudny
* **B** 0 zdanych, ale i_pTM trajektorii >= 0,6 -> filtry za ostre
* **C** na 50+ trajektoriach i_pTM ani razu > 0,35 -> potok zepsuty
* **D** miedzy 0,35 a 0,6 -> nierozstrzygniete

Ten bieg rozstrzyga **A i B**. Warunek C wymaga 50+ trajektorii, czyli biegu
TPU — na T4 z multimerem wejdzie okolo 10-12.
'''.splitlines(keepends=True)
zmiany.append("0: naglowek")

# ---------- 1. KONFIGURACJA ----------
nb["cells"][1]["source"] = f'''# ===== POZYTYWNA KONTROLA POTOKU: PD-L1, USTAWIENIA AUTOROW (notatka 55) =====
# PO CO. Wszystkie nasze szkielety Chagas maja i_pTM trajektorii 0,15-0,29,
# a LCB1 — zmierzony binder RBD o sub-nM KD — w naszym potoku dostaje 0,85
# i 0,18 i NIE ZDAJE naszych filtrow. Nie wiemy, czy problemem jest cel,
# czy przyrzad. To mierzy przyrzad.

# ===== Z ICH settings_target/PDL1.json, bez jednej naszej zmiany =====
HOTSPOT   = "{ICH["target_hotspot_residues"]}"
LANCUCHY  = "{ICH["chains"]}"
PROJEKTOW = {ICH["number_of_final_designs"]}
# Ich zakres dlugosci to {ICH["lengths"]}. Bierzemy JEDNA liczbe z ich zakresu,
# blisko mediany zmierzonych binderow PD-L1 (98).
DLUGOSCI  = [100, 100]

KARTY = [0, 1]
# OBIE KARTY IDENTYCZNE — dwie niezalezne repliki, nie para porownawcza.
HOTSPOTY_KARTY  = {{0: HOTSPOT, 1: HOTSPOT}}
ODLEGLOSC_KARTY = {{0: 20.0, 1: 20.0}}      # ich inter_contact_distance
# Rozlaczne ziarna, zeby karty nie liczyly tego samego dwa razy.
SEEDY_KARTY = {{0: [101, 102, 103, 104, 105, 106],
               1: [201, 202, 203, 204, 205, 206]}}

ZAKAZ = "C"                 # ich omit_AAs
MAX_TRAJ = 6                # sufit na karte; zegar utnie wczesniej, jesli trzeba
GODZIN_MAX = 8.0

# ===== NASZE TRZY ODSTEPSTWA OD AUTOROW, TU WYLACZONE =====
MULTIMER = True             # ich default_4stage_multimer.json (my mielismy False)
MAX_MPNN = 2                # ich (my 1)
PROBKUJ_MODELE = True       # ich sample_models (my False)
LUZNE_ROZWOJOWE = False     # filtry DOMYSLNE (my luzowalismy dwa progi)
PROG_HYDROFOB = None
PROG_UNSAT = None

# ===== RACHUNEK PAMIECI PRZED INSTALACJA =====
_K = 12.92 / 479 ** 2       # zmierzone na T4: 446 reszt -> 10,83 GiB
_CEL = 115                  # PDL1.pdb autorow
_N = _CEL + max(DLUGOSCI)
_SZAC = _K * _N ** 2
print(f"cel {{_CEL}} reszt + binder do {{max(DLUGOSCI)}} = {{_N}} -> {{_SZAC:.2f}} GiB na karte")
if _SZAC > 10.0:
    raise SystemExit(f"STOP: {{_SZAC:.2f}} GiB > 10 GiB")

# ===== BRAMKI ODWROCONE WZGLEDEM BIEGU POROWNAWCZEGO =====
# W biegu "promien 20 vs 8" bramki WYMAGALY, zeby karty roznily sie promieniem.
# Tu jest odwrotnie: karty nie moga roznic sie NICZYM poza ziarnem.
if sorted(HOTSPOTY_KARTY) != sorted(KARTY) or sorted(ODLEGLOSC_KARTY) != sorted(KARTY):
    raise SystemExit("STOP: zestawy nie pasuja do kart")
if len(set(HOTSPOTY_KARTY.values())) != 1:
    raise SystemExit("STOP: karty maja rozne hotspoty — przestaja byc replikami")
if len(set(ODLEGLOSC_KARTY.values())) != 1:
    raise SystemExit("STOP: karty maja rozny promien — przestaja byc replikami")
if len(set(DLUGOSCI)) != 1:
    raise SystemExit("STOP: dlugosc musi byc jedna")
if sorted(SEEDY_KARTY) != sorted(KARTY):
    raise SystemExit("STOP: ziarna nie pasuja do kart")
if set(SEEDY_KARTY[0]) & set(SEEDY_KARTY[1]):
    raise SystemExit("STOP: ziarna kart sie pokrywaja — karty policza to samo")
print(f"dwie repliki, hotspot {{HOTSPOT}}, dlugosc {{DLUGOSCI[0]}}, "
      f"ziarna {{SEEDY_KARTY[0]}} i {{SEEDY_KARTY[1]}}")
print(f"ustawienia autorow: multimer {{MULTIMER}}, MPNN/traj {{MAX_MPNN}}, "
      f"sample_models {{PROBKUJ_MODELE}}, filtry domyslne")
'''.splitlines(keepends=True)
zmiany.append("1: konfiguracja PD-L1, obie karty jako repliki, bramki odwrocone")

# ---------- 2. CEL ----------
pdb = (BC / "example/PDL1.pdb").read_bytes()
reszt = len({l[22:26] for l in pdb.decode().splitlines()
             if l.startswith("ATOM") and l[21] == "A"})
assert reszt == 115, reszt
nb["cells"][2]["source"] = f'''# ===== CEL wbudowany: PDL1.pdb autorow BindCrafta =====
import base64, os, pathlib
pathlib.Path("/kaggle/working/bialka").mkdir(parents=True, exist_ok=True)
_B64 = "{base64.b64encode(pdb).decode()}"
open("/kaggle/working/bialka/cel.pdb", "wb").write(base64.b64decode(_B64))
_r = len({{l[22:26] for l in open("/kaggle/working/bialka/cel.pdb")
          if l.startswith("ATOM") and l[21] == "A"}})
assert _r == {reszt}, f"cel ma {{_r}} reszt, ma miec {reszt}"
print(f"cel zapisany: {{os.path.getsize('/kaggle/working/bialka/cel.pdb')}} B, {{_r}} reszt")
'''.splitlines(keepends=True)
zmiany.append(f"2: cel PDL1.pdb ({len(pdb)} B, {reszt} reszt)")

# ---------- 8. USTAWIENIA ----------
s = "".join(nb["cells"][8]["source"])
s = s.replace('"chains": "A",', '"chains": LANCUCHY,')
s = s.replace('a["sample_models"] = False                      # bez tego para nie jest para',
              'a["sample_models"] = PROBKUJ_MODELE              # ich default True')
s = s.replace('"binder_name": f"ts_chagas_g{g}"', '"binder_name": f"pdl1_g{g}"')
s += '''
# ===== KONTROLA: filtry MUSZA byc dokladnie domyslne =====
# To jest caly sens pozytywnej kontroli. Jesli rozluznimy progi, to nie
# zmierzymy potoku autorow, tylko nasz wlasny.
_d = json.load(open(BC + "/settings_filters/default_filters.json"))
_f = json.load(open(W + "/filters.json"))
_roz = [k for k in _d if _f.get(k) != _d[k]]
if _roz:
    raise SystemExit(f"STOP: filtry rozniace sie od domyslnych: {_roz[:5]}")
print(f"sprawdzone: wszystkie {len(_d)} filtrow dokladnie domyslne")
for _k in ("1_i_pTM", "Average_i_pTM", "1_pLDDT", "1_i_pAE"):
    if _k in _d:
        print(f"   {_k:16s} {_d[_k]}")
# I kontrola, ze obie karty maja IDENTYCZNE pliki advanced poza niczym.
_a = [json.load(open(pa)) for _, _, pa in ZESTAWY]
_dif = [k for k in _a[0] if _a[0][k] != _a[1][k]]
if _dif:
    raise SystemExit(f"STOP: karty roznia sie nastawami {_dif} — maja byc repliki")
print("sprawdzone w plikach advanced_g*.json: karty identyczne, rozne tylko ziarna")
'''
nb["cells"][8]["source"] = s.splitlines(keepends=True)
zmiany.append("8: lancuch/nazwa z konfiguracji, sample_models ich, kontrola filtrow i identycznosci kart")

# ---------- 9. ZIARNA NA KARTE ----------
s9 = "".join(nb["cells"][9]["source"])
st = 'env["WYMUS_SEEDY"] = ",".join(str(x) for x in SEEDY)'
assert st in s9, "nie znalazlem ustawiania WYMUS_SEEDY"
s9 = s9.replace(st, 'env["WYMUS_SEEDY"] = ",".join(str(x) for x in SEEDY_KARTY[g])')
nb["cells"][9]["source"] = s9.splitlines(keepends=True)
zmiany.append("9: ziarna osobno na kazda karte")

# ---------- 10, 11. analizy z innego celu — wyrzucone ----------
for i, co in ((10, "gdzie siadly"), (11, "czy wiez ustawila interfejs")):
    nb["cells"][i]["source"] = (
        f'# ===== "{co}": pominiete w kontroli =====\n'
        f'# Listy reszt tej analizy (EPITOP, KIESZEN, TWARZ_CIECIA) sa\n'
        f'# z trans-sialidazy i na PD-L1 nic nie znacza. Kontrola mierzy\n'
        f'# JEDNA rzecz: czy i_pTM dochodzi do progu.\n'
        f'print("analiza \\"{co}\\" pominieta — inny cel")\n'
    ).splitlines(keepends=True)
zmiany.append("10,11: analizy z listami reszt trans-sialidazy wyrzucone")

WYJKAT.mkdir(exist_ok=True)
WYJ.write_text(json.dumps(nb, ensure_ascii=False))
(WYJKAT / "kernel-metadata.json").write_text(json.dumps({
    "id": "aquari5/kontrola-pdl1-gpu", "title": "kontrola pdl1 gpu",
    "code_file": "kontrola_pdl1_gpu.ipynb", "language": "python",
    "kernel_type": "notebook", "is_private": True,
    "enable_gpu": True, "enable_tpu": False, "enable_internet": True,
    "dataset_sources": [], "competition_sources": [], "kernel_sources": [],
}, indent=1))
print(f"zapisane: {WYJ} ({WYJ.stat().st_size/1024:.0f} KiB, {len(nb['cells'])} komorek)")
for z in zmiany:
    print("  komorka", z)
