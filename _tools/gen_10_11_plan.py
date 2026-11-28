# -*- coding: utf-8 -*-
"""
10. un 11. klases fizikas saturs vienā mācību gadā.

Divas fizikas stundas nedēļā - trešdienā un piektdienā. Saturs ņemts no
abu klašu plāniem (gen_dabaszinibas_plani.py) un salikts secīgi: vispirms
10. klases, tad 11. klases temati. Pārbaudes darbi numurēti caurviju
PD1 ... PD6.

Datumu prasības:
  * pirmais PD - 08.10.2026. ir ceturtdiena, tāpēc tas ir tuvākajā stundā
    pirms tā, trešdien 07.10.2026.;
  * pēdējais PD - maija vidū (piektdien 14.05.2027.).

Trešdienas un piektdienas ārpus brīvlaikiem un svētku dienām ir tieši 68
(G.BRIVLAIKI, G.SVETKI; 18.11.2026. ir trešdiena, 26.03.2027. - Lielā
Piektdiena). Lai PD1 būtu 11. stundā, 10.1. tematam pievienotas trīs
stundas (abi izvēles padziļinājumi un nostiprināšana). Lai pēdējais PD
būtu 64. stundā, izņemtas piecas: 10. klases noslēguma bloks pārcelts uz
gada beigām, divas radiācijas stundas apvienotas vienā un 11. klases vides
faktoru četras stundas - divās (tāpat kā gen_all_plan.py).
"""

import datetime as dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gen_dabaszinibas_plani as G            # noqa: E402
from gen_dabaszinibas_plani import (          # noqa: E402
    Plans, NAVY, GREY, para, kalendars, temata_tabula)
from gen_all_plan import PDnum, T9_APVIENOTS  # noqa: E402


# ------------------------------------- kalendārs: trešdiena un piektdiena
def slots_tr_pk(sakums=dt.date(2026, 9, 1), beigas=dt.date(2027, 5, 31)):
    out, cur = [], sakums
    while cur <= beigas:
        if (cur.weekday() in (2, 4)
                and not any(a <= cur <= b for a, b in G.BRIVLAIKI)
                and cur not in G.SVETKI):
            out.append(cur)
        cur += dt.timedelta(days=1)
    return out


# 10.1. - pirms PD1 pievienoti abi izvēles padziļinājumi un nostiprināšana
T1_PAPILDUS = [
    ("Mērījumu kļūdu apstrāde", "Cik ticams ir mans rezultāts?",
     "Aprēķina vidējo vērtību un absolūto kļūdu atkārtotiem mērījumiem; "
     "pieraksta rezultātu formā x = x̄ ± Δx un salīdzina mērījumus."),
    ("Debess novērojums", "Ko var saskatīt ar binokli vai teleskopu?",
     "Plāno patstāvīgu novērojumu ar binokli vai teleskopu; pieraksta "
     "novērojumu un salīdzina redzēto ar objekta attālumu un izmēru."),
    ("Nostiprināšana", "Kā no mēroga nonākt līdz skaitlim?",
     "Sasaista mērogu, mērvienības, mērierīces un pētījuma plānošanu; "
     "labo tipiskās kļūdas un gatavojas pārbaudes darbam."),
]

# 10.3. - divas radiācijas stundas apvienotas
T3_APVIENOTS = ("Starojuma fons un radiācijas drošība",
                "Cik daudz starojuma saņemam un kā no tā pasargāties?",
                "Nosauc dabiskos un mākslīgos jonizējošā starojuma avotus un "
                "salīdzina devas ar fonu; pamato aizsardzību ar laiku, "
                "attālumu un ekranēšanu.")

GADA_NOSL = [
    G.K10_NOSL[0],
    G.K11_NOSL[0],
    ("Pārbaudes darbu kļūdu analīze",
     "Kuras kļūdas gada laikā atkārtojās?",
     "Atrod savas biežākās kļūdas sešos pārbaudes darbos un izlabo tās "
     "līdzīgos uzdevumos."),
    G.K10_NOSL[1],
]


def t1_bloks():
    return G.K10_T1[:-1] + T1_PAPILDUS + G.K10_T1[-1:]


def t3_bloks():
    out = []
    for s in G.K10_T3:
        if s[0] == "Jonizējošais starojums un fons":
            out.append(T3_APVIENOTS)
        elif s[0] != "Radiācijas drošība":
            out.append(s)
    assert len(out) == len(G.K10_T3) - 1
    return out


def kalendars_tr_pk(doc, pd_saraksts):
    kalendars(doc, pd_saraksts)
    # kalendārā teksts rakstīts klasēm ar stundu piektdienās - pārraksta
    p = next(x for x in doc.paragraphs
             if x.text.startswith("Mācību gada sākums"))
    p.runs[0].text = (
        "Mācību gada sākums 01.09.2026., noslēgums 31.05.2027. Brīvlaiki: "
        "19.–23.10.2026., 23.12.2026.–04.01.2027., 15.–19.03.2027. "
        "Fizikas stundas un pārbaudes darbi notiek trešdienās un "
        "piektdienās; datumi ir provizoriski. Stundu nav svētku dienās: "
        "18.11.2026. (Latvijas Republikas proklamēšanas diena, trešdiena) "
        "un 26.03.2027. (Lielā Piektdiena). 04.05.2027. ir otrdiena, un "
        "fizikas stundas tā neskar.")


def build(path):
    G.DATUMI = slots_tr_pk()

    p = Plans()
    nr = PDnum()
    # ---------------------------------------------------------- 10. klase
    a1 = p.bloks(nr(t1_bloks()))
    a3 = p.bloks(nr(t3_bloks()))
    a5 = p.bloks(nr(G.K10_T5))
    # ---------------------------------------------------------- 11. klase
    b7 = p.bloks(nr(G.K11_T7A + G.K11_T7B))
    b8 = p.bloks(nr(G.K11_T8))
    b9 = p.bloks(nr(T9_APVIENOTS + G.K11_NOSL_PD))
    nosl = p.bloks(GADA_NOSL)

    assert p.n == len(G.DATUMI), (p.n, len(G.DATUMI))
    assert p.pd[0][2] == "07.10.2026", p.pd[0]
    assert p.pd[-1][2] == "14.05.2027", p.pd[-1]

    doc = G.new_doc("10.–11. klases saturs vienā gadā", p.n)
    doc.paragraphs[0].runs[0].text = (
        "Dabaszinības (fizikas daļa)  |  %s  |  10.–11. klases saturs vienā "
        "gadā  |  %s  |  2 fizikas stundas nedēļā (trešdiena, piektdiena)  "
        "|  %d mācību stundas" % (G.SKOLA, G.GADS, p.n))
    doc.paragraphs[1].runs[0].text = (
        "Mācību priekšmets dabaszinības ietver fiziku, bioloģiju un ķīmiju. "
        "Šis plāns aptver TIKAI fizikas daļu — divas stundas nedēļā. Visi "
        "vērtējumi ir pārbaudes darbi (PD).")
    para(doc, "Vienā mācību gadā apgūst 10. un 11. klases dabaszinību "
              "fizikas saturu — %d stundas, %d pārbaudes darbi. Vispirms "
              "10. klases temati, tad 11. klases temati. Pirmais pārbaudes "
              "darbs ir %s (08.10. ir ceturtdiena, tāpēc darbs ir "
              "iepriekšējā stundā), pēdējais — %s."
         % (p.n, len(p.pd), p.pd[0][2], p.pd[-1][2]),
         size=9, bold=True, color=NAVY, after=4)
    para(doc, "Abu klašu plānos ir 68 stundas, un trešdienu un piektdienu "
              "šajā mācību gadā arī ir 68. Lai pirmais darbs būtu oktobra "
              "sākumā un pēdējais maija vidū, 10.1. tematā pievienotas trīs "
              "stundas (mērījumu kļūdu apstrāde, debess novērojums, "
              "nostiprināšana), bet divas radiācijas stundas un četras vides "
              "faktoru stundas apvienotas. Abu klašu noslēguma stundas "
              "pārceltas uz gada beigām. Visi programmas temati un datu "
              "bukleta formulas ir saglabātas.",
         size=8.5, italic=True, color=GREY, after=8)

    kalendars_tr_pk(doc, p.pd)

    para(doc, "10. KLASES SATURS", size=11, bold=True, color=NAVY,
         before=10, after=2)
    temata_tabula(doc, "10.1. Pasaule ap mums un tās pētīšana (%d stundas)"
                  % len(a1),
                  "Matērija, mērogs, fizikālie lielumi un mērierīces — "
                  "pamats visam kursam.", a1)
    temata_tabula(doc, "10.3. Atoma uzbūve, vielas uzbūve, vielas stāvokļi "
                  "(%d stundas)" % len(a3),
                  "Atoma un kodola uzbūve, radioaktivitāte, vielas "
                  "daļiņveida uzbūve un kristālrežģi.", a3, G.IZV10_3)
    temata_tabula(doc, "10.5. Materiālu veidi un īpašības (%d stundas)"
                  % len(a5),
                  "Materiālu fizikālās īpašības un to saistība ar uzbūvi.",
                  a5, G.IZV10_5)

    para(doc, "11. KLASES SATURS", size=11, bold=True, color=NAVY,
         before=10, after=2)
    temata_tabula(doc, "10.7. Cietu ķermeņu kustība un mijiedarbība "
                  "(%d stundas)" % len(b7),
                  "Kursa apjomīgākais aprēķinu temats. Divi pārbaudes darbi: "
                  "kustības apraksts un spēki.", b7, G.IZV11_7)
    temata_tabula(doc, "10.8. Šķidrumi dabā un tehnikā (%d stundas)"
                  % len(b8),
                  "Blīvums, spiediens un cēlējspēks.", b8, G.IZV11_8)
    temata_tabula(doc, "10.9. Vides faktoru ietekme uz cilvēka organismu "
                  "(%d stundas)" % len(b9),
                  "Vides fizikālie faktori — troksnis, apgaismojums un "
                  "starojums; noslēguma pārbaudes darbs par šķidrumiem un "
                  "vidi.", b9)
    temata_tabula(doc, "Gada noslēguma nostiprināšana (%d stundas)"
                  % len(nosl),
                  "Formatīvas stundas pēc pēdējā PD: apkopo abu klašu "
                  "saturu. Jauns summatīvs darbs nav paredzēts.", nosl)

    para(doc, "Temati 10.2., 10.4., 10.6. un 10.10. ir bioloģijas un ķīmijas "
              "daļā — fizikas stundās tos neapgūst.",
         size=8.5, italic=True, color=GREY, before=8)

    doc.save(path)
    return p


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    out = ("C:/aphysics/Dabaszinibas/"
           "Dabaszinības 10.-11. klase - saturs vienā gadā, tematu un PD "
           "plāns.docx")
    p = build(out)
    print("10.-11.: %d stundas, %d PD  ->  %s"
          % (p.n, len(p.pd), os.path.basename(out)))
    for kods, tema, datums, _ in p.pd:
        print("      %-5s %-50s %s" % (kods, tema[:50], datums))
