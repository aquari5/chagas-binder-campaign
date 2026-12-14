# 67. Bindery odpływają 19 Å od hotspotu i wszystkie na ten sam płat

Data: 11.12.2026. Policzone z plików CSV i struktur, które leżały na dysku.
Koszt: zero. Bieg 3 w kolejce.

## Wynik główny

| | PD-L1 (12 przyjętych) | TYR209 (0 przyjętych) |
|---|---|---|
| hotspot | reszta 56 | 163 / 209 / 219 |
| `inter_contact_distance` | **20,0 Å** | **20,0 Å** (to samo) |
| środek styku od hotspotu | **4,6 Å** (2,4–7,4) | **18,9 Å** (13,3–23,0) |
| projektów dotykających hotspotu | **19 / 19** | **0 / 8** |

**Nasze bindery nie wiążą miejsca, które im wskazujemy.** Osiadają średnio
19 Å dalej. PD-L1 przy identycznym ustawieniu siada dokładnie na swoim
hotspocie w każdym z 19 przypadków — więc promień 20 Å sam z siebie nie jest
przyczyną. Odpływanie jest **cechą tego celu**, nie ustawienia.

## Wszystkie osiem zbiegło się na ten sam płat

Rdzeń styku, reszty dotykane przez ≥ 5 z 8 projektów:

| reszta | projektów | |
|---|---|---|
| **Lys200** | 8/8 | zasadowa |
| **Gln202** | 8/8 | |
| **Arg249** | 8/8 | zasadowa |
| Phe226 | 7/8 | |
| Tyr248 | 7/8 | |
| Asn281 | 6/8 | |
| Lys201 | 6/8 | zasadowa |
| Asp247 | 6/8 | kwasowa |
| Gly227 | 6/8 | |
| Ala225 | 5/8 | |
| Arg311 | 5/8 | zasadowa |
| Trp312 | 5/8 | |
| Tyr119 | 5/8 | |
| Ser122 | 5/8 | |

Osiem niezależnych trajektorii, osiem razy ten sam płat. To **preferowane
miejsce wiązania** na tym białku, znalezione niezależnie, i nie jest nim to,
które wybraliśmy.

Warto zauważyć: **Tyr119, Arg311 i Trp312** należą do okolicy, którą celowaliśmy
w pierwszych ośmiu biegach jako kieszeń katalityczną (hotspot 59/119/312).

## Dlaczego to miejsce jest złe do projektowania

| | miejsce PD-L1 | płat, na który odpływają | otoczenie Tyr209 |
|---|---|---|---|
| zasadowe | 12,8 % | **25,1 %** (Arg 15,8 + Lys 9,3) | 8,5 % |
| kwasowe | 19,2 % | 10,4 % | 9,8 % |
| **netto** | **−6,4 pp** | **+14,8 pp** | **−1,3 pp** |
| hydrofobowe | — | — | 50,3 % |

Płat docelowy jest **silnie zasadowy**, więc binder musi być kwasowy. I jest:
interfejsy naszych binderów mają Glu 13,8 % + Asp 10,0 % = **23,8 %** reszt
kwasowych, wobec **10,1 %** u PD-L1, przy jednoczesnym ubytku Arg (2,5 % wobec
11,1 %). Komplementarność ładunku jest więc **poprawna fizycznie** — to nie
artefakt. Ale interfejs oparty na parach jonowych zamiast na upakowaniu
hydrofobowym daje:

| metryka | PD-L1 | nasz | próg filtra |
|---|---|---|---|
| Interface_Hydrophobicity | 50,0 | 41,3 | — |
| dG/dSASA | −2,60 | −1,92 | — |
| **i_pAE** | **0,15** | **0,33** | **≤ 0,35** |

**To jest cała przyczyna zera przyjętych projektów.** Próg i_pAE to 0,35.
PD-L1 ma 0,09–0,23, czyli margines ~0,20. My mamy medianę 0,33 — margines
0,02. Wartości pojedyncze: 0,18 / 0,20 / 0,20 / 0,27 / 0,39 / 0,47 / 0,54 /
0,59, czyli **4 z 8 trajektorii przechodzi**, ale bez zapasu. Przepisanie
sekwencji przez MPNN pogarsza i_pAE choćby trochę — i wszystkie 160 próbek
wypada. PD-L1 takie pogorszenie wchłania.

To zgadza się z `failure_csv.csv`: i_pAE jest filtrem numer jeden w obu
biegach (PD-L1 175 odrzuceń, my 160).

## Sprostowanie mojego własnego rozumowania z dzisiaj

Zmierzywszy skład styku (zasadowe 25,1 %) byłem gotów napisać, że **miejsce
Tyr209 jest zasadowe i dlatego źle wybrane**. To byłoby błędne. Otoczenie
samego Tyr209 w promieniu 20 Å ma netto **−1,3 pp** i 50,3 % reszt
hydrofobowych — czyli profil bardzo podobny do miejsca PD-L1. **Wybór miejsca
był dobry. Problem jest w tym, że binder tam nie siada.** Zasadowy jest płat,
na który odpływa.

## Co z tego wynika do zrobienia

Najlepsza trajektoria biegu 1 (`s383847`: i_pAE **0,18**, i_pTM 0,85,
dG −57,6, SC 0,59, 4 zderzenia) jest klasy PD-L1. Mamy więc dowód, że ten
cel potrafi dać trajektorię z marginesem — tylko rzadko i nie tam, gdzie
celujemy.

Dwie drogi, wzajemnie wykluczające się:

**(A) Zmusić binder do Tyr209.** Obniżyć `inter_contact_distance` z 20 Å
(domyślne autorów) do ~10 Å, żeby hotspot był ograniczeniem, a nie podpowiedzią.
Otoczenie Tyr209 ma chemię, jakiej chcemy (netto −1,3 pp, 50 % hydrofobowych),
a nigdy tam nie wiązaliśmy. Największa szansa na i_pAE z marginesem.
Koszt: odstępstwo od ustawień autorów, które właśnie pracowicie usunęliśmy.

**(B) Przyjąć płat, który wygrywa.** Celować wprost w Lys200 / Gln202 / Arg249.
Białko „chce" tam być wiązane (8/8), więc trajektorie będą powstawać łatwo —
ale płat jest zasadowy, interfejs będzie jonowy i i_pAE prawdopodobnie zostanie
przy 0,33 bez marginesu. Czyli więcej trajektorii tej samej jakości, która już
dała 0 z 160.

**Rekomendacja: (A).** Wybór (B) jest optymalizowaniem drogi, o której
wiadomo, że kończy się tam, gdzie jesteśmy.

Uwaga: wariant 8 Å był w listopadzie uruchomiony (`advanced_8A.json`
w `wyn_tpu_nasz`), ale z hotspotem 117/118/127 i długością 62, i nie dał ani
jednej struktury. Nie jest to więc test tej hipotezy — przy właściwym miejscu
i długości rzecz jest niesprawdzona.

## Bieg 3, który stoi w kolejce

Testuje co innego — wyłączenie naszej kary (notatka 64, warunki U1/U2/U3),
z budżetem 7,5 h zamiast 3,6 h. To zostaje bez zmian: jest zarejestrowane
i niedokończone, a wynik jest potrzebny niezależnie. Droga (A) to następny
bieg, po nim.
