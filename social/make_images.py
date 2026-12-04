"""Builds the 4:5 LinkedIn images in the deck's colours."""
import base64, io, subprocess, pathlib, qrcode
from qrcode.constants import ERROR_CORRECT_M

HERE = pathlib.Path(__file__).parent
CAS = "https://www.unige.ch/formcont/en/courses/health-data-science"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

def qr_data_uri():
    q = qrcode.QRCode(error_correction=ERROR_CORRECT_M, box_size=10, border=1)
    q.add_data(CAS); q.make(fit=True)
    b = io.BytesIO(); q.make_image(fill_color="#0F5A60", back_color="white").save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
QR = qr_data_uri()
HORIZ = False

# Deck palette (from the summary slides)
# panel tints: grey EDF2F3, teal E2EFF0, green E5F1E9, gold FBF1DC
# labels: teal 0F5A60, green 1F7A4D, gold 8A5A0C ; body 365458 ; card border D3DFE1
TRUST = [
    ("Quick checks", "grey", "", [("🔁", "Run multiple times", "Models are not deterministic"),
                                  ("👥", "Cross-examine", "Ask several models"),
                                  ("📊", "Simple figures and tables", "Visual checks catch wrong numbers"),
                                  ("🔍", "Spot-check", "A few values by hand")]),
    ("Thorough checks", "gold", "", [("📓", "Auditable notebooks", "Read the code, e.g. Quarto, R Markdown"),
                                     ("🧪", "Evals with planted answers", "Known effect in fake data")]),
    ("Fewer errors over time", "green", "", [("💪", "Stronger models", "Fewer errors, check leaderboards"),
                                             ("🧭", "Build familiarity", "Learn where models tend to fail")]),
]
PRIVACY = [
    ("Everyday hygiene", "grey", "for anything you share online", [("✅", "Check it", "Vetted platforms and terms"),
                                                                   ("🧽", "Clean it", "Strip names, IDs, dates"),
                                                                   ("🗑️", "Clear it", "Delete chats when done")]),
    ("Limit what cloud AI keeps", "teal", "", [("🚫", "Opt out", "Not used for training"),
                                               ("⏳", "Temporary chats", "No saved history")]),
    ("Keep it off cloud AI", "green", "data stays with you", [("🎲", "Synthetic data", "AI only sees fake rows"),
                                                              ("💻", "Local models", "Stays on your machine")]),
    ("Your organisation", "gold", "", [("🤝", "Agreements", "Contract terms, data region"),
                                       ("🔒", "Zero retention APIs", "Provider does not store data"),
                                       ("🏢", "Host it yourself", "Open models on own servers")]),
]

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{position:relative;width:%(w)dpx;height:%(h)dpx;font-family:Arial,Helvetica,sans-serif;background:#fff;color:#365458}
.title{font-size:%(tsize)dpx;font-weight:700;color:#0F5A60;line-height:1.15;letter-spacing:-.01em}
.uline{width:74px;height:5px;background:#C28A1E;margin:14px 0 0}
.sub{font-size:19px;color:#657E82;margin-top:10px}
.sh{font-size:%(shsize)dpx;font-weight:700;color:#0F5A60;margin:%(shmt)dpx 0 10px}
.sh span{font-weight:400;color:#657E82;font-size:.72em;margin-left:8px}
.row{display:flex;gap:10px;margin-bottom:10px}
.panel{flex:1;border-radius:14px;padding:10px 10px 10px}
.panel.grey{background:#EDF2F3}.panel.teal{background:#E2EFF0}.panel.green{background:#E5F1E9}.panel.gold{background:#FBF1DC}
.pl{font-size:%(plsize)gpx;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin:2px 4px 7px;color:#0F5A60}
.panel.green .pl{color:#1F7A4D}.panel.gold .pl{color:#8A5A0C}
.pl span{font-weight:400;text-transform:none;letter-spacing:0;color:#657E82;margin-left:8px}
.cards{display:flex;gap:8px}
.card{flex:1;background:#fff;border:1.5px solid #D3DFE1;border-radius:11px;padding:%(cpad)s}
.panel.green .card{border-color:#C6E0CE}.panel.gold .card{border-color:#EAD6AC}
.num{font-size:%(nsize)dpx;font-weight:700;color:#0F5A60}
.panel.gold .num{color:#8A5A0C}
.num i{font-style:normal;font-size:.95em;margin-left:6px}
.ch{font-size:%(chsize)gpx;font-weight:700;color:#0F5A60;margin-top:5px;line-height:1.2}
.cd{font-size:%(cdsize)gpx;margin-top:4px;line-height:1.3}
.card.hz .em{float:right;font-size:%(emsize)dpx;line-height:1;margin:0 0 4px 8px}.card.hz .num{font-size:1em}.card.hz .ch{margin-top:0}
"""

def card(n, e, h, d, desc=True):
    if HORIZ:
        return (f'<div class="card hz"><span class="em">{e}</span><div class="ch"><span class="num">{n}.</span> {h}</div>'
                + (f'<div class="cd">{d}</div>' if desc else '') + '</div>')
    return f'<div class="card"><div class="num">{n}.<i>{e}</i></div><div class="ch">{h}</div>' + (f'<div class="cd">{d}</div>' if desc else '') + '</div>'

def panel(group, start, desc=True):
    name, tint, sub, items = group
    cards = "".join(card(start + i, *it, desc=desc) for i, it in enumerate(items))
    s = f' <span>{sub}</span>' if sub else ''
    return f'<div class="panel {tint}"><div class="pl">{name}{s}</div><div class="cards">{cards}</div></div>', start + len(items)

def stacked(groups, rows, desc=True):
    """rows: list of lists of group indices that share a row."""
    n = 1; out = []
    for r in rows:
        ps = []
        for gi in r:
            p, n = panel(groups[gi], n, desc); ps.append(p)
        out.append('<div class="row">' + "".join(ps) + '</div>')
    return "".join(out)

FOOT_LIGHT = f"""<div class="foot" style="position:absolute;left:%(pad)dpx;right:%(pad)dpx;bottom:%(fb)dpx;display:flex;align-items:center;gap:26px;
 border-top:2px solid #D3DFE1;padding-top:%(fpt)dpx">
 <img src="{QR}" style="width:%(qr)dpx;height:%(qr)dpx">
 <div><div style="font-size:%(f1)dpx;font-weight:700;color:#0F5A60">CAS in Health Data Science · University of Geneva</div>
 <div style="font-size:%(f2)dpx;margin-top:6px">Part-time and fully online: data management, statistics and responsible AI use for health research.</div>
 <div style="font-size:%(f2)dpx;margin-top:6px;color:#8A5A0C;font-weight:700">unige.ch/formcont/en/courses/health-data-science</div></div></div>"""

FOOT_TEAL = f"""<div style="position:absolute;left:0;right:0;bottom:0;height:%(fh)dpx;background:#0F5A60;color:#fff;display:flex;align-items:center;gap:28px;padding:0 %(pad)dpx">
 <img src="{QR}" style="width:%(qr)dpx;height:%(qr)dpx;background:#fff;padding:7px;border-radius:8px">
 <div><div style="font-size:%(f1)dpx;font-weight:700">CAS in Health Data Science · University of Geneva</div>
 <div style="font-size:%(f2)dpx;margin-top:6px;color:#D9E9EA">Part-time and fully online: data management, statistics and responsible AI use for health research.</div>
 <div style="font-size:%(f2)dpx;margin-top:6px;color:#EDCA70;font-weight:700">unige.ch/formcont/en/courses/health-data-science</div></div></div>"""

def page(w, h, css_vars, body):
    css = BASE_CSS % dict(w=w, h=h, **css_vars)
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'

options = {}

# ---- Final design: dark page, short labels, full sectioning; two versions ----
# Each group: (label, tint, [(emoji, title, description), ...])
TRUST3 = [
    ("Quick checks", "grey", [("🔁", "Multiple runs", "Models are not deterministic"),
                              ("👥", "Cross-examine", "Ask several models"),
                              ("📊", "Simple figures", "Visual checks are easy"),
                              ("🔍", "Spot-check", "A few values by hand")]),
    ("Thorough checks", "gold", [("📓", "Notebooks", "e.g. Quarto, Jupyter"),
                                 ("🧪", "Evals", "Known effect in fake data")]),
    ("Fewer errors over time", "green", [("💪", "Better models", "Fewer errors; check leaderboards"),
                                         ("🧭", "Familiarity", "Learn model weak spots")]),
]
PRIV3 = [
    ("Everyday hygiene", "grey", [("✅", "Check it", "Vet platforms; read ToS"),
                                  ("🧽", "Clean it", "Strip identifying info"),
                                  ("🗑️", "Clear it", "Delete data not in use")]),
    ("Limit what cloud AI keeps", "teal", [("🚫", "Opt out", "Disallow training"),
                                           ("⏳", "Temp chats", "No saved history")]),
    ("Keep it off cloud AI", "green", [("🎲", "Synthetic data", "Build analyses on fake data"),
                                       ("💻", "Local models", "AI on your machine")]),
    ("For organisations", "gold", [("🤝", "Agreements", "Privacy-enforcing contracts"),
                                   ("🔒", "ZDR APIs", "Provider does not store data"),
                                   ("🏢", "Self-hosted", "Open models on own servers")]),
]
ROWS_T = [[0], [1, 2]]
ROWS_P = [[0], [1, 2], [3]]

CSS3 = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:#0F5A60;font-family:Arial,Helvetica,sans-serif;color:#365458;
     display:flex;flex-direction:column;padding:24px 28px 0}
.eb{color:#EDCA70;font-weight:700;letter-spacing:.12em;font-size:16px;text-transform:uppercase}
h1{color:#fff;font-size:31px;font-weight:700;white-space:nowrap;margin-top:8px;letter-spacing:-.01em}
h1 b{color:#EDCA70}
.ul{width:84px;height:5px;background:#C28A1E;margin-top:12px;border-radius:2px}
.sh{display:flex;align-items:baseline;gap:14px;margin:0 2px 10px}
.sh .t{font-size:40px;font-weight:700}
.sh .s{font-size:27px;font-weight:600}
.sec{display:flex;flex-direction:column;flex:1 0 auto}
.row{display:flex;flex-grow:1;gap:12px}
.row + .row{margin-top:10px}
.grp{flex:1;display:flex;flex-direction:column}
.lab{font-size:16.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin:0 2px 7px}
.lab.grey,.lab.teal{color:#0F5A60}.lab.green{color:#1F7A4D}.lab.gold{color:#8A5A0C}
.cards{display:flex;gap:10px;flex:1}
.c{flex:1;border-radius:13px;border:1.5px solid}
.em{flex:none;line-height:1}
.h{display:flex;align-items:center;font-size:24px;font-weight:700;color:#0F5A60;line-height:1.12}
.d{margin-top:8px;line-height:1.25}
.foot{margin-top:auto;display:flex;align-items:center;gap:24px;padding:12px 4px 20px;color:#fff}
.foot img{width:108px;height:108px;background:#fff;padding:6px;border-radius:9px}
.foot .course-title{font-size:23px}
.foot .course-detail{font-size:16.5px;margin-top:6px}
"""
# Version A: white section rectangles; group labels above tinted cards
CSS_A = """
h1{font-size:36px}
.sec{background:#fff;border-radius:22px;padding:18px 18px 20px;margin-top:18px}
.c{min-width:0;padding:16px 12px}
.h{gap:7px}
.em{font-size:25px}
.d{font-size:22px}
.row + .row{margin-top:14px}
.lab{margin-bottom:9px}
.sh .t{color:#0F5A60}.sh .s{color:#365458}
.c.grey{background:#EDF2F3;border-color:#D3DFE1}.c.teal{background:#E2EFF0;border-color:#C3DCDF;padding-inline:10px}
.c.green{background:#E5F1E9;border-color:#C6E0CE}.c.gold{background:#FBF1DC;border-color:#EAD6AC}
.grp.teal + .grp.green .c:first-child{flex-grow:1.14}
"""
# Version B: no white rectangles; slide-style tinted group panels with white cards on the dark page
CSS_B = """
h1{font-size:36px}
.sec{margin-top:20px}
.sh{align-items:center;gap:14px;margin-bottom:14px}
.sh .t{font-size:36px;color:#fff}
.sh .s{font-size:25px;color:#CFE3E3;border-left:3px solid #C28A1E;padding-left:14px}
.grp{border-radius:16px;padding:12px 10px}
.grp.grey{background:#EDF2F3}.grp.teal{background:#E2EFF0}.grp.green{background:#E5F1E9}.grp.gold{background:#FBF1DC}
.lab{font-size:17px;margin:2px 4px 9px}
.c{background:#fff;border-color:#D3DFE1;padding:18px 12px 20px}
.h{gap:8px;white-space:nowrap}
.em{font-size:32px}
.d{font-size:21px}
.grp.green .c{border-color:#C6E0CE}.grp.gold .c{border-color:#EAD6AC}
.row + .row{margin-top:16px}
.foot{padding-top:20px}
"""
CSS_LARGE = """
body{padding:18px 18px 0}
.eb{font-size:17px}
h1{font-size:49px;line-height:1.02;margin-top:8px}
h1 b{display:block}
.ul{margin-top:9px}
.sec{margin-top:12px}
.sh{gap:11px;margin-bottom:8px}
.sh .t{font-size:43px}
.sh .s{font-size:30px}
.row{gap:8px}
.row + .row{margin-top:9px}
.lab{font-size:19px;letter-spacing:.045em;margin-bottom:6px}
.cards{gap:7px}
.c{min-width:0;padding:10px 8px}
.c.teal{padding-inline:8px}
.h{font-size:28px;gap:5px;white-space:normal}
.em{font-size:24px}
.d{font-size:26px;line-height:1.12;margin-top:5px}
.grp.teal .c:last-child{flex-grow:1.13}
.grp.teal + .grp.green .c:first-child{flex-grow:1.36}
.foot{padding:10px 0 12px;gap:14px}
.foot img{width:90px;height:90px}
.foot .course-title{font-size:25px}
.foot .course-detail{font-size:18px;margin-top:3px}
"""
CSS_A_LARGE = ".sec{padding:10px;border-radius:16px}"
CSS_B_LARGE = ".grp{padding:7px;border-radius:12px}.sh .s{padding-left:11px}"
CSS_B_MEDIUM = """
body{padding:21px 22px 0}
h1{font-size:46px;line-height:1.07;letter-spacing:-.018em}
h1 b{display:inline}
.sec{margin-top:16px}
.sh{margin-bottom:10px}
.sh .t{font-size:39px}
.sh .s{font-size:28px}
.row + .row{margin-top:12px}
.grp{padding:9px}
.lab{font-size:18px;margin-bottom:7px}
.c{padding:14px 9px}
.c.teal{padding-inline:9px}
.h{font-size:26px;gap:6px}
.d{font-size:24px;line-height:1.18;margin-top:6px}
.foot{padding:13px 0 16px}
.foot img{width:96px;height:96px}
"""

def c3(tint, e, h, d):
    return (f'<div class="c {tint}"><div class="h"><span class="em">{e}</span><span>{h}</span></div>'
            f'<div class="d">{d}</div></div>')
def section(title, sub, groups, rows, *, group_weights=None):
    group_weights = group_weights or {}
    out = []
    for r in rows:
        gs = []
        for gi in r:
            lab, tint, items = groups[gi]
            cards = "".join(c3(tint, *item) for item in items)
            weight = group_weights.get(gi, len(items))
            gs.append(f'<div class="grp {tint}" style="flex:{weight}"><div class="lab {tint}">{lab}</div><div class="cards">{cards}</div></div>')
        out.append('<div class="row">' + "".join(gs) + '</div>')
    return f'<div class="sec"><div class="sh"><span class="t">{title}</span><span class="s">{sub}</span></div>{"".join(out)}</div>'
def page3(extra, *, title_accent="Trust and Privacy Checklist"):
    body = f"""<div class="eb">Summary from our CAS in Health Data Science session</div>
<h1>AI Agents in Health Research: <b>{title_accent}</b></h1><div class="ul"></div>
{section("Trust", "8 strategies for checking agent work", TRUST3, ROWS_T)}
{section("Privacy", "10 strategies for protecting your data", PRIV3, ROWS_P, group_weights={2: 3})}
<div class="foot"><img src="{QR}"><div>
<div class="course-title" style="font-weight:700">CAS in Health Data Science · University of Geneva</div>
<div class="course-detail" style="color:#D9E9EA">Part-time and fully online: data management, statistics and responsible AI use for health research.</div>
<div class="course-detail" style="color:#EDCA70;font-weight:700">unige.ch/formcont/en/courses/health-data-science</div></div></div>"""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS3}{extra}</style></head><body>{body}</body></html>'
options["4x5_A"] = (1080, 1350, page3(CSS_A))
options["4x5_B"] = (1080, 1350, page3(CSS_B))
options["4x5_A_large_text"] = (1080, 1350, page3(CSS_A + CSS_LARGE + CSS_A_LARGE))
options["4x5_B_large_text"] = (1080, 1350, page3(CSS_B + CSS_LARGE + CSS_B_LARGE))
options["4x5_B_medium_text"] = (1080, 1350, page3(CSS_B + CSS_LARGE + CSS_B_LARGE + CSS_B_MEDIUM,
                                               title_accent="Trust and Privacy"))

def render(version):
    w, h, html = options[version]
    source = HERE / f"linkedin_{version}.html"
    source.write_text(html)
    try:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                        f"--window-size={w},{h}", "--virtual-time-budget=3000",
                        f"--screenshot={HERE / f'linkedin_{version}.png'}", source.resolve().as_uri()], check=True)
    finally:
        source.unlink()


if __name__ == "__main__":
    for version in options:
        render(version)
