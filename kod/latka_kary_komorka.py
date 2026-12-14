# ===== LATKA: KARA ZA KONTAKT ZE SZCZELINA =====
# BindCraft zna tylko "siadaj tutaj" (hotspoty) i nie ma pojecia
# "tego nie dotykaj". Zmierzone: wiez na hotspoty NIE kontroluje miejsca
# ani przy 20 A (spelniana palcem, notatka 30), ani przy 8 A (binder
# skonczyl 24,6 A od hotspotow, notatka 33). Wiec zamiast nagradzac
# epitop, czynimy szczeline KOSZTOWNA.
#
# KALIBRACJA, nie domysl: na naszych strukturach, ktore w szczeline
# wpadly, dystanse CA wychodza 8-10 A. Przy progu 12 A i wadze 0,5
# (domyslne z poprzedniego projektu) kara wynosi 0,00-1,42, a i_con
# wnosi 5-6 — czyli bylaby 4-10x za slaba. Prog 14 A i waga 1,0 daja
# ~4,8, czyli rzad i_con.
import pathlib, re, py_compile, tempfile
p_cu = pathlib.Path("/kaggle/working/BindCraft/functions/colabdesign_utils.py")
t_cu = p_cu.read_text()
if "def add_zakazane_loss" in t_cu:
    print("latka kary juz byla")
else:
    FUNKCJA = '\ndef add_zakazane_loss(self, zakazane_reszty, weight=0.5, prog_A=12.0):\n    \'\'\'Odpycha bindera od wskazanych reszt celu.\n\n    BindCraft zna tylko hotspoty, czyli "siadaj tutaj". Nie ma pojęcia\n    "tego nie dotykaj", a my mamy reszty zakazane: rozbieżne u myszy albo\n    zajęte przez transferynę. Bez tego członu bindery lgnęły do Tyr211\n    w KAŻDEJ trajektorii na Macu, a my odsiewaliśmy je po fakcie.\n\n    Liczone na CA, bo łańcuchów bocznych w trakcie halucynacji jeszcze nie ma\n    (sekwencja dopiero powstaje). relu zeruje karę powyżej progu, żeby nie\n    odpychać bindera w nieskończoność i nie konkurować z hotspotami.\n\n    PRÓG SKALIBROWANY, nie zgadnięty. Na prawdziwym interfejsie LCB1-RBD\n    (26 reszt w kontakcie ciężkimi atomami <= 4.5 A) rozkład CA-CA wyszedł:\n    mediana 8.1, 90 percentyl 11.3, maks 12.8 A. Czyli:\n\n        prog  8 A -> wylapuje 50% prawdziwych kontaktow   (pierwotna wartosc, MARTWA)\n        prog 10 A -> 73%\n        prog 12 A -> 96%, falszywie 19% niekontaktow\n\n    Pierwsza wersja miala 8 A i byla bezuzyteczna: Tyr211 w naszej trajektorii\n    jest w kontakcie, a jego CA stoi 10.1 A od bindera, wiec kara wychodzila 0.\n\n    NAPIECIE, ktorego nie da sie usunac progiem: Lys344 (nasza kotwica pH)\n    lezy 10.0 A od Tyr211, a caly rdzen 10.0-14.4 A. Przy progu 12 A kara\n    za 211 ciagnie wiec rowniez od 344. Dlatego waga jest mala (0.5), a nie\n    1.0 - kara ma przechylac wybor strony epitopu, nie wygrywac z hotspotami.\n    Czy to sie udaje, rozstrzyga pomiar po trajektorii, nie ten komentarz.\n\n    Zwraca listę reszt, które faktycznie znalazł w celu — do sprawdzenia,\n    że numeracja się zgadza, zamiast wierzyć w to na słowo.\n    \'\'\'\n    numery = np.asarray(self._pdb["idx"]["residue"])[:self._target_len]\n    zakazane = np.asarray(sorted(zakazane_reszty))\n    poz = np.where(np.isin(numery, zakazane))[0]\n    if len(poz) == 0:\n        return []\n\n    poz_j = jnp.asarray(poz)\n    dlugosc_bindera = self._binder_len\n\n    def loss_fn(inputs, outputs):\n        ca = outputs["structure_module"]["final_atom_positions"][:, residue_constants.atom_order["CA"]]\n        cel = ca[poz_j]\n        binder = ca[-dlugosc_bindera:]\n        d = jnp.linalg.norm(cel[:, None, :] - binder[None, :, :], axis=-1)\n        najblizszy = d.min(axis=1)\n        return {"zakaz": jax.nn.relu(prog_A - najblizszy).mean()}\n\n    self._callbacks["model"]["loss"].append(loss_fn)\n    self.opt["weights"]["zakaz"] = weight\n    return numery[poz].tolist()\n'
    WOLANIE = '\n    # LATKA (nasza): kara za kontakt z zakazanymi resztami celu.\n    if advanced_settings.get("zakazane_reszty"):\n        _zn = add_zakazane_loss(af_model, advanced_settings["zakazane_reszty"],\n                                weight=advanced_settings.get("waga_zakazu", 1.0),\n                                prog_A=advanced_settings.get("prog_zakazu_A", 14.0))\n        _ocz = sorted(advanced_settings["zakazane_reszty"])\n        if sorted(_zn) != _ocz:\n            raise ValueError(f"Kara: w celu znaleziono {sorted(_zn)}, podano {_ocz}. "\n                             f"Numeracja sie nie zgadza — przerywam.")\n        print(f"kara za kontakt z {_zn}, waga {advanced_settings.get(\'waga_zakazu\', 1.0)}, "\n              f"prog {advanced_settings.get(\'prog_zakazu_A\', 14.0)} A", flush=True)\n'
    kotwica = "    # add the helicity loss\n    add_helix_loss(af_model, helicity_value)"
    if kotwica not in t_cu:
        raise SystemExit("STOP: nie znalazlem kotwicy przy add_helix_loss — "
                         "BindCraft zmienil kod, kara NIE zostalaby dodana")
    t_cu = t_cu.replace(kotwica, WOLANIE + "\n" + kotwica, 1)
    t_cu = t_cu.rstrip() + "\n" + FUNKCJA
    p_cu.write_text(t_cu)
    py_compile.compile(str(p_cu), cfile=tempfile.mktemp(), doraise=True)
    print("latka kary ZALOZONA, colabdesign_utils.py kompiluje sie")
    assert "def add_zakazane_loss" in p_cu.read_text()
    assert "zakazane_reszty" in p_cu.read_text()
    print("sprawdzone: funkcja i wolanie sa w pliku")
