"""The two yes pages of a build, the spec page (Gate A) and the proof page (Gate B), in one look.

The look is the talk's: white page, thick ink outlines, bold heads, soft clay washes, value pills.
The kit's brand/ folder gives the fonts (DM Sans, Inter), one clay object and the lockup. Each page
carries them inside itself (data URLs): it opens the same in any browser, offline, as one file.
Without brand/ (a part copy of the kit) a page falls back to the system font and shows no picture.
Standard library only.
"""
import base64
import html
from pathlib import Path

# The font files a page carries: the heads in DM Sans, the body in Inter (normal and bold).
FONTS = [("DM Sans", "400 800", "DMSans-Variable-latin.woff2"),
         ("Inter", "400", "Inter-Regular.woff2"),
         ("Inter", "700", "Inter-Bold.woff2")]
LOCKUP = "logos/lockup-512.png"

CSS = """
:root{--ink:#111111;--body:#333333;--muted:#5c5c5c;--line:#d8d5cc;--sand:#efece4;--sun:#f4ead0;--sage:#dcebe6;
  --rose:#f3e7e2;--teal:#015870;--deep:#a8534f;
  --head:"DM Sans",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  --text:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
*{box-sizing:border-box}
html{background:#ffffff}
body{margin:0;color:var(--ink);font-family:var(--text);font-size:17px;line-height:1.45}
h1,h2,h3,p,ol,ul{margin:0;padding:0}
.page{max-width:1320px;margin:0 auto;padding:28px 36px 30px}
.top{display:flex;align-items:baseline;justify-content:space-between;gap:20px;flex-wrap:wrap}
.kicker{font-family:var(--head);font-weight:700;font-size:15px;color:var(--muted)}
.made{font-size:14px;color:var(--muted)}
h1{font-family:var(--head);font-weight:800;font-size:clamp(30px,3.4vw,44px);line-height:1.08;letter-spacing:-1.2px;margin-top:4px}
.does{font-family:var(--head);font-weight:500;font-size:clamp(19px,1.8vw,24px);line-height:1.3;color:var(--body);margin-top:10px;max-width:60ch}
h2{font-family:var(--head);font-weight:700;font-size:19px;line-height:1.3;letter-spacing:-.2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.flow{list-style:none;display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));column-gap:34px;row-gap:22px;margin-top:22px}
.flow li{position:relative;border:3px solid var(--ink);border-radius:18px;padding:14px 16px 16px;background:var(--sage);min-height:118px}
.flow li.first{background:var(--sand)}
.flow li.last{background:var(--sun)}
.flow li::before{content:"\\2192";position:absolute;left:-29px;top:50%;transform:translateY(-50%);font-family:var(--head);font-weight:700;font-size:24px}
.flow li.rowstart::before{content:none}
.flow .n{font-family:var(--head);font-weight:700;font-size:14px;color:var(--muted)}
.flow h3{font-family:var(--head);font-weight:700;font-size:19px;line-height:1.3;margin-top:2px}
.flow p.t{font-size:15px;line-height:1.35;color:var(--body);margin-top:6px}
.cols{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:22px;margin-top:22px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:22px}
.box{border:2px solid var(--line);border-radius:18px;padding:18px 20px}
.box ul,.box ol{list-style:none;margin-top:10px;display:grid;gap:9px}
.box li{display:grid;grid-template-columns:auto 1fr;gap:10px;align-items:baseline;font-size:16px;color:var(--body)}
.val{font-family:var(--head);font-weight:700;color:var(--ink);background:var(--sun);border-radius:8px;padding:1px 9px;white-space:nowrap;min-width:92px;text-align:center}
.val.out{background:var(--rose)}.val.ok{background:var(--sage)}
.check{font-family:var(--head);font-weight:800;color:var(--teal)}
.no{font-family:var(--head);font-weight:800;color:var(--deep)}
.eye{font-family:var(--head);font-weight:800;color:var(--ink)}
.tally{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}
.tally span{font-family:var(--head);font-weight:700;font-size:15px;border-radius:999px;padding:3px 12px;background:var(--sand)}
.tally .moved{background:var(--sage)}.tally .review{background:var(--sun)}.tally .out{background:var(--rose)}
.yes{border:3px solid var(--ink);background:var(--sage)}
.yes .ask{font-family:var(--head);font-weight:700;font-size:21px;line-height:1.3;margin-top:10px}
.yes p.small{font-size:15px;color:var(--body);margin-top:10px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px;margin-top:22px}
.stat{border:3px solid var(--ink);border-radius:18px;padding:12px 16px;background:var(--sand)}
.stat.ok{background:var(--sage)}.stat.bad{background:var(--rose)}
.stat b{display:block;font-family:var(--head);font-weight:800;font-size:26px;letter-spacing:-.5px}
.stat span{font-size:14px;color:var(--body)}
details{margin-top:22px}
summary{font-family:var(--head);font-weight:700;cursor:pointer}
table{border-collapse:collapse;width:100%;margin-top:10px;font-size:15px}
td,th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left}
td.bad{color:var(--deep);font-weight:700}
img{max-width:100%;border:2px solid var(--line);border-radius:18px;margin-top:10px}
.hero{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:28px;align-items:center}
img.clay{width:150px;border:0;border-radius:0;margin:0;transform:rotate(-6deg);filter:drop-shadow(0 10px 12px rgba(17,17,17,.16))}
.foot{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap;margin-top:22px;padding-top:14px;border-top:2px solid var(--line);font-size:14px;color:var(--muted)}
.foot p{max-width:80ch}
img.lockup{height:30px;width:auto;border:0;border-radius:0;margin:0}
@media (max-width:1000px){
  .flow{grid-template-columns:1fr;row-gap:26px}
  .flow li{min-height:0}
  .flow li::before,.flow li.rowstart::before{content:"\\2193";left:50%;top:-27px;transform:translateX(-50%)}
  .flow li.first::before{content:none}
  .cols,.two{grid-template-columns:1fr}
  .page{padding:22px 18px 28px}
  img.clay{width:96px}
}
"""


def esc(v):
    return html.escape(str(v), quote=True)


class Brand:
    """The kit's brand/ folder, read once a page. Every part is empty when the folder is missing."""

    def __init__(self, root=None):
        self.dir = Path(root) / "brand" / "assets" if root else None

    def data(self, rel, mime):
        f = self.dir / rel if self.dir else None
        if not f or not f.is_file():
            return ""
        return "data:%s;base64,%s" % (mime, base64.b64encode(f.read_bytes()).decode("ascii"))

    def fonts(self):
        out = []
        for family, weight, name in FONTS:
            url = self.data("fonts/" + name, "font/woff2")
            if url:
                out.append("@font-face{font-family:\"%s\";font-style:normal;font-weight:%s;font-display:swap;"
                           "src:url(%s) format(\"woff2\")}" % (family, weight, url))
        return "\n".join(out)


def head(title, brand=None):
    fonts = brand.fonts() if brand else ""
    return ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>%s</title>\n<style>%s\n%s</style>\n</head>\n<body>\n<main class=\"page\">\n"
            % (esc(title), fonts, CSS))


def tail(foot, brand=None):
    logo = brand.data(LOCKUP, "image/png") if brand else ""
    mark = "<img class=\"lockup\" src=\"%s\" alt=\"The Kiln, a 2X company\">" % logo if logo else ""
    return "<footer class=\"foot\"><p>%s</p>%s</footer>\n</main>\n</body>\n</html>\n" % (esc(foot), mark)


def top(kicker, name, does, made="", brand=None, clay=""):
    """The page top. clay: one picture name from brand/assets/clay (one clay object a page)."""
    art = brand.data("clay/%s.png" % clay, "image/png") if brand and clay else ""
    text = ("<div class=\"top\"><p class=\"kicker\">%s</p><p class=\"made\">%s</p></div>\n<h1>%s</h1>\n"
            "<p class=\"does\">%s</p>\n" % (esc(kicker), esc(made), esc(name), esc(does)))
    if not art:
        return text
    return "<header class=\"hero\"><div>%s</div><img class=\"clay\" src=\"%s\" alt=\"\"></header>\n" % (text, art)


def flow_cols(n):
    """Boxes a row: all in one row up to five, else two rows."""
    return n if n <= 5 else (n + 1) // 2


def flow(steps):
    """steps: (title, text) pairs. One box each, with an arrow from the box before."""
    if not steps:
        return ""
    cols = flow_cols(len(steps))
    out = ["<h2 class=\"sr\">How it flows</h2>", "<ol class=\"flow\" style=\"--cols:%d\" aria-label=\"How it flows, in %d steps\">" % (cols, len(steps))]
    for i, (title, text) in enumerate(steps):
        cls = (["first"] if i == 0 else []) + (["last"] if i == len(steps) - 1 else []) + \
              (["rowstart"] if i % cols == 0 else [])
        out.append("<li class=\"%s\"><p class=\"n\">Step %d</p><h3>%s</h3>%s</li>" % (
            " ".join(cls), i + 1, esc(title), "<p class=\"t\">%s</p>" % esc(text) if text else ""))
    return "\n".join(out) + "</ol>\n"


def box(title, items, mark="", cls="", extra=""):
    """A box with a list. mark: 'check', 'no', 'eye' (numbers), or 'val' (items are (pill, text, tone))."""
    if not items and not extra:
        return ""
    rows = []
    for i, it in enumerate(items, 1):
        if mark == "val":
            pill, text, tone = it
            rows.append("<li><span class=\"val %s\">%s</span><span>%s</span></li>" % (esc(tone), esc(pill), esc(text)))
        else:
            sign = {"check": "&#10003;", "no": "&#10005;", "eye": str(i)}.get(mark, "&bull;")
            rows.append("<li><span class=\"%s\">%s</span><span>%s</span></li>" % (mark or "eye", sign, esc(it)))
    return "<section class=\"box %s\"><h2>%s</h2><ul>%s</ul>%s</section>\n" % (cls, esc(title), "".join(rows), extra)


def tally(counts):
    """counts: (status, n) pairs, from the files."""
    if not counts:
        return ""
    return "<div class=\"tally\">%s</div>" % "".join(
        "<span class=\"%s\">%d %s</span>" % (esc(k), n, esc(k)) for k, n in counts)


def yes_box(title, ask, notes):
    return ("<section class=\"box yes\"><h2>%s</h2><p class=\"ask\">%s</p>%s</section>\n"
            % (esc(title), esc(ask), "".join("<p class=\"small\">%s</p>" % esc(n) for n in notes)))


def stats(items):
    """items: (value, label, tone) with tone ok, bad or ''."""
    return "<div class=\"stats\">%s</div>\n" % "".join(
        "<div class=\"stat %s\"><b>%s</b><span>%s</span></div>" % (esc(t), esc(v), esc(k)) for v, k, t in items)
