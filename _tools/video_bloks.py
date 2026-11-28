# -*- coding: utf-8 -*-
"""Calcubo video lapas augšā (calcubo.lv/play, play/r.html, smart/).

Video ir media/brain_<valoda>.mp4 (720p, ~4 MB) ar pirmā kadra attēlu
media/brain_<valoda>.webp; angļu lapās - angļu video, latviešu - latviešu.
Šis modulis zina tikai video bloku (SRP); to pašu bloku liek visas trīs
lapas (DRY). Ceļš uz media/ ir relatīvs no lapas mapes, tāpēc lapa
strādā gan calcubo.lv, gan atverot failu datorā.
"""

import os

import divvalodu_lapa
import valoda
from courses import SITE_ROOT

MEDIA = "media"

HTML = """<figure class="vb">
<video controls playsinline preload="metadata" poster="%(poster)s">
<source src="%(video)s" type="video/mp4">
</video>
</figure>"""


def _saite(mape, lapa, fails):
    """Ceļš no lapas mapes līdz media/«fails»."""
    sheit = os.path.dirname(divvalodu_lapa.cels(mape, lapa))
    return os.path.relpath(os.path.join(SITE_ROOT, MEDIA, fails),
                           sheit).replace(os.sep, "/")


def render(mape, lapa):
    """Video bloks lapai mape/[lv/]lapa tagadējā valodā."""
    v = valoda.tagad()
    return HTML % {"video": _saite(mape, lapa, "brain_%s.mp4" % v),
                   "poster": _saite(mape, lapa, "brain_%s.webp" % v)}


# Sākumā video ir mazs, lai e-pasta forma zem tā redzama uzreiz; kad
# nospiež «play», tas izaug (klase «liels», JS).
CSS = """
.vb{width:100%;max-width:12rem;margin:0 auto;border-radius:var(--r);
  overflow:hidden;background:#000;transition:max-width .35s ease;
  box-shadow:0 18px 40px -18px rgba(56,189,248,.45)}
.vb.liels{max-width:34rem}
.vb video{display:block;width:100%;aspect-ratio:9/16;max-height:78vh;
  object-fit:contain;background:#000}
@media (prefers-reduced-motion:reduce){.vb{transition:none}}
"""

JS = """
(function(){
  Array.prototype.forEach.call(document.querySelectorAll(".vb video"),
    function(v){v.addEventListener("play",function(){
      v.parentNode.classList.add("liels");});});
})();
"""


def css():
    return CSS


def js():
    """Video izaug, kad to palaiž."""
    return JS
