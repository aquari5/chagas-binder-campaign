# 59. Skan hotspotów padł: komentarz zjadł długość bindera

Data: 07.12.2026. Status: **bieg nieudany, zero trajektorii, wyroku nie ma.**
Warunki A1/A2/B1/C1/D1 z notatki 58 pozostają **nierozstrzygnięte**.

## Co się stało

| | |
|---|---|
| wysłany | 06.12 17:37 |
| w kolejce TPU | ~16 h |
| start | ~09:35 07.12 |
| koniec | 10:07 07.12 |
| czas pracy | **0,55 h** (3 ramiona × 0,03 h) |
| trajektorii | **0** |
| kwota TPU | 13,20 h → **12,65 h** |

Każde z trzech ramion padło natychmiast:

```
File "/kaggle/working/BindCraft/bindcraft.py", line 94
  samples = np.arange(min(target_settings["lengths"]),
                      max(target_settings["lengths"]) + 1)
KeyError: 'lengths'
```

## Przyczyna — mój własny komentarz

Budownik podmieniał w szablonie hotspot na zmienną per ramię. Podmiana celowała
w napis `'"target_hotspot_residues": HOTSPOTY,'` i dopisywała na końcu
komentarz. W szablonie w **tej samej linii** stało dalej `"lengths": DLUGOSCI,`,
więc komentarz je **zakomentował**:

```python
# po podmianie (bieg, który padł):
"target_hotspot_residues": hotspot,   # JEDYNA roznica miedzy ramionami "lengths": DLUGOSCI,
```

Cały ten eksperyment istnieje po to, żeby **ustalić długość bindera na 100** i
rozplątać miejsce od długości. Parametr, który jest celem eksperymentu, usunął
komentarz wyjaśniający, że ramiona różnią się tylko hotspotem.

Dowód, że to różnica względem biegu, który zadziałał — `settings_pdl1.json`
z kontroli PD-L1 ma `"lengths": [100, 100]`, trzy pliki skanu nie mają tego
klucza wcale.

## Drugi błąd (nie zabił biegu, ale zabiłby analizę)

Komórka 12 padała na `NameError: EPITOP is not defined`. Przepisując komórkę 1
pod skan zgubiłem definicje `EPITOP` i `SKALA_13G9`, których komórka 12 używa.
Gdyby projekty policzyły się poprawnie, analiza „gdzie siadły" padłaby mimo to.

## Dlaczego straże tego nie złapały — to jest ważniejsze od samego błędu

Przed wysłaniem bieg przechodził cztery bramki:

1. kara obecna w **każdym** ramieniu, identyczne listy 65 reszt
2. pliki `advanced_*.json` identyczne bajt w bajt
3. ustawienia różnią się **wyłącznie** hotspotem (plus nazwa i katalog)
4. filtry dokładnie domyślne, zero odchyleń od 218

Wszystkie cztery przeszły — i **wszystkie cztery były poprawne**. Bramka 3
sprawdzała, że pliki różnią się tylko hotspotem. Trzy pliki bez `lengths`
różnią się tylko hotspotem **wzorowo**. Bramka porównująca warianty między
sobą nie może wykryć wady wspólnej wszystkim wariantom.

Żadna bramka nie pytała: czy ten plik ma w ogóle pola, których BindCraft
wymaga. A wzorzec leżał na dysku — `settings_pdl1.json` z biegu, który
przeszedł.

## Naprawa

1. Podmiana obejmuje **cały** fragment razem z `"lengths": DLUGOSCI,`,
   komentarz na końcu linii, plus `assert` że fragment występuje dokładnie raz.
2. Dodane do konfiguracji `EPITOP` i `SKALA_13G9`.
3. **Bramka kluczy** w komórce 10: zestaw wymaganych pól wzięty z
   `settings_pdl1.json` (biegu, który przeszedł), i odtworzenie
   **dokładnie linii 94** `bindcraft.py` z żądaniem wyniku `[100]`.
4. **Lokalna symulacja komórki 10 przed wysłaniem**: wykonanie pętli ramion na
   prawdziwym `default_4stage_multimer.json`, zapis plików do katalogu
   tymczasowego i uruchomienie na nich linii 94. Plus kontrola, że żadna
   komórka nie używa niezdefiniowanej nazwy konfiguracyjnej i że wszystkie
   się kompilują.

Punkt 4 wyłapałby ten błąd w 3 sekundy na CPU, zamiast po 16 h kolejki.

## Stan

Wersja 2 wysłana 13:27, w kolejce TPU. Kwota 12,65 h, bieg potrzebuje 6,4 h
pracy. Dozór PID 8870 (PPID 1) pobierze wynik sam. Ramiona **bez zmian**
względem rejestracji w notatce 58 — mimo że dopisek z 07.12 sugeruje, że
Val181 w ramieniu B może być zbyt zakopany. Zmiana ramion po rejestracji
byłaby naciąganiem eksperymentu pod świeżą hipotezę.
