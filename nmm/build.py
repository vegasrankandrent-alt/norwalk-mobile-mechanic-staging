#!/usr/bin/env python3
"""Static site generator for Norwalk Mobile Mechanic.

  python3 build.py            -> staging build (noindex, robots blocked) into ./docs
  python3 build.py --prod     -> production build (indexable) into ./docs

Edit URLs below, and copy/services/cities in content.py.
"""
import json, os, shutil, sys, html
from datetime import date
from content import *

STAGING_URL = "https://vegasrankandrent-alt.github.io/norwalk-mobile-mechanic-staging"
PROD_URL = "https://www.norwalkmobilemechanic.com"

PROD = "--prod" in sys.argv
STAGING = not PROD
SITE_URL = PROD_URL if PROD else STAGING_URL
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
TODAY = date.today().isoformat()

PAGES = []  # (path, priority) for sitemap


def esc(s):
    return html.escape(s, quote=True)


def px(key, w=1200):
    pid = IMG[key][0]
    return f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w={w}"


def img(key, cls="", eager=False, sizes="(max-width: 800px) 100vw, 50vw"):
    alt = IMG[key][1]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{cls}" src="{px(key, 1200)}" srcset="{px(key, 600)} 600w, {px(key, 1200)} 1200w, {px(key, 1800)} 1800w" '
            f'sizes="{sizes}" width="1200" height="800" alt="{esc(alt)}" {load}>')


def tel_link(cls="", label=None):
    return f'<a class="{cls}" href="tel:{PHONE_TEL}">{label or "Call " + PHONE}</a>'


# ---------------------------------------------------------------- layout

def nav(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    loc = "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES)
    return f"""
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="{r}" aria-label="{BRAND} home"><span class="logo-mark">NMM</span><span class="logo-text">Norwalk <b>Mobile Mechanic</b></span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="main-nav">Menu</button>
    <nav id="main-nav" class="main-nav" aria-label="Main">
      <ul>
        <li><a href="{r}">Home</a></li>
        <li class="has-sub"><a href="{r}services/">Services</a><ul class="sub">{svc}</ul></li>
        <li class="has-sub"><a href="{r}service-areas/">Service Areas</a><ul class="sub">{loc}</ul></li>
        <li><a href="{r}about/">About</a></li>
        <li><a href="{r}contact/">Contact</a></li>
      </ul>
    </nav>
    {tel_link("btn btn-call header-call", PHONE)}
  </div>
</header>"""


from urllib.parse import quote_plus

MAP_QUERY = quote_plus(f"{BRAND}, {STREET}, {CITY}, {STATE} {ZIP}")
MAP_EMBED = f"https://www.google.com/maps?q={MAP_QUERY}&output=embed"
MAP_LINK = f"https://www.google.com/maps/search/?api=1&query={MAP_QUERY}"
MAP_DIRECTIONS = f"https://www.google.com/maps/dir/?api=1&destination={MAP_QUERY}"


def footer_map():
    return f"""
  <div class="wrap footer-map">
    <div class="footer-map-text">
      <h2 class="footer-h">Find Our Mobile Mechanic in Norwalk, CA</h2>
      <address>
        <strong>{BRAND}</strong><br>
        {STREET}<br>
        {CITY}, {STATE} {ZIP}<br>
        {tel_link("", PHONE)}
      </address>
      <p>We bring the repair shop to your home, office or roadside anywhere in {CITY} and nearby Southeast LA County cities.</p>
      <p class="footer-map-links"><a href="{MAP_DIRECTIONS.replace('&', '&amp;')}" target="_blank" rel="noopener">Get Directions</a> &middot; <a href="{MAP_LINK.replace('&', '&amp;')}" target="_blank" rel="noopener">View on Google Maps</a></p>
    </div>
    <div class="footer-map-frame">
      <iframe src="{MAP_EMBED.replace('&', '&amp;')}" title="Map of {BRAND} at {STREET}, {CITY}, {STATE} {ZIP}" width="600" height="300" style="border:0" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
    </div>
  </div>"""


def footer(r):
    svc = "".join(f'<li><a href="{r}services/{s["slug"]}/">{s["name"]} in Norwalk</a></li>' for s in SERVICES)
    loc = "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">Mobile Mechanic {c["name"]}</a></li>' for c in CITIES)
    return f"""
<section class="cta-band">
  <div class="wrap cta-inner">
    <div><h2>Car trouble? We come to you.</h2><p>Mobile auto repair in Norwalk, CA and nearby cities. Call for an honest quote.</p></div>
    {tel_link("btn btn-call btn-lg")}
  </div>
</section>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">{BRAND}</p>
      <p>Mobile auto repair serving {CITY}, {STATE} {ZIP} and surrounding Southeast LA County cities.</p>
      <p><strong>Phone:</strong> {tel_link("", PHONE)}<br><strong>Address:</strong> {STREET}, {CITY}, {STATE} {ZIP}<br><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br><strong>Hours:</strong> {HOURS}<br><strong>Service area:</strong> {CITY}, {STATE} {NORWALK_ZIPS}</p>
    </div>
    <div><p class="footer-h">Services</p><ul>{svc}</ul></div>
    <div><p class="footer-h">Service Areas</p><ul><li><a href="{r}">Mobile Mechanic Norwalk</a></li>{loc}</ul></div>
    <div><p class="footer-h">Company</p><ul><li><a href="{r}about/">About Us</a></li><li><a href="{r}contact/">Contact Us</a></li><li><a href="{r}services/">All Services</a></li><li><a href="{r}service-areas/">All Service Areas</a></li></ul></div>
  </div>
{footer_map()}
  <div class="wrap footer-bottom"><p>&copy; {date.today().year} {BRAND}. All rights reserved. Photos courtesy of <a href="https://www.pexels.com" rel="nofollow noopener" target="_blank">Pexels</a>.</p></div>
</footer>
<a class="mobile-call" href="tel:{PHONE_TEL}" aria-label="Call {PHONE}">&#9742; Call Now: {PHONE}</a>
<script src="{r}assets/js/main.js" defer></script>"""


def business_schema():
    return {
        "@context": "https://schema.org",
        "@type": "AutoRepair",
        "@id": f"{SITE_URL}/#business",
        "name": BRAND,
        "url": f"{SITE_URL}/",
        "telephone": PHONE,
        "image": px("hero", 1200),
        "priceRange": "$$",
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": CITY, "addressRegion": STATE, "postalCode": ZIP, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": 33.9022, "longitude": -118.0817},
        "hasMap": MAP_LINK,
        "openingHours": HOURS_SCHEMA,
        "areaServed": [{"@type": "City", "name": f"{CITY}, {STATE}"}] + [{"@type": "City", "name": f'{c["name"]}, {STATE}'} for c in CITIES],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Mobile auto repair services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"]}} for s in SERVICES]},
    }


def breadcrumb_schema(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE_URL}/{p}"} for i, (n, p) in enumerate(crumbs)]}


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def breadcrumbs_html(r, crumbs):
    items = []
    for i, (n, p) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            items.append(f'<li><a href="{r}{p}">{esc(n)}</a></li>')
    return f'<nav class="breadcrumbs wrap" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def faq_html(faqs, heading):
    items = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'<section class="section"><div class="wrap narrow"><h2>{heading}</h2><div class="faq">{items}</div></div></section>'


def page(path, title, meta, body, schemas, og_img="hero", priority="0.8"):
    """path: '' for home, 'services/' etc. Always ends with / or is ''."""
    depth = path.count("/")
    r = "../" * depth
    canonical = f"{SITE_URL}/{path}"
    robots = "noindex, nofollow" if (STAGING or path == "thank-you/") else "index, follow, max-image-preview:large"
    banner = '<div class="staging-bar">STAGING SITE: not indexed by search engines</div>' if STAGING else ""
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    doc = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta name="geo.region" content="US-CA">
<meta name="geo.placename" content="{CITY}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{px(og_img, 1200)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f1b2d">
<link rel="preconnect" href="https://images.pexels.com">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=Archivo+Narrow:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{ld}
</head>
<body>
{banner}
<a class="skip" href="#main">Skip to content</a>
{nav(r)}
<main id="main">
{body(r)}
</main>
{footer(r)}
</body>
</html>"""
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(doc)
    PAGES.append((path, priority))


def service_cards(r, exclude=None):
    out = []
    for s in SERVICES:
        if s["slug"] == exclude:
            continue
        out.append(f'<a class="card" href="{r}services/{s["slug"]}/"><h3>{s["name"]}</h3><p>{esc(s["short"])}</p><span class="more">Learn more &rarr;</span></a>')
    return f'<div class="cards">{"".join(out)}</div>'


def city_links(r, exclude=None, home=True):
    items = [f'<li><a href="{r}">Norwalk</a></li>'] if home else []
    items += [f'<li><a href="{r}service-areas/{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES if c["slug"] != exclude]
    return f'<ul class="pill-list">{"".join(items)}</ul>'


def quote_form(r, service=None, city=None, compact=False, title="Get a Free Quote"):
    def opts(items, sel, first):
        out = f"<option value=\"\">{first}</option>"
        for i in items:
            out += f'<option{" selected" if i == sel else ""}>{i}</option>'
        return out
    svc = opts([s["name"] for s in SERVICES] + ["Other / not sure"], service, "Choose a service")
    cty = opts(["Norwalk"] + [c["name"] for c in CITIES] + ["Other"], city, "Choose your city")
    msg = f'<label>What needs to be repaired?<textarea name="repair_details" rows="{2 if compact else 3}" required placeholder="e.g. brakes squeaking, car won&#39;t start, check engine light on"></textarea></label><label>Best time to reach you <span class="opt">(optional)</span><input name="best_time" placeholder="e.g. weekday mornings"></label>'
    return f"""<form class="quote-form{' compact' if compact else ''}" action="https://api.web3forms.com/submit" method="POST">
  <p class="form-title">{title}</p>
  <p class="form-sub">Fast response. No obligation.</p>
  <div class="row2"><label>Name<input name="name" autocomplete="name" required></label>
  <label>Phone<input name="phone" type="tel" autocomplete="tel" inputmode="tel" required></label></div>
  <label>Vehicle (year, make, model)<input name="vehicle" placeholder="e.g. 2015 Honda Civic" required></label>
  <div class="row2"><label>Service<select name="service" required>{svc}</select></label>
  <label>City<select name="city" required>{cty}</select></label></div>
  {msg}
  <input type="hidden" name="access_key" value="{FORM_KEY}">
  <input type="hidden" name="subject" value="New quote request - {BRAND}">
  <input type="hidden" name="from_name" value="{BRAND} Website">
  <input type="hidden" name="redirect" value="{SITE_URL}/thank-you/">
  <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
  <button class="btn btn-call btn-lg btn-block" type="submit">Get My Free Quote</button>
  <p class="form-note">Prefer to talk? Call <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
</form>"""


TRUST = f"""<ul class="trust">
<li><b>We come to you</b><span>Home, work or parking lot</span></li>
<li><b>No tow truck</b><span>Save time and money</span></li>
<li><b>Upfront quotes</b><span>Approve before we start</span></li>
<li><b>{HOURS.split(' ')[0]}</b><span>{HOURS.split(' ', 1)[1]}</span></li>
</ul>"""

HOW = """<section class="section alt"><div class="wrap">
<h2 class="center">How our mobile car repair works</h2>
<ol class="steps">
<li><b>Call or request a quote</b><span>Tell us your vehicle and what's going on. We'll give you a price range and an arrival window.</span></li>
<li><b>We drive to you</b><span>Your mechanic arrives with the tools and parts at your home, office or wherever the car is parked.</span></li>
<li><b>Diagnose and approve</b><span>We confirm the problem and the price. No work starts until you say yes.</span></li>
<li><b>Fixed on the spot</b><span>Most repairs are done in one visit while you get on with your day.</span></li>
</ol></div></section>"""


# ---------------------------------------------------------------- pages

def build_home():
    faqs = [
        ("What does a mobile mechanic do?", f"A mobile mechanic brings the tools and parts to your car instead of you bringing the car to a shop. We handle brakes, batteries, starters, alternators, diagnostics, oil changes and more anywhere in {CITY}, CA."),
        ("What areas do you serve?", "We serve Norwalk (" + NORWALK_ZIPS + ") plus " + ", ".join(c["name"] for c in CITIES[:-1]) + f" and {CITIES[-1]['name']}."),
        ("Is a mobile mechanic more expensive than a shop?", "Often it's comparable or less, because you skip the tow and the time off work, and we don't carry the overhead of a large shop building."),
        ("Do I need to be there during the repair?", "We need access to the car and keys, and someone to approve the quote. Many customers hand over the keys and go back to work."),
        ("What can't be done in a driveway?", "Big jobs like transmission rebuilds or work that needs a vehicle lift are better done in a shop. We'll always tell you up front."),
    ]

    def body(r):
        return f"""
<section class="hero">
  {img("hero", "hero-img", eager=True, sizes="100vw")}
  <div class="hero-overlay"></div>
  <div class="wrap hero-content hero-grid">
    <div>
      <p class="eyebrow">Mobile auto repair &bull; {CITY}, {STATE} {ZIP}</p>
      <h1>Mobile Mechanic in Norwalk, CA</h1>
      <p class="lead">Brakes, batteries, diagnostics, oil changes and more, done at your home, office or roadside. No tow truck and no waiting room.</p>
      <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-ghost btn-lg" href="#quote">Get a Free Quote</a></div>
    </div>
    <div id="quote" class="hero-form">{quote_form(r, compact=True, title="Get a Free Quote in Minutes")}</div>
  </div>
</section>
<div class="wrap">{TRUST}</div>

<section class="section"><div class="wrap split">
  <div>
    <h2>Norwalk's auto repair shop on wheels</h2>
    <p>When your car breaks down, the last thing you want is to arrange a tow, find a ride and wait at a shop. {BRAND} brings the repair to you. Our mobile mechanics serve every part of Norwalk, from the neighborhoods around Cerritos College and Norwalk Town Square to homes off Firestone Blvd, Imperial Hwy, Rosecrans Ave and Studebaker Rd.</p>
    <p>We handle the repairs drivers need most: <a href="{r}services/mobile-brake-repair/">brake repair</a>, <a href="{r}services/car-battery-replacement/">battery replacement</a>, <a href="{r}services/check-engine-light-diagnostics/">check engine light diagnostics</a>, <a href="{r}services/starter-alternator-repair/">starters and alternators</a>, <a href="{r}services/mobile-oil-change/">oil changes</a> and more. You get a clear quote before any work starts, and most jobs are finished in a single visit.</p>
    <p>{tel_link("btn btn-call")}</p>
  </div>
  <div>{img("roadside", "rounded")}</div>
</div></section>

<section class="section alt"><div class="wrap">
  <h2 class="center">Mobile auto repair services in Norwalk</h2>
  <p class="center sub-lead">Cars, trucks and SUVs, foreign and domestic.</p>
  {service_cards(r)}
  <p class="center"><a class="btn btn-outline" href="{r}services/">View all services</a></p>
</div></section>

<section class="section"><div class="wrap split reverse">
  <div>{img("wrench", "rounded")}</div>
  <div>
    <h2>Why Norwalk drivers choose a mobile mechanic</h2>
    <ul class="checks">
      <li><b>Save the tow.</b> A car that won't start gets fixed where it sits.</li>
      <li><b>Keep your day.</b> We work in your driveway or office lot while you work, rest or take care of the kids.</li>
      <li><b>See the work.</b> You can watch us work, see the old parts and ask questions.</li>
      <li><b>Honest pricing.</b> You approve the quote before we pick up a wrench.</li>
      <li><b>Local.</b> We know Norwalk, from the 5 and 605 interchange to the side streets off Pioneer Blvd.</li>
    </ul>
  </div>
</div></section>

{HOW}

<section class="section"><div class="wrap">
  <h2 class="center">Serving Norwalk and nearby cities</h2>
  <p class="center sub-lead">Based in Norwalk ({NORWALK_ZIPS}), we also travel throughout Southeast LA County.</p>
  {city_links(r, home=False)}
  <p class="center"><a class="btn btn-outline" href="{r}service-areas/">See all service areas</a></p>
</div></section>

{faq_html(faqs, "Mobile mechanic FAQs")}
"""
    page("", f"Mobile Mechanic Norwalk CA | We Come to You | Call {PHONE}",
         f"Trusted mobile mechanic in Norwalk, CA. Brake repair, battery replacement, diagnostics and more at your home or work. No tow needed. Call {PHONE}.",
         body, [business_schema(), faq_schema(faqs),
                {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": f"{SITE_URL}/"}], priority="1.0")


def build_services_hub():
    crumbs = [("Home", ""), ("Services", "services/")]

    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Mobile Auto Repair Services in Norwalk, CA</h1>
  <p class="lead">Everything below can be done at your home, workplace or wherever your car is parked in Norwalk and nearby cities.</p>
  {tel_link("btn btn-call btn-lg")}
</div></section>
<section class="section"><div class="wrap">{service_cards(r)}</div></section>
<section class="section alt"><div class="wrap narrow">
  <h2>Don't see your repair listed?</h2>
  <p>We handle many other repairs too, including belts, spark plugs, ignition coils, sensors, suspension parts, fleet maintenance and more. Call {tel_link("", PHONE)} and describe the problem, and we'll tell you if it can be done on-site.</p>
</div></section>
{HOW}"""
    page("services/", "Mobile Auto Repair Services Norwalk CA | Norwalk Mobile Mechanic",
         f"Mobile brake repair, battery replacement, diagnostics, oil changes, AC and cooling system repair in Norwalk, CA. We come to you. Call {PHONE}.",
         body, [business_schema(), breadcrumb_schema(crumbs)], priority="0.9")


def build_service(s):
    crumbs = [("Home", ""), ("Services", "services/"), (s["name"], f'services/{s["slug"]}/')]
    schema = {
        "@context": "https://schema.org", "@type": "Service",
        "name": f'{s["name"]} in {CITY}, {STATE}', "serviceType": s["name"],
        "provider": {"@id": f"{SITE_URL}/#business"},
        "areaServed": [{"@type": "City", "name": f"{CITY}, {STATE}"}] + [{"@type": "City", "name": f'{c["name"]}, {STATE}'} for c in CITIES],
        "description": s["meta"], "url": f'{SITE_URL}/services/{s["slug"]}/',
    }

    def body(r):
        intro = "".join(f"<p>{esc(p)}</p>" for p in s["intro"])
        signs = "".join(f"<li>{esc(x)}</li>" for x in s["signs"])
        inc = "".join(f"<li>{esc(x)}</li>" for x in s["includes"])
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero with-img"><div class="wrap split">
  <div>
    <p class="eyebrow">Mobile service &bull; {CITY}, {STATE}</p>
    <h1>{s["name"]} in Norwalk, CA</h1>
    <p class="lead">{esc(s["short"])} We come to you.</p>
    <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-outline btn-lg" href="#quote">Request a Quote</a></div>
  </div>
  <div>{img(s["img"], "rounded", eager=True)}</div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>{s["kw"][0].upper() + s["kw"][1:]}</h2>
  {intro}
</div></section>
<section class="section alt"><div class="wrap two-col">
  <div class="box"><h2>Signs you need {s["name"].lower()}</h2><ul class="checks">{signs}</ul></div>
  <div class="box"><h2>What's included</h2><ul class="checks">{inc}</ul></div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>{s["name"]} near you</h2>
  <p>We provide {s["name"].lower()} throughout Norwalk ({NORWALK_ZIPS}) and these nearby cities:</p>
  {"<ul class='pill-list'>" + "".join(f'<li><a href="{r}service-areas/{c["slug"]}/">{s["name"]} in {c["name"]}</a></li>' for c in CITIES) + "</ul>"}
</div></section>
<section class="section alt" id="quote"><div class="wrap narrow-form">{quote_form(r, service=s["name"], title=f'Get a {s["name"]} Quote')}</div></section>
{faq_html(s["faqs"], f'{s["name"]} FAQs')}
<section class="section alt"><div class="wrap">
  <h2 class="center">Other mobile repair services</h2>
  {service_cards(r, exclude=s["slug"])}
</div></section>"""
    page(f'services/{s["slug"]}/', s["title"], s["meta"], body,
         [schema, faq_schema(s["faqs"]), breadcrumb_schema(crumbs)], og_img=s["img"], priority="0.8")


def build_areas_hub():
    crumbs = [("Home", ""), ("Service Areas", "service-areas/")]

    def body(r):
        cards = f'<a class="card" href="{r}"><h3>Norwalk, CA</h3><p>Our home base. ZIP codes {NORWALK_ZIPS}.</p><span class="more">View &rarr;</span></a>'
        cards += "".join(f'<a class="card" href="{r}service-areas/{c["slug"]}/"><h3>{c["name"]}, CA</h3><p>{c["name"]} is {c["dir"]}. ZIP codes {c["zips"]}.</p><span class="more">View &rarr;</span></a>' for c in CITIES)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Mobile Mechanic Service Areas Near Norwalk, CA</h1>
  <p class="lead">From our base in Norwalk we cover the surrounding Southeast LA County cities. If you're close to one of these areas, call and ask; we may still be able to reach you.</p>
  {tel_link("btn btn-call btn-lg")}
</div></section>
<section class="section"><div class="wrap"><div class="cards">{cards}</div></div></section>"""
    page("service-areas/", "Mobile Mechanic Service Areas | Norwalk, Cerritos, Downey & More",
         "Norwalk Mobile Mechanic serves Norwalk, Cerritos, Downey, Santa Fe Springs, Bellflower, La Mirada, Artesia, Whittier, Lakewood and Hawaiian Gardens, CA.",
         body, [business_schema(), breadcrumb_schema(crumbs)], priority="0.9")


def build_city(c):
    n = c["name"]
    crumbs = [("Home", ""), ("Service Areas", "service-areas/"), (f"{n}, CA", f'service-areas/{c["slug"]}/')]
    faqs = [
        (f"Do you really come to {n}?", f"Yes. {n} is {c['dir']}, well within our regular service area. We serve ZIP codes {c['zips']}."),
        (f"What repairs can you do at my home in {n}?", "Most common repairs, including brakes, batteries, starters, alternators, diagnostics, oil changes, AC and cooling system work. Jobs that need a lift are referred to a shop."),
        (f"Can you fix my car at work or in a parking lot in {n}?", "Usually, yes, as long as the property allows it and there's a safe, level place to work."),
    ]
    schema = {
        "@context": "https://schema.org", "@type": "Service", "serviceType": "Mobile auto repair",
        "name": f"Mobile Mechanic in {n}, {STATE}", "provider": {"@id": f"{SITE_URL}/#business"},
        "areaServed": {"@type": "City", "name": f"{n}, {STATE}"}, "url": f'{SITE_URL}/service-areas/{c["slug"]}/',
    }

    def body(r):
        svc = "".join(f'<li><a href="{r}services/{s["slug"]}/"><b>{s["name"]}</b></a> &mdash; {esc(s["short"])}</li>' for s in SERVICES)
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero with-img"><div class="wrap split">
  <div>
    <p class="eyebrow">Serving {n}, CA {c["zips"]}</p>
    <h1>Mobile Mechanic in {n}, CA</h1>
    <p class="lead">On-site car repair at your home, work or roadside in {n}. No tow truck, no waiting room, and an upfront quote before we start.</p>
    <div class="hero-ctas">{tel_link("btn btn-call btn-lg")}<a class="btn btn-outline btn-lg" href="#quote">Request a Quote</a></div>
  </div>
  <div>{img(c["img"], "rounded", eager=True)}</div>
</div></section>
<div class="wrap">{TRUST}</div>
<section class="section"><div class="wrap narrow">
  <h2>Your local mobile auto repair in {n}</h2>
  <p>{BRAND} is based just next door in Norwalk, and {n} ({c["dir"]}) is part of our regular service area. We get around quickly using {c["roads"]}, so we can reach homes, apartments and businesses all over town, including the areas near {c["spots"]}.</p>
  <p>{esc(c["local"])}</p>
  <p>Every visit starts with an honest diagnosis and a clear price. If the repair can be done on-site, and most can, we fix it right there. If it truly needs a shop, we'll tell you.</p>
</div></section>
<section class="section alt"><div class="wrap narrow">
  <h2>Mobile repair services we offer in {n}</h2>
  <ul class="svc-list">{svc}</ul>
</div></section>
<section class="section" id="quote"><div class="wrap narrow-form">{quote_form(r, city=n, title=f"Get a Free Quote in {n}")}</div></section>
{faq_html(faqs, f"{n} mobile mechanic FAQs")}
<section class="section alt"><div class="wrap">
  <h2 class="center">Other nearby cities we serve</h2>
  {city_links(r, exclude=c["slug"])}
</div></section>"""
    page(f'service-areas/{c["slug"]}/', f"Mobile Mechanic {n} CA | On-Site Car Repair",
         f"Need a mobile mechanic in {n}, CA? We repair brakes, batteries, starters, AC and more at your home or work. Serving {c['zips']}. Call {PHONE}.",
         body, [schema, faq_schema(faqs), breadcrumb_schema(crumbs)], og_img=c["img"], priority="0.8")


def build_about():
    crumbs = [("Home", ""), ("About Us", "about/")]

    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>About Norwalk Mobile Mechanic</h1>
  <p class="lead">Honest, convenient car repair that comes to you in Norwalk and Southeast LA County.</p>
</div></section>
<section class="section"><div class="wrap split">
  <div>
    <h2>Why we do things differently</h2>
    <p>Most people don't have a spare day to drop a car at the shop, find a ride and wait for a call. We started {BRAND} to take that hassle away. We bring the tools, parts and know-how to your driveway, office lot or wherever your car stopped running.</p>
    <p>We keep things simple. We listen to what's happening with your car, diagnose it properly and explain the problem in plain English. Then we give you a price before any work begins. No upselling and no surprises on the bill.</p>
  </div>
  <div>{img("tools", "rounded")}</div>
</div></section>
<section class="section alt"><div class="wrap">
  <h2 class="center">What you can expect</h2>
  <div class="cards three">
    <div class="card static"><h3>Straight answers</h3><p>We tell you what's urgent, what can wait and what you don't need at all.</p></div>
    <div class="card static"><h3>Quality parts</h3><p>We use parts that meet or exceed original-equipment standards, and we can quote options at different price points.</p></div>
    <div class="card static"><h3>Respect for your space</h3><p>Drip mats, clean work habits, and all old parts and fluids taken away for proper disposal.</p></div>
  </div>
</div></section>
<section class="section"><div class="wrap narrow">
  <h2>Proudly serving Norwalk and neighbors</h2>
  <p>Norwalk is home base, and we also cover nearby cities:</p>
  {city_links(r, home=False)}
  <p>See our full list of <a href="{r}services/">mobile repair services</a> or <a href="{r}contact/">get in touch</a> for a quote.</p>
</div></section>"""
    page("about/", "About Us | Norwalk Mobile Mechanic | Norwalk, CA",
         f"Learn about {BRAND}, a mobile auto repair service bringing honest, on-site car repair to Norwalk, CA and nearby cities. Call {PHONE}.",
         body, [business_schema(), breadcrumb_schema(crumbs)], og_img="tools", priority="0.6")


def build_contact():
    crumbs = [("Home", ""), ("Contact Us", "contact/")]
    def body(r):
        return f"""
{breadcrumbs_html(r, crumbs)}
<section class="page-hero"><div class="wrap">
  <h1>Contact Norwalk Mobile Mechanic</h1>
  <p class="lead">The fastest way to reach us is by phone. You can also send a request below and we'll get back to you with a quote.</p>
</div></section>
<section class="section"><div class="wrap two-col">
  <div class="box">
    <h2>Call or text</h2>
    <p class="big-phone">{tel_link("", PHONE)}</p>
    <p><strong>Hours:</strong> {HOURS}</p>
    <p><strong>Address:</strong> {STREET}, {CITY}, {STATE} {ZIP}<br><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><strong>Service area:</strong> Norwalk, CA {NORWALK_ZIPS} and nearby cities, including {", ".join(c["name"] for c in CITIES)}.</p>
    <p>Please have your vehicle's year, make and model ready, plus a short description of the problem.</p>
    {img("handoff", "rounded")}
  </div>
  <div class="box">
    {quote_form(r, title="Request a Quote")}
  </div>
</div></section>"""
    page("contact/", f"Contact Us | Mobile Mechanic Norwalk CA | {PHONE}",
         f"Contact {BRAND} for a quote on mobile car repair in Norwalk, CA and nearby cities. Call {PHONE} or send a request online.",
         body, [business_schema(), breadcrumb_schema(crumbs)], og_img="handoff", priority="0.7")


def build_thanks():
    def body(r):
        return f"""
<section class="section"><div class="wrap narrow center">
  <h1>Thanks! We got your request.</h1>
  <p class="lead">We'll call you back shortly with a quote. Need help right now? Call us.</p>
  <p>{tel_link("btn btn-call btn-lg")}</p>
  <p><a href="{r}">Back to the homepage</a></p>
</div></section>"""
    page("thank-you/", f"Thank You | {BRAND}", "Thanks for your quote request.", body, [], priority="0.1")
    PAGES.pop()  # keep out of sitemap


def build_404():
    robots = '<meta name="robots" content="noindex">'
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page Not Found | {BRAND}</title>{robots}<link rel="stylesheet" href="{SITE_URL}/assets/css/style.css"></head>
<body><main class="section"><div class="wrap narrow center"><h1>Page not found</h1><p>Sorry, that page doesn't exist. Need a mobile mechanic in Norwalk?</p>
<p><a class="btn btn-call btn-lg" href="tel:{PHONE_TEL}">Call {PHONE}</a></p><p><a href="{SITE_URL}/">Go to the homepage</a> &middot; <a href="{SITE_URL}/services/">Services</a> &middot; <a href="{SITE_URL}/contact/">Contact</a></p></div></main></body></html>"""
    with open(os.path.join(OUT, "404.html"), "w") as f:
        f.write(doc)


def build_meta_files():
    urls = "".join(f"<url><loc>{SITE_URL}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        if STAGING:
            f.write("# STAGING - block all crawlers\nUser-agent: *\nDisallow: /\n")
        else:
            f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"), os.path.join(OUT, "assets"))
    build_home()
    build_services_hub()
    for s in SERVICES:
        build_service(s)
    build_areas_hub()
    for c in CITIES:
        build_city(c)
    build_about()
    build_contact()
    build_thanks()
    build_404()
    build_meta_files()
    print(f"Built {len(PAGES)} pages -> {OUT} ({'STAGING' if STAGING else 'PRODUCTION'}, {SITE_URL})")


if __name__ == "__main__":
    main()
