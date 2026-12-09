#!/usr/bin/env python3
"""
Social share images (Open Graph) for every page.

Run from the project root:   python3 _build/og.py      then   python3 _build/build.py

Writes assets/img/og/<page>.jpg (1200x630) for the home page, each calculator, the rates
page, the guides hub and each guide, plus the site-wide fallback assets/img/og.jpg.
build.py points each page's og:image at its own picture when the file exists.

Needs Google Chrome (renders the picture) and macOS `sips` (turns it into a small JPEG).
Run it again only when you add a page or change a title; the images are committed.
"""
import html, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build  # noqa: E402  (main() doesn't run on import)

ROOT = build.ROOT
OUT = os.path.join(ROOT, "assets", "img", "og")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
e = html.escape

TEMPLATE = """<!DOCTYPE html><html data-theme="light"><head><meta charset="utf-8">
<link rel="stylesheet" href="{css}">
<style>
html,body{{margin:0;width:1200px;height:630px;overflow:hidden;background:var(--paper)}}
.og{{position:relative;width:1200px;height:630px;padding:72px 80px;box-sizing:border-box;display:flex;flex-direction:column}}
.og::before{{content:"";position:absolute;inset:0;background-image:var(--guilloche-img);background-size:420px 210px;opacity:.9}}
.og>*{{position:relative}}
.brand{{font-size:44px;gap:20px}} .brand svg{{width:72px;height:72px}}
.kicker{{margin-top:auto;font:700 30px/1.2 var(--f-body);color:var(--marigold-text);letter-spacing:.01em}}
h1{{font-size:{size}px;line-height:1.04;margin:14px 0 0;color:var(--text);max-width:1000px;letter-spacing:-.03em}}
.sub{{margin-top:auto;font:600 28px/1.3 var(--f-body);color:var(--ink)}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:12px;background:var(--marigold)}}
</style></head><body><div class="og">
<div class="brand">{logo}<span>Rupify</span></div>
<div class="kicker">{kicker}</div>
<h1>{title}</h1>
<div class="sub">{sub}</div>
<div class="bar"></div>
</div></body></html>"""


def pages():
    yield "home", "Free finance calculators for India", "Know the number before you sign.", \
        "SIP, EMI, FD, PPF, retirement and income tax, in lakh and crore"
    group_of = {s: g for g, _, _, items in build.GROUPS for s, _, _ in items}
    for c in build.CALCS:
        yield c["slug"], group_of.get(c["slug"], c.get("group", "Calculator")), c["h1"], \
            "Free · No sign-up · Nothing you type leaves your browser"
    yield "interest-rates", "Updated after every RBI policy", "Latest interest rates in India", \
        "Repo, FD, PPF, small savings and loan rates, with sources"
    yield "guides", "Money guides", "Plain-language guides to SIPs, loans and tax", \
        "Worked examples you can rerun in our calculators"
    for gd in build.GUIDES:
        yield "guides--" + gd["slug"], f"Guide · {gd['minutes']}-minute read", gd["title"], \
            "Worked examples in rupees, lakh and crore"


def render(name, kicker, title, sub, tmp):
    size = 92 if len(title) <= 28 else 80 if len(title) <= 44 else 66
    page = TEMPLATE.format(css="file://" + os.path.join(ROOT, "assets", "css", "site.css"),
                           logo=build.LOGO, kicker=e(kicker), title=e(title), sub=e(sub), size=size)
    src = os.path.join(tmp, name + ".html")
    png = os.path.join(tmp, name + ".png")
    with open(src, "w", encoding="utf-8") as f:
        f.write(page)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--force-device-scale-factor=1", "--window-size=1200,630", "--virtual-time-budget=3000",
                    "--screenshot=" + png, "file://" + src], check=True, capture_output=True)
    jpg = os.path.join(OUT, name + ".jpg")
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82", png, "--out", jpg],
                   check=True, capture_output=True)
    return jpg


def main():
    if not os.path.exists(CHROME):
        sys.exit("Google Chrome not found. Set CHROME=/path/to/chrome and run again.")
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp()
    try:
        n = 0
        for name, kicker, title, sub in pages():
            render(name, kicker, title, sub, tmp)
            n += 1
        shutil.copyfile(os.path.join(OUT, "home.jpg"), os.path.join(ROOT, "assets", "img", "og.jpg"))
        print("Made %d share images in assets/img/og/" % n)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
