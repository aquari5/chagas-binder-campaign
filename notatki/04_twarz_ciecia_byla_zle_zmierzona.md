# 04. Twarz ciecia byla zle zmierzona: 1093 A^2 to bylo 2856 A^2

Data: 10 XI 2026, podczas czekania na kolejke Kaggle.

## Jak to wyszlo

Napisalem `~/bialka-env/chagas/gdzie_siadly.py` — skrypt, ktory odpowiada na
glowne pytanie oba biegow: czy binder siadl na epitopie, czy na sztucznej
powierzchni, ktora zrobilo przyciecie celu.

Zrobilem do niego **test z znana odpowiedzia**: sztuczny binder (12 atomow CA)
postawiony 4 A nad epitopem i drugi 4 A nad twarzia ciecia. Pierwszy musi
wyjsc EPITOP, drugi TWARZ CIECIA.

Drugi wyszedl **"gdzie indziej"**.

## Dlaczego

W `cel_kaggle.json` mialem liste twarzy ciecia z **10 reszt** — ale to byly
tylko reszty **blizej niz 12 A od epitopu**. Binder postawiony na twarzy
dotykal glownie reszt twarzy, ktorych na tej liscie nie bylo, wiec policzyly
sie jako "inne" i przewazyly (145 kontaktow "innych" kontra 96 "twarzy").

Czyli: **glowna liczba tego biegu bylaby zanizona**, i to cicho. Bez testu
z znana odpowiedzia zobaczylbym maly odsetek na twarzy ciecia i uznal, ze
przyciecie nie szkodzi.

## Prawdziwy rozmiar twarzy

Zmierzone porzadnie: SASA na reszte w celu przycietym minus SASA tej samej
reszty w pelnym enzymie, wzrost > 5 A^2 = reszta odslonieta przez ciecie.

| | reszt | A^2 |
|---|---|---|
| dotad w pliku ("blisko epitopu") | 10 | 255 |
| podawane jako cala twarz | — | 1093 |
| **zmierzone SASA, cala twarz** | **85** | **2856** |

Zadna reszta twarzy nie lezy w epitopie — to dobra wiadomosc, granice sie nie
mieszaja. Zla wiadomosc jest arytmetyczna:

> **Sztuczna powierzchnia (2856 A^2) jest 3,3 razy wieksza od prawdziwego
> miejsca celu (epitop 13G9: 870 A^2).**

Najbardziej odslonite: 326 (163 A^2), 54 (100), 325 (92), 380 (84), 364 (83).

## Co to zmienia

1. **Bieg kontrolny jest jeszcze bardziej uzasadniony niz myslalem.** Dajemy
   projektowaniu powierzchnie trzy razy wieksza od celu i patrzymy, czy pojdzie
   na latwe. To nie subtelny efekt.
2. **Argument za pelnym enzymem jest mocniejszy.** Te 2856 A^2 w pelnym
   enzymie po prostu nie istnieje.
3. **Komorka 9 w notatniku na Kaggle policzy za malo** — ma w sobie stara
   liste 10 reszt. Biegu NIE przepycham na nowo (stracilbym godzine kolejki);
   liczbe przeliczam lokalnie z pobranych PDB tym samym `gdzie_siadly.py`,
   ktory juz ma pelna liste. Liczba z notatnika to dolne ograniczenie.

## Regula

Test z znana odpowiedzia na glownej liczbie projektu, zanim ta liczba cokolwiek
rozstrzygnie. Tu kosztowal 10 minut i zlapal zanizenie 2,6-krotne.
