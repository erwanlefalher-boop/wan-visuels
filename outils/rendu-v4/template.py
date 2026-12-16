"""Gabarit HTML des carrousels WAN (1080 x 1350), fidèle à la série v3."""
import html, os

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

CSS = """
@font-face{font-family:SG;src:url('%(a)s/sg-latin.woff2') format('woff2');font-weight:300 700;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;}
@font-face{font-family:SG;src:url('%(a)s/sg-latinext.woff2') format('woff2');font-weight:300 700;}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{background:#13110f url('%(a)s/bg.png');font-family:SG,sans-serif;color:#ECE6D9;position:relative;-webkit-font-smoothing:antialiased}
.wrap{position:absolute;left:85px;right:84px;top:0;bottom:0}
.hdr{position:absolute;top:71px;left:0;right:0;height:70px;border-bottom:1px solid #2c2823}
.hdr img{height:42px;display:block}
.hdr .lab{position:absolute;right:0;top:12px;font-size:21px;letter-spacing:.2em;color:#B1ADA6;text-transform:uppercase;font-weight:500}
.kick{color:#D0682F;font-size:20px;letter-spacing:.16em;text-transform:uppercase;font-weight:500}
.cover .kick{margin-top:252px}
.cover h1{font-size:112px;line-height:1.08;font-weight:700;text-transform:uppercase;margin-top:44px;letter-spacing:-.005em}
.dots{height:4px;margin:30px 0 34px;background-image:radial-gradient(circle,#D0682F 1.6px,transparent 1.9px);background-size:10px 4px;background-repeat:repeat-x}
.lede{font-size:39px;line-height:1.45;color:#B5AE9C;font-weight:400}
.foot{position:absolute;left:0;bottom:104px;font-size:19px;letter-spacing:.18em;color:#B1ADA6;text-transform:uppercase;font-weight:500}
.inner .kick{margin-top:212px}
.inner h2{font-size:68px;line-height:1.1;font-weight:700;text-transform:uppercase;margin-top:18px}
.big{font-size:104px;line-height:1.05;font-weight:600;letter-spacing:-.01em}
.bigtxt{font-size:36px;line-height:1.45;color:#B5AE9C;margin-top:6px}
.p{font-size:38px;line-height:1.48;color:#E4DED1;margin-top:26px}
.p:first-child{margin-top:0}
.note{position:absolute;left:0;right:0;bottom:104px;font-size:21px;line-height:1.45;color:#8f897e}
.list{margin-top:24px;border-top:1px solid #2c2823}
.li{display:flex;gap:30px;padding:26px 0 28px;border-bottom:1px solid #2c2823}
.li .n{color:#D0682F;font-size:22px;width:40px;flex:none;padding-top:8px}
.li .t{font-size:36px;font-weight:600;line-height:1.25}
.li .d{font-size:29px;line-height:1.42;color:#B5AE9C;margin-top:8px}
.bars{margin-top:44px}
.bar{margin-bottom:30px}
.bar .bl{font-size:20px;letter-spacing:.12em;text-transform:uppercase;color:#B1ADA6;margin-bottom:10px;font-weight:500}
.bar .row{display:flex;align-items:center;gap:18px}
.bar .fill{height:68px;background:#6b4a33}
.bar .fill.hi{background:#D0682F}
.bar .fill.lo{background:#3d4a39}
.bar .v{font-size:44px;font-weight:600;white-space:nowrap}
.src{margin-top:40px}
.src p{font-size:25px;line-height:1.5;color:#E4DED1;margin-bottom:30px}
.src p.lbl{font-size:20px;color:#8f897e;letter-spacing:.14em;text-transform:uppercase;margin-bottom:12px}
.end .logo{margin-top:330px;width:540px}
.end .tag{font-size:22px;letter-spacing:.2em;color:#B1ADA6;margin-top:30px;font-weight:500}
.end .dots{margin:34px 0 30px}
.end .line{font-size:37px;line-height:1.5}
.end .cta{font-size:29px;color:#B5AE9C;margin-top:22px;line-height:1.45}
.end .slogan{position:absolute;left:-4px;bottom:98px;width:440px}
.end .handle{position:absolute;right:0;bottom:120px;font-size:21px;letter-spacing:.2em;color:#B1ADA6;font-weight:500}
.q{margin-top:110px;position:relative}
.q .mark{font-size:170px;line-height:.6;color:#D0682F;font-weight:700;height:70px}
.q .txt{font-size:56px;line-height:1.36;font-weight:500;margin-top:24px}
.q .who{margin-top:56px;font-size:34px;font-weight:600}
.q .role{font-size:27px;color:#B5AE9C;margin-top:6px;line-height:1.4}
.pill{display:inline-block;margin-top:36px;border:1.5px solid #D0682F;color:#D0682F;font-size:19px;letter-spacing:.14em;text-transform:uppercase;padding:10px 16px;border-radius:4px;font-weight:500}
.ctab{margin-top:40px;border:1.5px solid #D0682F;border-radius:6px;padding:26px 30px;font-size:34px;font-weight:600;text-align:center;letter-spacing:.06em;text-transform:uppercase}
"""


def e(s):
    return html.escape(s, quote=False)


def header(label, i, n):
    return (f'<div class="hdr"><img src="{ASSETS}/logo-small.png">'
            f'<div class="lab">{e(label)} &nbsp;·&nbsp; {i:02d}/{n:02d}</div></div>')


def slide_html(post, s, i, n):
    t = s["type"]
    body = header(post["label"], i, n)
    cls = "inner"
    if t == "cover":
        cls = "cover"
        body += f'<div class="kick">{e(s["kicker"])}</div><h1>{s["title"]}</h1><div class="dots"></div>'
        body += f'<div class="lede">{e(s["lede"])}</div>'
        body += f'<div class="foot">{e(post["foot"])}</div>'
    elif t == "end":
        cls = "end"
        body += f'<img class="logo" src="{ASSETS}/logo-big.png"><div class="tag">COACHING SCIENTIFIQUE · CYCLISME</div><div class="dots"></div>'
        body += f'<div class="line">{e(s["line"])}</div>'
        if s.get("cta"):
            body += f'<div class="cta">{e(s["cta"])}</div>'
        body += f'<img class="slogan" src="{ASSETS}/slogan.png"><div class="handle">@WANCOACHING</div>'
    else:
        body += f'<div class="kick">{e(s["kicker"])}</div>'
        if s.get("title"):
            body += f'<h2>{s["title"]}</h2>'
        if t == "stat":
            body += '<div class="dots"></div>'
            body += f'<div class="big">{e(s["big"])}</div><div class="bigtxt">{e(s["bigtxt"])}</div>'
            for p in s.get("paras", []):
                body += f'<div class="p">{e(p)}</div>'
        elif t == "text":
            body += '<div class="dots"></div>'
            for p in s["paras"]:
                body += f'<div class="p">{e(p)}</div>'
        elif t == "list":
            body += '<div class="list">'
            for k, (a, b) in enumerate(s["items"], 1):
                body += f'<div class="li"><div class="n">{k:02d}</div><div><div class="t">{e(a)}</div><div class="d">{e(b)}</div></div></div>'
            body += '</div>'
        elif t == "bars":
            mx = max(b[1] for b in s["bars"])
            body += '<div class="bars">'
            for lab, val, disp, kind in s["bars"]:
                w = int(640 * val / mx)
                body += f'<div class="bar"><div class="bl">{e(lab)}</div><div class="row"><div class="fill {kind}" style="width:{w}px"></div><div class="v">{e(disp)}</div></div></div>'
            body += '</div>'
        elif t == "quote":
            body += f'<div class="q"><div class="mark">“</div><div class="txt">{e(s["quote"])}</div>'
            body += f'<div class="who">{e(s["who"])}</div><div class="role">{e(s["role"])}</div></div>'
            body += f'<div class="pill">Témoignage · pas une étude</div>'
        elif t == "sources":
            body += '<div class="src">'
            for r in s["refs"]:
                if r.startswith("§"):
                    body += f'<p class="lbl">{e(r[1:])}</p>'
                else:
                    body += f'<p>{e(r)}</p>'
            body += '</div>'
        elif t == "cta":
            body += '<div class="dots"></div>'
            for p in s.get("paras", []):
                body += f'<div class="p">{e(p)}</div>'
            body += f'<div class="ctab">{e(s["button"])}</div>'
        if s.get("note"):
            body += f'<div class="note">{e(s["note"])}</div>'
    return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{CSS % {"a": ASSETS}}</style></head>'
            f'<body class="{cls}"><div class="wrap">{body}</div></body></html>')
