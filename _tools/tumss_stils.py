# -*- coding: utf-8 -*-
"""Tumšais izskats lapām ar Calcubo video (calcubo.lv/play un smart/), lai
lapa saskan ar tumši zilo video fonu.

Tikai šīs lapas: CSS mainīgos (palette.py) pārraksta pašas lapas <style>,
kas nāk pēc kopējā :root, tāpēc pārējā vietne paliek gaiša. Šis modulis
zina tikai tumšās vērtības un to, kur gaišajā stilā krāsas ir ierakstītas
tieši (SRP); paši komponenti paliek play_stils / smart_stils (DRY).
"""

TOKENS = {
    "bg":        "#060D1F",
    "surface":   "#0D1830",
    "surface2":  "#14234A",
    "line":      "#22355F",
    "fg":        "#E5ECF8",
    "dim":       "#93A3C4",
    "primary":   "#A5B4FC",
    "violet":    "#A78BFA",
    "cyan":      "#67E8F9",
    "amber-ink": "#FBBF24",
    "sh":        "0 1px 3px rgba(0,0,0,.5),0 0 0 1px rgba(103,232,249,.06)",
    "sh-lg":     "0 10px 24px -6px rgba(56,189,248,.30)",
}

# Vietas, kur gaišajā stilā krāsa ir ierakstīta tieši, nevis mainīgajā.
CSS = """
body{background:radial-gradient(120% 60% at 50% 0%,#0F2147 0%,var(--bg) 60%)
  fixed,var(--bg)}
header{background:linear-gradient(135deg,#1E1B4B 0%,#312E81 45%,#0E7490 100%)}
.pl-zina.ok{color:#34D399}
.pl-zina.kluda,.pl-laiks.maz{color:#F87171}
.pl-c .pl-z{background:rgba(52,211,153,.18);color:#34D399}
.pl-w .pl-z{background:rgba(248,113,113,.18);color:#F87171}
.pl-slava.labs{background:radial-gradient(circle at 50% 0%,
  rgba(251,191,36,.22) 0%,rgba(251,191,36,0) 70%)}
.pl-ievade input::placeholder{color:var(--dim)}
"""


def css():
    """Mainīgo pārrakstīšana + tiešās krāsas; liek lapas stila sākumā."""
    return ":root{%s}" % ";".join("--%s:%s" % kv for kv in TOKENS.items()) + CSS
