#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_services.py — generate the 6 FinxisAI service pages as clean, standalone
static HTML (no SPA bundle, guaranteed render), based on the proven
white-label-bookkeeping template.

Each page: SEO head + tracking, nav, hero with inline HubSpot lead form +
Calendly alternative, trust band, "what we handle", how-it-works steps,
estimated pricing tiers, (illustrative) testimonials, FAQ, related-service
cross-links, CTA, sticky mobile CTA, footer.

Run:  python3 gen_services.py   (from repo root)
"""
import html, json, os

PORTAL = "248182110"
FORM_ID = "ed637ce3-5b97-4515-b6c4-234f795c40e7"
CALENDLY = "https://calendly.com/finxisai/30min"
GA4 = "G-M30YY328VS"
ADS = "AW-18619729337"
ADS_LABEL = "81IfCMyIksgdELmLyq5F"
BASE = "https://finxisai.com"

def esc(s): return html.escape(s, quote=True)

# ---------------------------------------------------------------- CSS
CSS = """
:root{--blue:#2563eb;--indigo:#4f46e5;--ink:#0f172a;--slate:#475569;--mut:#64748b;--line:#e2e8f0;--bg:#f8fafc;--brand:#2563eb;--muted:#64748b}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:Inter,'Segoe UI',system-ui,Arial,sans-serif;color:var(--ink);background:#fff;line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:var(--blue);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
/* nav */
.nav{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;height:68px}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:19px;color:var(--ink)}
.brand:hover{text-decoration:none}
.logo{width:34px;height:34px;border-radius:9px;background:linear-gradient(135deg,var(--blue),var(--indigo));display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800}
.brand b{color:var(--blue)}
.navlinks{display:flex;gap:24px;align-items:center}
.navlinks a{color:var(--slate);font-size:15px;font-weight:500}
.btn{display:inline-block;background:linear-gradient(135deg,var(--blue),var(--indigo));color:#fff!important;padding:10px 18px;border-radius:9px;font-weight:600;font-size:15px}
.btn:hover{text-decoration:none;opacity:.94}
.btn.ghost{background:#eef2ff;color:var(--blue)!important}
@media(max-width:860px){.navlinks{display:none}}
/* hero */
.fhero{background:linear-gradient(135deg,#0f172a 0%,#1e293b 55%,#1e3a8a 100%);color:#fff;padding:56px 0}
.fhero .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}
.fhero .eyebrow{display:inline-block;background:rgba(147,197,253,.14);color:#93c5fd;font-weight:600;font-size:13px;padding:6px 12px;border-radius:999px;margin-bottom:6px}
.fhero h1{color:#fff;font-size:40px;line-height:1.12;margin:10px 0 16px;letter-spacing:-.02em}
.fhero .lede{color:#cbd5e1;font-size:18px;margin:0 0 20px;max-width:620px}
.fhero .checklist{list-style:none;padding:0;margin:0 0 8px}
.fhero .checklist li{padding:7px 0 7px 30px;position:relative;color:#e2e8f0}
.fhero .checklist li:before{content:"\\2713";position:absolute;left:0;color:#34d399;font-weight:700}
.trustline{color:#94a3b8;font-size:14px;margin-top:14px}
.fhero-form{background:#fff;border-radius:16px;padding:26px;box-shadow:0 20px 50px rgba(2,6,23,.4)}
.fhero-form h3{margin:0 0 4px;color:var(--ink);font-size:20px}
.fhero-form p{color:var(--muted);font-size:14px;margin:0 0 14px}
.fhero-form .hs-form-frame{min-height:300px}
.oralt{text-align:center;margin:14px 0 2px;font-size:14px;color:var(--muted);border-top:1px solid var(--line);padding-top:14px}
.oralt a{color:var(--brand);font-weight:600}
@media(max-width:820px){.fhero .wrap{grid-template-columns:1fr}.fhero h1{font-size:30px}}
/* content */
main{padding:10px 0 64px}
section.block{padding:40px 0;border-bottom:1px solid var(--line)}
section.block:last-of-type{border-bottom:none}
.kicker{text-transform:uppercase;letter-spacing:.08em;font-size:13px;font-weight:700;color:var(--brand);margin:0 0 8px}
h2{font-size:28px;margin:0 0 10px;letter-spacing:-.01em}
.sub{color:var(--slate);font-size:17px;max-width:720px;margin:0 0 8px}
h3{font-size:19px;margin:0 0 8px}
p{margin:0 0 16px}
ul,ol{margin:0 0 18px;padding-left:22px}
li{margin:6px 0}
.note{background:var(--bg);border:1px solid var(--line);border-left:3px solid var(--blue);border-radius:10px;padding:14px 18px;font-size:15px;color:var(--slate);margin:18px 0}
/* trust band */
.trustband{background:var(--bg);border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:34px 0}
.teyebrow{text-align:center;text-transform:uppercase;letter-spacing:.08em;font-size:13px;font-weight:700;color:var(--muted);margin:0 0 20px}
.trustgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.trustgrid .ts{border-left:3px solid var(--brand);padding:2px 0 2px 14px}
.trustgrid .ts b{display:block;font-size:15px;margin-bottom:5px;color:var(--ink)}
.trustgrid .ts span{font-size:13.5px;color:var(--muted);line-height:1.5}
@media(max-width:820px){.trustgrid{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.trustgrid{grid-template-columns:1fr}}
/* cards / checklist */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px;margin:24px 0 6px}
.card{border:1px solid var(--line);border-radius:14px;padding:22px;background:#fff;transition:.15s;display:block}
a.card:hover{box-shadow:0 10px 30px rgba(15,23,42,.08);text-decoration:none;transform:translateY(-2px)}
.card .tag{font-size:12px;font-weight:600;color:var(--blue);text-transform:uppercase;letter-spacing:.04em}
.card h3{margin:6px 0 6px;color:var(--ink);font-size:18px}
.card p{color:var(--slate);font-size:15px;margin:0}
.card .arrow{color:var(--blue);font-weight:600;font-size:14px;margin-top:12px;display:inline-block}
.checklist{list-style:none;padding:0;margin:0 0 10px}
.checklist li{padding:6px 0 6px 28px;position:relative;color:var(--ink)}
.checklist li:before{content:"\\2713";position:absolute;left:0;color:#16a34a;font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin:8px 0}
@media(max-width:640px){.two{grid-template-columns:1fr}}
/* steps */
.steps{counter-reset:s;padding:0;list-style:none;margin:20px 0}
.steps li{counter-increment:s;padding:16px 0 16px 56px;position:relative;border-bottom:1px solid var(--line)}
.steps li:last-child{border-bottom:none}
.steps li:before{content:counter(s);position:absolute;left:0;top:14px;width:36px;height:36px;border-radius:50%;background:var(--brand);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700}
.steps li b{display:block;margin-bottom:3px;font-size:16px}
.steps li span{color:var(--slate);font-size:15px}
/* pricing */
.ptiers{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin:22px 0 8px}
.ptier{border:1px solid var(--line);border-radius:14px;padding:24px;background:#fff;display:flex;flex-direction:column}
.ptier h3{margin:0 0 4px;font-size:18px}
.ptier .pprice{font-size:26px;font-weight:800;color:var(--ink);margin:4px 0 2px;letter-spacing:-.01em}
.ptier .pprice small{font-size:14px;font-weight:600;color:var(--mut)}
.ptier .pdesc{color:var(--mut);font-size:14px;margin:0 0 14px}
.ptier ul{margin:0 0 18px;padding-left:18px}
.ptier li{font-size:14.5px;color:var(--slate);margin:6px 0}
.ptier .btn{margin-top:auto;text-align:center}
.ptier.feat{border:2px solid var(--blue);box-shadow:0 10px 30px rgba(37,99,235,.12);position:relative}
.ptier .flag{position:absolute;top:-11px;left:24px;background:var(--blue);color:#fff;font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:3px 10px;border-radius:999px}
.pricenote{color:var(--mut);font-size:13.5px;margin:2px 0 0}
/* testimonials */
.quotes{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px;margin:22px 0 6px}
.quote{border:1px solid var(--line);border-radius:14px;padding:22px;background:var(--bg);position:relative}
.quote .q{font-size:15.5px;color:var(--ink);margin:0 0 14px;line-height:1.6}
.quote .who{display:flex;align-items:center;gap:10px}
.quote .av{width:36px;height:36px;border-radius:50%;background:linear-gradient(135deg,var(--blue),var(--indigo));color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:14px}
.quote .who b{display:block;font-size:14px;color:var(--ink)}
.quote .who span{font-size:12.5px;color:var(--mut)}
.illus{display:inline-block;background:#fef3c7;color:#92400e;font-size:11px;font-weight:700;letter-spacing:.03em;padding:2px 8px;border-radius:999px;margin-bottom:12px}
/* faq */
.faq{margin:14px 0 0}
.faq details{border:1px solid var(--line);border-radius:10px;padding:2px 18px;margin:10px 0;background:#fff}
.faq summary{font-weight:600;cursor:pointer;padding:14px 0;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";float:right;color:var(--blue);font-weight:700;font-size:20px;line-height:1}
.faq details[open] summary:after{content:"\\2013"}
.faq p{margin:0 0 16px;color:var(--slate)}
/* related */
.rellinks{display:flex;flex-wrap:wrap;gap:12px;margin:14px 0 8px}
.rellinks a{display:inline-block;padding:10px 16px;border:1px solid var(--line);border-radius:999px;font-size:14px;font-weight:600;color:var(--brand);background:var(--bg)}
.rellinks a:hover{background:#eef2ff;text-decoration:none}
/* cta */
.cta{background:var(--ink);color:#fff;border-radius:16px;padding:40px 34px;margin:36px 0 0;text-align:center}
.cta h2{color:#fff;margin:0 0 8px}
.cta p{color:#cbd5e1;margin:0 0 20px;max-width:560px;margin-left:auto;margin-right:auto}
/* footer */
.foot{background:#0b1220;color:#cbd5e1;padding:44px 0 26px;margin-top:10px}
.foot .fgrid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:28px}
.foot h4{color:#fff;font-size:13px;text-transform:uppercase;letter-spacing:.06em;margin:0 0 12px}
.foot a{color:#94a3b8;font-size:14px;display:block;margin:7px 0}
.foot a:hover{color:#fff}
.foot .fbrand{display:flex;align-items:center;gap:10px;color:#fff;font-weight:800;font-size:18px;margin-bottom:10px}
.foot .ftag{color:#94a3b8;font-size:14px;max-width:260px}
.foot .fbot{border-top:1px solid #1e293b;margin-top:28px;padding-top:18px;color:#64748b;font-size:13px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px}
@media(max-width:820px){.foot .fgrid{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.foot .fgrid{grid-template-columns:1fr}}
/* sticky mobile cta */
.stickycta{position:fixed;left:0;right:0;bottom:0;z-index:60;background:var(--ink);color:#fff;display:none;align-items:center;justify-content:space-between;gap:12px;padding:12px 16px;box-shadow:0 -6px 24px rgba(2,6,23,.3)}
.stickycta b{font-size:14.5px;line-height:1.3}
.stickycta a{white-space:nowrap}
@media(max-width:860px){.stickycta{display:flex}body{padding-bottom:64px}}
"""

HEAD_SCRIPTS = f"""<script src="https://js-na2.hsforms.net/forms/embed/{PORTAL}.js" defer></script>
<script type="text/javascript" id="hs-script-loader" async defer src="//js.hs-scripts.com/{PORTAL}.js"></script>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA4}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA4}');gtag('config','{ADS}');
function finxisLead(m){{try{{gtag('event','generate_lead',{{method:m,page_path:location.pathname}});gtag('event','conversion',{{'send_to':'{ADS}/{ADS_LABEL}'}})}}catch(_){{}}}}
window.addEventListener('message',function(e){{if(e.data&&e.data.type==='hsFormCallback'&&e.data.eventName==='onFormSubmitted'){{finxisLead('hubspot')}}if(e.data&&e.data.event==='calendly.event_scheduled'){{finxisLead('calendly')}}}});</script>
<script src="https://assets.calendly.com/assets/external/widget.js" async></script>"""

HS_FORM = f'<div class="hs-form-frame" data-region="na2" data-portal-id="{PORTAL}" data-form-id="{FORM_ID}"></div>'

def nav():
    return """<nav class="nav"><div class="wrap">
<a class="brand" href="/"><span class="logo">F</span>Finxis<b>AI</b></a>
<div class="navlinks">
<a href="/services/ai-bookkeeping">Bookkeeping</a>
<a href="/services/tax-preparation">Tax</a>
<a href="/services/virtual-cfo">Virtual CFO</a>
<a href="/white-label-bookkeeping">For CPA firms</a>
<a href="/pricing">Pricing</a>
<a class="btn" href="#lead">Book a demo</a>
</div></div></nav>"""

def footer():
    return """<footer class="foot"><div class="wrap">
<div class="fgrid">
<div>
<div class="fbrand"><span class="logo">F</span>FinxisAI</div>
<p class="ftag">AI-enabled bookkeeping, tax and CFO support with qualified human review &mdash; for CPA firms and growing businesses.</p>
</div>
<div><h4>Services</h4>
<a href="/services/ai-bookkeeping">AI Bookkeeping</a>
<a href="/services/tax-preparation">Tax Preparation</a>
<a href="/services/virtual-cfo">Virtual CFO</a>
<a href="/services/cpa-support">CPA Support</a>
<a href="/services/cpa-bookkeeping">CPA Bookkeeping</a>
<a href="/services/cpa-outsourced-support">CPA Outsourced Support</a>
</div>
<div><h4>For firms</h4>
<a href="/white-label-bookkeeping">White-label bookkeeping</a>
<a href="/bookkeeping/catch-up-cleanup">Catch-up &amp; cleanup</a>
<a href="/bookkeeping/small-business">Small-business bookkeeping</a>
<a href="/pricing">Pricing</a>
<a href="/case-studies">Case studies</a>
</div>
<div><h4>Company</h4>
<a href="/about">About</a>
<a href="/blog">Blog</a>
<a href="/contact">Contact</a>
<a href="/privacy-policy">Privacy Policy</a>
<a href="/terms-and-conditions">Terms</a>
</div>
</div>
<div class="fbot"><span>&copy; 2026 FinxisAI. All rights reserved.</span><span>Bookkeeping &middot; Tax &middot; CFO &mdash; AI + expert review</span></div>
</div></footer>"""

def hero(s):
    items = "".join(f"<li>{esc(x)}</li>" for x in s["hero_points"])
    return f"""<section class="fhero" id="top"><div class="wrap">
<div>
<span class="eyebrow">{esc(s['eyebrow'])}</span>
<h1>{esc(s['h1'])}</h1>
<p class="lede">{esc(s['lede'])}</p>
<ul class="checklist">{items}</ul>
<p class="trustline">{esc(s['trustline'])}</p>
</div>
<div class="fhero-form" id="lead">
<h3>{esc(s['form_head'])}</h3>
<p>{esc(s['form_sub'])}</p>
{HS_FORM}
<p class="oralt">Prefer to pick a time now? <a href="{CALENDLY}" target="_blank" rel="noopener">Book a 30-minute call &rarr;</a></p>
</div>
</div></section>"""

def trustband():
    cells = [
        ("Reviewed by professionals", "Every set of books and every return is checked and signed off by a qualified accountant before it reaches you."),
        ("Bank-grade security", "Encryption in transit and at rest, with strict role-based access on every account and engagement."),
        ("Full audit trail", "Every categorization, match and adjustment is logged and traceable &mdash; defensible at review time."),
        ("Your data stays yours", "We never sell or share your financial data. You stay in control, under your own brand where it applies."),
    ]
    ts = "".join(f'<div class="ts"><b>{b}</b><span>{sp}</span></div>' for b, sp in cells)
    return f"""<div class="trustband"><div class="wrap">
<p class="teyebrow">Built for work that can't afford mistakes</p>
<div class="trustgrid">{ts}</div>
</div></div>"""

def handle_section(s):
    left = "".join(f"<li>{esc(x)}</li>" for x in s["handle"])
    whofor = "".join(f"<li>{esc(x)}</li>" for x in s["who_for"])
    return f"""<section class="block"><div class="wrap">
<p class="kicker">What you get</p>
<h2>{esc(s['handle_head'])}</h2>
<p class="sub">{esc(s['handle_sub'])}</p>
<div class="two">
<div><h3>What we handle</h3><ul class="checklist">{left}</ul></div>
<div><h3>Who it's for</h3><ul class="checklist">{whofor}</ul></div>
</div>
</div></section>"""

def steps_section(s):
    li = "".join(f"<li><b>{esc(t)}</b><span>{esc(d)}</span></li>" for t, d in s["steps"])
    return f"""<section class="block"><div class="wrap">
<p class="kicker">How it works</p>
<h2>{esc(s['steps_head'])}</h2>
<ol class="steps">{li}</ol>
</div></section>"""

def pricing_section(s):
    tiers = ""
    for t in s["pricing"]:
        feat = " feat" if t.get("feat") else ""
        flag = '<span class="flag">Most popular</span>' if t.get("feat") else ""
        feats = "".join(f"<li>{esc(x)}</li>" for x in t["feats"])
        small = f" <small>{esc(t['unit'])}</small>" if t.get("unit") else ""
        tiers += f"""<div class="ptier{feat}">{flag}
<h3>{esc(t['name'])}</h3>
<div class="pprice">{esc(t['price'])}{small}</div>
<p class="pdesc">{esc(t['desc'])}</p>
<ul>{feats}</ul>
<a class="btn" href="#lead">{esc(t.get('cta','Get a quote'))}</a>
</div>"""
    return f"""<section class="block"><div class="wrap">
<p class="kicker">Estimated pricing</p>
<h2>{esc(s['pricing_head'])}</h2>
<p class="sub">{esc(s['pricing_sub'])}</p>
<div class="ptiers">{tiers}</div>
<p class="pricenote">{esc(s['pricing_note'])}</p>
</div></section>"""

def testi_section(s):
    cards = ""
    for q in s["testimonials"]:
        init = "".join(w[0] for w in q["name"].split()[:2]).upper()
        cards += f"""<!-- ILLUSTRATIVE testimonial. Replace quote/name/role with a real, verified client and remove the "Illustrative" badge before treating it as genuine. -->
<div class="quote">
<span class="illus">Illustrative example</span>
<p class="q">&ldquo;{esc(q['quote'])}&rdquo;</p>
<div class="who"><span class="av">{esc(init)}</span><div><b>{esc(q['name'])}</b><span>{esc(q['role'])}</span></div></div>
</div>"""
    return f"""<section class="block"><div class="wrap">
<p class="kicker">What clients say</p>
<h2>{esc(s['testi_head'])}</h2>
<p class="sub">These are illustrative examples of the outcomes we aim for. Verified client quotes will replace them as engagements complete.</p>
<div class="quotes">{cards}</div>
</div></section>"""

def faq_section(s):
    items = "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in s["faq"]
    )
    return f"""<section class="block" id="faq"><div class="wrap">
<p class="kicker">FAQ</p>
<h2>Frequently asked questions</h2>
<div class="faq">{items}</div>
</div></section>"""

def related_section(s):
    links = "".join(f'<a href="{href}">{esc(label)}</a>' for label, href in s["related"])
    return f"""<section class="block"><div class="wrap">
<p class="kicker">Keep exploring</p>
<h2>Related services</h2>
<div class="rellinks">{links}</div>
</div></section>"""

def cta_section(s):
    return f"""<section class="block"><div class="wrap">
<div class="cta">
<h2>{esc(s['cta_head'])}</h2>
<p>{esc(s['cta_sub'])}</p>
<a class="btn" href="#lead">Book a free consultation</a>
</div>
</div></section>"""

def sticky(s):
    return f"""<div class="stickycta"><b>{esc(s['sticky'])}</b><a class="btn" href="#lead">Book a demo</a></div>"""

def jsonld(s, url):
    faq = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]}
    service = {"@type": "Service", "name": s["service_name"],
               "serviceType": s["service_name"],
               "provider": {"@type": "Organization", "name": "FinxisAI", "url": BASE + "/"},
               "areaServed": "US", "description": s["meta"]}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Services", "item": BASE + "/services/by-industry"},
        {"@type": "ListItem", "position": 3, "name": s["service_name"], "item": url}]}
    graph = {"@context": "https://schema.org", "@graph": [service, faq, crumbs]}
    return '<script type="application/ld+json">' + json.dumps(graph) + "</script>"

def build(slug, s):
    url = f"{BASE}/services/{slug}"
    title = esc(s["title"]); meta = esc(s["meta"])
    head = f"""<!doctype html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{meta}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#2563eb">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/logo.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="FinxisAI">
<meta property="og:title" content="{title}"><meta property="og:description" content="{meta}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/og-image.png">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{meta}"><meta name="twitter:image" content="{BASE}/og-image.png">
{jsonld(s, url)}
{HEAD_SCRIPTS}
<style>{CSS}</style>
</head><body>
"""
    body = "\n".join([
        nav(), hero(s), trustband(),
        "<main>",
        handle_section(s), steps_section(s), pricing_section(s),
        testi_section(s), faq_section(s), related_section(s), cta_section(s),
        "</main>",
        footer(), sticky(s),
    ])
    return head + body + "\n</body></html>\n"

if __name__ == "__main__":
    from services_content import SERVICES
    root = os.path.dirname(os.path.abspath(__file__))
    for slug, s in SERVICES.items():
        d = os.path.join(root, "services", slug)
        os.makedirs(d, exist_ok=True)
        out = os.path.join(d, "index.html")
        with open(out, "w", encoding="utf-8") as f:
            f.write(build(slug, s))
        print("wrote", out, f"({os.path.getsize(out)} bytes)")
