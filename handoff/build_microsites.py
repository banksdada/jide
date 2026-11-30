"""Builds the 20 SEO microsites (one folder each, /<slug>/index.html), the /hire-jide/ hub, the 20 UK city
pages (/gospel-singer-<city>/, data in cities_data.py) and the /gospel-singer-uk/ hub.
Reuses the site's own header, footer, styles and script. Also rewrites sitemap.xml.
Run from anywhere:  python3 handoff/build_microsites.py   (after build_prototype.py, never before)"""
import os, re, json, html, math
from microsites_data import SITE, GROUPS, PAGES
from cities_data import CITIES, CITY_GROUPS, LONDON_ORIGIN, STATIONS, BIO_FACTS, ROTATING_FAQS

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
E = html.escape
src = open(os.path.join(ROOT, "story.html"), encoding="utf-8").read()

def root_rel(s):
    s = re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/)([^"]+)"', lambda m: '%s="/%s"' % (m.group(1), m.group(2)), s)
    return s.replace('href="/index.html"', 'href="/"')

header = root_rel(re.search(r'<header class="nav".*?</header>', src, re.S).group(0))
header = header.replace(' aria-current="page"', "")
footer = root_rel(re.search(r'<footer class="footer">.*?</footer>', src, re.S).group(0))
bookbar = root_rel(re.search(r'<div class="bookbar".*?</div>\n', src, re.S).group(0))
fonts = re.search(r'<link href="https://fonts.googleapis.com/css2[^>]*>', src).group(0)
by_slug = {p["slug"]: p for p in PAGES}

def head(title, desc, path, jsonld, extra=""):
    url = SITE + path
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#0e0a07">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/logo/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{fonts}
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>
<body class="page-micro">
<a class="skip" href="#main">Skip to content</a>
{header}
<main id="main">
'''

TAIL = "\n" + footer + "\n" + bookbar + '<script src="/script.js"></script>\n</body>\n</html>\n'

def crumbs(items):
    return '<p class="crumbs">' + " / ".join(f'<a href="{u}">{E(t)}</a>' for t, u in items[:-1]) + (" / " if len(items) > 1 else "") + f"<span>{E(items[-1][0])}</span></p>"

def breadcrumb_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, "item": SITE + u} for i, (t, u) in enumerate(items)]}

def page(p):
    path = f"/{p['slug']}/"
    gname = next(g[1] for g in GROUPS if g[0] == p["group"])
    items = [("Home", "/"), ("Hire Jide", "/hire-jide/"), (p["h1"], path)]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Person", "@id": SITE + "/#jide", "name": "Jide Arowolo", "url": SITE + "/"},
        {"@type": "Service", "name": p["h1"], "description": p["desc"], "url": SITE + path,
         "provider": {"@id": SITE + "/#jide"}, "areaServed": {"@type": "Country", "name": "United Kingdom"}},
        breadcrumb_ld(items)]}
    out = head(p["title"], p["desc"], path, ld)
    out += f'''<section class="page-head" style="--bg:url(/images/{p["bg"]}.jpg)">
  <div class="wrap">
    {crumbs(items)}
    <h1>{E(p["h1"])}</h1>
    <p>{E(p["lead"])}</p>
    <p class="page-head__cta"><a class="btn btn--gold" href="/book.html">Book Jide</a> <a class="btn btn--ghost" href="/music.html">Listen to the music</a></p>
  </div>
</section>
<section class="section">
  <div class="wrap story">
    <figure class="story__photo" data-reveal>
      <div class="cover cover--portrait" data-title="Jide Arowolo"><img src="/images/jide-portrait.webp" alt="Jide Arowolo smiling with his hands clasped" width="900" height="1200" loading="lazy" onerror="this.remove()"></div>
    </figure>
    <div class="story__text" data-reveal>
      <h2 class="h2">{E(p["h2"])}</h2>
      {"".join("<p>" + E(t) + "</p>" for t in p["paras"])}
      <ul class="facts" aria-label="Career highlights">
        <li><strong>30+</strong> years in mainstage music</li>
        <li><strong>5</strong> albums</li>
        <li><strong>London</strong> based</li>
      </ul>
    </div>
  </div>
</section>
<section class="section section--story">
  <div class="wrap">
    <h2 class="h2" data-reveal>What to expect</h2>
    <div class="beyond">
      {"".join(f'<article data-reveal><h3>{E(h)}</h3><p>{E(t)}</p></article>' for h, t in p["cards"])}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap faq">
    <h2 class="h2" data-reveal>Questions</h2>
    {"".join(f'<details data-reveal><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in p["faqs"])}
  </div>
</section>
<section class="section section--story">
  <div class="wrap">
    <h2 class="h2" data-reveal>More from Jide</h2>
    <ul class="places">
      {"".join(f'<li data-reveal><a href="/{r}/"><strong>{E(by_slug[r]["h1"])}</strong><span>{E(by_slug[r]["lead"])}</span></a></li>' for r in p["related"])}
      <li data-reveal><a href="/hire-jide/"><strong>All ways to hire Jide</strong><span>Concerts, worship, lessons, production and more.</span></a></li>
    </ul>
  </div>
</section>
<section class="cta">
  <h2 class="h2">Tell Jide about your plans</h2>
  <p>Send the date, place and kind of event, and he will reply by email. You can also write to <a href="mailto:info@jidearowolo.com">info@jidearowolo.com</a>.</p>
  <a class="btn btn--gold" href="/book.html">Send a booking enquiry</a>
</section>
</main>'''
    out += TAIL
    return path, out

def hub():
    path = "/hire-jide/"
    title = "Hire Jide Arowolo: Concerts, Worship, Lessons and More"
    desc = "Ways to hire Jide Arowolo, a London musician: gospel and afro pop concerts, worship leading, piano lessons, workshops, production and songwriting."
    items = [("Home", "/"), ("Hire Jide", path)]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Person", "@id": SITE + "/#jide", "name": "Jide Arowolo", "url": SITE + "/"},
        {"@type": "CollectionPage", "name": title, "description": desc, "url": SITE + path},
        breadcrumb_ld(items)]}
    out = head(title, desc, path, ld)
    out += f'''<section class="page-head" style="--bg:url(/images/bg-piano.jpg)">
  <div class="wrap">
    {crumbs(items)}
    <h1>Hire Jide</h1>
    <p>Concerts, worship, teaching, production and private events, from a London-based musician with 30+ years of experience.</p>
    <p class="page-head__cta"><a class="btn btn--gold" href="/book.html">Book Jide</a></p>
  </div>
</section>
'''
    for g, name, blurb in GROUPS:
        lis = "".join(f'<li data-reveal><a href="/{p["slug"]}/"><strong>{E(p["h1"])}</strong><span>{E(p["lead"])}</span></a></li>' for p in PAGES if p["group"] == g)
        out += f'''<section class="section{" section--story" if GROUPS.index((g, name, blurb)) % 2 else ""}">
  <div class="wrap">
    <h2 class="h2" data-reveal>{E(name)}</h2>
    <p class="lede" data-reveal>{E(blurb)}</p>
    <ul class="places places--wide">{lis}</ul>
  </div>
</section>
'''
    out += '''<section class="section section--story">
  <div class="wrap">
    <h2 class="h2" data-reveal>Gospel singer and worship leader across the UK</h2>
    <p class="lede" data-reveal>Planning an event outside London? See how far each city is from London and what to include in your enquiry.</p>
    <ul class="places places--wide"><li data-reveal><a href="/gospel-singer-uk/"><strong>Gospel singer across the UK</strong><span>Manchester, Birmingham, Leeds, Cardiff, Edinburgh and more.</span></a></li></ul>
  </div>
</section>
<section class="cta">
  <h2 class="h2">Not sure which fits?</h2>
  <p>Tell Jide what you are planning and he will reply by email. You can also write to <a href="mailto:info@jidearowolo.com">info@jidearowolo.com</a>.</p>
  <a class="btn btn--gold" href="/book.html">Send a booking enquiry</a>
</section>
</main>'''
    return path, out + TAIL

# ------------------------------------------------------------------ UK city pages
# One page per city in cities_data.py, plus the /gospel-singer-uk/ hub. Facts only: see the rules at the
# top of cities_data.py. A page mentions past performances only if the city's "performed" field is set.
def _haversine_miles(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 3958.8 * 2 * math.asin(math.sqrt(h))

for c in CITIES:
    c["miles"] = int(round(_haversine_miles(LONDON_ORIGIN, (c["lat"], c["lon"])) / 5.0)) * 5
city_by_slug = {c["slug"]: c for c in CITIES}
BG_CYCLE = ["bg-piano", "bg-sax", "bg-drum", "bg-violin"]

def cap(s):
    return s[0].upper() + s[1:]

def nearest_cities(c, n=2):
    others = [o for o in CITIES if o["slug"] != c["slug"]]
    others.sort(key=lambda o: _haversine_miles((c["lat"], c["lon"]), (o["lat"], o["lon"])))
    return others[:n]

BAND_PLAN = {
    "short": "{name} is close enough to London that many events can be planned as a single-day trip. Tell Jide the start time, the length of the programme and any sound check you need, and he will confirm what works.",
    "medium": "{name} is a half-day journey from London, so timing matters. Give the start and finish times early in your enquiry, and say whether a rehearsal or sound check the day before would help.",
    "long": "{name} is a long way from London, so it helps to plan early. Say in your enquiry how travel and any overnight stay would be arranged, and which dates are flexible. Jide will tell you what is possible.",
}
BAND_CARD = {
    "short": "Often workable as a single-day trip.",
    "medium": "Allow for about half a day of travel each way.",
    "long": "Plan early; an overnight stay is likely.",
}
BAND_ENQUIRY = {
    "short": "The date, the venue, the start and finish times and the expected audience. If you need a sound check, say when.",
    "medium": "The date, the venue, the start and finish times and the expected audience, plus whether arriving the day before would help.",
    "long": "The date, the venue, the expected audience, how travel and any overnight stay would be arranged, and which dates are flexible.",
}

def city_page(c, idx):
    name = c["name"]
    path = f"/gospel-singer-{c['slug']}/"
    h1 = f"Gospel singer and worship leader in {name}"
    title = f"Gospel Singer & Worship Leader in {name} | Jide Arowolo"
    desc = (f"Book Jide Arowolo, a London-based gospel singer and worship leader, for events in {name}. "
            f"{cap(c['rail'])} from London by train. Send your date.")
    a, b, d = c["nearby"]
    near = nearest_cities(c)
    items = [("Home", "/"), ("Hire Jide", "/hire-jide/"), ("Across the UK", "/gospel-singer-uk/"), (h1, path)]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Person", "@id": SITE + "/#jide", "name": "Jide Arowolo", "url": SITE + "/"},
        {"@type": "Service", "name": h1, "description": desc, "url": SITE + path,
         "provider": {"@id": SITE + "/#jide"}, "areaServed": {"@type": "City", "name": name}},
        breadcrumb_ld(items)]}
    paras = [
        "Jide Arowolo is a London-based gospel singer, pianist and worship leader with 30+ years of experience. "
        + BIO_FACTS[idx % len(BIO_FACTS)],
        f"{c['fact']} It is {c['rail']} from central London by the fastest trains, and about {c['miles']} miles away in a "
        f"straight line. The main route runs from {STATIONS[c['slug']][0]} to {STATIONS[c['slug']][1]}. "
        f"Train times change, so check the timetable before you plan.",
        BAND_PLAN[c["band"]].format(name=name) + f" If your event is in or near {a}, {b} or {d}, say so in your enquiry.",
    ]
    if c.get("performed"):
        paras.insert(1, f"Jide in {name}: {c['performed']}")
    cards = [
        ("Services and prayer nights", "Lead worship for Sunday services, special services, prayer nights and celebrations."),
        ("Concerts and conferences", "Gospel and afro pop concerts, or worship at a conference session or evening."),
        (f"Getting to {name}", f"{cap(c['rail'])} by train from London, {c['miles']} miles in a straight line. {BAND_CARD[c['band']]}"),
    ]
    faqs = [
        (f"Does Jide travel to {name}?",
         f"Jide is based in London and can be booked for events across the UK. {name} is {c['rail']} from London by the fastest trains. "
         "Send the date and place in the booking form and he will tell you whether it works."),
        (f"What should I include in my enquiry for an event in {name}?", BAND_ENQUIRY[c["band"]]),
        ROTATING_FAQS[idx % len(ROTATING_FAQS)],
    ]
    related = "".join(
        f'<li data-reveal><a href="/gospel-singer-{o["slug"]}/"><strong>Gospel singer in {E(o["name"])}</strong>'
        f'<span>{E(cap(o["rail"]))} from London by train.</span></a></li>' for o in near)
    related += (f'<li data-reveal><a href="/worship-leader-for-hire-uk/"><strong>{E(by_slug["worship-leader-for-hire-uk"]["h1"])}</strong>'
                f'<span>{E(by_slug["worship-leader-for-hire-uk"]["lead"])}</span></a></li>')
    related += ('<li data-reveal><a href="/gospel-singer-uk/"><strong>Across the UK</strong>'
                '<span>See every city and how far it is from London.</span></a></li>')
    out = head(title, desc, path, ld)
    out += f'''<section class="page-head" style="--bg:url(/images/{BG_CYCLE[idx % 4]}.jpg)">
  <div class="wrap">
    {crumbs(items)}
    <h1>{E(h1)}</h1>
    <p>Jide is a London-based gospel singer and worship leader. Tell him the date and place of your event in {E(name)}.</p>
    <p class="page-head__cta"><a class="btn btn--gold" href="/book.html">Book Jide</a> <a class="btn btn--ghost" href="/music.html">Listen to the music</a></p>
  </div>
</section>
<section class="section">
  <div class="wrap story">
    <figure class="story__photo" data-reveal>
      <div class="cover cover--portrait" data-title="Jide Arowolo"><img src="/images/jide-portrait.webp" alt="Jide Arowolo smiling with his hands clasped" width="900" height="1200" loading="lazy" onerror="this.remove()"></div>
    </figure>
    <div class="story__text" data-reveal>
      <h2 class="h2">Booking Jide for an event in {E(name)}</h2>
      {"".join("<p>" + E(t) + "</p>" for t in paras)}
      <ul class="facts" aria-label="Career highlights">
        <li><strong>30+</strong> years in mainstage music</li>
        <li><strong>5</strong> albums</li>
        <li><strong>London</strong> based</li>
      </ul>
    </div>
  </div>
</section>
<section class="section section--story">
  <div class="wrap">
    <h2 class="h2" data-reveal>What to expect</h2>
    <div class="beyond">
      {"".join(f'<article data-reveal><h3>{E(h)}</h3><p>{E(t)}</p></article>' for h, t in cards)}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap faq">
    <h2 class="h2" data-reveal>Questions</h2>
    {"".join(f'<details data-reveal><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs)}
  </div>
</section>
<section class="section section--story">
  <div class="wrap">
    <h2 class="h2" data-reveal>More from Jide</h2>
    <ul class="places">{related}</ul>
  </div>
</section>
<section class="cta">
  <h2 class="h2">Tell Jide about your event in {E(name)}</h2>
  <p>Send the date, place and kind of event, and he will reply by email. You can also write to <a href="mailto:info@jidearowolo.com">info@jidearowolo.com</a>.</p>
  <a class="btn btn--gold" href="/book.html">Send a booking enquiry</a>
</section>
</main>'''
    return path, out + TAIL

def uk_hub():
    path = "/gospel-singer-uk/"
    title = "Gospel Singer and Worship Leader Across the UK | Jide Arowolo"
    desc = "Jide Arowolo is a London-based gospel singer and worship leader. See how far 20 UK cities are from London and what to include when you book him."
    items = [("Home", "/"), ("Hire Jide", "/hire-jide/"), ("Across the UK", path)]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Person", "@id": SITE + "/#jide", "name": "Jide Arowolo", "url": SITE + "/"},
        {"@type": "CollectionPage", "name": title, "description": desc, "url": SITE + path},
        breadcrumb_ld(items)]}
    out = head(title, desc, path, ld)
    out += f'''<section class="page-head" style="--bg:url(/images/bg-piano.jpg)">
  <div class="wrap">
    {crumbs(items)}
    <h1>Gospel singer and worship leader across the UK</h1>
    <p>Jide lives in London and can be booked for events across the UK. Pick your city to see the journey and what to include in your enquiry.</p>
    <p class="page-head__cta"><a class="btn btn--gold" href="/book.html">Book Jide</a></p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <h2 class="h2" data-reveal>Home city</h2>
    <ul class="places places--wide"><li data-reveal><a href="/gospel-singer-london/"><strong>Gospel singer in London</strong><span>Jide's home city, with 30+ years of experience.</span></a></li></ul>
  </div>
</section>
'''
    for gi, (g, gname, blurb) in enumerate(CITY_GROUPS):
        lis = "".join(
            f'<li data-reveal><a href="/gospel-singer-{c["slug"]}/"><strong>{E(c["name"])}</strong>'
            f'<span>{E(cap(c["rail"]))} from London by train.</span></a></li>' for c in CITIES if c["group"] == g)
        out += f'''<section class="section{" section--story" if gi % 2 == 0 else ""}">
  <div class="wrap">
    <h2 class="h2" data-reveal>{E(gname)}</h2>
    <p class="lede" data-reveal>{E(blurb)}</p>
    <ul class="places places--wide">{lis}</ul>
  </div>
</section>
'''
    out += '''<section class="cta">
  <h2 class="h2">Planning an event?</h2>
  <p>Send the date, place and kind of event, and Jide will reply by email. You can also write to <a href="mailto:info@jidearowolo.com">info@jidearowolo.com</a>.</p>
  <a class="btn btn--gold" href="/book.html">Send a booking enquiry</a>
</section>
</main>'''
    return path, out + TAIL

built = [page(p) for p in PAGES] + [hub()] + [city_page(c, i) for i, c in enumerate(CITIES)] + [uk_hub()]
for path, out in built:
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)

# sitemap
urls = ["/", "/music.html", "/story.html", "/watch.html", "/book.html"] + [p for p, _ in built]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
print("built", len(built), "pages; sitemap urls", len(urls))
