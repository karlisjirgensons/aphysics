# -*- coding: utf-8 -*-
"""Dienas izaicinājuma lapas (calcubo.lv/play):

    play/index.html      angliski - spēle un «I'm a parent» forma
    play/r.html          angliski - rezultāts, ko bērns nosūta vecākiem
    play/lv/index.html   tas pats latviski
    play/lv/r.html

Angļu valoda ir galvenā, tāpēc tā ir pašā play/ (saite, ko dod visiem), un
latviskā ir apakšmapē. Abas valodas būvē viens kods ar valoda.ar (DRY).

Lapas karkass, galva un valodu pārslēgs ir tie paši, kas visā vietnē
(divvalodu_lapa, kas tos ņem no site_index). Šis modulis tikai
saliek lapas no gatavām daļām (SRP): teikumi - play_teksti, uzdevumi -
play_uzdevumi, rezultāts - play_rezultats, spēle - play_spele, dalīšanās -
play_dalisana, e-pasta forma - play_forma, stils - play_stils, tumšais
izskats - tumss_stils, video augšā - video_bloks.

Lapas secība: video -> e-pasta forma ar «Esmu vecāks (18+)» rūtiņu (atvērta,
ne izkrītoša) -> «Sākt dienas izaicinājumu». Rezultāta lapa (r.html, saite vecākiem) arī sākas ar video.
Angļu lapās pēc e-pasta parādās poga uz LinkedIn (latviešu lapās nav).
"""

import html

import divvalodu_lapa
import play_dalisana
import play_forma
import play_rezultats
import play_slava
import play_spele
import play_stils
import play_teksti
import play_uzdevumi
import tumss_stils
import valoda
import video_bloks
from play_teksti import teksts

MAPE = "play"
SPELE, REZULTATS = "index.html", "r.html"


def cels(lapa, kura=None):
    """Lapas fails valodā «kura» (pēc noklusējuma - tagadējā)."""
    return divvalodu_lapa.cels(MAPE, lapa, kura)


def e(atslega):
    return html.escape(teksts(atslega))


def skripts(starts):
    """Visi spēles moduļi vienā <script> un lapas palaišana «starts»."""
    return "<script>%s</script>" % "\n".join([
        play_teksti.js(), play_uzdevumi.js(), play_slava.js(),
        play_rezultats.js(),
        play_dalisana.js(), play_forma.js(), play_spele.js(),
        video_bloks.js(), starts])


def lapa(virsraksts, kas, saturs, starts, head=""):
    """Lapa ar Calcubo video augšā - tumšā izskatā, lai saskan ar video."""
    return divvalodu_lapa.lapa(virsraksts, MAPE, kas, saturs,
                               skripts(starts), tumss_stils.css() +
                               play_stils.css() + video_bloks.css(), head)


# ------------------------------------------------------------------ spēle
SPELES_SATURS = """<section id="pl-sakums">
%(video)s
<div class="pl-kartite">
<h2>%(agri)s</h2>
<p>%(kapec)s</p>
%(forma)s
</div>
<div class="pl-kartite pl-start">
<button type="button" class="pl-poga pl-galvena pl-liela" id="pl-sakt">%(sakt)s</button>
<p class="pl-meta">%(meta)s</p>
</div>
</section>
<section id="pl-spele" class="pl-kartite" hidden></section>
<section id="pl-rezultats" hidden>
<div class="pl-kartite"><div class="pl-karte"></div><div class="pl-dalities"></div></div>
<div class="pl-kartite" id="pl-pieaug" hidden>
<h2>%(agri)s</h2>
<p>%(kapec)s</p>
%(forma18)s
</div>
</section>"""

SPELES_STARTS = """
document.getElementById("pl-sakt").onclick=function(){
  var v=document.querySelector(".vb video");if(v){v.pause();}  /* video paslēpjas */
  PS.sak();};
PF.sak("");
"""


def render_spele():
    return lapa(teksts("virsraksts"), SPELE, SPELES_SATURS % {
        "video": video_bloks.render(MAPE, SPELE), "sakt": e("sakt"),
        "meta": e("sakt_meta"),
        "agri": e("agri"), "kapec": e("agri_kapec"),
        "forma": play_forma.render("play", vecaks=True, linkedin=valoda.en()),
        "forma18": play_forma.render("play-18", linkedin=valoda.en())}, SPELES_STARTS)


# -------------------------------------------------------------- rezultāts
REZ_SATURS = """%(video)s
<section class="pl-kartite"><div class="pl-karte"></div></section>
<section class="pl-kartite">
<h2>%(agri)s</h2>
<p>%(kapec)s</p>
%(forma)s
</section>
<p class="pl-centrs"><a class="pl-poga pl-galvena" href="index.html">%(izmeginat)s</a></p>"""

# Rezultāts ir saitē (?r=...); valodu pārslēgam tas jānes līdzi.
REZ_STARTS = """
(function(){
  var k=new URLSearchParams(location.search).get("r")||"",x=PR.lasi(k),
      el=document.querySelector(".pl-karte");
  if(x){PR.karte(el,x);}
  else{el.innerHTML='<p class="pl-zina kluda">'+PT.T.slikta_saite+'</p>';}
  Array.prototype.forEach.call(document.querySelectorAll(".valodas a"),
    function(a){a.href+=location.search;});
  PF.sak(x?k:"");
})();
"""

REZ_HEAD = """<meta name="robots" content="noindex">
<meta property="og:title" content="%(t)s">
<meta property="og:description" content="%(d)s">
"""


def render_rezultats():
    return lapa(teksts("rez_virsraksts"), REZULTATS, REZ_SATURS % {
        "video": video_bloks.render(MAPE, REZULTATS),
        "agri": e("agri_vecakiem"), "kapec": e("agri_kapec"),
        "forma": play_forma.render("rezultats", vecaks=True,
                                   linkedin=valoda.en()),
        "izmeginat": e("izmeginat")}, REZ_STARTS,
        REZ_HEAD % {"t": e("zina_virsraksts"), "d": e("sakt_meta")})


# --------------------------------------------------------------- būvēšana
def build():
    out = []
    for v in valoda.VALODAS:
        with valoda.ar(v):
            out.append(divvalodu_lapa.raksti(cels(SPELE), render_spele()))
            out.append(divvalodu_lapa.raksti(cels(REZULTATS), render_rezultats()))
    return out
