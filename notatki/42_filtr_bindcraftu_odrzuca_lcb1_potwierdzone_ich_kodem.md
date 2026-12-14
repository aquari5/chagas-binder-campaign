> # !!! WNIOSEK TEJ NOTATKI ZOSTAL WYCOFANY 25 XI 2026 !!!
>
> Liczby ponizej sa poprawne i powtarzalne. **Wyciagniety z nich wniosek
> byl zly.** Pomiar RMSD (notatka 44) pokazal, ze niski i_pTM nie znaczy
> "filtr nie widzi styku" - znaczy, ze **AF2 postawil binder w zupelnie
> innym miejscu** (LCB1 w trybie ptm: 41,7 A od krystalu). i_pTM uczciwie
> sledzi poprawnosc pozy: 0,846 -> 0,83 A, 0,102 -> 41,7 A.
>
> Czyli **filtr BindCraftu dziala prawidlowo** - odrzuca zle przewidziane
> kompleksy, a nie prawdziwe bindery. Zgloszenie na GitHuba odpada.
> Czytaj **notatke 44**, zanim uzyjesz czegokolwiek stad.

# Potwierdzone ICH kodem: filtr BindCraftu odrzuca LCB1

Data: **25 XI 2026**. Skrypt: `~/bialka-env/chagas/kontrola_bindcraft_lcb1.py`,
wynik: `~/bialka-env/chagas/kontrola_bindcraft/wynik.json`,
log: `kontrola_bindcraft.log`.

Nie odtwarzalem ich logiki. Wywolalem **ich funkcje**
`functions.colabdesign_utils.predict_binder_complex` z **ich** plikami
`settings_advanced/default_4stage_multimer.json` i
`settings_filters/default_filters.json`, i **ich** scaffoldingiem
(`generate_directories`, `generate_filter_pass_csv`,
`perform_advanced_settings_check`, `clean_pdb`).

Wejscie: LCB1 (55 reszt, `DKEWILQKIYEIMRLLDELGHAEASMRVSDLIYEFMKKGDERLLEEAERLLEEVE`),
cel = RBD z 7JZU (193 reszty). LCB1: Cao i in., *Science* 2020, binder
de novo o **zmierzonym powinowactwie**, struktura krystaliczna.

## Co ustala sam kod

`use_multimer_design` w **kazdym z 20 plikow nastaw dostarczonych
z BindCraftem** = `True`. `load_af2_models()` zamienia to na:

```
design_models = [0,1,2,3,4]        # projektowanie: AF2-multimer
prediction_models = [0,1]          # WALIDACJA: dwa modele
multimer_validation = False        # WALIDACJA: AF2-ptm, nie multimer
```

README, linia 69, potwierdza ze to zamysl: *"whether to use AF2-ptm or
AF2-multimer for binder design; the other model will be used for
validation then"*. Walidacja modelem innym niz projektowanie jest
**sluszna** - to obrona przed przeuczeniem pod wlasny model.

`default_filters.json` wymaga `i_pTM >= 0,50` od **modelu 1 i modelu 2
osobno** oraz od sredniej. W `predict_binder_complex` po pierwszym
niezdanym progu jest **`break`**, a struktura jest **usuwana z dysku**.

## Wynik: dwa ramiona

### Ramie A - ICH DOMYSLNA SCIEZKA (AF2-ptm, modele [0,1])

| miara | LCB1 model 1 | prog | werdykt |
|---|---|---|---|
| pLDDT | 0,88 | >= 0,80 | zdane |
| pTM | 0,74 | >= 0,55 | zdane |
| **i_pTM** | **0,10** | **>= 0,50** | **ODPADA** |
| **i_pAE** | **0,88** | **<= 0,35** | **ODPADA** |

`pass_af2_filters = False`. Model 2 **nigdy nie zostal policzony** -
kod przerwal po modelu 1.

### Ramie B - KONTROLA (AF2-multimer, modele [0..4])

| miara | model 1 | model 2 | prog |
|---|---|---|---|
| pLDDT | 0,83 | 0,72 | >= 0,80 |
| pTM | 0,91 | 0,76 | >= 0,55 |
| i_pTM | **0,85** | **0,18** | >= 0,50 |
| i_pAE | 0,20 | 0,72 | <= 0,35 |

Model 1 zdaje **wszystko**. Model 2 odpada na trzech progach.
`pass_af2_filters = False`.

## Dwa wnioski

**1. Kontrola dziala, wiec wynik ramienia A jest prawdziwy.** W trybie
multimer LCB1 dostaje i_pTM 0,85 i przechodzi wszystkie progi na modelu 1.
Czyli cel i binder sa zestawione poprawnie, plik jest dobry, a **0,10
w trybie AF2-ptm jest wlasnoscia modelu, nie bledem przygotowania.**
Liczby zgadzaja sie z notatka 35 (0,102 i 0,85) policzona niezaleznie
naszym skryptem - to replikacja dwiema roznymi sciezkami kodu.

**2. LCB1 zostaje odrzucony w OBU trybach, z dwoch roznych przyczyn.**
W trybie AF2-ptm (ich domyslnym) - bo prawdziwy kompleks dostaje tam 0,10.
W trybie multimer - bo **zasada "oba modele musza zdac"** wywala go na
modelu 2 (0,18), chociaz model 1 dal 0,85.

## Czego to NIE dowodzi, i to jest wazne

**To nie jest "BindCraft ma blad".** Mocny kontrargument, ktory trzeba
postawic samemu, zanim postawi go ktos inny:

> Projekty BindCraftu powstaja przez **backprop przez AF2-multimer**,
> czyli sa optymalizowane pod oko AF2. Walidacja modelem **innym**
> (AF2-ptm) ma wylapac wlasnie to przeuczenie. LCB1 nie byl projektowany
> AF2 w ogole - to projekt Rosetty z 2020 - wiec **nie ma powodu dobrze
> wypadac w zadnym z tych dwoch modeli.**

Czyli wlasciwa teza nie jest "filtr odrzuca prawdziwe bindery", a:

**prog 0,50 ustawiony dla skali i_pTM multimera jest stosowany do skali
AF2-ptm, gdzie potwierdzony krystalograficznie kompleks nanomolowy
dostaje 0,10. Filtr nie sprawdza "czy to wiaze" - sprawdza "czy to ma
kształt, ktory AF2-ptm rozpoznaje".**

To jest teza slabsza, ale uczciwa i nadal wazna: ludzie moga wyrzucac
projekty, ktore wiaza inaczej niz AF2 sie spodziewa.

**Drugie ograniczenie: n = 1.** Jeden binder, jeden cel. To wystarcza,
zeby pokazac **przypadek**, ktory filtr odrzuca. Nie wystarcza, zeby
powiedziec, **jak czesto** to sie zdarza. Zeby z tego byl wniosek, a nie
anegdota, trzeba **2-3 dalsze bindery de novo o zmierzonym powinowactwie
i strukturze krystalicznej** (np. miniproteiny Bakera przeciw IL-2Ralfa,
PD-L1, TrkA) przepuszczone ta sama sciezka.

## Co z tym zrobic

Zgloszenie na GitHubie BindCraftu: liczby obu ramion, skrypt, nazwa
struktury kontrolnej, i postawiony wprost kontrargument z sekcji wyzej.
Koszt: zero. To **jedyna rzecz z calego projektu Chagasa z darmowa droga
do ludzi, ktorzy z tego skorzystaja** - i dotyczy wszystkich uzytkownikow
BindCraftu, nie jednej choroby.

Przed zgloszeniem warto dolozyc te 2-3 dalsze kontrole. Bez nich to jest
dobry raport o jednym przypadku; z nimi to jest wynik.

Patrz tez: 35 (pierwszy pomiar, nasz skrypt), NAUCZKI punkt F,
PODSUMOWANIE punkt 5.
