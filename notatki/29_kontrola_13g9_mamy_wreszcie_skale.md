> **OSLABIONE 21 XI 2026 — patrz notatka 35.** To byla zla kontrola: 13G9 jest
> przeciwcialem, wiec jego porazka nic nie mowi o binderach de novo. Wlasciwa
> kontrola (LCB1, 7JZU) pokazala, ze rurociag Rosetty dziala, a AF2 byl slepy
> tylko w trybie monomer.

# 29. Kontrola ze znaną odpowiedzią: AF2 oblał ją sam, Rosetta dała nam skalę

**Data:** 20 XI 2026, lokalnie na macu. Pierwsza w tym projekcie kontrola
ze znaną odpowiedzią — przeciwciało 13G9 o **KD 0,72 nM**, czyli binder,
o którym *wiemy*, że wiąże nasz epitop.

## Część 1: kontrola przez AF2 — oblana przez kontrolę, nie przez nas

scFv 13G9 (VH + GGGGS×3 + VL, wycięte z 3OPZ, wszystkie 23 reszty paratopu
w środku), cel = powłoka 18 Å, 92 reszty. Ten sam rurociąg co nasze projekty.

| grupa | nazwa | i_pTM | **pLDDT** | i_pAE |
|---|---|---|---|---|
| **dodatnia** | 13G9_scFv | 0,091 | **0,345** | 0,926 |
| nasze | 1_l67_s874507_m1 | 0,061 | 0,904 | 0,894 |
| nasze | 0_l64_s675465_m2 | 0,061 | 0,863 | 0,896 |
| nasze | 1_l57_s931809_m12 | 0,046 | 0,967 | 0,916 |
| ujemna | …m13_TASOWANA | 0,057 | 0,732 | 0,894 |
| ujemna | …m12_TASOWANA | 0,060 | 0,599 | 0,879 |

**pLDDT 0,345 dla prawdziwego przeciwciała** znaczy, że AF2 z pustą MSA
**nie potrafi zwinąć domeny zmiennej**. Przeciwciała są notorycznie
zależne od MSA, a my z zasady liczymy bez niej. i_pTM policzone dla
niezwiniętego bindera nie znaczy nic.

**Konsekwencje, pierwsza przeciwko mnie:**

1. **Werdykt z notatki 26 jest słabszy, niż go postawiłem.** „0 z 140, nie
   mamy bindera" opierało się na mierze, która nie rozpoznaje znanej
   odpowiedzi. Nie unieważnia to tych 140 pomiarów, ale odbiera im status
   wyroku.
2. **Droga „przeszczep CDR na nanociało" podrożała przed startem.**
   Projektowalibyśmy rusztowanie przeciwciałowe narzędziem, które nie umie
   takiego rusztowania ocenić. Dobrze, że sprawdzone za darmo.
3. Kontrola ujemna zadziałała: nasze projekty (0,046–0,061) są **nie do
   odróżnienia** od tasowanych (0,057–0,060). Zastrzeżenie: to przycięty cel
   epitopowy, a projekty były celowane w kieszeń — więc to potwierdzenie,
   że nie trafiają w epitop, nie dowód losowości.

## Część 2: Rosetta — i wreszcie mamy skalę odniesienia

Rosetta nie potrzebuje MSA, bo dostaje strukturę krystaliczną. Kopia 1 z 3OPZ,
cel = łańcuch A, Fab = H+L zlane w łańcuch B, **po relaksacji** tym samym
protokołem co nasze modele.

| miara | **13G9 (KD 0,72 nM)** | nasz najlepszy | stosunek |
|---|---|---|---|
| dG | **−40,48** | −27,27 | 67 % |
| dSASA | **1750,2 Å²** | 1175,9 Å² | 67 % |
| dG/dSASA | −2,31 | −2,22 | 96 % |
| ShapeComplementarity | **0,56** | 0,71 | **127 %** |
| wiązań wodorowych | 10 | — | — |
| niezaspokojonych | 3 | 1 | lepiej u nas |
| hydrofobowość powierzchni | 0,28 | — | — |

(Surowa struktura bez relaksacji dawała dG **+196** i binder_score 1467 —
ten sam artefakt naprężeń, który dwa dni temu dał dodatnie dG na naszych
modelach. Bez relaksacji nie wolno tego czytać.)

## Co ta skala zmienia

**Nasz najlepszy projekt osiąga dwie trzecie dG i dwie trzecie zakopanej
powierzchni prawdziwego przeciwciała**, przy praktycznie identycznej gęstości
energii i **lepszym** dopasowaniu kształtu. Po stronie Rosetty nie jesteśmy
więc w innej lidze — jesteśmy mniejsi.

I rzecz, która powinna zmienić nasze progi:

> **Prawdziwe 13G9 ma ShapeComplementarity 0,56, a próg filtra BindCraftu
> to 0,60.** Binder o KD 0,72 nM **oblałby** filtr, którym odrzucaliśmy
> własne projekty.

To nie znaczy, że filtry są bezużyteczne — znaczy, że są dostrojone do
minibiałek de novo, nie do tego epitopu, i że oblanie ich nie jest dowodem
braku wiązania.

## Co zostaje prawdą niezależnie od tej kontroli

Nasze projekty **nie dotykają epitopu**: 0 trafień na 50 struktur, trzy
niezależne pomiary. To jest wada celowania, nie oceny, i kontrola jej nie
podważa.

## Wniosek na następny krok

Przestaję szukać lepszego narzędzia do halucynacji i lepszej wagi. Dwie
rzeczy są teraz wyżej:

1. **Naprawić miarę.** Dopóki nie mamy oceny, która rozpoznaje 13G9, nie
   wiemy, co odrzucamy. Opcje: AF2 z szablonem bindera (`use_initial_guess`,
   `predict_initial_guess` w BindCrafcie) — wtedy model nie musi zwijać
   przeciwciała od zera; albo Boltz, którego mamy w projekcie i który jest
   nowszy od AF2; albo ocena wyłącznie Rosettą ze skalą z tej notatki.
2. **Celować w epitop, nie w kieszeń.** Hotspoty 59, 119, 312 nie zawierają
   ani jednej reszty rozłącznego epitopu (notatka 22). Paratop 13G9 pokazuje,
   czym się ten epitop wiąże: **aromatami** — 6 Tyr, 2 Trp, 1 Phe na 23
   reszty kontaktu.

Powiązane: [28] (3OPZ, paratop), [26] (werdykt, który trzeba osłabić),
[24] (liczby Rosetty — teraz mają skalę), [22] (hotspoty poza epitopem).
