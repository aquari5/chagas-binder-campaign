#!/usr/bin/env python3
"""Buduje notatnik TPU: TYR209, PROMIEN KONTAKTU 10 A (notatka 68).

Punkt wyjscia: kaggle_tpu_zakaz/tpu_zakaz_twarzy.ipynb — ten sam notatnik,
ktory przepracowal 7 h na TPU bez awarii i ktory byl podstawa kontroli PD-L1.
Nie przepisuje go, tylko podmieniam konkretne komorki.

CO SIE ZMIENIA WOBEC BIEGU "ZAKAZ TWARZY" I DLACZEGO
1. TRZY ramiona rozniace sie WYLACZNIE hotspotem (tam: dwa rozniace sie kara).
   Kara za twarz ciecia jest teraz we WSZYSTKICH ramionach, bo cel jest
   przyciety i artefakt istnieje — kieszen nr 2 z detekcji LIGSITE to 8 na 11
   reszt twarzy ciecia, czyli zakaz byl trafnie wycelowany (notatka 58).
2. Dlugosc 100 zamiast 62. Powod: jedyna dzialajaca kontrola (PD-L1) szla przy
   100, miedzykwartyl Proteinbase to 82-129, a 55-65 bylo skutkiem bramki
   pamieci T4, nie wyborem. Na TPU bramka nie obowiazuje.
3. Ustawienia AUTOROW, jak w kontroli: multimer True, MPNN 2, sample_models
   True, filtry DOMYSLNE. Skoro na tych ustawieniach PD-L1 dzialal, to na nich
   sie mierzy cel, a nie na naszych trzech odstepstwach.
4. Pomiar predkosci na PRAWDZIWYCH parametrach (ten sam blad zrodla co w
   kontroli PD-L1: binder_len i hotspot byly na sztywno).
5. Komorka 12 ("gdzie siadly") ZOSTAJE — tu cel to znowu trans-sialidaza,
   wiec listy reszt maja sens. W kontroli PD-L1 byla wyrzucona.

CZEGO NIE RUSZAM: komorek 3-8 (diagnoza TPU, instalacja, wagi, latki) ani 13-14.
"""
import base64, json, pathlib, re

KAT = pathlib.Path.home() / "bialka-env/chagas"
BC = pathlib.Path.home() / "bialka-env/narzedzia/BindCraft_mac"
ZRODLO = KAT / "kaggle_tpu_zakaz/tpu_zakaz_twarzy.ipynb"
WYJKAT = KAT / "kaggle_tyr209p10"
WYJ = WYJKAT / "tyr209p10.ipynb"

nb = json.loads(ZRODLO.read_text())
assert len(nb["cells"]) == 15, len(nb["cells"])
zmiany = []

CEL_JSON = json.loads((KAT / "cele/cel_akt.json").read_text())
TWARZ = sorted(CEL_JSON["twarz_ciecia"])
assert len(TWARZ) == 65, len(TWARZ)

# ---------- 1. KONFIGURACJA ----------
nb["cells"][1]["source"] = f'''# ===== CZYSTE MIEJSCE TYR209 (notatka 61) =====
# PO CO. Kontrola PD-L1 (notatka 57) zdala: ten sam kod, te same filtry
# domyslne, 23 trajektorie, mediana i_pTM 0,79, 12 przyjetych projektow.
# Na naszym celu: 7 trajektorii, wszystkie <= 0,29, zero przyjetych.
# Rurociag jest wiec sprawny. Zostaje MIEJSCE na celu — i to mierzy ten bieg.
#
# CO POKAZALA DETEKCJA KIESZENI (LIGSITE, siatka 1 A, sonda 3 A, PSP >= 6/7):
#   kieszen 1:  85 A^3, 26 reszt, 0 twarzy ciecia, 6 z 6 reszt centrum akt.
#   kieszen 2:  33 A^3, 11 reszt, 8 TWARZY CIECIA -> artefakt, odrzucona
#   kieszen 3:  28 A^3, 13 reszt, 0 twarzy ciecia, 0 epitopu -> nietknieta
# Najwieksza kieszen tego celu ma 85 A^3. Typowa kieszen lekowalna: 200-1000.
# Powierzchnia trans-sialidazy jest gladka. To fakt o celu, nie o nas.
#
# CO BYLO SPLECIONE: kieszen 1 (hotspot 59,119,312) ma najlepsza mediane
# z celow Chagas — 0,21 wobec 0,17 na epitopie — ale KAZDY jej bieg szedl
# przy dlugosci 55-65, a jedyna dzialajaca kontrola przy 100. Miejsca
# od dlugosci nie rozdziela zaden dotychczasowy bieg.

# JEDNA dlugosc dla wszystkich ramion: na TPU kazda nowa dlugosc to osobna
# kompilacja XLA po ~11 min, a trzy ramiona maja sie roznic TYLKO hotspotem.
DLUGOSCI = [100, 100]

# ===== TRZY RAMIONA: (nazwa, kara, hotspot) =====
# Kara identyczna we wszystkich — rozni je WYLACZNIE hotspot.
KARA = {{"waga": 2.0, "prog_A": 14.0}}
RAMIONA = [
    # Czyste miejsce z notatki 58 (dopisek 2): 0,0% twarzy ciecia w 20 A,
    # trzy aromaty, najlepsze dopasowanie do profilu Tyr56 z PD-L1.
    # JEDNO ramie: caly budzet na jedno miejsce (rejestracja: notatka 61).
    ("tyr209p10", KARA, "209,219,163"),
]
# Dla komorki 12 (analiza "gdzie siadly") — suma hotspotow wszystkich ramion.
HOTSPOTY = "163,209,219"
SKALA_13G9 = {{"dG": -40.5, "dSASA": 1750.0, "SC": 0.56, "hbonds": 10}}
EPITOP = [115, 116, 117, 118, 119, 121, 122, 123, 124, 125, 127, 128,
          171, 199, 200, 201, 248, 311, 312]   # 13G9, dla komorki 12

# ===== USTAWIENIA AUTOROW, te same, na ktorych PD-L1 zadzialal =====
MULTIMER = True               # ich default_4stage_multimer.json
MAX_MPNN = 2                  # ich
PROBKUJ_MODELE = True         # ich sample_models
LUZNE_ROZWOJOWE = False       # filtry DOMYSLNE, nierozluznione
PROG_HYDROFOB = None
PROG_UNSAT = None
ZAKAZ = "C"                   # ich omit_AAs
ODLEGLOSC = 10.0            # 20,0 -> 10,0: JEDYNA zmiana (notatka 68)
PROJEKTOW = 100

GODZIN_MAX = 8.5              # sufit sesji TPU to 9 h
GODZIN_PRACY = 7.5
GODZIN_NA_RAMIE = GODZIN_PRACY / len(RAMIONA)
KARTY = [0]
PLIK_CELU = "cel.pdb"

# Reszty twarzy ciecia w numeracji PDB (notatka 37): {len(TWARZ)} reszt,
# 2332,6 A^2 sztucznej wklesłej powierzchni po przycieciu do 30-380.
TWARZ_CIECIA = {TWARZ}

_N = 351 + max(DLUGOSCI)
print(f"cel 351 + binder {{max(DLUGOSCI)}} = {{_N}} reszt")
print(f"na T4 byloby ~{{12.92/479**2*_N**2:.2f}} GiB (bramka 10,0) — dlatego TPU")
print(f"ramion: {{len(RAMIONA)}}, po kolei, po {{GODZIN_NA_RAMIE:.2f}} h")
for _n, _k, _h in RAMIONA:
    print(f"   {{_n:9s}} hotspot {{_h:15s}} kara waga {{_k['waga']}} prog {{_k['prog_A']}} A")
print(f"zakaz twarzy ciecia: {{len(TWARZ_CIECIA)}} reszt we WSZYSTKICH ramionach")
'''.splitlines(keepends=True)
zmiany.append("1: jedno ramie tyr209p10, promien 10 A, dlugosc 100, ustawienia autorow")

# ---------- 2. CEL wbudowany: cel_akt.pdb ----------
pdb = (KAT / "cele/cel_akt.pdb").read_bytes()
linie = [l for l in pdb.decode().splitlines() if l.startswith("ATOM") and l[21] == "A"]
reszt = len({l[22:26] for l in linie})
assert reszt == 351, reszt
nb["cells"][2]["source"] = f'''# ===== CEL wbudowany w notatnik: cel_akt.pdb =====
# 1MS4 lancuch A, reszty 30-380, {reszt} reszt, {len(pdb)} bajtow.
# Zakres wybrany tak, zeby zachowac SCIANY kieszeni katalitycznej:
# z 129 reszt w 16 A od jej srodka tylko 3 leza poza 30-380 (cel_akt.json).
# Wbudowany, a nie sciagany — notatnik ma byc samowystarczalny.
import base64, os, pathlib
pathlib.Path("/kaggle/working/bialka").mkdir(parents=True, exist_ok=True)
_B64 = "{base64.b64encode(pdb).decode()}"
open("/kaggle/working/bialka/cel.pdb", "wb").write(base64.b64decode(_B64))
_n = {{int(l[22:26]) for l in open("/kaggle/working/bialka/cel.pdb")
       if l.startswith("ATOM") and l[21] == "A"}}
assert len(_n) == {reszt}, f"cel ma {{len(_n)}} reszt, ma miec {reszt}"
assert min(_n) == 30 and max(_n) == 380, f"zakres {{min(_n)}}-{{max(_n)}}, ma byc 30-380"
# Hotspoty i reszty kary MUSZA istniec w celu, inaczej bieg mierzy co innego.
_hot = {{int(x) for _n2, _k2, _h2 in RAMIONA for x in _h2.split(",")}}
_brak = sorted(_hot - _n)
if _brak: raise SystemExit(f"STOP: hotspoty nieobecne w celu: {{_brak}}")
_brakt = sorted(set(TWARZ_CIECIA) - _n)
if _brakt: raise SystemExit(f"STOP: reszty kary nieobecne w celu: {{_brakt}}")
print(f"cel zapisany: {{os.path.getsize('/kaggle/working/bialka/cel.pdb')}} B, "
      f"{{len(_n)}} reszt {{min(_n)}}-{{max(_n)}}")
print(f"sprawdzone: wszystkie {{len(_hot)}} hotspotow i {{len(TWARZ_CIECIA)}} reszt kary sa w celu")
'''.splitlines(keepends=True)
zmiany.append(f"2: cel_akt.pdb ({len(pdb)} B, {reszt} reszt) + kontrola obecnosci hotspotow")

# ---------- 9. POMIAR na prawdziwych parametrach ----------
s9 = "".join(nb["cells"][9]["source"])
for a_, b_ in [('binder_len=65', 'binder_len={BLEN}'),
               ('hotspot="59,119,312"', 'hotspot="{HOT}"'),
               ('use_multimer=False', 'use_multimer={MULT}')]:
    assert a_ in s9, f"nie znalazlem w komorce 9: {a_}"
    s9 = s9.replace(a_, b_)
s9 = s9.replace('_p.Path("/kaggle/working/pomiar.py").write_text(r"""',
                '# Pomiar MUSI iec na parametrach biegu: inaczej zanizony czas daje\n'
                '# za duzy MAX_TRAJ i zegar ucina ramie w trakcie (sprawdz_budzet.py).\n'
                'BLEN, HOT, MULT = DLUGOSCI[0], RAMIONA[0][2], MULTIMER\n'
                '_p.Path("/kaggle/working/pomiar.py").write_text(f"""')
s9 = s9.replace('w = {"backend"', 'w = {{"backend"')
s9 = s9.replace('"ukladow": len(jax.devices())}', '"ukladow": len(jax.devices())}}')
s9 = s9.replace('print(f"  krok {i+1}: {cz[-1]:.1f} s", flush=True)',
                'print(f"  krok {{i+1}}: {{cz[-1]:.1f}} s", flush=True)')
nb["cells"][9]["source"] = s9.splitlines(keepends=True)
zmiany.append("9: pomiar na prawdziwych parametrach (dlugosc 100, hotspot ramienia A, multimer)")

# ---------- 10. USTAWIENIA: hotspot PER RAMIE + bramki odwrocone ----------
s = "".join(nb["cells"][10]["source"])
assert "for nazwa, kara in RAMIONA:" in s
s = s.replace("for nazwa, kara in RAMIONA:", "for nazwa, kara, hotspot in RAMIONA:")
# UWAGA: w szablonie "lengths" stoi w TEJ SAMEJ linii. Komentarz na koncu
# linii zakomentowalby ja (tak padl bieg 07.12). Podmieniamy CALY fragment.
_stare = '"target_hotspot_residues": HOTSPOTY, "lengths": DLUGOSCI,'
_nowe  = '"target_hotspot_residues": hotspot, "lengths": DLUGOSCI,  # hotspot: jedyna roznica'
assert s.count(_stare) == 1, f"szablon zmieniony, fragment wystepuje {s.count(_stare)}x"
s = s.replace(_stare, _nowe)
s = s.replace('    a["sample_models"] = False',
              '    a["sample_models"] = PROBKUJ_MODELE   # ich default True')
s = s.replace("    ZESTAWY.append((nazwa, kara, ps, pa))",
              "    ZESTAWY.append((nazwa, kara, ps, pa))")
s = s.replace('''    _opis = "brak" if kara is None else f"waga {kara['waga']} prog {kara['prog_A']} A"
    print(f"ramie {nazwa}: promien {ODLEGLOSC} A | omit {ZAKAZ} | kara {_opis}")''',
'''    _opis = "brak" if kara is None else f"waga {kara['waga']} prog {kara['prog_A']} A"
    print(f"ramie {nazwa}: hotspot {hotspot} | promien {ODLEGLOSC} A | kara {_opis}")''')
# Bramki: kara we WSZYSTKICH ramionach; ramiona identyczne poza hotspotem;
# filtry dokladnie domyslne.
s = s.replace('''_z = [json.load(open(pa)).get("zakazane_reszty") for _, _, _, pa in ZESTAWY]
if sum(1 for x in _z if x) != 1:
    raise SystemExit(f"STOP: zakazane_reszty w {sum(1 for x in _z if x)} plikach, ma byc w 1")
print("sprawdzone w plikach advanced_*.json: kara dokladnie w jednym ramieniu")''',
'''_z = [json.load(open(pa)).get("zakazane_reszty") for _, _, _, pa in ZESTAWY]
if sum(1 for x in _z if x) != len(ZESTAWY):
    raise SystemExit(f"STOP: kara ma byc w KAZDYM z {len(ZESTAWY)} ramion, "
                     f"a jest w {sum(1 for x in _z if x)}")
if any(sorted(x) != sorted(TWARZ_CIECIA) for x in _z):
    raise SystemExit("STOP: ramiona maja rozne listy zakazanych reszt")
print(f"sprawdzone: kara ({len(TWARZ_CIECIA)} reszt) identyczna we wszystkich "
      f"{len(ZESTAWY)} ramionach")
# Ramiona musza byc IDENTYCZNE poza hotspotem — inaczej skan nie mierzy miejsca.
_tresc = [open(pa, "rb").read() for _, _, _, pa in ZESTAWY]
if len(set(_tresc)) != 1:
    raise SystemExit("STOP: pliki advanced_*.json NIE sa identyczne — "
                     "ramiona roznia sie czyms poza hotspotem")
print("sprawdzone: advanced_*.json identyczne bajt w bajt we wszystkich ramionach")
_s = [json.load(open(ps)) for _, _, ps, _ in ZESTAWY]
# BRAMKA KLUCZY: 07.12 bieg padl na KeyError: 'lengths', bo komentarz zjadl
# te linijke, a zadna bramka nie patrzyla, czy plik ma w ogole wymagane pola.
# Wzorzec to zestaw kluczy z kontroli PD-L1, ktora PRZESZLA.
_WYMAGANE = {"design_path", "binder_name", "starting_pdb", "chains",
             "target_hotspot_residues", "lengths", "number_of_final_designs"}
for (_nz, _, _ps, _), _d1 in zip(ZESTAWY, _s):
    _brak = _WYMAGANE - set(_d1)
    if _brak:
        raise SystemExit(f"STOP: {_nz} nie ma wymaganych pol {sorted(_brak)} "
                         f"(wzorzec: kontrola PD-L1)")
    # Odtworz DOKLADNIE linie 94 bindcraft.py: jesli ona padnie, padnie bieg.
    _pr = list(range(min(_d1["lengths"]), max(_d1["lengths"]) + 1))
    if _pr != [DLUGOSCI[0]]:
        raise SystemExit(f"STOP: {_nz} da dlugosci {_pr}, "
                         f"a skan wymaga dokladnie [{DLUGOSCI[0]}]")
print(f"sprawdzone: kazde ramie ma wszystkie {len(_WYMAGANE)} wymagane pola "
      f"i da dlugosc dokladnie {DLUGOSCI[0]}")
# Ta bramka ma sens TYLKO przy wielu ramionach. Przy jednym nic sie nie
# rozni, _rozne == [] i stary warunek zabijal bieg (tak padl bieg 07.12 22:0x).
if len(_s) >= 2:
    _klucze = {k for d in _s for k in d}
    _rozne = sorted(k for k in _klucze
                    if len({json.dumps(d.get(k), sort_keys=True) for d in _s}) != 1)
    if _rozne != ["binder_name", "design_path", "target_hotspot_residues"]:
        raise SystemExit(f"STOP: ramiona roznia sie polami {_rozne}, "
                         f"a moga tylko hotspotem (plus nazwa i katalog)")
    print(f"sprawdzone: ustawienia roznia sie wylacznie hotspotem: "
          f"{[d['target_hotspot_residues'] for d in _s]}")
else:
    # Jedno ramie: nie ma czego porownywac, wiec sprawdzamy wartosc bezwzgledna.
    _oczek = RAMIONA[0][2]
    if _s[0]["target_hotspot_residues"] != _oczek:
        raise SystemExit(f"STOP: hotspot w pliku to "
                         f"{_s[0]['target_hotspot_residues']}, a ma byc {_oczek}")
    print(f"sprawdzone: jedno ramie, hotspot {_oczek} zgodny z konfiguracja")
# Filtry DOMYSLNE — ten sam warunek, ktory przeszla kontrola PD-L1.
_f = json.load(open(W + "/filters.json"))
_d = json.load(open(BC + "/settings_filters/default_filters.json"))
_roz = [k for k in _d if _f.get(k) != _d[k]]
if _roz:
    raise SystemExit(f"STOP: filtry rozniace sie od domyslnych: {_roz[:5]}")
print(f"sprawdzone: wszystkie {len(_d)} filtrow dokladnie domyslne")
for _k in ("1_i_pTM", "Average_i_pTM", "1_pLDDT"):
    if _k in _d: print(f"   {_k:16s} {_d[_k]}")''')
nb["cells"][10]["source"] = s.splitlines(keepends=True)
zmiany.append("10: hotspot per ramie + bramki (kara wszedzie, ramiona identyczne, filtry domyslne)")

# ---------- RAMIONA to trojki: przejrzyj KAZDA komorke ----------
# Pieć biegow padlo na tym kolejno w komorkach 10, 12 (trzy petle) i 13.
# Zamiast latac po jednej: jeden przebieg po wszystkich + asercja koncowa.
# BEZ wymagania dwukropka: komorka 13 miala WYRAZENIE LISTOWE
# [f"wyniki_{n}" for n, _ in RAMIONA if ...] — szosta awaria tej rodziny.
_PETLA = re.compile(r"for\s+([A-Za-z_][\w, ]*?)\s+in\s+RAMIONA\b")
_popr = []
for _i, _kom in enumerate(nb["cells"]):
    if _kom.get("cell_type") != "code":
        continue
    _txt = "".join(_kom["source"]); _orig = _txt
    for _m in list(_PETLA.finditer(_txt)):
        _zm = [x.strip() for x in _m.group(1).split(",") if x.strip()]
        if len(_zm) == 3:
            continue                       # juz poprawne
        if len(_zm) != 2:
            raise SystemExit(f"STOP: komorka {_i}: petla po RAMIONA z {len(_zm)} "
                             f"zmiennymi ({_zm}) — nie wiem, jak poprawic")
        _nowa = f"for {_zm[0]}, {_zm[1]}, _h{_i} in RAMIONA"
        _txt = _txt.replace(_m.group(0), _nowa)
    if _txt != _orig:
        nb["cells"][_i]["source"] = _txt.splitlines(keepends=True)
        _popr.append(_i)
# ASERCJA: nigdzie nie zostalo rozpakowanie na 2 zmienne
for _i, _kom in enumerate(nb["cells"]):
    if _kom.get("cell_type") != "code":
        continue
    for _m in _PETLA.finditer("".join(_kom["source"])):
        _n = len([x for x in _m.group(1).split(",") if x.strip()])
        if _n != 3:
            raise SystemExit(f"STOP: komorka {_i} nadal ma petle po RAMIONA "
                             f"z {_n} zmiennymi: {_m.group(0)}")
zmiany.append(f"RAMIONA: poprawione petle w komorkach {_popr}" if _popr
              else "RAMIONA: wszystkie petle juz trojkowe")


# ---------- 11. uruchomienie: rozpakowanie trojki ----------
s11 = "".join(nb["cells"][11]["source"])
assert "for nazwa, kara, ps, pa in ZESTAWY:" in s11
nb["cells"][11]["source"] = s11.splitlines(keepends=True)

# ---------- 0. naglowek ----------
# ---------- NAZWA PACZKI ----------
# Szablon pochodzi z projektu pMHC i paczka nazywala sie wyniki_pmhc.tar.gz.
# Znalazla to lokalna symulacja komorki 13, gdy nauczyla sie rozpakowywac owijke.
_t13 = "".join(nb["cells"][13]["source"])
# RAMIONA zyje w notatniku, nie tutaj — nazwe ramienia czytam z komorki 1
_m13 = re.search(r'\("([A-Za-z0-9_]+)",\s*(?:KARA|None)', "".join(nb["cells"][1]["source"]))
if not _m13:
    raise SystemExit("STOP: nie odczytalem nazwy ramienia z komorki 1")
_nazwa = f"wyniki_{_m13.group(1)}.tar.gz"
if "wyniki_pmhc.tar.gz" in _t13:
    nb["cells"][13]["source"] = _t13.replace("wyniki_pmhc.tar.gz", _nazwa).splitlines(keepends=True)
    zmiany.append(f"13: nazwa paczki -> {_nazwa}")

# ---------- ODPORNOSC KOMOREK ANALITYCZNYCH ----------
# Szesc biegow pod rzad skonczylo sie statusem ERROR, bo padala komorka 12
# albo 13 — PO policzeniu wszystkiego. Obliczenia robi komorka 11; komorki
# 12 (analiza) i 13 (pakowanie) sa dodatkiem i ich blad nie moze przewracac
# biegu. Zrodlo kazdej owijam w base64, zeby nie ruszac wciec ani cudzyslowow.
import base64 as _b64
for _nr in (12, 13):
    _zr = "".join(nb["cells"][_nr]["source"])
    if "ODPORNA" in _zr:
        continue
    _b = _b64.b64encode(_zr.encode()).decode()
    nb["cells"][_nr]["source"] = (
        f'# ODPORNA: blad tej komorki NIE przewraca biegu\n'
        f'import base64, traceback\n'
        f'_src = base64.b64decode("{_b}").decode()\n'
        f'try:\n'
        f'    exec(compile(_src, "komorka{_nr}", "exec"), globals())\n'
        f'except Exception:\n'
        f'    traceback.print_exc()\n'
        f'    print("UWAGA: komorka {_nr} padla. Obliczenia sa gotowe i zapisane; "\n'
        f'          "analize robimy lokalnie. Bieg NIE jest nieudany.")\n'
    ).splitlines(keepends=True)
    zmiany.append(f"{_nr}: owinieta w try/except (blad nie przewraca biegu)")

nb["cells"][0]["source"] = '# TYR209, PROMIEN KONTAKTU 10 A (notatka 68) — droga A\n\n**Session options:** Accelerator **TPU VM v5e-8**, Internet **On**.\n\n## Dlaczego\n\nNotatka 67: bindery NIE WIAZALY wskazanego miejsca. Srodek styku wypadal\nsrednio **18,9 A** od hotspotu (zakres 13,3-23,0) i **zaden z 8** projektow\nnie dotknal ani jednej reszty hotspotu. Kontrola PD-L1 przy IDENTYCZNYM\nustawieniu trafia swoja reszte 56 w **19 z 19** przypadkow, srednio 4,6 A.\n\nWszystkie 8 zbieglo sie na ten sam, inny plat: Lys200/Gln202/Arg249 (8/8),\ndalej Phe226, Tyr248, Arg311, Trp312. Plat jest silnie ZASADOWY\n(netto +14,8 pp), wiec interfejs wychodzi jonowy: Glu+Asp 23,8 % wobec\n10,1 % u PD-L1, hydrofobowosc 41,3 wobec 50,0, dG/dSASA -1,92 wobec -2,60.\nSkutek: **i_pAE 0,33 przy progu filtra 0,35** — margines 0,02, gdy PD-L1\nma 0,20. MPNN pogarsza i_pAE o wlos i wszystkie 160 probek wypada.\n\nOtoczenie samego Tyr209 jest dobre (netto -1,3 pp, 50,3 % hydrofobowych),\ntylko nigdy tam nie wiazalismy.\n\n## Mechanizm (potwierdzony w kodzie colabdesign/af/loss.py)\n\nPrzy podanym hotspocie strata i_con liczy sie WYLACZNIE wzgledem reszt\nhotspotu, z cutoffem = `inter_contact_distance` = **20 A** i num = 2.\n`get_con_loss(binary=False)` nasyca sie, gdy dwie reszty bindera sa\nprawdopodobnie w 20 A — co spelnia binder 19 A dalej. Hotspot jest przy\n20 A podpowiedzia kierunku, nie ograniczeniem miejsca.\n\n## TEN BIEG: jedna zmiana\n\n`inter_contact_distance`: **20,0 -> 10,0 A**. Wszystko inne jak w biegu 1,\nKARA ZA TWARZ CIECIA WLACZONA (65 reszt, waga 2,0, prog 14 A), zeby\nporownanie z biegiem 1 (n=8) bylo jednozmiennowe. Pytanie o kare rozstrzyga\nosobno bieg 3.\n\n## WARUNKI (notatka 68, zapisane przed obliczeniem)\n\n* **W1** mediana odleglosci srodka styku od hotspotu **<= 8 A** ORAZ **>= 50 %**\n  projektow dotyka reszty hotspotu -> cutoff byl przyczyna, miejsce sterowalne\n* **W2** mediana i_pAE **<= 0,25** -> chemia Tyr209 daje lepiej przewidywalny\n  interfejs\n* **W3** >= 1 projekt `Accepted` -> kandydat\n* **W0** mediana odleglosci nadal **> 12 A** -> cutoff nie byl przyczyna,\n  droga A zamknieta, zostaje droga B (celowac w Lys200/Gln202/Arg249)\n\n**RYZYKO zapisane z gory:** zacieśnienie cutoffu moze masowo odrzucac\ntrajektorie na wczesnych etapach. Jesli ukonczonych trajektorii bedzie\n**< 3**, wynik jest NIEDOMIERZONY i nie orzekam ani W1, ani W0.\n\nTyr209 nadal NIE jest centrum aktywnym — zaden wynik nie daje inhibitora.\n'.splitlines(keepends=True)
zmiany.append("0: naglowek z warunkami W0-W3 z notatki 68")

WYJKAT.mkdir(exist_ok=True)
WYJ.write_text(json.dumps(nb, ensure_ascii=False))
(WYJKAT / "kernel-metadata.json").write_text(json.dumps({
    # UWAGA: budownik NADPISUJE kernel-metadata.json przy kazdej przebudowie.
    # Recznie poprawiony id/title zginie — zmieniac TUTAJ, nie w pliku.
    # Bieg 09.12 poszedl pod stary slug wlasnie z tego powodu.
    "id": "aquari5/skan-hotspotow",   # slug mylacy: tresc to Tyr209 (notatka 61)
    "title": "skan hotspotow",
    "code_file": "tyr209p10.ipynb", "language": "python",
    "kernel_type": "notebook", "is_private": True,
    "enable_gpu": False, "enable_tpu": True, "enable_internet": True,
    "machine_shape": "TpuV5E8",
    "dataset_sources": [], "competition_sources": [], "kernel_sources": [],
}, indent=1))

print(f"zapisane: {WYJ}  ({WYJ.stat().st_size/1024:.0f} KiB, {len(nb['cells'])} komorek)")
for z in zmiany:
    print("  zmiana komorki", z)
