# 61. Rejestracja: bieg na czystym miejscu Tyr209

Data: 07.12.2026, 18:4x. **Zapisane przed jakimkolwiek obliczeniem.**
Decyzja Antoniego: przerwać skan hotspotów w kolejce i puścić to zamiast niego.

## Status skanu hotspotów — zamknięty jako NIEWYKONANY

Skan z notatki 58 (trzy ramiona: kieszeń1, kieszeń3, epitop) zostaje przerwany
w kolejce TPU. Warunki **A1, A2, B1, C1, D1 nigdy nie zostaną ocenione**.
Rejestracja 58 jest zamknięta jako „nie wykonano", nie jako „nie powiodło się".
Nie wolno jej później użyć jako dowodu w żadną stronę.

Bilans skanu: dwie wersje, 16 h + 5 h kolejki, 0,55 h kwoty TPU spalone na
błędzie `lengths`, zero trajektorii.

## Co się zmienia w logice budżetu — uczciwie

Zmodyfikowany C1 (notatka 58, dopisek 2) dawał prawo do **jednego** biegu na
czystym miejscu, ale **po** porażce skanu. Skanu nie będzie, więc Tyr209 nie
jest już wyjątkiem po porażce — jest biegiem głównym. Oznacza to, że zniknął
hamulec przywiązany do skanu i trzeba go zastąpić własnym, poniżej.

## Co biegnie

| | |
|---|---|
| cel | `cel_akt.pdb`, 351 reszt, numeracja 30–380 |
| hotspot | **209, 219, 163** (Tyr, Phe, Phe) |
| skażenie twarzą cięcia w 20 Å | **0,0 %** (ramiona skanu: 15,3 / 15,0 / 6,0 %) |
| długość bindera | 100 (jedna, stała — jedna kompilacja XLA) |
| kara za twarz cięcia | 65 reszt, waga 2,0, próg 14 Å |
| filtry | domyślne BindCraft, 218, zero odchyleń |
| multimer | tak | 
| omit_AAs | C |
| maszyna | TPU v5e-8, kwota 12,65 h, bieg 6,4 h pracy |
| ramion | **jedno** — cały budżet na jedno miejsce, nie 2,13 h |

Dlaczego jedno ramię: po notatce 60 pytanie nie jest już „które z trzech
miejsc jest najlepsze", a „czy na tym białku da się w ogóle uzyskać
interfejs". To pytanie ma jedno najlepsze miejsce i warto dać mu cały czas.

## Odczyt GŁÓWNY — kontakt, nie i_pTM

Po notatce 60 pierwszym odczytem jest **liczba reszt celu w kontakcie**
(ciężki atom bindera < 5 Å), nie i_pTM. Odniesienie z PD-L1 tą samą miarą:
przyjęte 22,8, odrzucone 24,3, surowe trajektorie 23,9, najniższa 19.
Dotychczasowe chagas: 3,5–6,0.

## Warunki, zapisane teraz

- **T1 — interfejs powstał.** Mediana kontaktów ≥ 15 reszt.
  ⇒ przyczyną porażki było miejsce. Białko jest wiązalne, centrum aktywne nie.
- **T2 — interfejs częściowy.** Mediana 8–14.
  ⇒ miejsce pomaga, ale czegoś brakuje; wolno zmienić jedną rzecz i powtórzyć.
- **T3 — interfejs nie powstał.** Mediana ≤ 7, czyli w zakresie wszystkich
  dotychczasowych biegów.
  ⇒ **TWARDY STOP.** Najczystsze i najlepiej dopasowane miejsce na tym celu,
  pełny budżet, poprawna długość, potwierdzona kara — i nadal brak kontaktu.
  Wtedy wynikiem projektu jest zdanie: *ten potok nie wiąże tego celu, a
  przyczyna nie leży w miejscu, długości, filtrach ani maszynie.* Koniec
  wydawania obliczeń, bez dopisków i bez kolejnych wyjątków.
- **T4 — i_pTM.** Raportowany, ale **drugorzędny**. Przy T3 i_pTM nie znaczy
  nic, bo streszcza interfejs, którego nie ma (nauczka G13).

Dodatkowo raportowane bez progów: % kontaktów na twarzy cięcia (sprawdzenie,
czy kara dalej działa — odniesienie z notatki 60: 1,6–5,2 % z karą) oraz
% kontaktów z centrum aktywnym (dotychczas 0,0 % w 45 strukturach).

## Zastrzeżenie, którego nie wolno zgubić

Tyr209 **nie jest centrum aktywnym**. Nawet pełny sukces T1 nie daje
inhibitora trans-sialidazy ani kandydata na lek na Chagasa. Daje odpowiedź
diagnostyczną i zdanie o trudności centrum aktywnego. Tak to ma być opisane
w każdym podsumowaniu projektu.

---

## Dopisek 07.12.2026, 22:00 — wykonanie

Skan usunięty, bieg wysłany.

| | |
|---|---|
| kernel skanu | `aquari5/skan-hotspotow` — **usunięty** 07.12 21:5x |
| nowy kernel | `aquari5/tyr209-czyste-miejsce` (slug nadany przez Kaggle z tytułu, nie z id — id w metadanych poprawione na faktyczny) |
| status | QUEUED na TPU v5e-8 |
| kwota | 7,35 h zużyte, **12,65 h** zostało, odnowienie 12.12 |
| dozór | `czuwaj_tyr209.sh`, PID 13048, PPID 1 |

Dlaczego trzeba było usunąć kernel: Kaggle dopuszcza **jedną** sesję TPU, a
trzymała ją zakolejkowana wersja skanu. API Kaggle nie ma żadnej komendy
anulowania biegu (sprawdzone: brak cancel, stop, abort w całym kliencie) —
jedyną dźwignią jest `kernels delete`. Antoni zatwierdził to wprost.
Przed usunięciem potwierdzone, że lokalnie jest wszystko: notatnik, budownik,
wynik nieudanego biegu (5,4 GB) i log; budownik i metadane też w rekordzie
trwałym, więc kernel był w pełni odtwarzalny.

Pułapka po drodze, warta zapamiętania: `kaggle kernels delete` **bez `-y`
czeka na potwierdzenie ze stdin**. W trybie nieinteraktywnym, z wyjściem
przepuszczonym przez `sed`, nie widać ani pytania, ani niczego innego —
proces po prostu wisi. Mój wisiał 50 minut i wyglądał na „Kaggle nie
odpowiada". Dopiero sprawdzenie **pełnej** listy kerneli (`--page-size 100`,
nie `head`) pokazało, że kernel wciąż istnieje. Wcześniej obciąłem listę do
12 wierszy i uznałem brak wpisu za dowód usunięcia — a wpis był niżej.

## Odczyt po pobraniu

Dozór pobiera wynik sam. Kontakty liczyć skryptem
`04_ocena/kontakty/kontakty.py` na `wyn_tyr209/**/Trajectory/**/*.pdb`
oraz na katalogach `Accepted`/`Rejected`, i zestawić medianę z progami
T1 ≥ 15, T2 8–14, T3 ≤ 7. Odniesienie PD-L1 tą samą miarą: 22,8 / 24,3 / 23,9.

---

## Dopisek 2 — 09.12.2026, 14:10. Pierwszy bieg Tyr209 padł. Na mojej bramce.

Status na Kaggle: **ERROR**. Zero trajektorii.

```
Exception encountered at "In [10]":
SystemExit: STOP: ramiona roznia sie polami [], a moga tylko hotspotem
```

Bramka pilnowała, że ramiona różnią się **wyłącznie** hotspotem. Przy
**jednym** ramieniu nie różnią się niczym, więc lista różnic jest pusta,
a warunek `_rozne != ["binder_name", "design_path", "target_hotspot_residues"]`
jest prawdziwy i zabija bieg. Bramka napisana dla trzech ramion, uruchomiona
na jednym.

Koszt: 0,56 h kwoty TPU (7,35 → 7,91 h zużyte, zostało **12,09 h**,
odnowienie 12.12), plus ~2 dni kolejki.

### Trzeci raz z rzędu zabiłem bieg własnym kodem

1. 06.12 — komentarz zakomentował `"lengths": DLUGOSCI` (notatka 59)
2. 07.12 — ten sam notatnik przeszedł, ale skan został przerwany decyzją
3. 09.12 — bramka wielo-ramionowa uruchomiona na jednym ramieniu

Za każdym razem bieg stał w kolejce ~16–40 h, zanim pokazał błąd, który
lokalnie widać w sekundach.

### Dlaczego moja „lokalna symulacja" tego nie złapała — sedno sprawy

Po awarii z 06.12 dodałem symulację komórki 10. Ale symulowałem **tylko pętlę
zapisu ustawień**, wyciągniętą wyrażeniem regularnym:

```python
blok = re.search(r'for nazwa, kara, hotspot in RAMIONA:.*?ZESTAWY\.append.*?\n', k10, re.S)
```

Czyli sprawdzałem dokładnie ten fragment, który zepsułem **poprzednio**, i ani
linijki dalej. Bramki stały bezpośrednio pod nim i nigdy się u mnie nie
wykonały. Test napisany pod ostatnią awarię nie chroni przed następną.

Naprawa: `sprawdz_cal.py` wykonuje **całą komórkę 10**, bramki włącznie,
podmieniając tylko dwie twarde ścieżki `/kaggle/working` na lokalne, i
sprawdzając asercją, że po podmianie żadna nie została. Teraz wypisuje to,
co wypisze Kaggle:

```
sprawdzone: kara (65 reszt) identyczna we wszystkich 1 ramionach
sprawdzone: advanced_*.json identyczne bajt w bajt
sprawdzone: kazde ramie ma wszystkie 7 wymagane pola i da dlugosc dokladnie 100
sprawdzone: jedno ramie, hotspot 209,219,163 zgodny z konfiguracja
sprawdzone: wszystkie 218 filtrow dokladnie domyslne
```

Bramka poprawiona tak, by działała w obu przypadkach: przy ≥ 2 ramionach
porównuje ramiona, przy 1 sprawdza wartość bezwzględną hotspotu wobec
konfiguracji.

### Drugi, pomniejszy błąd: slug

Budownik **nadpisuje `kernel-metadata.json`** przy każdej przebudowie. Ręcznie
poprawiony identyfikator (`aquari5/tyr209-czyste-miejsce`) zginął przy
przebudowie i push poszedł pod stary `aquari5/skan-hotspotow` — kernel o tej
nazwie został więc odtworzony, dzień po usunięciu. Treść jest poprawna
(`code_file: tyr209.ipynb`, nagłówek z warunkami T1–T4), myli tylko nazwa.
Nie zmieniam jej: zmiana slugu to kolejne usuwanie, push i 24 min kompilacji
z kwoty. W budowniku dopisane ostrzeżenie, gdzie się to zmienia.

`aquari5/tyr209-czyste-miejsce` zostaje jako kernel w stanie ERROR — nie
trzyma sesji TPU, więc nie przeszkadza.

### Co zmierzono przy okazji — TPU potwierdzone

| | |
|---|---|
| kompilacja XLA | 1466,5 s (24,4 min) |
| iteracja | **5,81 s** |
| przewaga nad T4 | **11,70×** |
| trajektoria | ~8 min |

Moja arytmetyka z notatki 58 (TPU ~10,5 min na trajektorię przy 451 resztach)
była tym razem trafna. Wybór TPU wobec T4 był uzasadniony.

Pierwsze iteracje na Tyr209: i_pTM 0,10 / 0,08 / 0,16 / 0,18 / 0,20 / 0,16 —
etap logitów, **nie wyciągam z tego wniosku** (notatka 60 wyjaśnia, dlaczego
i_pTM bez interfejsu nic nie znaczy).

### Stan

Wersja poprawiona wysłana 09.12 14:07, QUEUED. Dozór PID 2168 (PPID 1).
Nieudany wynik odłożony jako `wyn_tyr209_padl_bramka`.

### Dozór ginie przy restartach Maca

Mac restartował się 08.12 15:18, był wyłączony 08.12 19:39 i wstał 09.12
13:57. Dozór (PPID 1) przeżywa zamknięcie aplikacji, ale **nie przeżywa
restartu** — zginął już trzeci raz z tego powodu. Blokada uśpienia nie pomaga,
bo dotyczy bezczynności, nie restartu. Trwałe rozwiązanie to LaunchAgent, ale
to stała zmiana w systemie i wymaga zgody Antoniego. Do tego czasu: po każdym
restarcie dozór trzeba odpalić ręcznie, a wynik na Kaggle i tak czeka.
