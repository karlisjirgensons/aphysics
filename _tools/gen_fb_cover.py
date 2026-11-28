# -*- coding: utf-8 -*-
"""Facebook lapas titulattēls dienas izaicinājumam (play/) - EN un LV.

Uzzīmē HTML ar vietnes paleti (palette.py) un spēles teikumiem
(play_teksti.py) un nofotografē to ar Chrome bez loga:
leads/facebook_cover_en.png un leads/facebook_cover_lv.png, 3280 × 1248
(Facebook 820 × 312 četrkāršā izšķirtspējā).

Attēlā tikai saite un uzdevuma kartīte. Telefonā Facebook nogriež malas (redz ~vidējos 2/3), un datorā apakšējo
kreiso stūri sedz lapas profila bilde, tāpēc viss svarīgais ir vidū.

    python gen_fb_cover.py
"""

import os
import subprocess
import tempfile

import valoda
from palette import FONT_LINK, root_css
from play_teksti import teksts

SAKNE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PLATUMS, AUGSTUMS = 820, 312
# Facebook lielos ekrānos titulattēlu izstiepj līdz ~1250 px un vēl saspiež,
# tāpēc zīmē 4× - teksts paliek ass.
MEROGS = 4

SAITE = {"en": "calcubo.lv/play", "lv": "calcubo.lv/play/lv"}

HTML = """<!doctype html><html lang="%(lang)s"><head><meta charset="utf-8">
%(fonts)s<style>%(root)s
*{box-sizing:border-box}
html,body{margin:0;width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{background:var(--grad);font-family:var(--font);color:#fff;
  display:flex;align-items:center;justify-content:center;gap:40px;
  position:relative}
.fons{position:absolute;inset:0;pointer-events:none;
  font-family:var(--font-h);font-weight:600;color:rgba(255,255,255,.10)}
.fons span{position:absolute}
.saite,.karte{zoom:.84}
.saite{padding:14px 24px;border-radius:var(--r-pill);
  background:#fff;color:var(--primary);font-family:var(--font-h);
  font-weight:600;font-size:20px;white-space:nowrap;
  box-shadow:0 10px 24px -8px rgba(0,0,0,.35)}
.karte{width:262px;padding:17px;border-radius:19px;background:#fff;
  color:var(--fg);box-shadow:0 20px 44px -12px rgba(30,27,75,.55);
  position:relative;transform:rotate(2deg)}
.augsa{display:flex;justify-content:space-between;font-size:13px;
  color:var(--dim);font-weight:500}
.augsa b{color:var(--primary)}
.josla{height:6px;margin:9px 0 13px;border-radius:9px;background:var(--line)}
.josla i{display:block;width:62%%;height:100%%;border-radius:9px;
  background:var(--grad)}
.q{margin:0;font-size:14px;color:var(--dim)}
.e{margin:3px 0 13px;font-family:var(--font-h);font-weight:600;font-size:26px;
  color:var(--fg);text-align:center}
.opt{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.opt span{padding:10px 0;border:1.5px solid var(--line);border-radius:11px;
  text-align:center;font-weight:600;font-size:17px}
.opt .ok{border-color:#10B981;background:#D1FAE5;color:#047857}
.zime{position:absolute;top:-22px;right:4px;padding:7px 14px;
  border-radius:var(--r-pill);background:linear-gradient(135deg,#F59E0B,#FBBF24);
  color:#fff;font-weight:700;font-size:12px;letter-spacing:.04em;
  text-transform:uppercase;transform:rotate(6deg);
  box-shadow:0 6px 14px -4px rgba(180,83,9,.6);white-space:nowrap}
</style></head><body>
<div class="fons">
<span style="left:40px;top:28px;font-size:44px">+</span>
<span style="left:170px;top:240px;font-size:34px">%%</span>
<span style="left:30px;top:250px;font-size:30px">÷</span>
<span style="right:52px;top:36px;font-size:40px">=</span>
<span style="right:120px;top:212px;font-size:46px">×</span>
<span style="right:30px;top:140px;font-size:28px">π</span>
</div>
<span class="saite">▶ %(saite)s</span>
<div class="karte">
<span class="zime">★ %(slava)s ★</span>
<div class="augsa"><span>%(uzdevums)s</span><b>12 s</b></div>
<div class="josla"><i></i></div>
<p class="q">%(q)s</p>
<p class="e">4(a + b)</p>
<div class="opt"><span>4a + b</span><span class="ok">4a + 4b</span>
<span>a + 4b</span><span>8ab</span></div>
</div>
</body></html>"""


def lapa(lang):
    with valoda.ar(lang):
        return HTML % {
            "lang": lang, "fonts": FONT_LINK, "root": root_css(),
            "w": PLATUMS, "h": AUGSTUMS, "saite": SAITE[lang],
            "slava": teksts("slava_3"), "uzdevums": teksts("uzdevums", n=2),
            "q": teksts("atver_iekavas")}


def fotografe(html_cels, png_cels):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu",
                    "--hide-scrollbars", "--force-device-scale-factor=%d" % MEROGS,
                    "--window-size=%d,%d" % (PLATUMS, AUGSTUMS),
                    "--virtual-time-budget=5000",
                    "--screenshot=" + png_cels, "file:///" + html_cels],
                   check=True, capture_output=True)


def main():
    mape = os.path.join(SAKNE, "leads")
    for lang in ("en", "lv"):
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False,
                                         encoding="utf-8") as f:
            f.write(lapa(lang))
        png = os.path.join(mape, "facebook_cover_%s.png" % lang)
        fotografe(f.name.replace("\\", "/"), png)
        os.remove(f.name)
        print(png)


if __name__ == "__main__":
    main()
