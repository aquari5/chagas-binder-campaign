# 20. Darmowa moc: co sie do czego nadaje (i czego nie zastapi)

**Data:** 17 XI 2026. Antoni zrobil research i przyniosl trzy opcje:
AlphaFold Server, ColabFold, Google Colab free tier. Wniosek na gore:
**zadna z nich nie zastepuje Kaggle w projektowaniu**, bo wszystkie trzy
sa albo przewidywaniem struktury, albo nie potrafia liczyc bez otwartej
przegladarki.

## Podzial, ktory tu decyduje o wszystkim

| | projektowanie (BindCraft) | sprawdzanie gotowych projektow |
|---|---|---|
| co to robi | gradient PRZEZ AF2, wlasna funkcja straty, wiezy na hotspoty | jedno przejscie w przod: sekwencja -> struktura |
| ile trwa | 1,5-2,5 h na trajektorie, potrzeba ich wielu | minuty na strukture |
| czym liczymy | Kaggle T4 x2, kolejka TPU | lokalnie, AF2 z pusta MSA |

AlphaFold Server i ColabFold **sa w prawej kolumnie**. Nie maja gradientow,
nie przyjmuja wlasnej straty, nie znaja pojecia hotspotu. Nie zastapia ani
jednej minuty z lewej kolumny.

## 1. AlphaFold Server (AF3)

Nie projektuje. Realna wartosc jest inna i warta nazwania: **zerwanie
kolowosci**. Projektujemy AF2 i sprawdzamy AF2, co jest znanym bledem
samopotwierdzenia. AF3 to inna generacja modelu, wiec byloby niezaleznym
sedzia. Trzy przeszkody:

1. **Nasza zasada**: nie wysylamy zaprojektowanych sekwencji na publiczne
   serwery. Ta zasada obowiazuje caly projekt i nie zmieniam jej sam.
2. **Warunki wyjscia**: wyniki nie moga byc uzywane "in docking or
   screening tools". Rankowanie naszych kandydatow da sie podciagnac pod
   screening. Przed uzyciem trzeba przeczytac regulamin, nie streszczenie.
3. **Limit** okolo 10-30 zadan na dobe; zrodla sie nie zgadzaja.

Wniosek: ewentualnie jako **ostatni** sprawdzian 1-3 skonczonych projektow,
jako swiadoma decyzja o ujawnieniu sekwencji. Nie jako moc obliczeniowa.

## 2. ColabFold

To AF2 z szybkim rurociagiem MSA. Ta szybkosc bierze sie z **publicznego**
serwera MMseqs2 (`api.colabfold.com`) — czyli dokladnie tego, czego nie
robimy. Zostaje `--msa-mode single_sequence`, ktory nic nie wysyla, ale
wtedy ginie jedyny powod, zeby brac ColabFold zamiast tego, co mamy
lokalnie. Dla bindera de novo MSA i tak nie ma sensu.

Wniosek: zero wartosci dodanej.

## 3. Google Colab free tier

**Sprawdzone, i to jest rozstrzygajace: na darmowym poziomie zamkniecie
przegladarki zatrzymuje obliczenia.** Wykonywanie w tle jest funkcja
platna. Dochodzi bezczynnosc ~90 min i "dynamic usage limits", ktore
Google sam opisuje jako zmienne i niegwarantowane.

Antoni wylacza komputer na noc. Bieg na 10 h jest tam **niewykonalny**.

Wniosek: tylko krotkie, pilnowane rzeczy do ~1-2 h.

## Czego ten research tak naprawde dowodzi

Ze **to, co mamy, jest najlepsza darmowa opcja, jaka istnieje** — i to nie
przez przypadek. Kaggle "Save & Run All (Commit)" to tryb **wsadowy**:
liczy na ich serwerach po zamknieciu przegladarki. Konkurencja tego nie ma:

- Colab free — brak wykonywania w tle (platne),
- Lightning AI free — 1 Studio z restartem co 4 h,
- Paperspace free — ubija sesje do 6 h,
- Kaggle — 12 h GPU / 9 h TPU, wsadowo, bez karty kredytowej.

Do tego 30 h tygodniowo na konto, a konto siostry legalnie podwaja pule.

## Najwazniejsze: moc nie jest teraz waskim gardlem

Stan na 17 XI: 20 h TPU w kolejce, 1,61 h GPU do 21 XI, ~30 h na koncie
siostry, 12,6 USD na Modalu. Pytanie, na ktorym stoi projekt — czy zacisk
do 14 A przestawia bindery na hotspoty — wymaga **jednej sesji na 10 h**,
i ona wlasnie leci. Wiecej darmowej mocy nie kupiloby dzisiaj zadnej
odpowiedzi. Waskim gardlem jest wiedza, nie karty.

Zrodla: hivenet (limity Colab), gmicloud i spheron (przeglady darmowych
GPU), usagepricing (zmiana planu Lightning z 21 IX 2026), EBI/Harvard O2
(limity AlphaFold Server).
