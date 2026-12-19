#!/usr/bin/env python3
"""Generates the static site. Bump VERSION to bust caches on CSS/JS/logo links."""
import pathlib, shutil
VERSION = "1.0.1"
PHONE_TEL = "+919960007326"; PHONE_TXT = "+91 99600 07326"; WA = "919960007326"
WA_DEFAULT = "Hello Starlightz Adobes, I'd like to know more about your new projects."
from urllib.parse import quote
WA_URL = f"https://wa.me/{WA}?text={quote(WA_DEFAULT)}"
ROOT = pathlib.Path(__file__).parent
WA_PATH = "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"

ICONS = {
"shield":'<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
"ban":'<circle cx="12" cy="12" r="10"/><path d="m4.9 4.9 14.2 14.2"/>',
"building":'<path d="M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18Z"/><path d="M6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2"/><path d="M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2"/><path d="M10 6h4M10 10h4M10 14h4M10 18h4"/>',
"tag":'<path d="M12.586 2.586A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.426 2.426 0 0 0 3.42 0l6.58-6.58a2.426 2.426 0 0 0 0-3.42z"/><circle cx="7.5" cy="7.5" r=".5" fill="currentColor"/>',
"handshake":'<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
"rocket":'<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/>',
"calendar":'<path d="M8 2v4M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/><path d="m9 16 2 2 4-4"/>',
"coins":'<circle cx="8" cy="8" r="6"/><path d="M18.09 10.37A6 6 0 1 1 10.34 18"/><path d="M7 6h1v4"/><path d="m16.71 13.88.7.71-2.82 2.82"/>',
"headset":'<path d="M3 11h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-5Zm0 0a9 9 0 1 1 18 0m0 0v5a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3Z"/><path d="M21 16v2a4 4 0 0 1-4 4h-5"/>',
"home":'<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
"trend":'<path d="M16 7h6v6"/><path d="m22 7-8.5 8.5-5-5L2 17"/>',
"office":'<rect width="16" height="20" x="4" y="2" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
"phone":'<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/>',
"mail":'<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
"pin":'<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
"arrow":'<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
"menu":'<path d="M4 6h16M4 12h16M4 18h16"/>',
"close":'<path d="M18 6 6 18M6 6l12 12"/>',
"check":'<path d="M20 6 9 17l-5-5"/>',
"x":'<path d="M18 6 6 18M6 6l12 12"/>',
"star":'<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/>',
"chev":'<path d="m6 9 6 6 6-6"/>',
"clock":'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
"file":'<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8M16 13H8M16 17H8"/>',
"search":'<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
"users":'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
"bank":'<path d="M3 22h18M6 18v-7M10 18v-7M14 18v-7M18 18v-7"/><path d="M12 2 20 7H4z"/>',
"percent":'<path d="M19 5 5 19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
"eye":'<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
"scale":'<path d="M12 3v18M5 21h14"/><path d="m5 8-3 7a4 4 0 0 0 6 0z"/><path d="m19 8-3 7a4 4 0 0 0 6 0z"/><path d="M3 8h18"/>',
}
def ic(n, cls=""):
    return f'<svg class="ic {("ic-"+n) if n=="arrow" else ""} {cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'.replace("  "," ")
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k,v in ICONS.items()) + '</defs></svg>'
WA_SVG = f'<svg class="wa-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{WA_PATH}"/></svg>'

PHOTO_CYCLES = {
    "Residential Apartments": [1571460, 1642125, 1457842,  apartment_id if False else 1571460],
    "Villas &amp; Row Houses": [1396122, 323780, 259588],
    "Commercial Spaces": [ office_id if False else 1170412, 1496373, 1181406],
    "Investment Opportunities": [323780, 1642125, 1396122],
    "About us image": [3184291],
    "Team member photo": [1181690, 3760263, 3771118, 3771089],
}
_PHOTO_COUNTS = {}
def photo_url(label):
    if label == "Map placeholder":
        return f"assets/img/placeholder.svg?v={VERSION}"
    ids = PHOTO_CYCLES.get(label, [323780])
    index = _PHOTO_COUNTS.get(label, 0)
    _PHOTO_COUNTS[label] = index + 1
    photo_id = ids[index % len(ids)]
    return f"https://images.pexels.com/photos/{photo_id}/pexels-photo-{photo_id}.jpeg?auto=compress&cs=tinysrgb&w=1600"

def ph(label, ratio="4/3", badge=""):
    b = f'<span class="badge">{badge}</span>' if badge else ""
    src = photo_url(label)
    suffix = " (illustrative stock photo)" if label != "Map placeholder" else " (map placeholder)"
    return f'<figure class="ph" style="--r:{ratio}">{b}<img src="{src}" alt="{label}{suffix}" width="800" height="600" loading="lazy" decoding="async"><figcaption>{label}</figcaption></figure>'

NAV = [("index.html","Home"),("about.html","About Us"),("projects.html","Projects"),("why-us.html","Why Us"),("loan-support.html","Loan Support"),("contact.html","Contact Us")]

def header(active):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==active else ""}>{t}</a>' for h,t in NAV)
    dl = "".join(f'<a class="dl" style="--i:{i}" href="{h}"{" aria-current=\"page\"" if h==active else ""}>{t}{ic("arrow")}</a>' for i,(h,t) in enumerate(NAV))
    return f'''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<header class="site-header"><div class="container nav-wrap">
<a class="logo" href="index.html" aria-label="Starlightz Adobes home"><img src="assets/img/logo.svg?v={VERSION}" alt="Starlightz Adobes" width="190" height="49"></a>
<nav class="nav" aria-label="Main">{links}</nav>
<div class="nav-actions"><a class="btn btn-navy btn-sm call-btn" href="tel:{PHONE_TEL}">{ic("phone")}<span>{PHONE_TXT}</span></a>
<button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">{ic("menu","i-menu")}{ic("close","i-close")}</button></div>
</div></header>
<div class="drawer" id="drawer">{dl}<a class="btn btn-wa" href="{WA_URL}" target="_blank" rel="noopener">{WA_SVG} Chat on WhatsApp</a></div>'''

def footer():
    fl = "".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    return f'''<footer class="site-footer"><div class="container">
<div class="foot-grid">
<div class="foot-logo"><img src="assets/img/logo-light.svg?v={VERSION}" alt="Starlightz Adobes" width="190" height="49" loading="lazy"><p>Your trusted channel partner for new residential and commercial projects. Best price, zero brokerage, support until possession.</p></div>
<div><h4>Quick links</h4><ul>{fl}</ul></div>
<div><h4>Explore</h4><ul><li><a href="projects.html">Residential apartments</a></li><li><a href="projects.html">Villas &amp; row houses</a></li><li><a href="projects.html">Commercial spaces</a></li><li><a href="projects.html">Investment opportunities</a></li></ul></div>
<div><h4>Get in touch</h4><ul>
<li class="contact-line">{ic("phone")}<a href="tel:{PHONE_TEL}">{PHONE_TXT}</a></li>
<li class="contact-line">{WA_SVG}<a href="{WA_URL}" target="_blank" rel="noopener">WhatsApp us</a></li>
<li class="contact-line">{ic("pin")}<span>Office address, City, State</span></li></ul></div>
</div>
<div class="foot-bottom"><span>© 2026 Starlightz Adobes. All rights reserved.</span><span>RERA details &amp; disclaimer: placeholder text</span></div>
</div></footer>
<a class="wa-float" href="{WA_URL}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WA_SVG.replace('class="wa-ico"','')}<span>Chat on WhatsApp</span></a>'''

def page(fname, title, desc, body, hero=""):
    html = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} | Starlightz Adobes</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a1d42">
<link rel="icon" type="image/svg+xml" href="assets/img/logo-mark.svg?v={VERSION}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="assets/css/style.css?v={VERSION}">
<script>document.documentElement.classList.add("js")</script>
</head><body>
{SPRITE}
{header(fname)}
<main id="main">
{hero}{body}
</main>
{footer()}
<script src="assets/js/main.js?v={VERSION}" defer></script>
</body></html>'''
    (ROOT/fname).write_text(html, encoding="utf-8")

def sub_hero(h1, lead):
    return f'<section class="hero hero-sm"><div class="hero-bg"></div><div class="container"><div class="hero-inner hero-anim"><h1>{h1}</h1><span class="bar" style="background:var(--gold-500)"></span><p class="lead">{lead}</p></div></div></section>'

def sec_head(h, p="", center=False):
    return f'<div class="sec-head rv{" center" if center else ""}"><h2>{h}</h2><span class="bar"></span>{"<p>"+p+"</p>" if p else ""}</div>'

def cta(h="Ready to book your dream home?", p="Talk to our team today. We shortlist, compare and negotiate for you at no cost."):
    return f'''<section class="section"><div class="container"><div class="cta rv rv-s"><div><h2>{h}</h2><p>{p}</p></div>
<div class="actions"><a class="btn" href="contact.html">Book a free site visit {ic("arrow")}</a><a class="btn btn-wa" href="{WA_URL}" target="_blank" rel="noopener">{WA_SVG} WhatsApp us</a></div></div></div></section>'''

def faq(items):
    out = ""
    for q,a in items:
        out += f'<div class="faq-item rv"><button class="faq-q" type="button" aria-expanded="false">{q}{ic("chev")}</button><div class="faq-a"><div><p>{a}</p></div></div></div>'
    return f'<div class="faq">{out}</div>'

WHY = [("tag","Guaranteed Best Price on New Projects"),("handshake","100% No Brokerage"),("rocket","Exclusive Pre-Launch &amp; Launch Offers"),("building","Direct Access to Top Builders"),("calendar","Free Site Visits &amp; Project Comparison"),("coins","Home Loan Assistance"),("headset","End-to-End Support Until Possession")]
CATS = [("Residential Apartments","building"),("Villas &amp; Row Houses","home"),("Commercial Spaces","office"),("Investment Opportunities","trend")]
PROJECTS = [
("Skyline Heights","apartments","Residential Apartments","Location Name, City","2 &amp; 3 BHK","Pre-launch"),
("Palm Grove Villas","villas","Villas & Row Houses","Location Name, City","3 &amp; 4 BHK villas","New launch"),
("Corporate Square","commercial","Commercial Spaces","Location Name, City","Office &amp; retail","Ready soon"),
("Green Meadows","apartments","Residential Apartments","Location Name, City","1, 2 &amp; 3 BHK","Under construction"),
("The Orchard Row Homes","villas","Villas & Row Houses","Location Name, City","3 BHK row houses","New launch"),
("Trade Hub Plaza","commercial","Commercial Spaces","Location Name, City","Shops &amp; showrooms","Pre-launch"),
("Urban Nest Plots","investment","Investment Opportunities","Location Name, City","Plots &amp; land","Limited units"),
("Riverside Residency","apartments","Residential Apartments","Location Name, City","2 &amp; 3 BHK","Possession soon"),
("Growth Corridor Homes","investment","Investment Opportunities","Location Name, City","High-growth zone","Early bird"),
]
def proj_card(p, i=0, filt=True):
    n,t,lab,loc,conf,badge = p
    return f'''<article class="proj-item rv" style="--d:{(i%3)*.08}s" data-type="{t}"><div class="proj">{ph(lab.replace("&","&amp;"),"16/10",badge)}
<div class="proj-body"><h3>{n}</h3><div class="meta">{ic("pin")}{loc}</div><div class="meta">{ic("home")}{conf}</div><div class="price">Price on request</div>
<a class="btn btn-sm" href="{WA_URL.split("?")[0]}?text={quote("Hello, I'm interested in "+n+". Please share details.")}" target="_blank" rel="noopener">{WA_SVG} Enquire on WhatsApp</a></div></div></article>'''

def emi_block():
    return f'''<div class="panel rv"><div class="calc" id="emi">
<div><div class="range-row"><div class="top"><label for="amt" style="margin:0">Loan amount</label><output id="amt-o" for="amt"></output></div><input id="amt" type="range" min="10" max="500" step="5" value="60"></div>
<div class="range-row"><div class="top"><label for="rate" style="margin:0">Interest rate (p.a.)</label><output id="rate-o" for="rate"></output></div><input id="rate" type="range" min="6" max="14" step="0.05" value="8.5"></div>
<div class="range-row"><div class="top"><label for="yrs" style="margin:0">Tenure</label><output id="yrs-o" for="yrs"></output></div><input id="yrs" type="range" min="5" max="30" step="1" value="20"></div>
<p class="note">Indicative figures only. Final rates and eligibility depend on the lender.</p></div>
<div class="emi-out"><div class="donut" id="donut"><div><span><small>Monthly EMI</small><b id="emi-v"></b></span></div></div>
<div class="legend"><span><i style="background:var(--navy-800)"></i>Principal</span><span><i style="background:var(--gold-500)"></i>Interest</span></div>
<div class="sum"><div><span>Total interest</span><b id="int-v"></b></div><div><span>Total payable</span><b id="tot-v"></b></div></div></div></div></div>'''

# ---------- HOME ----------
hero = f'''<section class="hero"><div class="hero-bg" role="img" aria-label="Modern residential architecture"></div><div class="container"><div class="hero-inner hero-anim">
<span class="kicker">Your trusted channel partner</span>
<h1>Book Your <em>Dream Home</em><small>at the Lowest Possible Price</small></h1>
<p class="lead">Get the best deals on new residential &amp; commercial projects from top builders, with complete support from selection to possession.</p>
<div class="actions"><a class="btn" href="projects.html">Explore Projects {ic("arrow")}</a><a class="btn btn-ghost" href="{WA_URL}" target="_blank" rel="noopener">{WA_SVG} Chat on WhatsApp</a></div>
</div></div></section>
<section class="trust" aria-label="Key benefits"><div class="container"><ul class="rv rv-s">
<li>{ic("shield")}Guaranteed Best Price</li><li>{ic("ban")}No Brokerage</li><li>{ic("building")}Direct Builder Offers</li></ul></div></section>'''

why_tiles = "".join(f'<div class="tile rv" style="--d:{i*.06}s">{ic(i_)}<span>{t}</span></div>' for i,(i_,t) in enumerate(WHY))
cat_cards = "".join(f'<a class="cat rv" style="--d:{i*.08}s" href="projects.html">{ph(t,"16/10")}<span class="cat-label">{ic(i_)}{t}</span></a>' for i,(t,i_) in enumerate(CATS))
featured = "".join(proj_card(p,i) for i,p in enumerate(PROJECTS[:6]))
steps = [("Tell us what you need","Share your budget, location and property type on a call or WhatsApp."),("We shortlist &amp; compare","Get a curated list of projects with transparent price comparisons."),("Free site visits","Visit shortlisted projects with us. We arrange pick-up and builder meetings."),("Negotiate &amp; book","We secure the best builder price and offers before you pay a rupee."),("Loan &amp; paperwork","Our team coordinates bank loans, agreements and registration."),("Possession &amp; beyond","We stay with you until the keys are in your hand.")]
step_html = "".join(f'<div class="step rv" style="--d:{i*.07}s"><h3>{h}</h3><p>{p}</p></div>' for i,(h,p) in enumerate(steps))
builders = "".join(f'<div class="logo-ph">Builder Logo {i}</div>' for i in range(1,9))
testi = [("Customer Name","Buyer, Residential Apartment","Replace this placeholder with a real testimonial from a happy customer. Keep it short, specific and honest."),("Customer Name","Investor, Commercial Space","Replace this placeholder with a real testimonial from a happy customer. Mention what made the experience good."),("Customer Name","Buyer, Villa","Replace this placeholder with a real testimonial from a happy customer, ideally mentioning savings or support.")]
tm = "".join(f'<div class="card quote rv" style="--d:{i*.1}s"><div class="stars" aria-label="5 out of 5 stars">{ic("star")*5}</div><p>“{t}”</p><div class="who"><div class="avatar">{n[0]}</div><div><b>{n}</b><small>{r}</small></div></div></div>' for i,(n,r,t) in enumerate(testi))
home_faq = faq([("Do I really pay no brokerage?","Yes. You pay the builder's price and nothing extra to us. We are rewarded by the builder, not by you."),("Is the price the same as booking directly with the builder?","You get the builder's best available price, plus pre-launch and channel-partner offers that are often not visible to walk-in buyers."),("Can you help with a home loan?","Yes. We connect you with partner banks, compare offers and help with documentation until disbursement."),("Do you charge for site visits?","No. Site visits and project comparisons are free, with no obligation to book.")])

home_body = f'''
<section class="section"><div class="container split"><div class="sec-head rv" style="margin:0"><h2>Why Buy Through Starlightz Adobes?</h2><span class="bar"></span></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,170px),1fr))">{why_tiles}</div></div></section>

<section class="section alt"><div class="container split"><div class="sec-head rv" style="margin:0"><h2>Find Your Perfect Property</h2><span class="bar"></span><p>Explore a wide range of new projects across residential, commercial and investment options.</p></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))">{cat_cards}</div></div></section>

<section class="section dark"><div class="container"><div class="stats">
<div class="stat rv"><b data-count="500" data-suffix="+">0</b><span>Happy families</span></div>
<div class="stat rv" style="--d:.08s"><b data-count="50" data-suffix="+">0</b><span>Builder partners</span></div>
<div class="stat rv" style="--d:.16s"><b data-count="100" data-suffix="%">0</b><span>No brokerage</span></div>
<div class="stat rv" style="--d:.24s"><b data-count="25" data-suffix="+">0</b><span>Cities &amp; micro-markets</span></div></div></div></section>

<section class="section"><div class="container">{sec_head("Featured Projects","A few handpicked launches from our builder partners. Contact us for the full list and today's best price.")}
<div class="grid g3">{featured}</div><p class="rv" style="text-align:center;margin:2rem 0 0"><a class="btn btn-navy" href="projects.html">View all projects {ic("arrow")}</a></p></div></section>

<section class="section alt"><div class="container">{sec_head("How It Works","From the first call to the day you get your keys.",True)}<div class="steps">{step_html}</div></div></section>

<section class="section"><div class="container">{sec_head("Our Builder Partners","Direct tie-ups mean better prices and early access.",True)}</div>
<div class="marquee rv" aria-label="Builder partner logos (placeholders)"><div class="track">{builders}{builders}</div></div></section>

<section class="section alt"><div class="container">{sec_head("What Our Customers Say")}<div class="grid g3">{tm}</div></div></section>

<section class="section"><div class="container">{sec_head("Plan Your Home Loan","Check your monthly EMI before you shortlist a project.",True)}{emi_block()}
<p class="rv" style="text-align:center;margin:1.5rem 0 0"><a class="btn btn-navy" href="loan-support.html">Get loan assistance {ic("arrow")}</a></p></div></section>

<section class="section alt"><div class="container">{sec_head("Frequently Asked Questions","",True)}{home_faq}</div></section>
{cta()}'''
page("index.html","Book Your Dream Home at the Lowest Possible Price","Starlightz Adobes is your trusted channel partner for new residential and commercial projects. Best price, no brokerage, direct builder offers.",home_body,hero)

# ---------- ABOUT ----------
values = [("shield","Transparency","Clear pricing and honest advice. No hidden charges, ever."),("users","Buyer first","We work for the buyer. Our recommendations follow your needs, not a builder's targets."),("handshake","Strong builder ties","Long-standing relationships that unlock better deals and early access."),("headset","Lifelong support","From shortlisting to possession and after, we stay reachable.")]
vals = "".join(f'<div class="card rv" style="--d:{i*.08}s"><div class="icon-badge">{ic(i_)}</div><h3>{t}</h3><p class="muted">{d}</p></div>' for i,(i_,t,d) in enumerate(values))
team = "".join(f'<div class="rv" style="--d:{i*.08}s">{ph("Team member photo","1/1")}<h3 style="margin:.8rem 0 0;font-size:1.05rem">Team Member Name</h3><p class="muted" style="margin:0">Designation</p></div>' for i in range(4))
about_body = f'''
<section class="section"><div class="container two"><div class="rv rv-l"><h2 class="h2">Your trusted channel partner for new projects</h2><span class="bar"></span>
<p>Starlightz Adobes helps families and investors buy new homes and commercial spaces at the lowest possible price. We partner directly with leading builders, so you get access to launch offers, pre-launch pricing and the best available deals without paying brokerage.</p>
<p>Replace this paragraph with your company story: when you started, how many customers you have helped and what makes your approach different.</p>
<ul class="checks"><li>{ic("check")}Direct tie-ups with top builders</li><li>{ic("check")}Free site visits and project comparison</li><li>{ic("check")}Home loan help and paperwork support</li></ul></div>
<div class="rv rv-r">{ph("About us image","4/3")}</div></div></section>
<section class="section dark"><div class="container"><div class="stats">
<div class="stat rv"><b data-count="500" data-suffix="+">0</b><span>Happy families</span></div><div class="stat rv" style="--d:.08s"><b data-count="50" data-suffix="+">0</b><span>Builder partners</span></div>
<div class="stat rv" style="--d:.16s"><b data-count="100" data-suffix="%">0</b><span>No brokerage</span></div><div class="stat rv" style="--d:.24s"><b data-count="10" data-suffix="+">0</b><span>Years of experience</span></div></div></div></section>
<section class="section"><div class="container two"><div class="card rv rv-l"><div class="icon-badge">{ic("eye")}</div><h3>Our vision</h3><p class="muted">To be the most trusted way for people to buy a new home, where every buyer gets the builder's best price and clear guidance.</p></div>
<div class="card rv rv-r"><div class="icon-badge">{ic("rocket")}</div><h3>Our mission</h3><p class="muted">To remove brokerage, confusion and stress from the home-buying journey, from the first enquiry until possession.</p></div></div></section>
<section class="section alt"><div class="container">{sec_head("What We Stand For","",True)}<div class="grid">{vals}</div></div></section>
<section class="section"><div class="container">{sec_head("Meet the Team","Add your team members here.",True)}<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))">{team}</div></div></section>
{cta("Let's find your next home")}'''
page("about.html","About Us","Learn about Starlightz Adobes, your trusted channel partner for new residential and commercial projects.",about_body,sub_hero("About Starlightz Adobes","Who we are and how we help you buy smarter."))

# ---------- PROJECTS ----------
allp = "".join(proj_card(p,i) for i,p in enumerate(PROJECTS))
proj_body = f'''<section class="section"><div class="container">
<div class="chips" role="group" aria-label="Filter projects"><button class="chip" type="button" data-filter="all" aria-pressed="true">All projects</button><button class="chip" type="button" data-filter="apartments" aria-pressed="false">Apartments</button><button class="chip" type="button" data-filter="villas" aria-pressed="false">Villas &amp; row houses</button><button class="chip" type="button" data-filter="commercial" aria-pressed="false">Commercial</button><button class="chip" type="button" data-filter="investment" aria-pressed="false">Investment</button></div>
<div class="grid g3" id="plist">{allp}</div><p id="empty" class="muted" hidden style="text-align:center">No projects in this category yet. Message us for upcoming launches.</p>
<p class="note rv" style="margin-top:1.5rem">Project names, locations and details are sample content. Replace with your live inventory.</p></div></section>
{cta("Can't find what you're looking for?","Tell us your budget, location and timeline. We'll shortlist matching projects for you.")}'''
page("projects.html","Projects","Browse new residential apartments, villas, commercial spaces and investment opportunities from top builders.",proj_body,sub_hero("Our Projects","New residential, commercial and investment projects from top builders."))

# ---------- WHY US ----------
why_detail = [("tag","Guaranteed best price","We negotiate with builders on your behalf to secure the lowest price available on the project."),("handshake","100% no brokerage","You never pay us a commission. Our fee comes from the builder."),("rocket","Pre-launch &amp; launch offers","Get early access to launches and exclusive offers before they are public."),("building","Direct builder access","Skip middlemen. Talk to sales heads and decision makers at top builders."),("calendar","Free site visits","We arrange visits, pick-ups and side-by-side comparisons at no cost."),("coins","Home loan assistance","Partner banks, quick approvals and help with documents."),("headset","Support until possession","Agreements, payments, registration and handover. We follow up for you."),("scale","Honest comparison","Unbiased pros and cons of every shortlisted project.")]
wd = "".join(f'<div class="card rv" style="--d:{(i%4)*.07}s"><div class="icon-badge">{ic(i_)}</div><h3>{t}</h3><p class="muted">{d}</p></div>' for i,(i_,t,d) in enumerate(why_detail))
rows = [("Best price guarantee",1,0),("Brokerage fee",1,0),("Pre-launch offers",1,0),("Free site visits",1,0),("Loan assistance",1,0),("Post-booking support",1,0)]
trs = "".join(f'<tr><td>{a}</td><td class="col-us">{ic("check")} {"Yes" if a!="Brokerage fee" else "None"}</td><td>{ic("x","no")} {"Rarely" if a!="Brokerage fee" else "1–2% typical"}</td></tr>' for a,_,_ in rows)
why_body = f'''<section class="section"><div class="container">{sec_head("Everything you get when you book through us","Eight reasons buyers choose Starlightz Adobes.")}<div class="grid">{wd}</div></div></section>
<section class="section alt"><div class="container">{sec_head("Starlightz Adobes vs. a typical broker","Sample comparison. Edit to match your offering.")}
<div class="tablewrap rv"><table><thead><tr><th>Feature</th><th>Starlightz Adobes</th><th>Typical broker</th></tr></thead><tbody>{trs}</tbody></table></div></div></section>
<section class="section"><div class="container">{sec_head("Your journey with us","",True)}<div class="steps">{step_html}</div></div></section>
<section class="section alt"><div class="container">{sec_head("Common questions","",True)}{home_faq}</div></section>
{cta()}'''
page("why-us.html","Why Us","Guaranteed best price, no brokerage, direct builder offers and end-to-end support until possession.",why_body,sub_hero("Why Buy Through Starlightz Adobes?","Better prices, zero brokerage and support all the way to possession."))

# ---------- LOAN ----------
banks = "".join(f'<div class="logo-ph" style="width:100%">Bank Logo {i}</div>' for i in range(1,7))
lsteps = [("Check eligibility","Share income and obligations. We estimate how much you can borrow."),("Compare lenders","We line up rates, fees and tenure from partner banks."),("Submit documents","Our team prepares and verifies your file to avoid delays."),("Sanction &amp; disbursal","We coordinate with the bank and builder until funds are released.")]
ls = "".join(f'<div class="step rv" style="--d:{i*.07}s"><h3>{h}</h3><p>{p}</p></div>' for i,(h,p) in enumerate(lsteps))
docs = ["Identity and address proof","Last 3–6 months salary slips or business financials","Last 6–12 months bank statements","Form 16 or income tax returns","Property documents and builder agreement"]
dl_ = "".join(f"<li>{ic('check')}{d}</li>" for d in docs)
loan_faq = faq([("How much loan can I get?","It depends on your income, existing EMIs, credit score and the property value. Use the calculator above, then speak to us for a personalised estimate."),("Do you charge for loan assistance?","No. Loan assistance is part of our end-to-end support when you book through us."),("Can I get a loan for under-construction properties?","Yes. Many banks fund under-construction projects in stages, linked to construction progress."),("Does a good credit score help?","Yes. A higher score generally means better rates and faster approval.")])
loan_body = f'''<section class="section"><div class="container">{sec_head("EMI Calculator","Estimate your monthly payment in seconds.",True)}{emi_block()}</div></section>
<section class="section alt"><div class="container">{sec_head("How loan assistance works","",True)}<div class="steps">{ls}</div></div></section>
<section class="section"><div class="container two"><div class="rv rv-l"><h2 class="h2">Documents you will need</h2><span class="bar"></span><ul class="checks">{dl_}</ul><p class="note">Exact requirements vary by lender and applicant type.</p></div>
<div class="grid rv rv-r" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr))">{banks}</div></div></section>
<section class="section alt"><div class="container">{sec_head("Loan FAQs","",True)}{loan_faq}</div></section>
{cta("Need help with your home loan?","Message us your requirement and we'll connect you with the right lender.")}'''
page("loan-support.html","Loan Support","Home loan assistance, EMI calculator and document support for your new home purchase.",loan_body,sub_hero("Home Loan Support","Compare lenders, calculate EMIs and get your loan sanctioned faster."))

# ---------- CONTACT ----------
contact_body = f'''<section class="section"><div class="container two" style="align-items:start">
<div class="panel rv rv-l"><h2 class="h2" style="font-size:1.6rem">Send us your requirement</h2><p class="muted">Fill in the form and it opens WhatsApp with your message ready to send.</p>
<form class="form" id="wa-form" novalidate>
<div class="row2"><div><label for="name">Full name</label><input id="name" name="name" type="text" autocomplete="name" required placeholder="Your name"></div>
<div><label for="phone">Phone number</label><input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="10-digit mobile number"></div></div>
<div class="row2"><div><label for="type">I'm looking for</label><select id="type" name="type"><option>Residential apartment</option><option>Villa / row house</option><option>Commercial space</option><option>Investment property</option><option>Home loan help</option></select></div>
<div><label for="budget">Budget</label><select id="budget" name="budget"><option>Below ₹50 Lakh</option><option>₹50 Lakh – ₹1 Cr</option><option>₹1 Cr – ₹2 Cr</option><option>Above ₹2 Cr</option></select></div></div>
<div><label for="message">Message (optional)</label><textarea id="message" name="message" rows="4" placeholder="Preferred location, timeline, any questions"></textarea></div>
<p id="form-err" class="note" role="alert" hidden style="color:#c0392b;font-weight:700"></p>
<button class="btn btn-wa" type="submit">{WA_SVG} Send on WhatsApp</button></form></div>
<div class="rv rv-r"><h2 class="h2" style="font-size:1.6rem">Contact details</h2><div class="info-list" style="margin-top:1.2rem">
<div class="info"><div class="icon-badge">{ic("phone")}</div><div><h3>Call us</h3><p><a href="tel:{PHONE_TEL}">{PHONE_TXT}</a></p></div></div>
<div class="info"><div class="icon-badge">{WA_SVG}</div><div><h3>WhatsApp</h3><p><a href="{WA_URL}" target="_blank" rel="noopener">Start a chat</a></p></div></div>
<div class="info"><div class="icon-badge">{ic("pin")}</div><div><h3>Office</h3><p>Office address line, City, State, PIN</p></div></div>
<div class="info"><div class="icon-badge">{ic("clock")}</div><div><h3>Working hours</h3><p>Mon – Sat, 10:00 AM – 7:00 PM</p></div></div></div>
<div style="margin-top:1.6rem">{ph("Map placeholder","16/10")}</div></div></div></section>
<section class="section alt"><div class="container">{sec_head("Before you reach out","",True)}{home_faq}</div></section>'''
page("contact.html","Contact Us","Contact Starlightz Adobes by phone or WhatsApp to book a free site visit.",contact_body,sub_hero("Contact Us","Book a free site visit or ask us anything about new projects."))

# ---------- 404 ----------
page("404.html","Page not found","Page not found",f'<section class="section"><div class="container" style="text-align:center;max-width:560px"><h1 class="h2">Page not found</h1><span class="bar"></span><p class="muted">The page you are looking for does not exist or has moved.</p><a class="btn" href="index.html">Back to home {ic("arrow")}</a></div></section>')

# ---------- assets ----------
(ROOT/"assets/css").mkdir(parents=True, exist_ok=True); (ROOT/"assets/js").mkdir(parents=True, exist_ok=True)
(ROOT/"assets/css/style.css").write_text((ROOT/"src/style.css").read_text().replace("{{V}}", VERSION), encoding="utf-8")
shutil.copy(ROOT/"src/main.js", ROOT/"assets/js/main.js")
print("built v"+VERSION)
