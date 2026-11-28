# -*- coding: utf-8 -*-
"""Dabaszinības (fizikas daļa). ĀT2 — Atoms, radioaktivitāte un viela.

Ātrais tests pirms PD2 «Atoma uzbūve, radioaktivitāte un vielas uzbūve»
(3.1.-3.12. stunda). Jautājumi neatkārto PD2 abu variantu testa daļu.
"""

AT = {
    "nr": 2,
    "nosaukums": "Atoms, radioaktivitāte un viela",
    "mape": "3. Atoma uzbūve, vielas uzbūve, vielas stāvokļi",
    "fails": "ĀT2. Atoms, radioaktivitāte un viela",
    "stundas": "3.1.-3.12.",
    "datums": "14.10.2026.",
    "laiks": 15,
    "apraksts": "Ātrais tests pirms temata pārbaudes darba. Pārbauda "
                "atoma uzbūvi un relatīvo atommasu, elektronu pārejas un "
                "fotona enerģiju, kodolreakcijas un sabrukšanu, "
                "pussabrukšanas periodu, starojuma fonu un devu, izotopu "
                "lietojumus, vielas daudzumu un kristāliskas vielas.",
    "atgadne": [
        "N = A − Z   ·   Ar = (A₁ · w₁ + A₂ · w₂) / 100 %   ·   E = hf",
        "N = N₀ / 2ⁿ   ·   n = t / T   ·   D = P · t   ·   n = m / M",
    ],
    "struktura": [
        ("1., 2.", "Raksturo atoma uzbūvi un aprēķina relatīvo atommasu",
         "3.1., 3.2."),
        ("3., 4.", "Saista elektrona pāreju starp līmeņiem ar fotona "
                   "izstarošanu un enerģiju E = hf", "3.3."),
        ("5., 6.", "Atšķir kodolsintēzi no dalīšanās un nosaka alfa "
                   "sabrukšanas produktu", "3.4., 3.5."),
        ("7.", "Aprēķina atlikušo masu pēc pussabrukšanas periodiem", "3.6."),
        ("8., 9.", "Nosauc galveno dabiskā fona avotu un aprēķina devu "
                   "D = P · t", "3.7., 3.8."),
        ("10.", "Pamato izotopa izvēli pēc pussabrukšanas perioda", "3.9."),
        ("11.", "Aprēķina vielas daudzumu", "3.10."),
        ("12.", "Atšķir kristāliskas un amorfas vielas pēc īpašībām",
         "3.11., 3.12."),
    ],
    "jautajumi": [
        ("Kur atrodas gandrīz visa atoma masa?",
         ["elektronapvalkā", "kodolā",
          "vienmērīgi visā atoma tilpumā", "elektronos"], 1),

        ("Dabiskajā hlorā ir 75 % ³⁵Cl un 25 % ³⁷Cl. Cik liela ir hlora "
         "relatīvā atommasa?",
         ["36", "35,0", "72", "35,5"], 3),

        ("Kas notiek, kad elektrons atomā pāriet uz zemāku enerģijas "
         "līmeni?",
         ["atoms absorbē fotonu", "atoms izstaro fotonu",
          "kodols sabrūk", "elektrons atstāj atomu"], 1),

        ("Kā mainās fotona enerģija, ja tā frekvence ir divas reizes "
         "lielāka?",
         ["samazinās 2 reizes", "nemainās", "palielinās 2 reizes",
          "palielinās 4 reizes"], 2),

        ("Kas notiek kodolsintēzē?",
         ["divi vieglie kodoli savienojas smagākā kodolā",
          "smags kodols sadalās divos vieglākos",
          "kodols izstaro elektronu",
          "elektrons pārlec uz augstāku līmeni"], 0),

        ("Rādijs ²²⁶Ra (Z = 88) izstaro alfa daļiņu. Kurš kodols rodas?",
         ["²²⁶Ac (Z = 89)", "²³⁰Th (Z = 90)", "²²²Rn (Z = 86)",
          "²²²Ra (Z = 88)"], 2),

        ("Joda-131 pussabrukšanas periods ir 8 dienas. Cik grami no 80 g "
         "paliks pēc 24 dienām?",
         ["40 g", "26,7 g", "20 g", "10 g"], 3),

        ("Kurš ir lielākais dabiskā starojuma fona avots Latvijā?",
         ["kosmiskais starojums", "pārtika un ūdens", "radons telpās",
          "rentgena izmeklējumi"], 2),

        ("Devas jauda ir 2 µSv/h. Cik lielu devu cilvēks saņem 5 stundās?",
         ["10 µSv", "2,5 µSv", "0,4 µSv", "7 µSv"], 0),

        ("Kāpēc medicīnas diagnostikā lieto izotopus ar īsu pussabrukšanas "
         "periodu?",
         ["lai ar tiem varētu noteikt atraduma vecumu",
          "lai tie izstarotu tikai alfa daļiņas",
          "lai tie nesabruktu",
          "lai pacients ilgi netiktu apstarots"], 3),

        ("Cik molu ir 36 g ūdens (M = 18 g/mol)?",
         ["0,5 mol", "2 mol", "18 mol", "648 mol"], 1),

        ("Ar ko kristāliska viela atšķiras no amorfas?",
         ["tai ir noteikta kušanas temperatūra",
          "sildot tā pakāpeniski mīkstinās",
          "tās daļiņas izkārtotas nesakārtoti",
          "tā vienmēr ir caurspīdīga"], 0),
    ],
}
