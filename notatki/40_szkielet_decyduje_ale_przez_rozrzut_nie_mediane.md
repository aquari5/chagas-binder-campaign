# Szkielet decyduje o trafieniach - ale przez ROZRZUT, nie przez mediane

Data: 23 XI 2026. Pelny zbior: **140 sekwencji, 7 szkieletow po 20**,
kazda przewidziana dwoma modelami AF2 multimer z pusta MSA.
Zrodlo: `~/bialka-env/chagas/walidacja_multimer.csv` (280 wierszy).
Wynik sekwencji = lepszy z dwoch modeli.

## Tabela pelna

| szkielet | mediana | max | odch. std | max-mediana | trafien >0,50 |
|---|---|---|---|---|---|
| g0_l62_s655780 | 0,136 | **0,774** | **0,233** | **0,638** | **4** |
| g1_l67_s874507 | 0,228 | 0,559 | 0,104 | 0,331 | **1** |
| g0_l61_s350389 | 0,132 | 0,450 | 0,077 | 0,318 | 0 |
| g1_l57_s931809 | 0,150 | 0,257 | 0,034 | 0,107 | 0 |
| g0_l73_s772034 | 0,193 | 0,249 | 0,024 | 0,055 | 0 |
| g0_l64_s675465 | 0,150 | 0,242 | 0,033 | 0,092 | 0 |
| g0_l63_s329454 | 0,138 | 0,147 | **0,005** | 0,009 | 0 |

## Dwa wnioski, ktore sie nie zgadzaja ze soba na pozor

**1. Szkielet decyduje.** 4 z 20 sekwencji na `g0_l62_s655780` przebily
0,50, przeciw 1 na pozostalych 120. Fisher dwustronny **p = 0,0014**.
Dwa czolowe szkielety razem: 5/40 vs 0/100, **p = 0,0016**. To jest mocne.

**2. Mediana szkieletu nie przewiduje trafien.** Szkielety ustawione po
medianie od najwyzszej daja liczby trafien: 1, 0, 0, 0, 0, **4**, 0.
Zwyciezca jest szosty z siedmiu. Zaleznosc jest zadna albo odwrotna.

Pogodzenie: to, co rozni szkielety, siedzi w **ogonie rozkladu**, nie
w jego srodku. Ranking po odchyleniu standardowym ustawia szkielety
dokladnie w kolejnosci trafien (0,233 -> 4 trafienia; 0,104 -> 1;
0,077 -> 0 ale max 0,45; dalej <=0,034 -> plasko i nic).

## Co to znaczy praktycznie

Szkielet nie jest "dobry" albo "zly". Szkielet jest **podatny** albo
**gluchy**. `g0_l63_s329454` ma odchylenie 0,005 - dwadziescia roznych
sekwencji dalo praktycznie ten sam wynik. Na takim szkielecie MPNN nie ma
czego szukac: geometria nie pozwala zadnej sekwencji zrobic interfejsu.
`g0_l62_s655780` ma odchylenie 46x wieksze - wiekszosc sekwencji lezy tam
tak samo nisko, ale geometria dopuszcza, zeby ktoras wystrzelila.

Wniosek operacyjny: **szkielety trzeba przesiewac na rozrzut, nie na
sredni wynik.** Zeby zmierzyc rozrzut, trzeba policzyc po kilkanascie
sekwencji na szkielet - po trzech nie da sie tego zobaczyc. Czyli na nowej
tarczy: mniej szkieletow, wiecej sekwencji na kazdy, i decyzja po
rozrzucie.

## Zwiazek z KRAS

W KRAS-ie (Bialka 5, zgloszenie z 9 XI, wniosek 0.1) bylo to samo
zjawisko: 158 ze 161 projektow rozrozniajacych peptyd siedzialo na jednym
szkielecie `l64_s661989`, a trzy inne duze rodziny daly 0/62, 0/47, 0/41.
Dwie niezalezne tarcze, dwa rozne kryteria sukcesu, ten sam wzor -
to replikacja, nie powtorzenie. Teraz dochodzi do tego, czym ten jeden
szkielet sie rozni: **nie poziomem, a rozrzutem.**

## Czego to nie mowi

Nie mowi, ze te 5 trafien wiaza. i_pTM to przewidywanie, nie pomiar
(notatka 35: LCB1, prawdziwy wiazacz, dostal 0,846 na jednym modelu
i 0,177 na drugim). Nie mowi tez, dlaczego jeden szkielet jest podatny -
tego nie wiem i z siedmiu szkieletow nie dowiem sie.

Patrz tez: 38 (ze sprostowaniem), 35 (filtr byl slepy bo monomer),
39 (zakaz twarzy nie robi roznicy), Bialka 5 methodology.md wniosek 0.1.
