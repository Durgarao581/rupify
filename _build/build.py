#!/usr/bin/env python3
"""
Rupify site builder.

Run from the project root:   python3 _build/build.py

It writes every page (index.html, sip-calculator/index.html, ...), sitemap.xml,
robots.txt and the rates page from data/rates.json. Edit settings in CONFIG below.
No packages needed: plain Python 3.8+.
"""
import json, os, re, html, datetime, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ----------------------------------------------------------------------------
# CONFIG — change these before going live
# ----------------------------------------------------------------------------
CONFIG = {
    "site_url": "https://www.rupify.co.in",          # your domain, no trailing slash
    "site_name": "Rupify",
    "tagline": "Free finance calculators and the latest loan and deposit rates for India",
    "contact_email": "hello@rupify.co.in",            # shown on Contact page
    "form_endpoint": "https://formsubmit.co/hello@rupify.co.in",  # contact form delivery (FormSubmit)
    "adsense_client": "",                           # e.g. ca-pub-1234567890123456 (adds the AdSense script + verification tag)
    "ga4_id": "G-CHG3RG6S2B",                                 # optional Google Analytics 4 id, e.g. G-XXXXXXX
    "owner": "Rupify Team",                         # shown on the About and Contact pages and as the guides' author
    "city": "Hyderabad, India",
}

from content import PAGES_CONTENT, FAQS, FAQ_LINKS  # noqa: E402
from guides import GUIDES  # noqa: E402

import hashlib


def ver(rel):
    """Short content hash so browsers fetch a fresh copy whenever a file changes."""
    with open(os.path.join(ROOT, rel), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


RATES = json.load(open(os.path.join(ROOT, "data", "rates.json"), encoding="utf-8"))
TODAY = datetime.date.today()
e = html.escape

# Pages carry these placeholders where their "last updated" date goes. When the page is
# written, the date is taken from _build/lastmod.json, and it only moves to today when the
# page's actual content changes (see stamp()). That keeps sitemap and article dates honest.
MOD_ISO, MOD_HUMAN = "@@MOD_ISO@@", "@@MOD_HUMAN@@"
LASTMOD_FILE = os.path.join(ROOT, "_build", "lastmod.json")

# When a calculator's numbers and rules were last checked against their sources. If that is later
# than the last content change, the page says "Reviewed <date>" instead of "Updated <date>".
# The sitemap keeps the real last-change date. Change a date only after checking the page.
REVIEWED = dict.fromkeys((
    "sip-calculator", "step-up-sip-calculator", "lumpsum-calculator", "swp-calculator",
    "personal-loan-emi-calculator", "car-loan-emi-calculator", "loan-prepayment-calculator",
    "income-tax-calculator", "epf-calculator", "nps-calculator", "gratuity-calculator",
    "retirement-calculator"), "2027-01-02")


def human(d):
    return f"{d.day} {d.strftime('%B %Y')}"


def og_image(slug):
    """Per-page social image made by _build/og.py, else the site-wide one."""
    name = (slug or "home").replace("/", "--") + ".jpg"
    if os.path.exists(os.path.join(ROOT, "assets", "img", "og", name)):
        return CONFIG["site_url"] + "/assets/img/og/" + name
    return CONFIG["site_url"] + "/assets/img/og.jpg"

# ----------------------------------------------------------------------------
# Navigation groups (used by header menu, home page and footer)
# ----------------------------------------------------------------------------
GROUPS = [
    ("Grow your money", "mari", "Plan investments and see what they become.", [
        ("sip-calculator", "SIP calculator", "Monthly investing"),
        ("step-up-sip-calculator", "Step-up SIP calculator", "SIP that rises yearly"),
        ("lumpsum-calculator", "Lumpsum calculator", "One-time investment"),
        ("fd-calculator", "FD calculator", "Fixed deposit"),
        ("rd-calculator", "RD calculator", "Recurring deposit"),
        ("ppf-calculator", "PPF calculator", "Tax-free, 15 years"),
        ("sukanya-samriddhi-calculator", "Sukanya Samriddhi calculator", "For your daughter"),
        ("swp-calculator", "SWP calculator", "Monthly income from savings"),
    ]),
    ("Borrow wisely", "ink", "Know the EMI and the real cost before you sign.", [
        ("home-loan-emi-calculator", "Home loan EMI", "Up to 30 years"),
        ("personal-loan-emi-calculator", "Personal loan EMI", "Up to 7 years"),
        ("car-loan-emi-calculator", "Car loan EMI", "Up to 7 years"),
        ("loan-prepayment-calculator", "Loan prepayment", "Save on interest"),
    ]),
    ("Plan retirement", "leaf", "See what you'll have, and what you need, to stop working.", [
        ("retirement-calculator", "Retirement / FIRE calculator", "How much you need"),
        ("epf-calculator", "EPF calculator", "Provident fund"),
        ("nps-calculator", "NPS calculator", "Pension and lump sum"),
        ("gratuity-calculator", "Gratuity calculator", "New labour code"),
    ]),
    ("Pay the right tax", "ink", "Compare both regimes in a minute.", [
        ("income-tax-calculator", "Income tax calculator", "FY 2026-27"),
        ("in-hand-salary-calculator", "In hand salary calculator", "CTC to monthly pay"),
        ("interest-rates", "Latest interest rates", "Repo, FD, PPF, loans"),
    ]),
]

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#1E2A78"/>'
        '<path d="M10 9.5h12M10 13.5h12M10 9.5h3.5a4.5 4.5 0 0 1 0 9H10l9 6.5" fill="none" stroke="#FFB81F" '
        'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ICON = {
    "sun": '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    "moon": '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "chev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>',
    "share": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>',
    "pdf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>',
    "reset": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5"/></svg>',
}


def url(slug):
    return CONFIG["site_url"] + "/" + (slug + "/" if slug else "")


# ----------------------------------------------------------------------------
# Layout
# ----------------------------------------------------------------------------
def head(p, prefix):
    title = p["title"]
    desc = p["desc"]
    canon = url(p["slug"])
    ld = p.get("ld", [])
    extra = ""
    if CONFIG["adsense_client"]:
        extra += ('<meta name="google-adsense-account" content="%s">\n'
                  '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>\n'
                  % (CONFIG["adsense_client"], CONFIG["adsense_client"]))
    if CONFIG["ga4_id"] or CONFIG["adsense_client"]:
        # Google consent mode: nothing is stored until the visitor accepts the cookie notice
        # (core.js shows it and sends the update). Must run before any Google tag.
        extra = ('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
                 'var c;try{c=localStorage.getItem("rupify-consent")}catch(e){}c=c==="yes"?"granted":"denied";'
                 'gtag("consent","default",{analytics_storage:c,ad_storage:c,ad_user_data:c,ad_personalization:c,wait_for_update:500});</script>\n') + extra
    if CONFIG["ga4_id"]:
        extra += ('<script async src="https://www.googletagmanager.com/gtag/js?id={0}"></script>\n'
                  '<script>gtag("js",new Date());gtag("config","{0}");</script>\n').format(CONFIG["ga4_id"])
    lds = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False) for x in ld)
    robots = '<meta name="robots" content="noindex">\n' if p.get("noindex") else ""
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{robots}<meta property="og:type" content="website">
<meta property="og:site_name" content="{CONFIG['site_name']}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_image(p['slug'])}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1E2A78" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0D1230" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{prefix}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{prefix}site.webmanifest">
<link rel="preload" href="{prefix}assets/fonts/manrope-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/bricolage-grotesque-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>(function(){{var t;try{{t=localStorage.getItem("rupify-theme")}}catch(e){{}}if(!t)t=matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";document.documentElement.setAttribute("data-theme",t)}})();</script>
<link rel="stylesheet" href="{prefix}assets/css/site.css?v={ver('assets/css/site.css')}">
{extra}{lds}</head>
"""


def header(active, prefix):
    menu = ""
    for g, dot, _, items in GROUPS:
        menu += f'<div><h4>{g}</h4>' + "".join(f'<a href="{prefix}{s}/">{n}</a>' for s, n, _ in items) + "</div>"
    def cur(s):
        return ' aria-current="page"' if active == s else ""
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <nav class="wrap nav" aria-label="Main">
    <a class="brand" href="{prefix or './'}">{LOGO}<span>{CONFIG['site_name']}</span></a>
    <ul class="nav-links" id="nav-links">
      <li class="has-menu"><button class="menu-btn-cal" aria-expanded="false" aria-controls="calc-menu">Calculators {ICON['chev']}</button>
        <div class="menu-panel" id="calc-menu">{menu}</div></li>
      <li><a href="{prefix}guides/"{cur('guides')}>Guides</a></li>
      <li><a href="{prefix}interest-rates/"{cur('interest-rates')}>Interest rates</a></li>
      <li><a href="{prefix}about/"{cur('about')}>About</a></li>
    </ul>
    <button class="icon-btn theme-toggle" type="button" aria-label="Switch dark mode" aria-pressed="false">{ICON['sun']}{ICON['moon']}</button>
    <button class="icon-btn menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">{ICON['menu']}</button>
  </nav>
</header>
"""


def footer(prefix, scripts=True, calc=False):
    cols = ""
    for g, _, _, items in GROUPS:
        cols += f'<div><h4>{g}</h4><ul>' + "".join(f'<li><a href="{prefix}{s}/">{n}</a></li>' for s, n, _ in items) + "</ul></div>"
    cols += f'<div><h4>Guides</h4><ul>' + "".join(f'<li><a href="{prefix}guides/{x["slug"]}/">{x["title"].split(":")[0]}</a></li>' for x in GUIDES[:4]) + f'<li><a href="{prefix}guides/">All guides</a></li></ul></div>'
    cookie_link = (' &nbsp; <button type="button" class="linklike" data-cookie-settings>Cookie settings</button>'
                   if CONFIG["ga4_id"] or CONFIG["adsense_client"] else "")
    js = ""
    if scripts:
        js = f'<script src="{prefix}assets/js/config.js?v={ver("assets/js/config.js")}"></script>\n<script src="{prefix}assets/js/core.js?v={ver("assets/js/core.js")}" defer></script>\n'
        if calc:
            js += f'<script src="{prefix}assets/js/calculators.js?v={ver("assets/js/calculators.js")}" defer></script>\n'
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="{prefix or './'}">{LOGO}<span>{CONFIG['site_name']}</span></a>
        <p class="muted" style="margin-top:12px;max-width:34ch">{CONFIG['tagline']}. Every calculation runs in your browser.</p>
      </div>
      {cols}
    </div>
    <p class="fine">
      <a href="{prefix}about/">About</a> &nbsp; <a href="{prefix}contact/">Contact</a> &nbsp; <a href="{prefix}privacy-policy/">Privacy policy</a> &nbsp; <a href="{prefix}disclaimer/">Disclaimer</a> &nbsp; <a href="{prefix}terms/">Terms of use</a>{cookie_link}<br><br>
      Results are estimates for planning, not financial, tax or legal advice. Rates change often; confirm with your bank or adviser before you decide.
      &copy; <span id="year">{TODAY.year}</span> {CONFIG['site_name']}.
    </p>
  </div>
</footer>
{js}</body>
</html>
"""


def page(p, body, prefix, calc=False):
    return head(p, prefix) + header(p["slug"], prefix) + body + footer(prefix, calc=calc)


def ad(name):
    return f'<div class="ad-slot" data-ad="{name}" aria-hidden="true"></div>'


# ----------------------------------------------------------------------------
# Form fields
# ----------------------------------------------------------------------------
def num(key, label, mn, mx, step, default, pre="", suf="", money=False, log=False, hint=""):
    return f"""<div class="field" data-key="{key}" data-kind="num" data-min="{mn}" data-max="{mx}" data-step="{step}" data-default="{default}"{' data-money="1"' if money else ''}{' data-scale="log"' if log else ''}{f' data-hint="{e(hint)}"' if hint else ''}>
  <div class="field-row"><label for="f-{key}">{label}</label>
    <div class="num">{f'<span class="pre">{pre}</span>' if pre else ''}<input id="f-{key}" type="text" inputmode="decimal" autocomplete="off">{f'<span class="suf">{suf}</span>' if suf else ''}</div></div>
  <input type="range" aria-label="{e(label)}" tabindex="-1">
  <div class="hint" aria-live="polite"></div>
</div>"""


def money(key, label, mn, mx, step, default, log=True, hint=""):
    return num(key, label, mn, mx, step, default, pre="₹", money=True, log=log, hint=hint)


def seg(key, label, options, default):
    b = "".join(f'<button type="button" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in options)
    return f"""<div class="field" data-key="{key}" data-kind="seg" data-default="{default}">
  <div class="field-row" style="flex-wrap:wrap"><span class="label" id="l-{key}">{label}</span><div class="seg" role="group" aria-labelledby="l-{key}">{b}</div></div>
  <div class="hint"></div>
</div>"""


def select(key, label, options, default):
    o = "".join(f'<option value="{v}"{" selected" if v == default else ""}>{t}</option>' for v, t in options)
    return f"""<div class="field" data-key="{key}" data-kind="select" data-default="{default}">
  <div class="field-row"><label for="f-{key}">{label}</label><select id="f-{key}">{o}</select></div>
  <div class="hint"></div>
</div>"""


def check(key, label, default=True, hint=""):
    return f"""<div class="field" data-key="{key}" data-kind="check" data-default="{'1' if default else '0'}">
  <label class="toggle"><input type="checkbox"{' checked' if default else ''}> {label}</label>
  <div class="hint">{hint}</div>
</div>"""


def faq_link(slug, q):
    """Link shown after an answer, from FAQ_LINKS in content.py. The FAQ data for search engines stays plain text."""
    href, text = FAQ_LINKS.get((slug, q), ("", ""))
    return f' <a href="{href}">{e(text)}</a>.' if href else ""


# ----------------------------------------------------------------------------
# Calculator page template
# ----------------------------------------------------------------------------
def calc_page(c):
    prefix = "../"
    faqs = FAQS.get(c["slug"], [])
    crumbs = [("Home", "./" if not prefix else prefix), (c["group"], prefix + "#calculators"), (c["name"], None)]
    ld = [
        {"@context": "https://schema.org", "@type": "WebApplication", "name": c["h1"], "url": url(c["slug"]),
         "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
         "description": c["desc"]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": url("")},
            {"@type": "ListItem", "position": 2, "name": c["name"], "item": url(c["slug"])}]},
    ]
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    c = dict(c, ld=ld)
    fields = "\n".join(c["fields"])
    more = ""
    if c.get("more"):
        more = f'<details class="more"><summary>{c.get("more_label", "More options")}</summary>' + "\n".join(c["more"]) + "</details>"
    opts = f" data-opts='{json.dumps(c['opts'])}'" if c.get("opts") else ""
    aff = ""
    if c.get("affiliate"):
        k, h, t = c["affiliate"]
        aff = f'<aside class="affiliate" data-affiliate="{k}" hidden><span class="tag">Partner link</span><h3>{h}</h3><p>{t}</p><a class="btn btn-primary btn-sm" href="#" rel="sponsored noopener" target="_blank">See offers</a></aside>'
    faq_html = ""
    if faqs:
        faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
            f"<details><summary>{e(q)}</summary><p>{e(a)}{faq_link(c['slug'], q)}</p></details>" for q, a in faqs) + "</div>"
    related = '<h2>Related calculators</h2><div class="related">' + "".join(
        f'<a href="../{s}/">{n}</a>' for s, n in c["related"]) + "</div>"
    content = PAGES_CONTENT[c["slug"]]
    parts = content.split("<!--ad-->")
    article = parts[0] + (ad("article") + parts[1] if len(parts) > 1 else "")
    crumb_html = " / ".join(f'<a href="{h}">{e(n)}</a>' if h else f'<span aria-current="page">{e(n)}</span>' for n, h in crumbs)
    body = f"""<main id="main" data-calc="{c['calc']}"{opts}>
  <div class="wrap">
    <div class="page-head">
      <nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
      <h1>{c['h1']}</h1>
      <p class="lede">{c['lede']}</p>
    </div>
    {ad('leader')}
    <div id="print-summary" class="print-only"></div>
    <div class="calc">
      <form class="panel inputs" onsubmit="return false" aria-label="Inputs">
        {fields}
        {more}
      </form>
      <section class="panel result" aria-live="polite" aria-label="Result">
        <div class="cheque">
          <div class="cheque-top"><span id="big-label">{c['big_label']}</span><strong>{CONFIG['site_name']}</strong></div>
          <div class="big" id="big">₹0</div>
          <p class="words" id="words"></p>
        </div>
        <div class="stats" id="stats"></div>
        <div class="viz"><svg class="donut" id="donut" aria-hidden="true"></svg><p class="insight" id="insight"></p></div>
        <div class="actions">
          <button class="btn btn-ghost btn-sm" type="button" data-act="share">{ICON['share']}Share result</button>
          <button class="btn btn-ghost btn-sm" type="button" data-act="pdf">{ICON['pdf']}Download PDF</button>
          <button class="btn btn-ghost btn-sm" type="button" data-act="reset">{ICON['reset']}Reset</button>
        </div>
      </section>
    </div>
    <button class="mbar" id="mbar" type="button" aria-hidden="true" tabindex="-1"><span id="mbar-label">{c['big_label']}</span><b id="mbar-v"></b></button>
    <section class="block">
      <div class="block-head"><h2>{c['chart_title']}</h2><div class="legend" id="legend"></div></div>
      <div class="panel" style="padding:16px 12px 8px"><div class="chart-wrap" id="chart"></div></div>
    </section>
    <section class="block">
      <div class="block-head"><h2>{c['table_title']}</h2>{'<span class="muted" style="font-size:.88rem">Tap a year to see each month</span>' if c.get('expandable') else ''}</div>
      <div class="table-wrap" id="table"></div>
    </section>
    {ad('incontent')}
    <article class="article">
      {aff}
      {article}
      {faq_html}
      {related}
      <p class="muted" style="margin-top:2em;font-size:.88rem">Updated {MOD_HUMAN}. Results are estimates for planning, not advice. <a href="../disclaimer/">Read the disclaimer</a>.</p>
    </article>
  </div>
</main>
"""
    return page(c, body, prefix, calc=True)


# ----------------------------------------------------------------------------
# Calculator definitions
# ----------------------------------------------------------------------------
D = RATES["defaults"]


def rupees(n):
    """1234567 -> ₹12,34,567"""
    s = str(int(n + 0.5))
    head, tail = s[:-3], s[-3:]
    head = re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", head)
    return "₹" + (head + "," if head else "") + tail


def ssy_monthly_table(rate):
    """Maturity for monthly deposits of ₹1,000 to ₹10,000, by the same maths as C.ssy in
    calculators.js. Uses the rate in data/rates.json, so it follows every rate update."""
    r, rows = rate / 100, ""
    for m in range(1000, 10001, 1000):
        bal = 0
        for y in range(1, 22):
            dep = m * 12 if y <= 15 else 0
            bal = bal * (1 + r) + dep * (1 + r * 6.5 / 12)
        put = m * 12 * 15
        rows += f"<tr><td>{rupees(m)}</td><td>{rupees(put)}</td><td><b>{rupees(bal)}</b></td></tr>"
    return ('<div class="table-wrap"><table class="data"><thead><tr><th>Monthly</th><th>Deposited</th>'
            '<th>Maturity</th></tr></thead><tbody>' + rows + "</tbody></table></div>")


def fd_monthly_table():
    """Monthly interest payout on ₹1, 5 and 10 lakh, by the same maths as fdMonthly in calculators.js."""
    rows = ""
    for r in (6, 6.5, 7, 7.5, 8):
        cells = "".join(f"<td><b>{rupees(p * r / (1 + r / 1200) / 1200)}</b></td>" for p in (100000, 500000, 1000000))
        rows += f"<tr><td>{r:.2f}%</td>{cells}</tr>"
    return ('<div class="table-wrap"><table class="data"><thead><tr><th>Yearly rate</th><th>₹1 lakh</th>'
            '<th>₹5 lakh</th><th>₹10 lakh</th></tr></thead><tbody>' + rows + "</tbody></table></div>")


PAGES_CONTENT["fd-calculator"] = PAGES_CONTENT["fd-calculator"].replace("<!--fd-monthly-table-->", fd_monthly_table())
PAGES_CONTENT["sukanya-samriddhi-calculator"] = PAGES_CONTENT["sukanya-samriddhi-calculator"].replace(
    "<!--ssy-monthly-table-->", ssy_monthly_table(D["ssy"])).replace("<!--ssy-rate-->", f"{D['ssy']:.2f}%")


def loan_for(emi, rate, years):
    """Loan that an EMI repays: the EMI formula turned around, same as C.eligible in calculators.js."""
    i = rate / 1200
    return emi * (1 - (1 + i) ** -(years * 12)) / i


def lakh(n):
    return f"₹{n / 1e5:.1f} lakh"


def salary_loan_table(rate, years=20):
    """Home loan by monthly take-home pay. Uses the home loan rate in data/rates.json, the same
    one the calculators start with, so the table and the calculator always agree."""
    rows = ""
    for s in (20000, 25000, 30000, 35000, 40000, 45000, 50000, 60000, 70000, 80000, 100000, 150000):
        rows += (f"<tr><td>{rupees(s)}</td><td>{lakh(loan_for(s * .4, rate, years))}</td>"
                 f"<td>{lakh(loan_for(s * .5, rate, years))}</td></tr>")
    return ('<div class="table-wrap" style="max-height:none"><table class="data"><thead><tr><th>Monthly pay</th><th>At 40% EMI</th>'
            '<th>At 50% EMI</th></tr></thead><tbody>' + rows + "</tbody></table></div>")


def salary_calc():
    """The small calculator inside the salary guide. Same card as the SIP one on the home page."""
    return f"""<section class="panel mini" data-calc="eligible" aria-label="Home loan eligibility calculator">
  <div class="cheque">
    <div class="cheque-top"><span id="big-label">Home loan you may get</span><strong>{CONFIG['site_name']}</strong></div>
    <div class="big" id="big">₹0</div>
    <p class="words" id="words"></p>
  </div>
  <div class="mini-inputs inputs">
    {money("salary", "Monthly take-home pay", 10000, 1000000, 1000, 30000)}
    {money("existing", "EMIs you already pay", 0, 500000, 500, 0)}
    {seg("share", "Pay allowed for EMIs", [("40", "40%"), ("50", "50%")], "50")}
    {num("rate", "Interest rate (yearly)", 5, 20, 0.05, D["home_loan"], suf="%")}
    {num("years", "Loan tenure", 1, 30, 1, 20, suf="years")}
  </div>
  <div class="stats" id="stats" style="border-top:1px solid var(--line)"></div>
  <div class="viz" style="grid-template-columns:110px 1fr;padding:16px 24px"><svg class="donut" id="donut" style="width:110px;height:110px" aria-hidden="true"></svg><p class="insight" id="insight" style="font-size:.9rem"></p></div>
  <div class="actions">
    <button class="btn btn-ghost btn-sm" type="button" data-act="share">{ICON['share']}Share result</button>
    <button class="btn btn-ghost btn-sm" type="button" data-act="reset">{ICON['reset']}Reset</button>
  </div>
</section>"""


def in_hand(ctc, pf="full", basic=0.5, pt=2400):
    """Monthly pay from yearly CTC under the new regime: the same maths as C.inhand in calculators.js
    with its starting options (gratuity and employer PF inside CTC, ESI when wages allow it)."""
    w = ctc * basic / 12
    pf_m = int(0.12 * (w if pf == "full" else min(w, 25000)) + 0.5 + 1e-9)
    esi = w <= 21000
    up = lambda x: -int(-(x - 1e-9) // 1) if x > 0 else 0
    gross = ctc - pf_m * 12 - w * 12 * 15 / 312 - (up(w * 0.0325) * 12 if esi else 0)
    if pt == 2400:  # Telangana and Andhra Pradesh
        pt = 0 if gross / 12 <= 15000 else 1800 if gross / 12 <= 20000 else 2400
    inc = max(0, gross + max(0, pf_m * 12 - 750000) - 75000)
    tax = sum(max(0, inc - t) * 0.05 for t in (400000, 800000, 1200000, 1600000, 2000000, 2400000))
    tax = 0 if inc <= 1200000 else min(tax, inc - 1200000)
    assert inc <= 5000000, "surcharge isn't handled here"
    tax = int(tax * 1.04 + 0.5)
    return (gross - pf_m * 12 - (up(w * 0.0075) * 12 if esi else 0) - pt - tax) / 12, tax


def in_hand_table():
    rows = ""
    for l in (3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 18, 20, 25, 30, 40, 50):
        (a, tax), (b, _) = in_hand(l * 1e5), in_hand(l * 1e5, "cap")
        rows += f"<tr><td>₹{l} lakh</td><td>{rupees(a)}</td><td>{rupees(b)}</td><td>{rupees(tax) if tax else 'Nil'}</td></tr>"
    return ('<div class="table-wrap" style="max-height:none"><table class="data"><thead><tr><th>Yearly CTC</th><th>PF on full basic</th>'
            '<th>PF on ₹25,000</th><th>Tax a year*</th></tr></thead><tbody>' + rows + "</tbody></table></div>")


_tags = {"@@A6@@": rupees(in_hand(6e5)[0]), "@@A20@@": rupees(in_hand(20e5)[0]), "@@B20@@": rupees(in_hand(20e5, "cap")[0]),
         "@@T@@": f"{max(l for l in range(1200, 1500) if in_hand(l * 1e3)[1] == 0) / 100:.1f}"}
FAQS["in-hand-salary-calculator"] = [(q, re.sub("@@[A-Z0-9]+@@", lambda m: _tags[m.group(0)], a)) for q, a in FAQS["in-hand-salary-calculator"]]
PAGES_CONTENT["in-hand-salary-calculator"] = PAGES_CONTENT["in-hand-salary-calculator"].replace("<!--in-hand-table-->", in_hand_table())


for _g in GUIDES:
    if _g["slug"] == "home-loan-eligibility-salary":
        _r = D["home_loan"]
        for _k, _v in {
            "<!--salary-calc-->": salary_calc(),
            "<!--salary-table-->": salary_loan_table(_r),
            "<!--rate-->": f"{_r:g}%",
            "<!--l30-->": lakh(loan_for(15000, _r, 20)),
            "<!--l100-->": lakh(loan_for(50000, _r, 20)), "<!--l100x-->": lakh(loan_for(40000, _r, 20)),
            **{f"<!--t{y}-->": f"₹{loan_for(50000, _r, y) / 1e5:.0f} lakh" for y in (15, 20, 25, 30)},
        }.items():
            assert _k in _g["body"], _k
            _g["body"] = _g["body"].replace(_k, _v)
        _g["has_calc"] = True

CALCS = [
    dict(slug="sip-calculator", calc="sip", group="Grow your money", name="SIP calculator",
         title="SIP Calculator – Monthly SIP Returns with Chart | Rupify",
         desc="Free SIP calculator for India. See how a monthly SIP grows in lakh and crore, with a year-by-year chart, inflation-adjusted value and shareable result.",
         h1="SIP calculator", lede="See what a monthly investment in a mutual fund could grow to. Move the sliders; the result updates as you go.",
         big_label="Estimated value", chart_title="How your SIP grows", table_title="Year-by-year growth",
         fields=[money("amount", "Monthly investment", 500, 1000000, 500, 10000),
                 num("rate", "Expected return (yearly)", 1, 30, 0.5, 12, suf="%"),
                 num("years", "Time period", 1, 40, 1, 15, suf="years")],
         affiliate=("sip", "Ready to start a SIP?", "Open an investment account with a SEBI-registered platform and start with as little as ₹500."),
         related=[("step-up-sip-calculator", "Step-up SIP"), ("lumpsum-calculator", "Lumpsum"), ("ppf-calculator", "PPF"), ("fd-calculator", "FD")]),
    dict(slug="step-up-sip-calculator", calc="stepup", group="Grow your money", name="Step-up SIP calculator",
         title="Step-up SIP Calculator – SIP with Yearly Increase | Rupify",
         desc="Calculate returns on a step-up (top-up) SIP that rises every year with your salary. Compare it with a flat SIP and see the extra wealth in lakh and crore.",
         h1="Step-up SIP calculator", lede="Raise your SIP a little every year as your income grows, and see how much more you end up with.",
         big_label="Estimated value", chart_title="How your step-up SIP grows", table_title="Year-by-year growth",
         fields=[money("amount", "Starting monthly SIP", 500, 1000000, 500, 10000),
                 num("step", "Yearly increase", 1, 50, 1, 10, suf="%"),
                 num("rate", "Expected return (yearly)", 1, 30, 0.5, 12, suf="%"),
                 num("years", "Time period", 1, 40, 1, 20, suf="years")],
         affiliate=("sip", "Ready to start a SIP?", "Most platforms let you add an automatic yearly top-up when you set up the SIP."),
         related=[("sip-calculator", "SIP"), ("lumpsum-calculator", "Lumpsum"), ("ppf-calculator", "PPF")]),
    dict(slug="lumpsum-calculator", calc="lumpsum", group="Grow your money", name="Lumpsum calculator",
         title="Lumpsum Calculator – One-time Investment Returns | Rupify",
         desc="Find the future value of a one-time mutual fund investment. See compounding year by year, how fast your money doubles, and its value in today's rupees.",
         h1="Lumpsum calculator", lede="Invest once and let it compound. See the value year by year and how long it takes to double.",
         big_label="Estimated value", chart_title="How your investment grows", table_title="Year-by-year growth",
         fields=[money("amount", "Investment amount", 5000, 100000000, 1000, 500000),
                 num("rate", "Expected return (yearly)", 1, 30, 0.5, 12, suf="%"),
                 num("years", "Time period", 1, 40, 1, 10, suf="years")],
         related=[("sip-calculator", "SIP"), ("swp-calculator", "SWP"), ("fd-calculator", "FD"), ("step-up-sip-calculator", "Step-up SIP")]),
    dict(slug="home-loan-emi-calculator", calc="emi", group="Borrow wisely", name="Home loan EMI calculator", opts={"unit": "years", "kind": "Home loan"},
         title="Home Loan EMI Calculator with Amortization Schedule | Rupify",
         desc="Calculate your home loan EMI, total interest and month-by-month amortization schedule. See how one extra EMI a year shortens your loan.",
         h1="Home loan EMI calculator", lede="Your monthly EMI, the total interest over the loan, and a full repayment schedule you can open month by month.",
         big_label="Monthly EMI", chart_title="Principal and interest each year", table_title="Repayment schedule", expandable=True,
         fields=[money("amount", "Loan amount", 100000, 100000000, 10000, 5000000),
                 num("rate", "Interest rate (yearly)", 5, 20, 0.05, D["home_loan"], suf="%"),
                 num("tenure", "Loan tenure", 1, 30, 1, 20, suf="years")],
         affiliate=("home_loan", "Compare home loan offers", "Check rates from several lenders before you choose. A 0.25% lower rate can save lakhs over 20 years."),
         related=[("guides/home-loan-eligibility-salary", "Home loan by salary"), ("loan-prepayment-calculator", "Prepayment"), ("personal-loan-emi-calculator", "Personal loan EMI"), ("income-tax-calculator", "Income tax"), ("interest-rates", "Latest rates")]),
    dict(slug="personal-loan-emi-calculator", calc="emi", group="Borrow wisely", name="Personal loan EMI calculator", opts={"unit": "months", "kind": "Personal loan"},
         title="Personal Loan EMI Calculator – EMI, Interest & Schedule | Rupify",
         desc="Work out your personal loan EMI for any amount, rate and tenure in months. See the total interest and a monthly repayment schedule.",
         h1="Personal loan EMI calculator", lede="Check the monthly EMI and the full cost of a personal loan before you accept an offer.",
         big_label="Monthly EMI", chart_title="Principal and interest each year", table_title="Repayment schedule", expandable=True,
         fields=[money("amount", "Loan amount", 10000, 5000000, 5000, 500000),
                 num("rate", "Interest rate (yearly)", 8, 36, 0.25, D["personal_loan"], suf="%"),
                 num("tenure", "Loan tenure", 6, 84, 6, 36, suf="months")],
         affiliate=("personal_loan", "Compare personal loan offers", "Pre-approved offers from your own bank are often cheaper. Compare the rate and the processing fee."),
         related=[("home-loan-emi-calculator", "Home loan EMI"), ("car-loan-emi-calculator", "Car loan EMI"), ("loan-prepayment-calculator", "Prepayment")]),
    dict(slug="car-loan-emi-calculator", calc="emi", group="Borrow wisely", name="Car loan EMI calculator", opts={"unit": "years", "kind": "Car loan"},
         title="Car Loan EMI Calculator – New & Used Car Loans | Rupify",
         desc="Calculate your car loan EMI and total interest. Try different down payments and tenures to find an EMI that fits your budget.",
         h1="Car loan EMI calculator", lede="Find an EMI that fits your budget. A bigger down payment or a shorter tenure saves the most interest.",
         big_label="Monthly EMI", chart_title="Principal and interest each year", table_title="Repayment schedule", expandable=True,
         fields=[money("amount", "Loan amount", 50000, 10000000, 10000, 800000),
                 num("rate", "Interest rate (yearly)", 6, 20, 0.05, D["car_loan"], suf="%"),
                 num("tenure", "Loan tenure", 1, 7, 1, 5, suf="years")],
         affiliate=("car_loan", "Compare car loan offers", "Dealer finance isn't always the cheapest. Check your bank's rate too."),
         related=[("personal-loan-emi-calculator", "Personal loan EMI"), ("home-loan-emi-calculator", "Home loan EMI"), ("loan-prepayment-calculator", "Prepayment")]),
    dict(slug="loan-prepayment-calculator", calc="prepay", group="Borrow wisely", name="Loan prepayment calculator",
         title="Loan Prepayment Calculator – Interest Saved & New Tenure | Rupify",
         desc="See how much interest you save by prepaying your home or personal loan. Compare reducing tenure versus reducing EMI, with lump sum or monthly extra payments.",
         h1="Loan prepayment calculator", lede="Pay a little extra on your loan and see how much interest you save, and whether to cut the tenure or the EMI.",
         big_label="Interest you save", chart_title="Loan balance over time", table_title="Repayment schedule with prepayment", expandable=True,
         fields=[money("amount", "Outstanding loan amount", 100000, 100000000, 10000, 4000000),
                 num("rate", "Interest rate (yearly)", 5, 24, 0.05, D["home_loan"], suf="%"),
                 num("tenure", "Remaining tenure", 1, 30, 1, 18, suf="years"),
                 money("lump", "One-time prepayment", 0, 50000000, 10000, 300000, hint="Set to 0 if you only want to pay extra monthly"),
                 num("after", "Make it after", 1, 360, 1, 12, suf="months"),
                 money("monthly", "Extra every month", 0, 500000, 500, 5000, log=False),
                 seg("mode", "After prepaying", [("tenure", "Reduce tenure"), ("emi", "Reduce EMI")], "tenure")],
         related=[("home-loan-emi-calculator", "Home loan EMI"), ("personal-loan-emi-calculator", "Personal loan EMI"), ("sip-calculator", "SIP")]),
    dict(slug="fd-calculator", calc="fd", group="Grow your money", name="FD calculator",
         title="FD Calculator – Fixed Deposit Maturity & Interest | Rupify",
         desc="Calculate fixed deposit maturity amount and interest with quarterly, monthly, half-yearly or yearly compounding. Also shows the monthly interest on ₹1 lakh, ₹5 lakh and ₹10 lakh.",
         h1="FD calculator", lede="Find your fixed deposit's maturity value and interest. Banks usually add interest every quarter.",
         big_label="Maturity amount", chart_title="How your FD grows", table_title="Year-by-year interest",
         fields=[seg("show", "Show", [("maturity", "Maturity"), ("monthly", "Monthly interest")], "maturity"),
                 money("amount", "Deposit amount", 1000, 100000000, 1000, 100000),
                 num("rate", "Interest rate (yearly)", 1, 12, 0.05, D["fd"], suf="%"),
                 num("years", "Tenure: years", 0, 10, 1, 3, suf="years"),
                 num("months", "Tenure: months", 0, 11, 1, 0, suf="months"),
                 select("freq", "Interest added", [("quarterly", "Every quarter"), ("monthly", "Every month"), ("half", "Every 6 months"), ("yearly", "Every year"), ("simple", "Paid out (simple)")], "quarterly")],
         affiliate=("fd", "Compare FD rates", "Small finance banks often pay more. Deposits up to ₹5 lakh per bank are insured by DICGC."),
         related=[("rd-calculator", "RD"), ("ppf-calculator", "PPF"), ("interest-rates", "Latest FD rates"), ("lumpsum-calculator", "Lumpsum")]),
    dict(slug="rd-calculator", calc="rd", group="Grow your money", name="RD calculator",
         title="RD Calculator – Recurring Deposit Maturity Value | Rupify",
         desc="Calculate recurring deposit maturity value and interest for banks and post office RD, using quarterly compounding as banks do.",
         h1="RD calculator", lede="Save a fixed amount every month and see what it grows to at maturity.",
         big_label="Maturity amount", chart_title="How your RD grows", table_title="Growth over time",
         fields=[money("amount", "Monthly deposit", 100, 1000000, 100, 5000),
                 num("rate", "Interest rate (yearly)", 1, 12, 0.05, D["rd"], suf="%"),
                 num("months", "Tenure", 6, 120, 3, 60, suf="months")],
         related=[("fd-calculator", "FD"), ("sip-calculator", "SIP"), ("ppf-calculator", "PPF")]),
    dict(slug="ppf-calculator", calc="ppf", group="Grow your money", name="PPF calculator",
         title="PPF Calculator – Maturity Value at 7.1% | Rupify",
         desc="Calculate Public Provident Fund maturity for 15 years or with 5-year extensions, at the current government rate. Year-wise balance table included.",
         h1="PPF calculator", lede=f"Public Provident Fund at the current rate of {RATES['defaults']['ppf']}% (Jan–Mar 2027). Interest and maturity are tax-free.",
         big_label="Maturity value", chart_title="How your PPF grows", table_title="Year-wise PPF balance",
         fields=[money("amount", "Yearly investment", 500, 150000, 500, 150000, log=False),
                 num("rate", "Interest rate", 5, 10, 0.05, D["ppf"], suf="%", hint="Set by the government every quarter"),
                 select("years", "Investment period", [("15", "15 years"), ("20", "20 years (1 extension)"), ("25", "25 years (2 extensions)"), ("30", "30 years (3 extensions)"), ("35", "35 years"), ("40", "40 years")], "15")],
         related=[("sukanya-samriddhi-calculator", "Sukanya Samriddhi"), ("sip-calculator", "SIP"), ("fd-calculator", "FD"), ("income-tax-calculator", "Income tax"), ("interest-rates", "Small savings rates")]),
    dict(slug="sukanya-samriddhi-calculator", calc="ssy", group="Grow your money", name="Sukanya Samriddhi calculator",
         title=f"Sukanya Samriddhi Yojana Calculator – SSY Maturity at {RATES['defaults']['ssy']}% | Rupify",
         desc="Calculate Sukanya Samriddhi Yojana (SSY) maturity for your daughter: 15 years of deposits, maturity at 21 years, tax-free. Year-wise balance by her age.",
         h1="Sukanya Samriddhi calculator", lede=f"Sukanya Samriddhi Yojana at the current rate of {RATES['defaults']['ssy']}% (Jan–Mar 2027). You deposit for 15 years; the account matures 21 years after you open it, completely tax-free.",
         big_label="Maturity value", chart_title="How the SSY account grows", table_title="Year-wise SSY balance",
         fields=[seg("freq", "You deposit", [("monthly", "Monthly"), ("yearly", "Yearly")], "monthly"),
                 money("amount", "Monthly deposit", 250, 12500, 250, 12500, log=False, hint="Up to ₹12,500 a month, which is ₹1.5 lakh a year"),
                 num("age", "Daughter's age today", 0, 10, 1, 2, suf="years", hint="The account can be opened until she turns 10"),
                 num("rate", "Interest rate", 5, 10, 0.05, D["ssy"], suf="%", hint="Set by the government every quarter")],
         related=[("ppf-calculator", "PPF"), ("sip-calculator", "SIP"), ("income-tax-calculator", "Income tax"), ("interest-rates", "Small savings rates")]),
    dict(slug="swp-calculator", calc="swp", group="Grow your money", name="SWP calculator",
         title="SWP Calculator – Monthly Withdrawal from Mutual Funds | Rupify",
         desc="Plan a Systematic Withdrawal Plan (SWP): see how long your corpus lasts, what's left after each year, and the most you can withdraw every month.",
         h1="SWP calculator", lede="Draw a monthly income from a lump sum while the rest stays invested. See what's left each year, or when the money runs out.",
         big_label="Balance left", chart_title="Your balance and what you've withdrawn", table_title="Year-by-year withdrawals",
         fields=[money("amount", "Total investment", 100000, 100000000, 10000, 5000000),
                 money("withdraw", "Monthly withdrawal", 500, 1000000, 500, 30000),
                 num("step", "Raise withdrawal each year by", 0, 15, 1, 0, suf="%", hint="To keep up with rising prices; 0 keeps it flat"),
                 num("rate", "Expected return (yearly)", 1, 20, 0.5, 8, suf="%"),
                 num("years", "Time period", 1, 40, 1, 20, suf="years")],
         related=[("retirement-calculator", "Retirement / FIRE"), ("lumpsum-calculator", "Lumpsum"), ("sip-calculator", "SIP"), ("fd-calculator", "FD")]),
    dict(slug="income-tax-calculator", calc="tax", group="Pay the right tax", name="Income tax calculator",
         title="Income Tax Calculator FY 2026-27 – New vs Old Regime | Rupify",
         desc="Compare your income tax under the new and old regime for FY 2026-27 (AY 2027-28). Includes ₹12 lakh rebate, standard deduction, surcharge and cess.",
         h1="Income tax calculator FY 2026-27", lede="Compare the new and old tax regimes in one go. Add your deductions to see which one saves you more.",
         big_label="Tax payable", chart_title="New vs old regime", table_title="How your tax is worked out",
         fields=[money("salary", "Yearly salary (gross)", 0, 100000000, 10000, 1500000),
                 money("other", "Other income", 0, 100000000, 1000, 0, hint="Interest, rent, freelance and so on"),
                 seg("age", "Your age", [("below", "Below 60"), ("60", "60–79"), ("80", "80+")], "below"),
                 check("salaried", "I'm salaried or a pensioner (standard deduction)", True),
                 money("empnps", "Employer's NPS contribution", 0, 2000000, 1000, 0, log=False, hint="Allowed in both regimes")],
         more_label="Deductions for the old regime",
         more=[money("c80", "Section 80C investments", 0, 150000, 1000, 150000, log=False, hint="PF, PPF, ELSS, life insurance, tuition fees. Max ₹1.5 lakh"),
               money("d80", "Health insurance (80D)", 0, 100000, 1000, 25000, log=False, hint="Self, family and parents"),
               money("hra", "HRA exemption", 0, 5000000, 1000, 0, hint="The exempt part of your house rent allowance"),
               money("hl", "Home loan interest (self-occupied)", 0, 200000, 1000, 0, log=False, hint="Max ₹2 lakh"),
               money("nps", "Your own NPS, 80CCD(1B)", 0, 50000, 1000, 0, log=False, hint="Max ₹50,000"),
               money("otherded", "Other deductions", 0, 2000000, 1000, 0, hint="80E, 80G, 80TTA and others")],
         related=[("ppf-calculator", "PPF"), ("home-loan-emi-calculator", "Home loan EMI"), ("sip-calculator", "SIP")]),
    dict(slug="in-hand-salary-calculator", calc="inhand", group="Pay the right tax", name="In hand salary calculator",
         title="In Hand Salary Calculator 2026-27 – CTC to Take Home | Rupify",
         desc="Enter your CTC to see your monthly in hand salary after PF, gratuity, professional tax and income tax for FY 2026-27. Table for ₹3 lakh to ₹50 lakh CTC.",
         h1="In hand salary calculator", lede="Enter your yearly CTC to see what reaches your bank account each month, after PF, gratuity, professional tax and income tax.",
         big_label="In hand salary a month", chart_title="In hand a month at other CTCs", table_title="From CTC to in hand",
         fields=[money("ctc", "Yearly CTC", 100000, 100000000, 10000, 1200000),
                 money("bonus", "Variable pay or bonus inside CTC", 0, 50000000, 5000, 0, hint="Yearly amount. It's left out of the monthly figure and shown separately"),
                 seg("regime", "Tax regime", [("new", "New"), ("old", "Old")], "new"),
                 seg("pf", "PF is worked out on", [("full", "Full basic"), ("cap", "₹25,000"), ("none", "No PF")], "full"),
                 select("state", "Professional tax", [("ap", "Andhra Pradesh"), ("gj", "Gujarat"), ("ka", "Karnataka"), ("mp", "Madhya Pradesh"),
                        ("mh", "Maharashtra (men)"), ("mhw", "Maharashtra (women)"), ("tn", "Tamil Nadu (Chennai)"), ("tg", "Telangana"),
                        ("wb", "West Bengal"), ("none", "No professional tax"), ("own", "Other: enter amount")], "tg")],
         more_label="Salary structure and old regime deductions",
         more=[num("basic", "Basic pay + DA, share of CTC", 20, 80, 1, 50, suf="%", hint="Share of CTC without variable pay. Your offer letter shows it"),
               check("gratuity", "Gratuity is part of my CTC", True),
               check("esi", "My employer is covered by ESI", True, hint="Counts only when PF wages are ₹21,000 a month or less"),
               money("noncash", "Other CTC items not paid as salary", 0, 5000000, 1000, 0, hint="Yearly: health insurance, employer's NPS share and so on"),
               money("ptown", "Professional tax a year", 0, 2500, 100, 0, log=False, hint="Used only if you choose 'Other: enter amount'. The most any state can charge is ₹2,500"),
               money("c80", "Old regime: 80C besides PF", 0, 150000, 1000, 0, log=False, hint="Your own PF is counted for you. Max ₹1.5 lakh together"),
               money("hra", "Old regime: HRA exemption", 0, 5000000, 1000, 0, hint="The exempt part of your house rent allowance"),
               money("otherded", "Old regime: other deductions", 0, 2000000, 1000, 0, hint="80D, home loan interest up to ₹2 lakh, your own NPS and others")],
         related=[("income-tax-calculator", "Income tax"), ("epf-calculator", "EPF"), ("gratuity-calculator", "Gratuity"), ("guides/home-loan-eligibility-salary", "Home loan by salary")]),
    dict(slug="epf-calculator", calc="epf", group="Plan retirement", name="EPF calculator",
         title="EPF Calculator 2027 – PF Balance at Retirement (8.25%) | Rupify",
         desc="Calculate your EPF balance at retirement at 8.25% interest, with the new ₹25,000 wage ceiling, salary hikes, VPF and employer share. Year-by-year table.",
         h1="EPF calculator", lede="See how much your provident fund will hold when you retire, using the current 8.25% rate and the new ₹25,000 wage ceiling.",
         big_label="EPF balance at retirement", chart_title="How your EPF grows", table_title="Year-by-year EPF balance",
         fields=[money("basic", "Monthly basic pay + DA", 5000, 1000000, 500, 40000),
                 num("age", "Your age", 18, 57, 1, 28, suf="years"),
                 num("retire", "Retirement age", 45, 60, 1, 58, suf="years"),
                 money("balance", "Current EPF balance", 0, 50000000, 1000, 200000),
                 num("hike", "Yearly salary increase", 0, 20, 0.5, 7, suf="%"),
                 check("full", "Employer pays 12% on full basic, not just ₹25,000", True)],
         more_label="Rates and VPF",
         more=[num("rate", "EPF interest rate", 6, 10, 0.05, D["epf"], suf="%", hint="8.25% for FY 2025-26"),
               num("share", "Your contribution (with VPF)", 12, 100, 1, 12, suf="%", hint="12% is mandatory; more is voluntary (VPF)")],
         related=[("nps-calculator", "NPS"), ("retirement-calculator", "Retirement / FIRE"), ("gratuity-calculator", "Gratuity"), ("ppf-calculator", "PPF")]),
    dict(slug="nps-calculator", calc="nps", group="Plan retirement", name="NPS calculator",
         title="NPS Calculator 2027 – Corpus, Lump Sum & Monthly Pension | Rupify",
         desc="Calculate your NPS corpus, the 80% lump sum and the monthly pension from the 20% annuity under the latest PFRDA rules. Includes yearly step-up.",
         h1="NPS calculator", lede="Estimate your National Pension System corpus at retirement, how much you can take as a lump sum, and your monthly pension.",
         big_label="NPS corpus at retirement", chart_title="How your NPS corpus grows", table_title="Year-by-year corpus",
         fields=[money("amount", "Monthly contribution", 500, 500000, 500, 5000),
                 num("step", "Yearly increase", 0, 20, 1, 5, suf="%"),
                 num("age", "Your age", 18, 69, 1, 30, suf="years"),
                 num("retire", "Retirement age", 60, 75, 1, 60, suf="years"),
                 num("rate", "Expected return", 6, 14, 0.5, 10, suf="%")],
         more_label="Annuity and existing balance",
         more=[num("annuity", "Share used for annuity", 0, 100, 5, 20, suf="%", hint="At least 20% if the corpus is above ₹12 lakh"),
               num("annrate", "Annuity rate", 4, 9, 0.1, 6, suf="%"),
               money("balance", "Current NPS balance", 0, 50000000, 1000, 0)],
         related=[("epf-calculator", "EPF"), ("retirement-calculator", "Retirement / FIRE"), ("income-tax-calculator", "Income tax"), ("ppf-calculator", "PPF")]),
    dict(slug="gratuity-calculator", calc="gratuity", group="Plan retirement", name="Gratuity calculator",
         title="Gratuity Calculator 2027 – New Labour Code Formula | Rupify",
         desc="Calculate gratuity with the 15/26 formula, the new labour code 50% wage rule, one-year eligibility for fixed-term staff and the ₹20 lakh tax-free limit.",
         h1="Gratuity calculator", lede="Work out the gratuity you'll receive when you leave, with the rules that changed under the new labour codes.",
         big_label="Gratuity payable", chart_title="Gratuity by years of service", table_title="Gratuity at your current wages",
         fields=[money("basic", "Monthly basic pay + DA", 5000, 2000000, 500, 50000),
                 num("years", "Years of service", 0, 50, 1, 10, suf="years"),
                 num("months", "Extra months", 0, 11, 1, 0, suf="months", hint="More than 6 months counts as a full year. For 6 months and some days, enter 7"),
                 seg("kind", "Employment type", [("permanent", "Permanent"), ("fixed", "Fixed-term")], "permanent"),
                 seg("covered", "Employer covered by gratuity law", [("yes", "Yes"), ("no", "No")], "yes")],
         more_label="New labour code wage rule",
         more=[money("gross", "Total monthly pay (gross)", 0, 5000000, 1000, 0, hint="Optional: used to apply the 50% wages rule")],
         related=[("epf-calculator", "EPF"), ("retirement-calculator", "Retirement / FIRE"), ("income-tax-calculator", "Income tax")]),
    dict(slug="retirement-calculator", calc="retire", group="Plan retirement", name="Retirement / FIRE calculator",
         title="Retirement & FIRE Calculator India – Corpus and SIP Needed | Rupify",
         desc="How much do you need to retire, or retire early? Calculate your retirement corpus with inflation and the monthly SIP to build it. Works for FIRE planning.",
         h1="Retirement and FIRE calculator", lede="Find the corpus you need to retire, early or at 60, and the monthly investment that gets you there.",
         big_label="Corpus needed", chart_title="Your savings over a lifetime", table_title="Year-by-year plan",
         fields=[num("age", "Your age", 18, 65, 1, 30, suf="years"),
                 num("retire", "Retire at", 30, 75, 1, 60, suf="years"),
                 money("expense", "Monthly expenses today", 5000, 2000000, 1000, 50000),
                 money("savings", "Savings you have now", 0, 500000000, 10000, 500000)],
         more_label="Inflation, returns and life expectancy",
         more=[num("life", "Plan until age", 60, 100, 1, 85, suf="years"),
               num("infl", "Inflation", 3, 10, 0.5, 6, suf="%"),
               num("pre", "Return before retirement", 4, 15, 0.5, 11, suf="%"),
               num("post", "Return after retirement", 3, 12, 0.5, 7, suf="%")],
         related=[("sip-calculator", "SIP"), ("step-up-sip-calculator", "Step-up SIP"), ("epf-calculator", "EPF"), ("nps-calculator", "NPS"), ("swp-calculator", "SWP")]),
]


# ----------------------------------------------------------------------------
# Home page
# ----------------------------------------------------------------------------
def home():
    p = dict(slug="", title="Rupify – SIP, EMI, FD, PPF & Income Tax Calculators for India",
             desc="Free finance calculators for India: SIP, home loan EMI, FD, RD, PPF, prepayment and income tax, plus the latest repo, FD and small savings rates.",
             ld=[{"@context": "https://schema.org", "@type": "WebSite", "name": CONFIG["site_name"], "url": url("")},
                 {"@context": "https://schema.org", "@type": "Organization", "name": CONFIG["site_name"], "url": url(""), "logo": CONFIG["site_url"] + "/assets/img/apple-touch-icon.png"}])
    groups = ""
    for g, dot, blurb, items in GROUPS:
        if g == "Borrow wisely":  # home page only: GROUPS also feeds the menu and footer of every page
            items = items[:1] + [("guides/home-loan-eligibility-salary", "Home loan by salary", "How much you can get")] + items[1:]
        groups += f'<div class="group"><h3><i class="dot {dot}"></i>{g}</h3><p>{blurb}</p><ul>' + "".join(
            f'<li><a href="{s}/">{n}<span>{sub}</span></a></li>' for s, n, sub in items) + "</ul></div>"
    ss = {r[0]: r[1] for r in RATES["small_savings"]["rows"]}
    fd_top = max(r["general"] for r in RATES["fd"]["rows"])
    body = f"""<main id="main">
  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <h1>Know the number before you sign.</h1>
        <p class="lede">EMIs, SIP returns, FD maturity and your tax, worked out in seconds in lakh and crore. Free, with no sign-up, and nothing you type leaves your browser.</p>
        <div class="hero-cta"><a class="btn btn-primary" href="home-loan-emi-calculator/">Calculate a loan EMI</a><a class="btn btn-ghost" href="#calculators">See all calculators</a></div>
      </div>
      <section class="panel mini" data-calc="mini" aria-label="Quick SIP calculator">
        <div class="cheque">
          <div class="cheque-top"><span id="big-label">Your SIP after 15 years</span><strong>Try it</strong></div>
          <div class="big" id="big">₹0</div>
          <p class="words" id="words"></p>
        </div>
        <div class="mini-inputs inputs">
          {money("amount", "Monthly SIP", 500, 500000, 500, 10000)}
          {num("rate", "Expected return", 1, 30, 0.5, 12, suf="%")}
          {num("years", "Years", 1, 40, 1, 15, suf="years")}
        </div>
        <div class="stats" id="stats" style="border-top:1px solid var(--line)"></div>
        <div class="viz" style="grid-template-columns:110px 1fr;padding:16px 24px"><svg class="donut" id="donut" style="width:110px;height:110px" aria-hidden="true"></svg><p class="insight" id="insight" style="font-size:.9rem"></p></div>
        <div class="actions"><a class="btn btn-ghost btn-sm" href="sip-calculator/">Open full SIP calculator</a></div>
      </section>
    </div>
  </section>
  {ad('leader')}
  <section class="band" id="calculators" style="padding-top:24px">
    <div class="wrap">
      <h2>Pick what you want to work out</h2>
      <div class="groups">{groups}</div>
    </div>
  </section>
  <section class="band" style="padding-top:8px">
    <div class="wrap">
      <div class="block-head"><h2>Rates right now</h2><a href="interest-rates/">All rates and sources</a></div>
      <div class="rate-strip">
        <div><div class="v">{RATES['repo']['rate']:.2f}%</div><div class="k">RBI repo rate, from {RATES['repo']['as_of']}</div></div>
        <div><div class="v">{ss['Public Provident Fund (PPF)']:.2f}%</div><div class="k">PPF, {RATES['small_savings']['period']}</div></div>
        <div><div class="v">{ss['Senior Citizens Savings Scheme']:.2f}%</div><div class="k">Senior Citizens Savings Scheme</div></div>
        <div><div class="v">{fd_top:.2f}%</div><div class="k">Top FD rate among big banks, {RATES['fd']['as_of']}</div></div>
      </div>
      <p class="muted" style="font-size:.88rem;margin-top:10px">{RATES['repo']['note']}</p>
    </div>
  </section>
  <section class="band" style="padding-top:8px">
    <div class="wrap">
      <div class="block-head"><h2>Guides</h2><a href="guides/">All guides</a></div>
      <ul class="g-list g-home">{"".join(f'<li class="g-item"><a href="guides/{x["slug"]}/"><h3>{e(x["title"])}</h3><span class="muted">{x["minutes"]}-minute read</span></a></li>' for x in GUIDES[:3])}</ul>
    </div>
  </section>
  <section class="band">
    <div class="wrap principles">
      <div><h3>Your numbers stay with you</h3><p>Every calculation runs on your phone or computer. We don't ask for your name, number or PAN, and we don't store what you enter.</p></div>
      <div><h3>Written for India</h3><p>Amounts in lakh and crore, the current tax slabs, RBI's latest repo rate and the government's small savings rates, with the date we last checked each one.</p></div>
      <div><h3>Explained in plain words</h3><p>Each result comes with a short note on what it means: how much is interest, how early a prepayment closes your loan, which tax regime suits you.</p></div>
    </div>
  </section>
  {ad('incontent')}
</main>
"""
    out = page(p, body, "", calc=True)
    return out


# ----------------------------------------------------------------------------
# Rates page
# ----------------------------------------------------------------------------
def rates_page():
    R = RATES
    def short(iso):
        d = datetime.date.fromisoformat(iso)
        return f"{d.day} {d.strftime('%b %Y')}"
    def src(sec):
        return f'<p class="muted" style="font-size:.88rem">As of {sec["as_of"]}. <a href="{sec["source"]}" rel="nofollow noopener" target="_blank">Source</a>.</p>'
    ss = "".join(f"<tr><td>{n}</td><td class='rate'>{r:.2f}%</td><td class='how'>{c}</td></tr>" for n, r, c in R["small_savings"]["rows"])

    def bank(r):
        return f'<a href="{e(r["source"])}" rel="nofollow noopener" target="_blank">{e(r["name"])}</a>'

    def change(r):
        if "prev" not in r:
            return ""
        dlt = round(r["general"] - r["prev"], 2)
        if not dlt:
            return '<span class="chg same">No change</span>'
        return f'<span class="chg {"up" if dlt > 0 else "down"}">{"↑" if dlt > 0 else "↓"} {abs(dlt):.2f}</span>'

    def fd_rows(rows):
        rows = sorted(rows, key=lambda r: -r["general"])
        return "".join(
            f"<tr><td>{bank(r)}</td><td class='rate' data-label='General'>{r['general']:.2f}%</td>"
            f"<td class='rate' data-label='Senior citizens'>{r['senior']:.2f}%</td>"
            f"<td class='how'>{e(r['tenure'])} · rates from {short(r['since'])} {change(r)}</td></tr>" for r in rows)

    def hike(r):
        return '<span class="chg yes">Yes</span>' if r["hike"] else '<span class="chg same">Not yet</span>'

    def loan_rows(rows):
        return "".join(
            f"<tr><td>{bank(r)}</td><td class='rate'>{e(r['rate'])}</td>"
            f"<td class='how'>{hike(r)} {e(r['basis'])}</td></tr>" for r in rows)

    fd, sfb = fd_rows(R["fd"]["rows"]), fd_rows(R["fd_sfb"]["rows"])
    hl, cl, pl = loan_rows(R["home_loan"]["rows"]), loan_rows(R["car_loan"]["rows"]), loan_rows(R["personal_loan"]["rows"])
    def asof(sec, extra=""):
        return f'<p class="muted" style="font-size:.88rem">Checked {sec["as_of"]} on each lender\'s own website; select a name to open its rate page.{extra}</p>'
    upd = human(datetime.date.fromisoformat(R["updated"]))

    # repo history: each change against the rate before it
    hist = R["repo"]["history"]
    hrows = ""
    for i, (d, r) in enumerate(hist):
        prev = hist[i + 1][1] if i + 1 < len(hist) else None
        chg = "" if prev is None else (f'<span class="chg same">{"↑" if r > prev else "↓"} {abs(r - prev):.2f}</span>')
        hrows += f"<tr><td>{short(d)}</td><td class='rate'>{r:.2f}%</td><td class='how'>{chg}</td></tr>"

    # what a 0.50% rise does to a typical home loan
    def emi(P, rate, n):
        i = rate / 1200
        return P * i * (1 + i) ** n / ((1 + i) ** n - 1)
    def months(P, rate, pay):
        import math
        i = rate / 1200
        return math.log(pay / (pay - P * i)) / math.log(1 + i)
    hike = round(R["repo"]["rate"] - hist[1][1], 2)
    base = 8.50
    P, n = 50_00_000, 240
    e0, e1 = emi(P, base, n), emi(P, base + hike, n)
    extra = round(months(P, base + hike, e0) - n)
    def ind(x):
        x = str(round(x)); h, t = x[:-3], x[-3:]
        while len(h) > 2: t = h[-2:] + "," + t; h = h[:-2]
        return "₹" + (h + "," + t if h else t)
    impact = f"""<div class="impact">
      <div><div class="v">+{ind(e1 - e0)}</div><div class="k">extra EMI every month</div></div>
      <div><div class="v">+{extra} months</div><div class="k">longer loan if the EMI stays the same</div></div>
      <div><div class="v">+{ind((e1 - e0) * n)}</div><div class="k">extra interest over 20 years</div></div>
    </div>
    <p class="muted" style="font-size:.88rem">For a ₹50 lakh home loan over 20 years when the rate rises by {hike:.2f}%, from {base:.2f}% to {base + hike:.2f}%: the EMI goes from {ind(e0)} to {ind(e1)}. <a href="../home-loan-emi-calculator/">Work out your own loan</a> or see <a href="../loan-prepayment-calculator/">how prepaying helps</a>.</p>"""
    faqs = FAQS["interest-rates"]
    faq_html = '<h2>Frequently asked questions</h2><div class="faq">' + "".join(
        f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs) + "</div>"
    p = dict(slug="interest-rates", title=f"Interest Rates in India ({datetime.date.fromisoformat(R['updated']).strftime('%b %Y')}): Repo, FD, Home Loan | Rupify",
             desc="Current RBI repo rate, PPF and small savings rates, top bank FD rates and home and personal loan rates in India, with dates and sources.",
             ld=[{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Home", "item": url("")},
                 {"@type": "ListItem", "position": 2, "name": "Interest rates", "item": url("interest-rates")}]},
                {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                 {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}])
    body = f"""<main id="main"><div class="wrap">
  <div class="page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span aria-current="page">Interest rates</span></nav>
    <h1>Latest interest rates in India</h1>
    <p class="lede">The rates that decide your EMI and your deposit returns, each with the date it was set and where it came from.</p>
    <span class="updated">Page updated {upd}</span>
  </div>
  {ad('leader')}
  <section class="block">
    <h2>RBI repo rate: {R['repo']['rate']:.2f}%</h2>
    <p>{R['repo']['note']}</p>
    {src(R['repo'])}
    <h3>What the latest hike means for a home loan</h3>
    {impact}
    <details class="history"><summary>Repo rate changes since 2020</summary>
    <div class="table-wrap rates-wrap"><table class="data rates-table"><thead><tr><th>From</th><th>Repo rate</th><th>Change</th></tr></thead><tbody>{hrows}</tbody></table></div>
    <p class="muted" style="font-size:.88rem">Source: <a href="{R['repo']['history_source']}" rel="nofollow noopener" target="_blank">RBI monetary policy statements</a>.</p>
    </details>
  </section>
  <section class="block">
    <div class="block-head"><h2>Small savings schemes, {R['small_savings']['period']}</h2><span class="head-links"><a href="../ppf-calculator/">PPF calculator</a><a href="../sukanya-samriddhi-calculator/">Sukanya Samriddhi calculator</a></span></div>
    <div class="table-wrap rates-wrap"><table class="data rates-table"><thead><tr><th>Scheme</th><th>Rate (yearly)</th><th>How interest works</th></tr></thead><tbody>{ss}</tbody></table></div>
    {src(R['small_savings'])}
    <p class="muted" style="font-size:.88rem">The government reviews these rates every quarter. The April–June 2027 rates are usually announced in the last days of March.</p>
  </section>
  <section class="block">
    <div class="block-head"><h2>EPF interest rate: {R['epf']['rate']:.2f}%</h2><a href="../epf-calculator/">EPF calculator</a></div>
    <p>{R['epf']['note']}</p>
    {src(R['epf'])}
  </section>
  {ad('incontent')}
  <section class="block">
    <div class="block-head"><h2>Fixed deposit rates at big banks</h2><a href="../fd-calculator/">FD calculator</a></div>
    <div class="table-wrap rates-wrap"><table class="data rates-table"><thead><tr><th>Bank</th><th>Highest rate, general</th><th>Highest rate, senior citizens</th><th>Tenure and rate card</th></tr></thead><tbody>{fd}</tbody></table></div>
    <div class="warn">{R['fd']['note']}</div>
    {asof(R['fd'], ' Compiled with the help of <a href="https://fds.money/" rel="nofollow noopener" target="_blank">fds.money</a>, which reads each bank&#39;s published rates.')}
  </section>
  <section class="block">
    <div class="block-head"><h2>Highest FD rates at small finance banks</h2><a href="../fd-calculator/">FD calculator</a></div>
    <div class="table-wrap rates-wrap"><table class="data rates-table"><thead><tr><th>Bank</th><th>Highest rate, general</th><th>Highest rate, senior citizens</th><th>Tenure and rate card</th></tr></thead><tbody>{sfb}</tbody></table></div>
    <div class="warn">{R['fd_sfb']['note']}</div>
    {asof(R['fd_sfb'])}
  </section>
  <section class="block">
    <div class="block-head"><h2>Home loan rates</h2><a href="../home-loan-emi-calculator/">Home loan EMI calculator</a></div>
    <div class="table-wrap rates-wrap"><table class="data rates-table"><thead><tr><th>Lender</th><th>Rate (yearly)</th><th>Includes the 4 Dec repo hike?</th></tr></thead><tbody>{hl}</tbody></table></div>
    <div class="warn">{R['home_loan']['note']}</div>
    {asof(R['home_loan'])}
  </section>
  <section class="block">
    <div class="block-head"><h2>Car loan rates</h2><a href="../car-loan-emi-calculator/">Car loan EMI calculator</a></div>
    <div class="table-wrap rates-wrap"><table class="data rates-table"><thead><tr><th>Lender</th><th>Rate (yearly)</th><th>Includes the 4 Dec repo hike?</th></tr></thead><tbody>{cl}</tbody></table></div>
    <p class="muted" style="font-size:.88rem">{R['car_loan']['note']}</p>
    {asof(R['car_loan'])}
  </section>
  <section class="block">
    <div class="block-head"><h2>Personal loan rates</h2><a href="../personal-loan-emi-calculator/">Personal loan EMI calculator</a></div>
    <div class="table-wrap rates-wrap"><table class="data rates-table"><thead><tr><th>Lender</th><th>Starting rate (yearly)</th><th>Includes the 4 Dec repo hike?</th></tr></thead><tbody>{pl}</tbody></table></div>
    <p class="muted" style="font-size:.88rem">{R['personal_loan']['note']}</p>
    {asof(R['personal_loan'])}
  </section>
  <article class="article">{PAGES_CONTENT['interest-rates']}{faq_html}</article>
</div></main>
"""
    return page(p, body, "../")


# ----------------------------------------------------------------------------
# Simple text pages
# ----------------------------------------------------------------------------
def text_page(slug, title, desc, h1, noindex=False):
    p = dict(slug=slug, title=title, desc=desc, noindex=noindex)
    content = PAGES_CONTENT[slug].format(**CONFIG, today=MOD_HUMAN,
                                         form_action=CONFIG["form_endpoint"] or "mailto:" + CONFIG["contact_email"],
                                         form_enctype="" if CONFIG["form_endpoint"] else ' enctype="text/plain"')
    body = f"""<main id="main"><div class="wrap">
  <div class="page-head"><nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span aria-current="page">{h1}</span></nav><h1>{h1}</h1></div>
  <article class="article" style="margin-top:12px">{content}</article>
</div></main>
"""
    return page(p, body, "../")


def guide_page(gd):
    prefix = "../../"
    published = datetime.date.fromisoformat(gd["published"])
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": gd["title"], "description": gd["desc"],
           "datePublished": published.isoformat(), "dateModified": MOD_ISO,
           "author": {"@type": "Organization", "name": CONFIG["owner"], "url": url("about")},
           "publisher": {"@type": "Organization", "name": CONFIG["site_name"], "logo": {"@type": "ImageObject", "url": CONFIG["site_url"] + "/assets/img/apple-touch-icon.png"}},
           "mainEntityOfPage": url("guides/" + gd["slug"]), "image": og_image("guides/" + gd["slug"])},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": url("")},
              {"@type": "ListItem", "position": 2, "name": "Guides", "item": url("guides")},
              {"@type": "ListItem", "position": 3, "name": gd["title"], "item": url("guides/" + gd["slug"])}]}]
    p = dict(slug="guides/" + gd["slug"], title=gd["seo_title"], desc=gd["desc"], ld=ld)
    parts = gd["body"].split("<!--ad-->")
    body_html = parts[0] + (ad("article") + parts[1] if len(parts) > 1 else "")
    cs, cl = gd["calc"]
    others = [x for x in GUIDES if x["slug"] != gd["slug"]][:3]
    more = "".join(f'<li><a href="../{x["slug"]}/">{e(x["title"])}</a></li>' for x in others)
    body = f"""<main id="main"><div class="wrap">
  <div class="page-head" style="max-width:72ch;margin:0 auto">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a> / <a href="../">Guides</a> / <span aria-current="page">{e(gd['title'])}</span></nav>
    <h1 style="font-size:clamp(1.9rem,3.6vw,2.6rem)">{e(gd['title'])}</h1>
    <p class="muted" style="font-size:.92rem">By <a href="../../about/">{CONFIG['owner']}</a>. Published {human(published)}, updated {MOD_HUMAN}. {gd['minutes']}-minute read.</p>
  </div>
  {ad('leader')}
  <article class="article" style="margin-top:8px">
    {body_html}
    <div class="cta-box"><p><b>Work it out with your own numbers.</b></p><a class="btn btn-primary" href="../../{cs}/">{cl}</a></div>
    <h2>More guides</h2>
    <ul>{more}</ul>
  </article>
</div></main>
"""
    return page(p, body, prefix, calc=gd.get("has_calc", False))


def guides_index():
    p = dict(slug="guides", title="Money Guides for India: SIP, Home Loans, Tax, PPF | Rupify",
             desc="Plain-language guides on SIPs, fixed deposits, home loans, prepayment, PPF and income tax for India, each with worked examples and a calculator.",
             ld=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Money guides", "url": url("guides"),
                  "mainEntity": {"@type": "ItemList", "itemListElement": [
                      {"@type": "ListItem", "position": i + 1, "url": url(f"guides/{x['slug']}"), "name": x["title"]} for i, x in enumerate(GUIDES)]}},
                 {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                     {"@type": "ListItem", "position": 1, "name": "Home", "item": url("")},
                     {"@type": "ListItem", "position": 2, "name": "Guides", "item": url("guides")}]}])
    items = "".join(f"""<li class="g-item"><a href="{x['slug']}/"><h2>{e(x['title'])}</h2><p>{e(x['desc'])}</p><span class="muted">{x['minutes']}-minute read</span></a></li>""" for x in GUIDES)
    body = f"""<main id="main"><div class="wrap">
  <div class="page-head"><nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <span aria-current="page">Guides</span></nav>
  <h1>Money guides</h1><p class="lede">Short, practical explainers for the decisions behind the numbers, each with a worked example you can rerun in our calculators.</p></div>
  {ad('leader')}
  <ul class="g-list">{items}</ul>
</div></main>
"""
    return page(p, body, "../")


def not_found():
    p = dict(slug="404", title="Page not found | Rupify", desc="This page doesn't exist.", noindex=True)
    links = "".join(f'<a href="/{s}/">{n}</a>' for _, _, _, items in GROUPS for s, n, _ in items)
    body = f"""<main id="main"><div class="wrap" style="padding:72px 20px">
  <h1>This page doesn't exist</h1>
  <p class="lede muted">The link may be old or mistyped. Pick a calculator below or go to the <a href="/">home page</a>.</p>
  <div class="related">{links}</div>
</div></main>
"""
    return page(p, body, "/")


# ----------------------------------------------------------------------------
# Write everything
# ----------------------------------------------------------------------------
def load_mods():
    try:
        with open(LASTMOD_FILE, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def stamp(slug, text, mods):
    """Fill in the page's last-updated date. The date stays put unless the page's own content
    (title, description, <main>) changed since the last build; asset versions, the footer and
    the header don't count."""
    main = re.search(r"<main.*</main>", text, re.S)
    meta = re.findall(r"<title>.*?</title>|<meta name=\"description\"[^>]*>", text)
    basis = "".join(meta) + (main.group(0) if main else text)
    h = hashlib.sha1(basis.encode("utf-8")).hexdigest()[:16]
    old = mods.get(slug)
    d = old["date"] if old and old.get("hash") == h else TODAY.isoformat()
    mods[slug] = {"hash": h, "date": d}
    if REVIEWED.get(slug, "") > d:
        text = text.replace("Updated " + MOD_HUMAN, "Reviewed " + human(datetime.date.fromisoformat(REVIEWED[slug])))
    text = text.replace(MOD_ISO, d).replace(MOD_HUMAN, human(datetime.date.fromisoformat(d)))
    text = re.sub(r"Published ([^,<]+), updated \1\.", r"Published \1.", text)  # same day: say it once
    return text, d


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    old_mods = load_mods()
    mods, dates = {}, {}

    def out(slug, text):
        text, dates[slug] = stamp(slug, text, old_mods)
        mods[slug] = old_mods[slug]
        write((slug + "/" if slug else "") + "index.html", text)

    out("", home())
    for c in CALCS:
        out(c["slug"], calc_page(c))
    out("interest-rates", rates_page())
    texts = [
        ("about", "About Rupify | Free Finance Calculators for India",
         "Who builds Rupify, how each calculator is checked, where our interest rates and tax slabs come from, and how the site is funded.", "About Rupify"),
        ("contact", "Contact Rupify: Report an Error or Suggest a Calculator",
         "Write to Rupify to report a wrong result or outdated rate, suggest a new calculator, or ask about partnerships. We reply within a few working days.", "Contact us"),
        ("privacy-policy", "Privacy Policy: Cookies, Analytics and Ads | Rupify",
         "What Rupify collects and what it doesn't: calculator inputs stay in your browser, and analytics or ad cookies are set only after you accept them.", "Privacy policy"),
        ("disclaimer", "Disclaimer: Estimates, Not Financial Advice | Rupify",
         "Rupify's calculators and guides give estimates for planning. They are not financial, tax or legal advice; confirm figures with your bank or adviser.", "Disclaimer"),
        ("terms", "Terms of Use | Rupify Finance Calculators",
         "The terms for using Rupify's free calculators, guides and rates: personal use, no advice, third-party links and ads, and the laws that apply.", "Terms of use"),
    ]
    for slug, t, d, h in texts:
        out(slug, text_page(slug, t, d, h))
    write("404.html", not_found())
    out("guides", guides_index())
    for gd in GUIDES:
        out("guides/" + gd["slug"], guide_page(gd))

    slugs = [""] + [c["slug"] for c in CALCS] + ["interest-rates", "guides"] + ["guides/" + x["slug"] for x in GUIDES] + [t[0] for t in texts]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for s in slugs:
        pr = "1.0" if s == "" else "0.9" if s in [c["slug"] for c in CALCS] or s == "interest-rates" else "0.8" if s.startswith("guides") else "0.3"
        sm += f"  <url><loc>{url(s)}</loc><lastmod>{dates[s]}</lastmod><priority>{pr}</priority></url>\n"
    sm += "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {CONFIG['site_url']}/sitemap.xml\n")
    if CONFIG["adsense_client"]:
        pub = CONFIG["adsense_client"].replace("ca-", "")
        write("ads.txt", f"google.com, {pub}, DIRECT, f08c47fec0942fa0\n")
    with open(LASTMOD_FILE, "w", encoding="utf-8") as f:
        json.dump(mods, f, indent=1, sort_keys=True)
        f.write("\n")
    print("Built %d pages for %s" % (len(slugs) + 1, CONFIG["site_url"]))


if __name__ == "__main__":
    main()
