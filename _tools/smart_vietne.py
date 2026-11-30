# -*- coding: utf-8 -*-
"""«Cik labi zini bērna matemātiku» lapas (calcubo.lv/smart):

    smart/index.html      angliski
    smart/lv/index.html   latviski

Lapa sākas ar Calcubo video (video_bloks) un «Saņem agro piekļuvi»
formu - to pašu, kas calcubo.lv/play (play_forma) ar avotu «smart»; tie
paliek augšā vienmēr. Kad vecāks atstāj e-pastu (vai jau atstājis agrāk),
zem formas parādās klases izvēle (1-9); tad 5 tās klases uzdevumi un
rezultāts ar sirsnīgu vārdu - formas tur vairs nav. Izskats tumšs
(tumss_stils), lai saskan ar video.

Šis modulis tikai saliek lapu (SRP): karkass - divvalodu_lapa, teikumi -
smart_teksti, uzdevumi - smart_uzdevumi, gaita - smart_aptauja, solis -
aptaujas_solis, stils - smart_stils, forma - play_forma.
"""

import html

import aptaujas_solis
import divvalodu_lapa
import play_forma
import play_teksti
import smart_aptauja
import smart_stils
import smart_teksti
import smart_uzdevumi
import tumss_stils
import valoda
import video_bloks
from smart_teksti import teksts

MAPE = "smart"
LAPA = "index.html"
AVOTS = "smart"

SATURS = """<div id="sm-ievads">
%(video)s
<section class="pl-kartite">
<h2>%(agri)s</h2>
<p>%(kapec)s</p>
%(forma)s
</section>
</div>
<section id="sm-sakums" class="pl-kartite pl-start" hidden>
<h2>%(ievads_v)s</h2>
<p>%(ievads)s</p>
<p class="sm-klases-v">%(klase_v)s</p>
<div class="sm-klases">
%(klases)s
</div>
<p class="pl-meta">%(meta)s</p>
</section>
<section id="sm-jaut" class="pl-kartite" hidden></section>
<section id="sm-rez" class="ap-rez" hidden>
<div class="pl-kartite sm-karte"></div>
<p class="pl-centrs"><button type="button" class="pl-poga" id="sm-cita">%(cita_klase)s</button></p>
</section>"""

STARTS = """
SM.sakt();
PF.sak("",SM.klases);
"""


def e(atslega, **vietas):
    return html.escape(teksts(atslega, **vietas))


def klasu_pogas():
    return "\n".join(
        '<button type="button" class="pl-poga sm-klase" data-k="%d">%s'
        '</button>' % (k, e("klase", n=k)) for k in smart_uzdevumi.KLASES)


def skripts():
    return "<script>%s</script>" % "\n".join([
        play_teksti.js(), smart_teksti.js(), smart_uzdevumi.js(),
        aptaujas_solis.js(), smart_aptauja.js(), play_forma.js(),
        video_bloks.js(), STARTS])


def render():
    saturs = SATURS % dict(
        {k: e(k) for k in ("ievads_v", "ievads", "klase_v", "meta",
                           "cita_klase")},
        video=video_bloks.render(MAPE, LAPA),
        agri=html.escape(play_teksti.teksts("agri")),
        kapec=html.escape(play_teksti.teksts("agri_kapec")),
        klases=klasu_pogas(),
        forma=play_forma.render(AVOTS, play_forma.POGA_VECAKIEM, vecaks=True,
                                 linkedin=valoda.en()))
    return divvalodu_lapa.lapa(teksts("virsraksts"), MAPE, LAPA, saturs,
                               skripts(), tumss_stils.css() +
                               smart_stils.css() + video_bloks.css())


def build():
    out = []
    for v in valoda.VALODAS:
        with valoda.ar(v):
            out.append(divvalodu_lapa.raksti(
                divvalodu_lapa.cels(MAPE, LAPA), render()))
    return out
