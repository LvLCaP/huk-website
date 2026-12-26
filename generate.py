#!/usr/bin/env python3
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).parent
SITE = "https://hukinteractive.com"
PUB = "ca-pub-5303891145826475"
EMAIL = "gubin2423@gmail.com"
SMARTBNB_IOS = "https://apps.apple.com/us/app/id6792449886"  # CrewTurn (formerly SmartBNB)

NAV = [
    ("/", "Home", "home"),
    ("/projects/", "Projects", "projects"),
    ("/about/", "About", "about"),
    ("/blog/", "Blog", "blog"),
    ("/contact/", "Contact", "contact"),
]


def page(
    path: str,
    title: str,
    description: str,
    body: str,
    active: str = "",
    canonical: Optional[str] = None,
    jsonld: str = "",
    og_image: str = "/assets/og.jpg",
    robots: str = "index,follow",
):
    canonical = canonical or f"{SITE}{path if path.endswith('/') or path.endswith('.html') else path + '/'}"
    if path == "/":
        canonical = f"{SITE}/"
    nav = "".join(
        f'<a href="{href}" class="{"is-active" if key == active else ""}">{label}</a>'
        for href, label, key in NAV
    )
    extra_ld = f",{jsonld}" if jsonld else ""
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="robots" content="{robots}" />
  <link rel="canonical" href="{canonical}" />
  <meta name="google-adsense-account" content="{PUB}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Huk Interactive" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{SITE}{og_image}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{description}" />
  <meta name="twitter:image" content="{SITE}{og_image}" />
  <link rel="icon" href="/assets/favicon.png" type="image/png" />
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Oxanium:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/styles.css?v=20261225b" />
  <script src="/consent.js?v=20261209"></script>
  <script type="application/ld+json">
  [{{
    "@context": "https://schema.org",
    "@type": "Organization",
    "@id": "{SITE}/#organization",
    "name": "Huk Interactive",
    "url": "{SITE}/",
    "logo": "{SITE}/assets/logo.svg",
    "email": "{EMAIL}",
    "address": {{"@type": "PostalAddress", "addressCountry": "UA"}},
    "sameAs": [
      "https://www.youtube.com/@HukInteractive",
      "https://www.instagram.com/hukinteractive/",
      "https://x.com/hukinteractive",
      "https://discord.gg/GKa2yTp5jG"
    ]
  }},
  {{
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "Huk Interactive",
    "url": "{SITE}/",
    "publisher": {{"@id": "{SITE}/#organization"}}
  }}{extra_ld}]
  </script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <div class="bg" aria-hidden="true"></div>
  <header class="site-header">
    <div class="container header-inner">
      <a class="logo" href="/"><img src="/assets/logo.svg" alt="" width="34" height="34" />Huk Interactive</a>
      <nav class="nav" aria-label="Primary">{nav}</nav>
      <div class="header-cta">
        <button class="menu-toggle" type="button" aria-expanded="false" aria-label="Open menu">☰</button>
      </div>
    </div>
  </header>
  <main id="main" tabindex="-1">
{body}
  </main>
  <footer class="footer">
    <div class="container">
      <div class="footer-inner">
        <div>
          <strong>Huk Interactive</strong>
          <p>Independent game and app studio in Ukraine. We ship mobile games, tools, and live experiments.</p>
          <p>Location: Ukraine · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
        <div class="footer-links">
          <a href="/projects/">Projects</a>
          <a href="/about/">About</a>
          <a href="/blog/">Blog</a>
          <a href="/contact/">Contact</a>
        </div>
        <div class="footer-links">
          <a href="/privacy/">Privacy Policy</a>
          <a href="/terms/">Terms of Service</a>
          <a href="/refund/">Refund Policy</a>
          <a href="/privacy/#cookies" data-cookie-settings>Cookie settings</a>
          <a href="/ads.txt">ads.txt</a>
        </div>
      </div>
      <p class="legal">© 2026 Huk Interactive. All rights reserved.</p>
    </div>
  </footer>
  <script src="/script.js?v=20261209"></script>
</body>
</html>
"""
    out = ROOT / path.lstrip("/")
    if path == "/":
        out = ROOT / "index.html"
    elif path.endswith("/"):
        out = ROOT / path.lstrip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


def render_pills(pills):
    html = []
    for item in pills:
        cls, label = item[0], item[1]
        href = item[2] if len(item) > 2 else None
        klass = f"pill {cls}".strip()
        if href:
            html.append(
                f'<a class="{klass}" href="{href}" target="_blank" rel="noopener noreferrer">{label}</a>'
            )
        else:
            html.append(f'<span class="{klass}">{label}</span>')
    return "".join(html)


def project_card(href, img, name, blurb, pills, kind="game"):
    label = "Game" if kind == "game" else "App"
    return f"""
        <article class="project-card" data-kind="{kind}" data-reveal>
          <a class="thumb" href="{href}"><img src="{img}" alt="{name} icon" width="108" height="108" /></a>
          <div class="body">
            <span class="kind-tag">{label}</span>
            <h3><a href="{href}">{name}</a></h3>
            <p>{blurb}</p>
            <div class="pills">{render_pills(pills)}</div>
          </div>
        </article>"""


TILL_IOS = "https://apps.apple.com/us/app/id6801702190"
NOOK_IOS = "https://apps.apple.com/us/app/id6801847990"
COZY_IOS = "https://apps.apple.com/us/app/id6837149822"
OWLS_IOS = "https://apps.apple.com/us/app/id6847658247"
TIRE_IOS = "https://apps.apple.com/us/app/id6809634550"
PRINT_MAC = "https://apps.apple.com/us/app/id6845309687"
OWNERLOT_IOS = "https://apps.apple.com/us/app/id6809220709"
SYNAPSE_IOS = "https://apps.apple.com/us/app/id6841716701"
AUTORIVIO_IOS = "https://apps.apple.com/us/app/id6844155799"
NAIL_IOS = "https://apps.apple.com/us/app/id6836152133"
TAZ_IOS = "https://apps.apple.com/us/app/id6802077353"

PROJECTS = [
    ("/projects/print-empire/", "/assets/projects/print-empire.png", "Print Empire: 3D Print Tycoon",
     "First-person 3D printing business sim. From an abandoned flat to your own factory.",
     [("live", "Live"), ("", "macOS", PRINT_MAC)], "game"),
    ("/projects/tire-empire/", "/assets/projects/tire-empire.png", "Tire Empire Idle Factory",
     "Idle tire plant. Build the line, stack the rubber, grow the factory.",
     [("live", "Live"), ("", "iOS", TIRE_IOS)], "game"),
    ("/projects/till/", "/assets/projects/till.png", "Till: Make Change",
     "Cashier game for practicing counting change. Make exact change before the customer walks.",
     [("live", "Live"), ("", "iOS", TILL_IOS)], "game"),
    ("/projects/suds-and-pegs/", "/assets/projects/suds-and-pegs.png", "Suds & Pegs",
     "Cozy laundry-sorting puzzle. Sort baskets of clothes into washers by color. Furnish your own laundromat.",
     [("review", "Coming to the App Store"), ("", "iOS")], "game"),
    ("/projects/moonlit-owls/", "/assets/projects/moonlit-owls.png", "Moonlit Owls",
     "Calm logic puzzle. Seat one owl in every row, column and grove. No timer, no lives, honest hints.",
     [("live", "Live"), ("", "iOS", OWLS_IOS)], "game"),
    ("/projects/cozy-stays/", "/assets/projects/cozy-stays.png", "Cozy Stays",
     "Idle rental tycoon. Host guests on your couch, keep it clean, grow to a private island.",
     [("live", "Live"), ("", "iOS", COZY_IOS)], "game"),
    ("/projects/synapse/", "/assets/projects/synapse.png", "Synapse: Build Your Own AI",
     "Idle tapper about growing an AI. Tap a living neural network and train it through ten eras.",
     [("live", "Live"), ("", "iOS", SYNAPSE_IOS)], "game"),
    ("/projects/nook-sort/", "/assets/projects/nook.png", "Nook Sort",
     "Cozy book-sorting puzzle. Fill a shelf, lock the color, keep the shop.",
     [("live", "Live"), ("", "iOS", NOOK_IOS)], "game"),
    ("/projects/crewturn/", "/assets/projects/smartbnb.png", "CrewTurn",
     "Operations hub for rental property teams. Live on the App Store.",
     [("live", "Live"), ("", "iOS", SMARTBNB_IOS)], "app"),
    ("/projects/autorivio/", "/assets/projects/autorivio.png", "AutoRivio",
     "Find the likely cause, follow the repair guide, run the shop. For mechanics, repair shops, and car owners.",
     [("live", "Live"), ("", "iPhone, iPad & Mac", AUTORIVIO_IOS)], "app"),
    ("/projects/tucson-appliance/", "/assets/projects/taz-repair.png", "TAZ Repair",
     "Request a washer, fridge, or oven repair in Tucson. Quotes, chat, and job status in one app.",
     [("live", "Live"), ("", "iOS", TAZ_IOS)], "app"),
    ("/projects/ownerlot/", "/assets/projects/ownerlot.svg", "OwnerLot",
     "Private-owner car marketplace. List a vehicle, chat with buyers, keep the deal on the lot.",
     [("live", "Live"), ("", "iOS", OWNERLOT_IOS)], "app"),
    ("/projects/nail-paradise-master/", "/assets/projects/nail-paradise-master.png", "Nail Paradise Master",
     "Booking app for the master of a nail studio in Phoenix. Appointments, clients, and gift cards.",
     [("live", "Live"), ("", "iOS", NAIL_IOS)], "app"),
]
# Hidden on 2026-12-25 at the owner's request: Sudoku Ink, Outflow, Invoice Sender. Their pages stay
# reachable (200, noindex) because other listings may link to them; see hidden=True below.

# Counters on the home, projects and about pages come from the list above, so they cannot go stale.
TITLES = len(PROJECTS)
TITLES_LIVE = sum(1 for p in PROJECTS if p[4][0][0] == "live")
TITLES_WORD = {12: "Twelve", 13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen"}.get(TITLES, str(TITLES))

# Short names for the moving strip on the home page, in catalog order. One per title.
TICKER = ["Print Empire", "Tire Empire", "Till", "Suds &amp; Pegs", "Moonlit Owls", "Cozy Stays", "Synapse", "Nook Sort",
          "CrewTurn", "AutoRivio", "TAZ Repair", "OwnerLot", "Nail Paradise Master"]
assert len(TICKER) == TITLES, "TICKER must list every catalog title once"
TICKER_ROW = "".join(f"<span>{n}</span>" for n in TICKER)


def software_ld(name, desc, url, app_id=None, category="Game", os_name="iOS"):
    data = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": name,
        "applicationCategory": category,
        "operatingSystem": os_name,
        "description": desc,
        "url": url,
        "author": {"@type": "Organization", "name": "Huk Interactive"},
    }
    if app_id:
        data["installUrl"] = f"https://apps.apple.com/app/id{app_id}"
    import json
    return json.dumps(data, ensure_ascii=False)


# --- Home ---
page(
    "/",
    "Huk Interactive — Game and App Studio",
    "Huk Interactive is an independent game and app studio in Ukraine. Games: Tire Empire, Till, Cozy Stays, Synapse. Apps: CrewTurn, AutoRivio, OwnerLot, TAZ Repair.",
    f"""
    <div class="ticker" aria-hidden="true">
      <div class="ticker-track">
        {TICKER_ROW}
        {TICKER_ROW}
      </div>
    </div>
    <section class="hero" id="home">
      <div class="container hero-inner">
        <div>
          <span class="eyebrow"><i class="live-dot"></i>Studio live · Ukraine</span>
          <h1>Arcade games.<br />Useful apps.<br />Shipped this year.</h1>
          <p class="lead">Huk Interactive is a small studio making idle tycoons, cozy puzzles, and tools people actually open. Unity and native iOS — from first sketch to the store.</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="/projects/">Play the catalog</a>
            <a class="btn btn-ghost" href="/projects/tire-empire/">Tire Empire</a>
          </div>
          <div class="metrics">
            <div><strong data-count="{TITLES}">{TITLES}</strong>titles in the catalog</div>
            <div><strong data-count="{TITLES_LIVE}">{TITLES_LIVE}</strong>live on the App Store</div>
            <div><strong>2026</strong>shipping year</div>
          </div>
        </div>
        <div class="hero-mosaic">
          <a class="mosaic-card is-hot" href="/projects/tire-empire/"><img src="/assets/projects/tire-empire.png" alt="" /><span>Tire Empire</span></a>
          <a class="mosaic-card" href="/projects/till/"><img src="/assets/projects/till.png" alt="" /><span>Till</span></a>
          <a class="mosaic-card" href="/projects/nook-sort/"><img src="/assets/projects/nook.png" alt="" /><span>Nook Sort</span></a>
          <a class="mosaic-card" href="/projects/cozy-stays/"><img src="/assets/projects/cozy-stays.png" alt="" /><span>Cozy Stays</span></a>
        </div>
      </div>
    </section>

    <section>
      <div class="container ks-banner">
        <div>
          <p class="section-kicker">Now shipping</p>
          <h2>Tire Empire Idle Factory</h2>
          <p class="muted">Live on the App Store for iPhone and iPad as Otto’s Tire Empire.</p>
        </div>
        <div class="hero-actions" style="margin:0">
          <a class="btn btn-primary" href="/projects/tire-empire/">See the game</a>
        </div>
      </div>
    </section>

    <section>
      <div class="container">
        <p class="section-kicker">What we do</p>
        <h2>A studio that ships both play and product.</h2>
        <div class="feature-grid" style="margin-top:28px">
          <article class="card" data-reveal><div class="icon">▶</div><h3>Mobile game development</h3><p>Idle factories, cashier arcade, cozy sorts, and calm logic puzzles. Tight loops, readable juice, store-ready builds.</p></article>
          <article class="card" data-reveal><div class="icon">⌂</div><h3>Apps for real work</h3><p>Rentals, auto repair shops, private car sales, appliance repair, and a nail studio’s bookings — tools with a game-studio finish.</p></article>
          <article class="card" data-reveal><div class="icon">✦</div><h3>Art, UI, and feel</h3><p>Icons you can read at thumb size. Menus that stay alive. The first ten seconds have to feel like a hit.</p></article>
          <article class="card" data-reveal><div class="icon">◎</div><h3>Live ops and ads</h3><p>AdMob, rewarded ads, IAP, and retention experiments. Monetization is part of the design, not a sticker.</p></article>
        </div>
      </div>
    </section>

    <section id="projects">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="section-kicker">Now in production</p>
            <h2>{TITLES_WORD} titles. One studio.</h2>
          </div>
          <a class="btn btn-ghost" href="/projects/">All projects</a>
        </div>
        <div class="project-grid">
          {''.join(project_card(*p) for p in PROJECTS)}
        </div>
      </div>
    </section>

    <section id="blog">
      <div class="container">
        <div class="section-head">
          <div>
            <p class="section-kicker">Dev log</p>
            <h2>Notes from the build</h2>
          </div>
          <a class="btn btn-ghost" href="/blog/">Read all</a>
        </div>
        <div class="blog-grid">
          <a class="blog-card" href="/blog/fantasy-ui-integration/"><p class="blog-meta">Feb 9, 2026</p><h3>Fantasy UI that still moves when the game freezes</h3><p>Unscaled time, pause menus, and why the Game Over screen comes next.</p></a>
          <a class="blog-card" href="/blog/bringing-the-samurai-to-life/"><p class="blog-meta">Feb 2, 2026</p><h3>Bringing the samurai to life</h3><p>Death states, instant restarts, and animation that has to feel like impact.</p></a>
          <a class="blog-card" href="/blog/project-stability/"><p class="blog-meta">Jan 27, 2026</p><h3>Stability before spectacle</h3><p>Unity Version Control, safe experiments, and keeping the run loop solid.</p></a>
        </div>
      </div>
    </section>
    """,
    active="home",
)

# --- Projects index ---
page(
    "/projects/",
    "Projects — Huk Interactive",
    "All Huk Interactive games and apps: Print Empire, Tire Empire, Till, Cozy Stays, Synapse, CrewTurn, AutoRivio, OwnerLot, TAZ Repair and more.",
    f"""
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumbs"><a href="/">Home</a> / Projects</p>
        <h1>The board</h1>
        <p class="lead">The Huk Interactive catalog — games you can play in a minute, and tools that keep a business moving.</p>
        <div class="filter-bar" role="group" aria-label="Filter projects">
          <button type="button" class="filter-chip is-active" data-filter="all" aria-pressed="true">All {TITLES}</button>
          <button type="button" class="filter-chip" data-filter="game" aria-pressed="false">Games</button>
          <button type="button" class="filter-chip" data-filter="app" aria-pressed="false">Apps</button>
        </div>
      </div>
    </section>
    <section>
      <div class="container">
        <div class="project-grid">
          {''.join(project_card(*p) for p in PROJECTS)}
        </div>
      </div>
    </section>
    """,
    active="projects",
)


def project_page(slug, name, img, status_pills, lead, body, app_id=None, category="GameApplication", extra_links="", os_name="iOS",
                 title=None, description=None, ld=None, hidden=False):
    """hidden=True: the page is out of the catalog and the sitemap, answers 200, and asks search engines not to index it."""
    pills = render_pills(status_pills)
    url = f"{SITE}/projects/{slug}/"
    if hidden:
        ld = ""
    else:
        ld = ld or software_ld(name, lead, url, app_id, category, os_name)
    page(
        f"/projects/{slug}/",
        title or f"{name} — Huk Interactive",
        description or lead,
        f"""
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumbs"><a href="/">Home</a> / <a href="/projects/">Projects</a> / {name}</p>
        <div class="project-hero">
          <img src="{img}" alt="{name} icon" width="140" height="140" />
          <div>
            <div class="pills">{pills}</div>
            <h1>{name}</h1>
            <p class="lead">{lead}</p>
            {extra_links}
          </div>
        </div>
      </div>
    </section>
    <section>
      <div class="container prose">
        {body}
        <p><a class="btn btn-ghost" href="/projects/">← All projects</a></p>
      </div>
    </section>
        """,
        active="projects",
        jsonld=ld,
        og_image=img,
        robots="noindex,follow" if hidden else "index,follow",
    )


# --- Till: Make Change (answer-first page, FAQ and schema for search and AI assistants) ---
import json as _json
from html import escape as _esc

TILL_URL = f"{SITE}/projects/till/"
TILL_LANGS = ("English, Arabic, Chinese (Simplified), French, German, Hindi, Indonesian, Italian, "
              "Japanese, Korean, Portuguese (Brazil), Russian, Spanish, Turkish and Ukrainian")
TILL_LEAD = ("Till: Make Change is a cashier game for iPhone and iPad for practicing counting change. "
             "A customer pays, and you tap bills and coins to hand back the exact change before their patience runs out. "
             "It is quick practice for new cashiers, kids learning to count money, and adults who want faster mental math.")
TILL_SHOTS = [
    ("/assets/projects/till/screen-1.webp", "A customer card shows the total, the amount paid and the change due, with coin and bill buttons below."),
    ("/assets/projects/till/screen-2.webp", "Shift results: tips earned, three stars and a Speed Demon badge."),
    ("/assets/projects/till/screen-3.webp", "Daily bonus calendar with a seven-day streak."),
    ("/assets/projects/till/screen-4.webp", "Main menu with the four tills: Corner shop, Airport, Diner and Night market."),
]
# (question, answer as HTML). The same text feeds the visible FAQ and the FAQPage JSON-LD.
TILL_FAQ = [
    ("What is Till: Make Change?",
     "Till: Make Change is a cashier and money math game for iPhone and iPad. Each customer shows what they owe and what they paid, and you build the exact change from bills and coins against the clock. It is made by Huk Interactive, a small independent studio from Ukraine."),
    ("Can Till help me practice counting change?",
     "Yes, it is built around that one skill. You see the total, the amount paid and the change due, then count it out yourself. Using the fewest pieces earns a Perfect, so you learn the efficient way to give change. Amounts start in whole dollars and get harder as you go: quarters, then nickels, then exact cents. Practice mode has no clock, and if you pause, the game highlights the next coin or bill. It is a game for repetition, not a formal cashier course."),
    ("Who is Till for?",
     "New or future cashiers who want to count back change faster, kids who are learning coins and bills, and adults who enjoy short mental-math sessions. A shift lasts about a minute or less, so it fits into a short break."),
    ("Is Till suitable for kids?",
     "Till is rated 4+ on the App Store. It is not in the App Store Kids category: it shows ads and offers in-app purchases, so younger children should play with a parent nearby. Parents can switch off the banner and full-screen ads with the No Ads purchase."),
    ("Which currency does Till use?",
     "US dollars: pennies, nickels, dimes, quarters and $1, $5, $10, $20 and $50 bills. Other currencies are not available."),
    ("Which languages does Till support?",
     f"{TILL_LANGS}."),
    ("Does Till have ads?",
     "Yes, from Google AdMob: a banner on the main menu and, after your first three shifts, a full-screen ad at most once every three shifts. Video ads are always optional, for example to add 10 seconds to a shift or to double your tips. The one-time No Ads or Till Pro purchase removes the banner and full-screen ads and gives those rewards without a video. Where the law requires it, the game asks for ad consent, and on iOS it asks before using the advertising identifier."),
    ("What can I buy in Till?",
     "All purchases are optional: No Ads; Till Pro (No Ads plus tips, boosts and a gold till skin); a Starter Pack (tips and a neon till skin); and tip packs. The App Store shows the price in your local currency. Apple processes every purchase, and Restore purchases in the shop brings back what you already bought."),
    ("Does Till work offline?",
     "Yes. Shifts, Practice mode and your progress work without an internet connection. Ads, Game Center leaderboards and purchases need a connection."),
    ("Do I need an account? Where is my progress saved?",
     "No account is needed. Progress (tips, streak, upgrades and skins) is saved on your iPhone or iPad and is not uploaded to our servers. Deleting the app deletes that progress."),
    ("Which devices does Till run on?",
     "iPhone and iPad with iOS or iPadOS 17 or later. Download it from the App Store: apps.apple.com/app/id6801702190."),
    ("How do I get support?",
     f"Email {EMAIL} with your device, iOS version and what happened. App Store refunds are handled by Apple at reportaproblem.apple.com."),
]

def _till_answer_html(q, a):
    a = _esc(a)
    a = a.replace("apps.apple.com/app/id6801702190", f'<a href="{TILL_APP_STORE}">apps.apple.com/app/id6801702190</a>')
    a = a.replace(EMAIL, f'<a href="mailto:{EMAIL}?subject=Till%20support">{EMAIL}</a>')
    a = a.replace("reportaproblem.apple.com", '<a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>')
    return a

TILL_APP_STORE = "https://apps.apple.com/app/id6801702190"

till_faq_html = "".join(
    f'\n        <h3>{_esc(q)}</h3>\n        <p>{_till_answer_html(q, a)}</p>' for q, a in TILL_FAQ
)
till_shots_html = "".join(
    f'\n          <figure><img src="{src}" alt="{_esc(alt)}" width="440" height="956" loading="lazy" decoding="async" /></figure>'
    for src, alt in TILL_SHOTS
)

till_ld = _json.dumps([
    {
        "@context": "https://schema.org",
        "@type": ["SoftwareApplication", "VideoGame"],
        "@id": f"{TILL_URL}#app",
        "name": "Till: Make Change",
        "alternateName": "Till",
        "description": TILL_LEAD,
        "url": TILL_URL,
        "sameAs": [TILL_APP_STORE],
        "installUrl": TILL_APP_STORE,
        "applicationCategory": "GameApplication",
        "applicationSubCategory": "Educational cashier and money math game",
        "genre": ["Simulation", "Casual", "Educational"],
        "operatingSystem": "iOS 17.0 or later, iPadOS 17.0 or later",
        "gamePlatform": ["iPhone", "iPad"],
        "playMode": "SinglePlayer",
        "contentRating": "4+",
        "inLanguage": ["en", "ar", "zh-Hans", "fr", "de", "hi", "id", "it", "ja", "ko", "pt-BR", "ru", "es", "tr", "uk"],
        "image": f"{SITE}/assets/projects/till.png",
        "screenshot": [f"{SITE}{src}" for src, _ in TILL_SHOTS],
        "audience": {"@type": "Audience", "audienceType": "Cashiers, kids learning to count money, adults practicing mental math"},
        "author": {"@id": f"{SITE}/#organization"},
        "publisher": {"@id": f"{SITE}/#organization"},
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "url": TILL_APP_STORE, "availability": "https://schema.org/InStock"},
    },
    {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": f"{TILL_URL}#faq",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in TILL_FAQ
        ],
    },
    {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Projects", "item": f"{SITE}/projects/"},
            {"@type": "ListItem", "position": 3, "name": "Till: Make Change", "item": TILL_URL},
        ],
    },
], ensure_ascii=False)[1:-1]  # page() wraps everything in one JSON-LD array

project_page(
    "till",
    "Till: Make Change",
    "/assets/projects/till.png",
    [("live", "Live on the App Store"), ("", "iPhone & iPad", TILL_APP_STORE), ("", "Cashier game")],
    TILL_LEAD,
    f"""
        <h2>At a glance</h2>
        <ul>
          <li><b>What it is:</b> a fast, one-thumb cashier and money math game.</li>
          <li><b>Who it is for:</b> new cashiers, kids learning coins and bills, adults who like quick mental math.</li>
          <li><b>Devices:</b> iPhone and iPad, iOS and iPadOS 17 or later.</li>
          <li><b>Money:</b> US dollars and cents.</li>
          <li><b>Languages:</b> {TILL_LANGS}.</li>
          <li><b>On the App Store:</b> free download with optional in-app purchases; ads can be removed with a one-time purchase.</li>
          <li><b>Account:</b> none. Progress stays on your device.</li>
          <li><b>Developer:</b> Huk Interactive (App Store seller name: Vitalii Huk).</li>
        </ul>
        <h2>How a shift works</h2>
        <p>Each customer card shows the <b>total</b>, what the customer <b>paid</b> and the <b>change due</b>. Tap coins and bills to build that amount, then tap Give. Use the fewest pieces for a Perfect and keep your combo going. A shift starts at about 40 seconds and every customer has a patience bar, so there is no time to stall. Upgrades and boosts make shifts longer.</p>
        <h2>Ways to practice</h2>
        <ul>
          <li><b>Practice mode</b> with no clock, to learn the drawer at your own pace.</li>
          <li><b>Hints:</b> pause for a moment and the next coin or bill on the shortest path lights up.</li>
          <li><b>Four tills</b> with up to three stars each: Corner shop, Diner (small tickets, more coins), Airport (bigger bills, $50 in the drawer) and Night market (odd cents, tight crowd).</li>
          <li><b>Real-life snags:</b> the drawer can run out of a coin, so you find another way to make the amount. VIP and golden customers tip more; rush customers will not wait.</li>
          <li><b>A reason to come back:</b> day and night shifts, a new daily rush (Black Friday, Happy hour, Tax day and more), daily tickets, a 7-day reward calendar, lucky drawers with rare till skins, ranks, badges and Game Center leaderboards.</li>
        </ul>
        <h2>Screenshots</h2>
        <div class="shots">{till_shots_html}
        </div>
        <p><a class="btn btn-primary" href="{TILL_APP_STORE}" target="_blank" rel="noopener noreferrer">Download Till on the App Store</a></p>
        <h2 id="faq">Frequently asked questions</h2>{till_faq_html}
        <p><a href="/privacy/">Privacy Policy</a> · <a href="/terms/">Terms of Service</a></p>
        <p class="breadcrumbs">Page updated <time datetime="2026-12-21">December 21, 2026</time>.</p>
    """,
    app_id="6801702190",
    extra_links=f'<a class="btn btn-primary" href="{TILL_APP_STORE}" target="_blank" rel="noopener noreferrer">Get it on the App Store</a>',
    title="Till: Make Change — Cashier Game for Counting Change",
    description="Till: Make Change is an iPhone and iPad cashier game for practicing counting change in US dollars. For new cashiers, kids learning money and adults.",
    ld=till_ld,
)

# --- Cozy Stays: Host Tycoon (facts checked against the 1.0.0 code and the App Store listing) ---
COZY_URL = f"{SITE}/projects/cozy-stays/"
COZY_APP_STORE = "https://apps.apple.com/app/id6837149822"
COZY_UPDATED = ("2026-12-25", "December 25, 2026")
COZY_LANGS = "English, French, German, Italian, Japanese, Portuguese (Brazil), Russian, Spanish and Ukrainian"
COZY_LEAD = ("Cozy Stays is an idle tycoon game for iPhone and iPad about running vacation rentals. "
             "Start with the couch in your living room, host guests, clean up after them, "
             "and work your way up to cabins, beach houses and a private island.")
COZY_SHOTS = [
    ("/assets/projects/cozy-stays/screen-1.webp", "My Homes tab: a pool villa, beach house, loft and forest cabin with guests staying, cleaning in progress and buttons for decor and hiring."),
    ("/assets/projects/cozy-stays/screen-2.webp", "Market tab: the list of properties to buy, from the living-room couch to the pool villa, with prices in coins."),
    ("/assets/projects/cozy-stays/screen-3.webp", "While you were away screen: coins earned by cleaners and guests, with the Collect button."),
    ("/assets/projects/cozy-stays/screen-4.webp", "Daily bonus ready to claim and a double income boost running."),
]
# (question, answer as plain text). Both lists feed the visible page and the FAQPage JSON-LD.
COZY_SUPPORT = [
    ("I bought Remove Ads, the Starter Pack or VIP Host and it is missing. What should I do?",
     "Open Shop in the game and tap Restore purchases. Use the Apple Account you bought it with. This brings back Remove Ads, the Starter Pack and VIP Host on a new device or after you reinstall the game."),
    ("My gem pack did not arrive. What should I do?",
     f"Close the game, connect to the internet and open it again: an unfinished purchase is delivered at launch. If the gems are still missing, email {EMAIL} with the date of the purchase. Restore purchases does not bring back gem packs, because gems are spent in the game."),
    ("How do I remove the ads?",
     "Buy Remove Ads, the Starter Pack or VIP Host in Shop. Any one of them turns off the banner and the full-screen ads. Reward videos stay available because you choose when to watch them."),
    ("Where is my progress saved?",
     "Only on your iPhone or iPad. The game has no account and no cloud save, so progress does not move between devices. Deleting the app deletes your progress."),
    ("How do I change my ad consent or tracking permission?",
     "Where ad consent is required, such as the EEA, the UK and Switzerland, open Shop in the game and tap Privacy settings. If you do not see that button, your region does not require it. Tracking permission is in the Settings app of your device, under Privacy & Security → Tracking."),
    ("How do I get a refund or report a problem?",
     f"App Store refunds are handled by Apple at reportaproblem.apple.com. For anything else, email {EMAIL} with your device, iOS version and what happened."),
]
COZY_FAQ = [
    ("What is Cozy Stays?",
     "Cozy Stays: Host Tycoon is an idle tycoon game for iPhone and iPad about running vacation rentals. You host guests, clean after each stay, upgrade the decor and buy more properties. It is made by Huk Interactive, a small independent studio from Ukraine."),
    ("Which properties can I buy?",
     "There are nine. The living-room couch and the cozy room are open from the start. The downtown studio opens at level 3, the forest cabin at level 5, the loft with a view at level 8, the beach house at level 11, the pool villa at level 15 and the private island at level 20. The luxury yacht costs 120 gems and has no level requirement."),
    ("Do I earn while the game is closed?",
     "Yes, from properties that have a cleaner. They earn at half the usual rate while you are away, for up to 3 hours, or up to 12 hours with VIP Host. When you come back, tap Collect before you close the game again, so the coins reach your balance."),
    ("Does Cozy Stays work offline?",
     "Yes. Your homes, guests and progress work without an internet connection. Ads, video rewards and purchases need a connection."),
    ("Does Cozy Stays have ads?",
     "Yes, from Google AdMob. There is a banner at the bottom of the screen. A full-screen ad can appear after you buy a property or hire a cleaner: on every third such moment at most, not in the first three minutes after launch, and more than three minutes apart. Reward videos are optional and give double income for 5 minutes, free coins or double the coins earned while you were away."),
    ("What can I buy in Cozy Stays?",
     "All purchases are optional, and none is a subscription. US prices: Remove Ads $2.99; Starter Pack $1.99 (150 gems, 5,000 coins and no ads); VIP Host $7.99 (1.5 times the income, up to 12 hours of offline earnings and no ads); 80 gems $0.99; 450 gems $4.99; 1,200 gems $9.99. “No ads” means no banner and no full-screen ads. The App Store shows the price in your currency, and Apple processes every purchase."),
    ("What are gems for?",
     "One gem finishes a stay or a cleaning at once. Five gems double your income for 10 minutes. The luxury yacht costs 120 gems. You start with 10 gems and get more from level-ups, the daily bonus and gem packs."),
    ("Is Cozy Stays suitable for kids?",
     "Cozy Stays is rated 4+ on the App Store, but it is not made for children under 13. It shows ads and offers in-app purchases, so younger children should play with a parent nearby."),
    ("Which devices and languages does Cozy Stays support?",
     f"iPhone and iPad with iOS or iPadOS 17 or later. Languages: {COZY_LANGS}."),
]


def cozy_qa_html(items):
    out = []
    for q, a in items:
        a = _esc(a)
        a = a.replace(EMAIL, f'<a href="mailto:{EMAIL}?subject=Cozy%20Stays%20support">{EMAIL}</a>')
        a = a.replace("reportaproblem.apple.com", '<a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>')
        out.append(f"\n        <h3>{_esc(q)}</h3>\n        <p>{a}</p>")
    return "".join(out)


cozy_shots_html = "".join(
    f'\n          <figure><img src="{src}" alt="{_esc(alt)}" width="440" height="956" loading="lazy" decoding="async" /></figure>'
    for src, alt in COZY_SHOTS
)

cozy_ld = _json.dumps([
    {
        "@context": "https://schema.org",
        "@type": ["SoftwareApplication", "VideoGame"],
        "@id": f"{COZY_URL}#app",
        "name": "Cozy Stays: Host Tycoon",
        "alternateName": "Cozy Stays",
        "description": COZY_LEAD,
        "url": COZY_URL,
        "sameAs": [COZY_APP_STORE],
        "installUrl": COZY_APP_STORE,
        "applicationCategory": "GameApplication",
        "applicationSubCategory": "Idle tycoon game",
        "genre": ["Simulation", "Casual"],
        "operatingSystem": "iOS 17.0 or later, iPadOS 17.0 or later",
        "gamePlatform": ["iPhone", "iPad"],
        "playMode": "SinglePlayer",
        "contentRating": "4+",
        "inLanguage": ["en", "fr", "de", "it", "ja", "pt-BR", "ru", "es", "uk"],
        "image": f"{SITE}/assets/projects/cozy-stays.png",
        "screenshot": [f"{SITE}{src}" for src, _ in COZY_SHOTS],
        "author": {"@id": f"{SITE}/#organization"},
        "publisher": {"@id": f"{SITE}/#organization"},
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "url": COZY_APP_STORE, "availability": "https://schema.org/InStock"},
    },
    {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": f"{COZY_URL}#faq",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in COZY_SUPPORT + COZY_FAQ
        ],
    },
    {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Projects", "item": f"{SITE}/projects/"},
            {"@type": "ListItem", "position": 3, "name": "Cozy Stays: Host Tycoon", "item": COZY_URL},
        ],
    },
], ensure_ascii=False)[1:-1]  # page() wraps everything in one JSON-LD array

project_page(
    "cozy-stays",
    "Cozy Stays: Host Tycoon",
    "/assets/projects/cozy-stays.png",
    [("live", "Live on the App Store"), ("", "iPhone & iPad", COZY_APP_STORE), ("", "Idle tycoon")],
    COZY_LEAD,
    f"""
        <h2>At a glance</h2>
        <ul>
          <li><b>What it is:</b> an idle tycoon game about vacation rentals.</li>
          <li><b>Devices:</b> iPhone and iPad, iOS and iPadOS 17 or later.</li>
          <li><b>Price:</b> free download with ads and optional in-app purchases. No subscription.</li>
          <li><b>Age rating:</b> 4+ on the App Store.</li>
          <li><b>Languages:</b> {COZY_LANGS}.</li>
          <li><b>Offline:</b> works without an internet connection.</li>
          <li><b>Account:</b> none. Progress stays on your device.</li>
          <li><b>Developer:</b> Huk Interactive (App Store seller name: Vitalii Huk).</li>
        </ul>
        <h2>How it plays</h2>
        <p>You start with a living-room couch, 50 coins and 10 gems. Guests check in on their own and pay when they leave. Then the place needs cleaning before the next guest can book.</p>
        <ul>
          <li><b>Clean or hire.</b> Tap to clean after each stay, or hire a cleaner for that property and it runs by itself.</li>
          <li><b>Upgrade the decor.</b> Better decor raises the payout and helps you earn higher ratings from the in-game guests. A higher rating brings the next booking sooner.</li>
          <li><b>Buy more homes.</b> Nine properties, from the couch to a private island and a luxury yacht. You can own several of the same kind.</li>
          <li><b>Step away.</b> Properties with a cleaner keep earning at half rate for up to 3 hours while the game is closed.</li>
          <li><b>Come back.</b> A daily bonus gives coins and gems, with 15 gems on day seven of a streak. Boosts double your income for a few minutes.</li>
        </ul>
        <h2>Screenshots</h2>
        <div class="shots">{cozy_shots_html}
        </div>
        <p><a class="btn btn-primary" href="{COZY_APP_STORE}" target="_blank" rel="noopener noreferrer">Download Cozy Stays on the App Store</a></p>
        <h2 id="support">Support</h2>
        <p>Email <a href="mailto:{EMAIL}?subject=Cozy%20Stays%20support">{EMAIL}</a> with your device, iOS version and what happened. We answer within a few days.</p>{cozy_qa_html(COZY_SUPPORT)}
        <h2 id="faq">Frequently asked questions</h2>{cozy_qa_html(COZY_FAQ)}
        <p><a href="/projects/cozy-stays/privacy/">Cozy Stays Privacy Policy</a> · <a href="/terms/">Terms of Service</a></p>
        <p class="breadcrumbs">Page updated <time datetime="{COZY_UPDATED[0]}">{COZY_UPDATED[1]}</time>.</p>
    """,
    app_id="6837149822",
    extra_links=f'<a class="btn btn-primary" href="{COZY_APP_STORE}" target="_blank" rel="noopener noreferrer">Get it on the App Store</a>',
    title="Cozy Stays: Host Tycoon — Idle Vacation Rental Game",
    description="Cozy Stays is an idle tycoon game for iPhone and iPad: host guests, clean, upgrade and grow from one couch to a private island. Support and FAQ.",
    ld=cozy_ld,
)

page(
    "/projects/cozy-stays/privacy/",
    "Cozy Stays Privacy Policy — Huk Interactive",
    "Cozy Stays has no accounts and no servers of its own. Progress stays on your device. Ads come from Google AdMob, with your consent where it is required.",
    f"""
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumbs"><a href="/">Home</a> / <a href="/projects/">Projects</a> / <a href="/projects/cozy-stays/">Cozy Stays</a> / Privacy</p>
        <h1>Cozy Stays Privacy Policy</h1>
        <p class="lead">Last updated {COZY_UPDATED[1]}</p>
      </div>
    </section>
    <section>
      <div class="container prose">
        <h2>Summary</h2>
        <p>Cozy Stays: Host Tycoon is a game for iPhone and iPad by Huk Interactive (App Store seller name: Vitalii Huk). It has no accounts, no sign-in and no servers of its own. We do not collect your name, email, contacts, photos or any other personal data. Google receives data from the game to show and measure ads through Google AdMob, and Apple processes purchases.</p>
        <h2>Data stored on your device</h2>
        <p>Your coins, gems, level, properties, boosts, daily bonus and unlocked purchases are saved on your device only. We cannot see them. Deleting the app removes all game data.</p>
        <h2>Ads (Google AdMob)</h2>
        <p>The game shows a banner, full-screen ads and optional reward videos from Google AdMob. Remove Ads, the Starter Pack and VIP Host turn off the banner and the full-screen ads. Reward videos stay available, and you choose whether to watch them.</p>
        <p>Google may collect and process device identifiers (the advertising identifier, IDFA, only if you allow tracking), your IP address, coarse location, how you interact with ads, and diagnostics. Google uses this data to serve, measure and personalise ads and to prevent fraud.</p>
        <ul>
          <li><strong>Consent.</strong> In the EEA, the UK and Switzerland the game asks for your consent through Google's consent message before personalised ads are shown. You can change your choice at any time in the game: Shop → Privacy settings.</li>
          <li><strong>Tracking.</strong> The game asks for your permission through Apple's App Tracking Transparency. If you decline, the advertising identifier is not shared. You can change this in the Settings app of your device: Privacy &amp; Security → Tracking.</li>
        </ul>
        <p>Google describes its use of this data in <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener noreferrer">How Google uses information from sites or apps that use its services</a> and in the <a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Google Privacy Policy</a>.</p>
        <h2>Purchases</h2>
        <p>Apple processes all purchases. We never receive your payment details. The game only asks Apple's StoreKit which purchases were made with your Apple Account. Apple's privacy policy: <a href="https://www.apple.com/legal/privacy/">apple.com/legal/privacy</a>.</p>
        <h2>Children</h2>
        <p>The game is not directed at children under 13, and we do not knowingly collect personal information from children. If you believe a child's data was collected through ads in the game, contact us and we will help you make a request to Google.</p>
        <h2>Your rights</h2>
        <p>We hold no personal data from the game, so there is nothing for us to export or delete. If you email us, that message is covered by the <a href="/privacy/">studio privacy policy</a>. For data that Google processes for ads, use Privacy settings in the game where available, your device's tracking settings and <a href="https://myadcenter.google.com/" target="_blank" rel="noopener noreferrer">Google's My Ad Center</a>.</p>
        <h2>Changes and contact</h2>
        <p>If this policy changes, the new version will be posted here with a new date. Questions: <a href="mailto:{EMAIL}?subject=Cozy%20Stays%20privacy">{EMAIL}</a>. Help with the game: <a href="/projects/cozy-stays/#support">Cozy Stays support</a>.</p>
      </div>
    </section>
    """,
    active="projects",
)

project_page(
    "nook-sort",
    "Nook Sort",
    "/assets/projects/nook.png",
    [("live", "Ready for distribution"), ("", "iOS", NOOK_IOS), ("", "Puzzle")],
    "A cozy shelf-sorting puzzle. Drag books onto a matching shelf, lock a color, and keep the shop tidy.",
    """
        <p>Nook Sort is our quiet puzzle. Books wait on the right. You drag them onto a shelf of the same color. Fill a shelf and it locks. Clear every shelf and the shop stays open.</p>
        <h2>How a nook works</h2>
        <p>A full matching shelf is the win condition for that row. An empty shelf is a workbench — park a book there when the move is stuck, then place it when a color opens. Campaign shelves get tighter as you go. Today’s nook is a fresh layout each day if you want a streak without a campaign grind.</p>
        <h2>Help without spoiling the think</h2>
        <p>Undo, a hint, or one extra empty shelf can unstick a board. Those can come from a short ad or from coins. No Ads and a starter pack are optional. No login. Progress stays on the device.</p>
        <p>Nook Sort is live on the App Store.</p>
    """,
    app_id="6801847990",
    extra_links=f'<a class="btn btn-primary" href="{NOOK_IOS}" target="_blank" rel="noopener noreferrer">Get it on the App Store</a>',
)

project_page(
    "crewturn",
    "CrewTurn",
    "/assets/projects/smartbnb.png",
    [("live", "Live on the App Store"), ("", "iOS", SMARTBNB_IOS), ("", "App")],
    "Rental turnovers, cleaners and repairs in one app — for hosts who run several homes with a crew. Formerly SmartBNB.",
    """
        <p>CrewTurn (formerly SmartBNB) is not a game. It is the app for people who run short-term and long-term rentals with cleaners and handymen and are tired of chats, notes, and spreadsheets that do not talk to each other. It is live on the App Store for iPhone and iPad.</p>
        <h2>Who it is for</h2>
        <ul>
          <li><strong>Owners</strong> see income, expenses, profit per home and what needs a decision.</li>
          <li><strong>Managers</strong> assign turnovers, cleans and repairs, then review the work.</li>
          <li><strong>Cleaners and handymen</strong> claim a job in one tap and get access codes, a checklist and photo handoff.</li>
          <li><strong>Tenants</strong> report a problem with photos for free.</li>
        </ul>
        <h2>What is in the product</h2>
        <p>A cleaning task before every checkout. Before and after photos, damage reports and supply checks. Lock, gate and lockbox codes with a route. Repair quotes approved before work starts. Team chats that translate each message. Custom roles and a 6-letter invite code. Interface in 17 languages, including Spanish.</p>
        <h2>Pricing</h2>
        <p>The first month is free through Apple, then $4 per month. Tenants stay free.</p>
        <p><a href="https://crewturn.hukinteractive.com/">Visit the CrewTurn website</a> · <a href="https://crewturn.hukinteractive.com/support/">Support</a> · <a href="https://crewturn.hukinteractive.com/privacy/">Privacy</a></p>
    """,
    app_id="6792449886",
    category="BusinessApplication",
    extra_links=f'<a class="btn btn-primary" href="{SMARTBNB_IOS}" target="_blank" rel="noopener noreferrer">Get it on the App Store</a>',
)

PE_FAQ = f"""
        <h2>Free to try, one purchase for the full game</h2>
        <p>Print Empire is free to download on the Mac App Store. The free part is the abandoned flat and the renovated flat, with every printer, model, order and hire available there. A single in-app purchase, <b>Full Game ($2.99 in the US; local prices vary)</b>, unlocks the house with garage, the office, the storefront, the factory and the final $2,500,000 goal. It is a one-time purchase: no subscription, no ads.</p>
        <h2>Support</h2>
        <h3>I bought the full game. How do I get it on another Mac or after reinstalling?</h3>
        <p>Open the game and press <b>Restore Purchases</b> in the main menu, in Settings, or in the Full Game window. Use the same Apple Account you bought it with.</p>
        <h3>Where are my saves?</h3>
        <p>On your Mac only, inside the app's own sandbox folder. There are three save slots plus autosave. Deleting the app deletes the saves.</p>
        <h3>Controls</h3>
        <p>WASD walk · Shift run · Ctrl crouch · E or left click interact (hold to pack or clean) · Q put an item back · Tab computer · M top-down manager view · P pause · 1/2/3 time speed · F1 help · Esc menu.</p>
        <h3>Something is wrong or a refund is needed</h3>
        <p>Email <a href="mailto:{EMAIL}?subject=Print%20Empire%20support">{EMAIL}</a> with your macOS version and what happened. We answer within a few days. Refunds for App Store purchases are handled by Apple at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
        <p><a href="/projects/print-empire/privacy/">Print Empire Privacy Policy</a> · <a href="/terms/">Terms of Service</a></p>
"""

project_page(
    "print-empire",
    "Print Empire: 3D Print Tycoon",
    "/assets/projects/print-empire.png",
    [("live", "Live on the Mac App Store"), ("", "macOS", PRINT_MAC), ("", "Simulation")],
    "A first-person business sim about 3D printing. Start in an abandoned flat with $200 and one spool of plastic, finish with a factory.",
    """
        <p>Clear the trash, buy a second-hand printer, pick a model and watch it print layer by layer. Take the print off the bed, pack every box by hand and sell from the shelf or ship bulk orders before the deadline. Chase daily trends, keep your rating up, service worn nozzles, hire packers, operators, sales managers and technicians, take a bank loan when you need to move fast.</p>
        <h2>Six properties</h2>
        <p>Abandoned flat, renovated flat, house with garage, office, a street storefront with walk-in customers, and a factory. Five printers, ten models, upgrades from a filament dryer to a packing conveyor, a top-down manager view, a day and night cycle, achievements and three save slots. English and Russian.</p>
    """ + PE_FAQ,
    app_id="6845309687",
    category="GameApplication",
    extra_links=f'<a class="btn btn-primary" href="{PRINT_MAC}" target="_blank" rel="noopener noreferrer">Get it on the Mac App Store</a>',
    os_name="macOS",
)

page(
    "/projects/print-empire/privacy/",
    "Print Empire Privacy Policy — Huk Interactive",
    "Print Empire collects no personal data: no accounts, no ads, no analytics. Saves stay on your Mac; Apple processes the in-app purchase.",
    f"""
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumbs"><a href="/">Home</a> / <a href="/projects/">Projects</a> / <a href="/projects/print-empire/">Print Empire</a> / Privacy</p>
        <h1>Print Empire Privacy Policy</h1>
        <p class="lead">Last updated December 9, 2026</p>
      </div>
    </section>
    <section>
      <div class="container prose">
        <h2>Summary</h2>
        <p>Print Empire: 3D Print Tycoon does not collect personal data. It has no accounts, no ads, no analytics, no tracking and no servers of its own. The game works offline.</p>
        <h2>Data stored on your Mac</h2>
        <p>Save slots, autosave and settings (language, graphics, volume, controls) are stored only on your Mac, in the app's sandbox container. We never receive them. Delete the app to delete them.</p>
        <h2>Purchases</h2>
        <p>The Full Game in-app purchase is processed by Apple. We never see your name, Apple Account or payment details. The game only asks Apple's StoreKit whether this Apple Account owns the Full Game, so it can unlock it. Apple's privacy policy: <a href="https://www.apple.com/legal/privacy/">apple.com/legal/privacy</a>.</p>
        <h2>Steam version</h2>
        <p>If you play the Steam version, Steam (Valve) receives your achievements and the in-game location shown as your Steam status. Valve's privacy policy applies to that data. The Mac App Store version contains no Steam code.</p>
        <h2>Children</h2>
        <p>The game is not directed at children under 13 and does not collect personal information from anyone.</p>
        <h2>Changes and contact</h2>
        <p>If this policy changes, the new version will be posted here with a new date. Questions: <a href="mailto:{EMAIL}?subject=Print%20Empire%20privacy">{EMAIL}</a>. The studio-wide policy for this website is at <a href="/privacy/">hukinteractive.com/privacy</a>.</p>
      </div>
    </section>
    """,
    active="projects",
)

SP_FAQ = f"""
        <h2>Free to play, fair ads</h2>
        <p>Suds &amp; Pegs is free. Ads never appear before level 20, never after a lost or stuck board, and never more than once every three and a half minutes of play. A short video ad is always optional: watch one when you want an extra undo, a hint or a spare peg. <b>Remove Ads ($3.99 in the US; local prices vary)</b> is a one-time purchase that turns off every ad that is not your own choice. Coin packs are optional.</p>
        <h2>Support</h2>
        <h3>I bought Remove Ads. How do I get it back on a new iPhone or iPad?</h3>
        <p>Open Settings in the game and tap <b>Restore Purchases</b>. The shop has the same button. Use the Apple Account you bought it with.</p>
        <h3>Where is my progress?</h3>
        <p>On your device. If iCloud is on for your Apple Account, the game also keeps a copy in your private iCloud storage, so your levels, coins and laundromat follow you to your other iPhone or iPad. We never see that copy.</p>
        <h3>I am stuck on a level</h3>
        <p>Every level is checked by a solver before it ships, so every board can be cleared. Use Undo (three free per level), a hint, or an extra peg for the clothesline. Restarting a level is always free.</p>
        <h3>How do I change ad consent?</h3>
        <p>If you are in a region where consent is required, open Settings in the game and tap <b>Privacy Choices</b>. Tracking permission on iOS is in the iPhone Settings app, under Privacy &amp; Security → Tracking.</p>
        <h3>How do I start over?</h3>
        <p>Settings → <b>Reset progress</b>. This clears levels, coins and decor on this device and in iCloud. Purchases are kept and can be restored.</p>
        <h3>Something is wrong or a refund is needed</h3>
        <p>Email <a href="mailto:{EMAIL}?subject=Suds%20%26%20Pegs%20support">{EMAIL}</a> with your device, iOS version and what happened. We answer within a few days. Refunds for App Store purchases are handled by Apple at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
        <p><a href="/projects/suds-and-pegs/privacy/">Suds &amp; Pegs Privacy Policy</a> · <a href="/terms/">Terms of Service</a></p>
"""

project_page(
    "suds-and-pegs",
    "Suds & Pegs: Cozy Laundry Sort",
    "/assets/projects/suds-and-pegs.png",
    [("review", "Coming to the App Store"), ("", "iOS"), ("", "Puzzle")],
    "A cozy laundry-sorting puzzle for iPhone and iPad. Tap the top item in a basket, send it to the washer of its color, and use the clothesline when you need a spare spot.",
    """
        <p>Suds &amp; Pegs is our laundry puzzle. Baskets of clothes sit at the bottom; every item is visible, but you can only take the top one. Washers wait in a queue above, each one a single color with room for three. Tap an item and it flies into a washer of its color. If none is free, it goes on the clothesline, which has five pegs. A full washer spins away, the next one rolls in, and matching clothes jump off the line into it. Run out of pegs with no move left and the board is stuck: undo and think again. No timers, no lives.</p>
        <h2>What is in the basket</h2>
        <ul>
          <li>300 levels. New ideas arrive slowly: pairs of socks that need two spots, zipped mesh bags, stains that rest on the line first, delicates that go to a hand-wash basin, and baskets with lids that open later.</li>
          <li>Every tenth level is a harder board. Every level was solved by a computer solver before it shipped.</li>
          <li>A daily puzzle with an optional timer and a streak.</li>
          <li>Three laundromats to furnish with coins you earn: 8 spots each, 3 styles per spot.</li>
          <li>Colorblind mode: every color also has its own pattern.</li>
          <li>English, Ukrainian, Russian, Spanish, German, French and Brazilian Portuguese.</li>
        </ul>
    """ + SP_FAQ,
    category="GameApplication",
)

page(
    "/projects/suds-and-pegs/privacy/",
    "Suds & Pegs Privacy Policy — Huk Interactive",
    "Suds & Pegs has no accounts and no analytics. Ads come from Google AdMob with your consent where required; progress stays on your device and in your iCloud.",
    f"""
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumbs"><a href="/">Home</a> / <a href="/projects/">Projects</a> / <a href="/projects/suds-and-pegs/">Suds &amp; Pegs</a> / Privacy</p>
        <h1>Suds &amp; Pegs Privacy Policy</h1>
        <p class="lead">Last updated December 14, 2026</p>
      </div>
    </section>
    <section>
      <div class="container prose">
        <h2>Summary</h2>
        <p>Suds &amp; Pegs: Cozy Laundry Sort is a puzzle game for iPhone and iPad by Huk Interactive. It has no accounts, no sign-in, no analytics and no servers of its own. We do not collect your name, email, contacts, location or photos. The only third party that receives data from the game is Google, which shows ads through Google AdMob.</p>
        <h2>Data stored on your device and in your iCloud</h2>
        <p>Your levels, coins, hints, laundromat decor, daily streak and settings are stored on your device. If iCloud is on for your Apple Account, the game also keeps a copy in Apple's iCloud key-value storage, so your progress can move between your own devices. That copy lives in your iCloud account; we cannot read it. Settings → Reset progress in the game erases it, and deleting the app removes the local copy.</p>
        <h2>Ads (Google AdMob)</h2>
        <p>The free version shows ads from Google AdMob: a full-screen ad after some wins (never before level 20, never after a loss, at most once every three and a half minutes of play) and optional video ads that you choose to watch for a reward. Remove Ads turns off the full-screen ads.</p>
        <p>To show and measure ads, the Google Mobile Ads SDK collects information such as your device's IP address, device model and OS version, app interactions with ads, and diagnostic and crash data from the ad SDK. Only if you allow tracking does it use your device's advertising identifier (IDFA).</p>
        <ul>
          <li><strong>Consent.</strong> In the EEA, the UK, Switzerland and US states with privacy laws that require it, the game shows Google's consent form (User Messaging Platform) before personalised ads. You can change your choice at any time: Settings → Privacy Choices in the game.</li>
          <li><strong>Tracking.</strong> On iOS the game asks your permission through App Tracking Transparency. If you decline, no advertising identifier is shared and ads are not personalised with it. You can change this in the iPhone Settings app → Privacy &amp; Security → Tracking.</li>
        </ul>
        <p>Google's use of this data is described in <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener noreferrer">How Google uses information from sites or apps that use its services</a> and in the <a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Google Privacy Policy</a>.</p>
        <h2>Purchases</h2>
        <p>Remove Ads and coin packs are processed by Apple. We never see your name, Apple Account or payment details. The game only asks Apple's StoreKit which purchases this Apple Account owns. Apple's privacy policy: <a href="https://www.apple.com/legal/privacy/">apple.com/legal/privacy</a>.</p>
        <h2>Children</h2>
        <p>The game is not directed at children under 13, and we do not knowingly collect personal information from children. Ad requests are not marked as child-directed. If you believe a child's data was collected through ads in the game, contact us and we will help you make a request to Google.</p>
        <h2>Your rights</h2>
        <p>We hold no personal data about you, so there is nothing for us to export or delete. For data processed by Google for ads, use the in-game Privacy Choices, your device's tracking settings and <a href="https://myadcenter.google.com/" target="_blank" rel="noopener noreferrer">My Ad Center</a>.</p>
        <h2>Changes and contact</h2>
        <p>If this policy changes, the new version will be posted here with a new date. Questions: <a href="mailto:{EMAIL}?subject=Suds%20%26%20Pegs%20privacy">{EMAIL}</a>. The studio-wide policy for this website is at <a href="/privacy/">hukinteractive.com/privacy</a>.</p>
      </div>
    </section>
    """,
    active="projects",
)

MO_FAQ = f"""
        <h2>Free to play, fair ads</h2>
        <p>Moonlit Owls is free. A full-screen ad can appear only after you solve a puzzle and tap Next: never before level 16, never in the middle of a puzzle, never after a mistake, and at most once every three and a half minutes. Video ads are always your choice: watch one for two extra hints. You get three free hints every day. <b>Remove Ads ($4.99 in the US; local prices vary)</b> is a one-time purchase that turns off the full-screen ads and gives unlimited hints.</p>
        <h2 id="support">Support</h2>
        <h3>I bought Remove Ads. How do I get it back on a new iPhone or iPad?</h3>
        <p>Open Settings in the game and tap <b>Restore Purchases</b>. The shop has the same button. Use the Apple Account you bought it with.</p>
        <h3>Where is my progress?</h3>
        <p>On your device. If iCloud is on for your Apple Account, the game also keeps a copy in your private iCloud storage, so solved puzzles, your owl album and settings follow you to your other iPhone or iPad. We never see that copy.</p>
        <h3>I am stuck on a puzzle</h3>
        <p>Every puzzle has exactly one solution, and a solver checked that it can be reached by logic alone, without guessing. Tap Hint: it first points out any owl or cross that cannot be right, then shows the next logical step and explains why it works. Undo is free and unlimited.</p>
        <h3>The colors are hard to tell apart</h3>
        <p>Turn on <b>Patterns</b> in Settings. Every grove then also gets its own pattern, so the board can be read without color.</p>
        <h3>How do I change ad consent?</h3>
        <p>If you are in a region where consent is required, open Settings in the game and tap <b>Privacy Choices</b>. Tracking permission on iOS is in the iPhone Settings app, under Privacy &amp; Security → Tracking.</p>
        <h3>Something is wrong or a refund is needed</h3>
        <p>Email <a href="mailto:{EMAIL}?subject=Moonlit%20Owls%20support">{EMAIL}</a> with your device, iOS version and what happened. We answer within a few days. Refunds for App Store purchases are handled by Apple at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
        <p><a href="/projects/moonlit-owls/privacy/">Moonlit Owls Privacy Policy</a> · <a href="/terms/">Terms of Service</a></p>
"""

project_page(
    "moonlit-owls",
    "Moonlit Owls: Calm Logic Puzzle",
    "/assets/projects/moonlit-owls.png",
    [("live", "Live on the App Store"), ("", "iOS", OWLS_IOS), ("", "Puzzle")],
    "A calm logic puzzle for iPhone and iPad. Seat one owl in every row, every column and every grove, and keep the owls from touching.",
    """
        <p>Moonlit Owls is our logic puzzle. The board is a grove split into colored areas. Place one owl in every row, every column and every area, and no two owls may touch, not even at a corner. Mark the squares you have ruled out with a cross, or drag across them. There is no timer and no lives: think as long as you like.</p>
        <h2>What is in the grove</h2>
        <ul>
          <li>300 puzzles in three chapters. The Grove teaches the classic rules. Lantern Path adds lanterns that count the owls around them. Twin Branches asks for two owls in every row, column and area on larger boards.</li>
          <li>Every puzzle has exactly one solution, and a solver checked that it can be reached by logic alone. Difficulty is set by the reasoning a puzzle needs, not by board size.</li>
          <li>Hints that explain why a move is right, not just where it goes.</li>
          <li>An optional daily puzzle; you can catch up on any of the last 30 days.</li>
          <li>An album of 30 owls to collect as you solve.</li>
          <li>Patterns for colorblind players, Night and Dawn themes, sound and haptics you can turn off.</li>
          <li>English, Ukrainian, Russian, Spanish, German, French and Brazilian Portuguese.</li>
        </ul>
    """ + MO_FAQ,
    app_id="6847658247",
    category="GameApplication",
    extra_links=f'<a class="btn btn-primary" href="{OWLS_IOS}" target="_blank" rel="noopener noreferrer">Get it on the App Store</a>',
)

page(
    "/projects/moonlit-owls/privacy/",
    "Moonlit Owls Privacy Policy — Huk Interactive",
    "Moonlit Owls has no accounts and no analytics. Ads come from Google AdMob with your consent where required; progress stays on your device and in your iCloud.",
    f"""
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumbs"><a href="/">Home</a> / <a href="/projects/">Projects</a> / <a href="/projects/moonlit-owls/">Moonlit Owls</a> / Privacy</p>
        <h1>Moonlit Owls Privacy Policy</h1>
        <p class="lead">Last updated December 15, 2026</p>
      </div>
    </section>
    <section>
      <div class="container prose">
        <h2>Summary</h2>
        <p>Moonlit Owls: Calm Logic Puzzle is a puzzle game for iPhone and iPad by Huk Interactive. It has no accounts, no sign-in, no analytics and no servers of its own. We do not collect your name, email, contacts, location or photos. The only third party that receives data from the game is Google, which shows ads through Google AdMob.</p>
        <h2>Data stored on your device and in your iCloud</h2>
        <p>Solved puzzles, your place in each chapter, daily puzzles, hints left, your owl album and settings are stored on your device. If iCloud is on for your Apple Account, the game also keeps a copy in Apple's iCloud key-value storage, so your progress can move between your own devices. That copy lives in your iCloud account; we cannot read it. Deleting the app removes the local copy.</p>
        <h2>Ads (Google AdMob)</h2>
        <p>The free version shows ads from Google AdMob: a full-screen ad after some solved puzzles (never before level 16, never during a puzzle, at most once every three and a half minutes) and optional video ads that you choose to watch for extra hints. Remove Ads turns off the full-screen ads.</p>
        <p>To show and measure ads, the Google Mobile Ads SDK collects information such as your device's IP address, device model and OS version, app interactions with ads, and diagnostic and crash data from the ad SDK. Only if you allow tracking does it use your device's advertising identifier (IDFA).</p>
        <ul>
          <li><strong>Consent.</strong> In the EEA, the UK, Switzerland and US states with privacy laws that require it, the game shows Google's consent form (User Messaging Platform) before personalised ads. You can change your choice at any time: Settings → Privacy Choices in the game.</li>
          <li><strong>Tracking.</strong> On iOS the game asks your permission through App Tracking Transparency. If you decline, no advertising identifier is shared and ads are not personalised with it. You can change this in the iPhone Settings app → Privacy &amp; Security → Tracking.</li>
        </ul>
        <p>Google's use of this data is described in <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener noreferrer">How Google uses information from sites or apps that use its services</a> and in the <a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Google Privacy Policy</a>.</p>
        <h2>Purchases</h2>
        <p>Remove Ads is processed by Apple. We never see your name, Apple Account or payment details. The game only asks Apple's StoreKit which purchases this Apple Account owns. Apple's privacy policy: <a href="https://www.apple.com/legal/privacy/">apple.com/legal/privacy</a>.</p>
        <h2>Children</h2>
        <p>The game is not directed at children under 13, and we do not knowingly collect personal information from children. Ad requests are not marked as child-directed. If you believe a child's data was collected through ads in the game, contact us and we will help you make a request to Google.</p>
        <h2>Your rights</h2>
        <p>We hold no personal data about you, so there is nothing for us to export or delete. For data processed by Google for ads, use the in-game Privacy Choices, your device's tracking settings and <a href="https://myadcenter.google.com/" target="_blank" rel="noopener noreferrer">My Ad Center</a>.</p>
        <h2>Changes and contact</h2>
        <p>If this policy changes, the new version will be posted here with a new date. Questions: <a href="mailto:{EMAIL}?subject=Moonlit%20Owls%20privacy">{EMAIL}</a>. The studio-wide policy for this website is at <a href="/privacy/">hukinteractive.com/privacy</a>.</p>
      </div>
    </section>
    """,
    active="projects",
)

project_page(
    "tire-empire",
    "Tire Empire Idle Factory",
    "/assets/projects/tire-empire.png",
    [("live", "Live on the App Store"), ("", "iOS", TIRE_IOS)],
    "An idle tire factory. Build the plant, keep the line moving, and grow the empire.",
    """
        <p>Tire Empire Idle Factory is our factory tycoon: you run a tire plant, buy machines, stack rubber, and try not to stall the line. The loop is idle on purpose — leave, come back, the plant should have moved.</p>
        <p>The game is live on the App Store for iPhone and iPad under the name Otto’s Tire Empire.</p>
    """,
    app_id="6809634550",
    extra_links=f'<a class="btn btn-primary" href="{TIRE_IOS}" target="_blank" rel="noopener noreferrer">Get it on the App Store</a>',
)

project_page(
    "sudoku-ink",
    "Sudoku Ink",
    "/assets/projects/sudoku-ink.svg",
    [("", "iOS"), ("", "Puzzle")],
    "Classic 9×9 sudoku with ink-dark grids. Pencil marks, one tap, no clutter.",
    """
        <p>Sudoku Ink is a straight puzzle. A dark board, bright ink, and a grid you can read on a phone in one glance. Notes stay thin. Mistakes are yours to keep or undo.</p>
        <h2>Why another sudoku</h2>
        <p>We wanted one that feels like paper without the smudge. No cartoon coach. No daily nag. Just a board, a timer if you want it, and the next puzzle.</p>
        <p>This project is not part of our current catalog. Questions: <a href="/contact/">Contact</a>.</p>
    """,
    hidden=True,
)

# --- Shared helpers for app pages added on 2026-12-25 (Synapse, AutoRivio, Nail Paradise Master, TAZ Repair) ---
def store_button(url, label):
    return f'<a class="btn btn-primary" href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>'


def shots_html(shots):
    return '<div class="shots">' + "".join(
        f'\n          <figure><img src="{src}" alt="{_esc(alt)}" width="440" height="956" loading="lazy" decoding="async" /></figure>'
        for src, alt in shots
    ) + "\n        </div>"


def faq_html(items):
    return "".join(f"\n        <h3>{_esc(q)}</h3>\n        <p>{_esc(a)}</p>" for q, a in items)


def app_ld(slug, name, desc, store_url, category, os_text, img, shots=(), faq=(), app_type="SoftwareApplication", extra=None):
    """JSON-LD for one app page: the app, its FAQ (if any) and breadcrumbs. page() wraps it in one array."""
    url = f"{SITE}/projects/{slug}/"
    app = {
        "@context": "https://schema.org",
        "@type": app_type,
        "@id": f"{url}#app",
        "name": name,
        "description": desc,
        "url": url,
        "sameAs": [store_url],
        "installUrl": store_url,
        "applicationCategory": category,
        "operatingSystem": os_text,
        "image": f"{SITE}{img}",
        "screenshot": [f"{SITE}{src}" for src, _ in shots],
        "author": {"@id": f"{SITE}/#organization"},
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "url": store_url, "availability": "https://schema.org/InStock"},
    }
    app.update(extra or {})
    items = [app]
    if faq:
        items.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "@id": f"{url}#faq",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq
            ],
        })
    items.append({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Projects", "item": f"{SITE}/projects/"},
            {"@type": "ListItem", "position": 3, "name": name, "item": url},
        ],
    })
    return _json.dumps(items, ensure_ascii=False)[1:-1]


# --- Synapse: Build Your Own AI (facts checked against the 1.1 code and the App Store listing) ---
# /synapse/ stays the support page: it is the Support and Marketing URL in the App Store listing.
SYNAPSE_LANGS = ("English, Chinese (Simplified and Traditional), French, German, Italian, Japanese, Korean, "
                 "Portuguese (Brazil), Russian, Spanish, Turkish and Ukrainian")
SYNAPSE_LEAD = ("Synapse is an idle tapper for iPhone and iPad about growing an artificial intelligence. "
                "Tap a living neural network, earn tokens, and train your model through ten eras, "
                "from a single perceptron to a superintelligence.")
SYNAPSE_SHOTS = [
    ("/assets/projects/synapse/screen-1.webp", "The neural network fires signals between glowing layers while a training run to Multimodal Model is 65% done."),
    ("/assets/projects/synapse/screen-2.webp", "Compute tab: Old Laptop, Gaming GPU, GPU Rack and Data Center, each with its income and price in tokens."),
    ("/assets/projects/synapse/screen-3.webp", "Daily bonus: day 4 of a seven-day streak, ready to claim."),
    ("/assets/projects/synapse/screen-4.webp", "Synapse Store with Lab Pass, Founder's License, Starter Lab and three packs of chips."),
]
SYNAPSE_FAQ = [
    ("What is Synapse?",
     "Synapse: Build Your Own AI is an idle tapper game for iPhone and iPad. You tap a glowing neural network, earn tokens, spend them on data, compute and research, and train your model into the next era. It is made by Huk Interactive, a small independent studio from Ukraine."),
    ("Is Synapse a real AI app?",
     "No, it is a game. The lines your AI says in the terminal are written in advance. The game does not run a language model and does not send anything you do to an AI service."),
    ("What are the ten eras?",
     "Perceptron, Markov Chain, Recurrent Net, LSTM, Transformer, Large Language Model, Multimodal, Autonomous Agent, AGI and Superintelligence. Each era grows the network, multiplies your income and unlocks new upgrades."),
    ("Do I earn while the game is closed?",
     "Yes. Your compute keeps earning at half the usual rate for up to 2 hours. Founder's License extends that to 8 hours. Lab Pass gives the full rate for up to 8 hours."),
    ("What happens when I open-source my model?",
     "You can release the model once you reach the Large Language Model era. The run starts again from Perceptron without your tokens and upgrades. You keep your chips, themes and Citations, and every Citation adds 10% to your income for good."),
    ("Does Synapse work offline?",
     "Yes. The game itself works without an internet connection. Ads, video rewards and purchases need one."),
    ("Does Synapse have ads?",
     "Yes, from Google AdMob. Most are videos you choose to watch for a reward, such as double income for 15 minutes or a free bonus every 10 minutes. A full-screen ad can also appear after a new era or after you release your model: never in your first ten minutes of play, and at least four minutes apart. There is no banner. Lab Pass and Founder's License turn all ads off and give the rewards at once."),
    ("What can I buy in Synapse?",
     "Everything is optional. Lab Pass is a weekly or monthly subscription: an auto-tapper, full offline earnings for up to 8 hours, 30 chips every day and rewards without ads. One-time purchases are Founder's License (double income and no ads), Starter Lab (300 chips, the Solar Flare theme and two hours of income at once) and packs of chips. The App Store shows the price in your currency before you pay."),
    ("Where is my progress saved?",
     "Only on your iPhone or iPad. The game has no account and no cloud save, so progress does not move between devices, and deleting the app deletes it."),
    ("Is Synapse suitable for kids?",
     "Synapse is rated 4+ on the App Store, but it is not made for children under 13. It shows ads and offers in-app purchases, so younger children should play with a parent nearby."),
    ("Which devices and languages does Synapse support?",
     f"iPhone and iPad with iOS or iPadOS 17 or later. Languages: {SYNAPSE_LANGS}."),
]

project_page(
    "synapse",
    "Synapse: Build Your Own AI",
    "/assets/projects/synapse.png",
    [("live", "Live on the App Store"), ("", "iPhone & iPad", SYNAPSE_IOS), ("", "Idle tapper")],
    SYNAPSE_LEAD,
    f"""
        <h2>At a glance</h2>
        <ul>
          <li><b>What it is:</b> an idle tapper game about building an AI. It is a game, not an AI tool.</li>
          <li><b>Devices:</b> iPhone and iPad, iOS and iPadOS 17 or later.</li>
          <li><b>Price:</b> free download with ads, optional in-app purchases and an optional subscription.</li>
          <li><b>Age rating:</b> 4+ on the App Store.</li>
          <li><b>Languages:</b> {SYNAPSE_LANGS}.</li>
          <li><b>Offline:</b> works without an internet connection.</li>
          <li><b>Account:</b> none. Progress stays on your device.</li>
          <li><b>Developer:</b> Huk Interactive (App Store seller name: Vitalii Huk).</li>
        </ul>
        <h2>How it plays</h2>
        <p>There is no big button. You tap the network itself: every tap fires a neuron, the signal races through the layers, and chain reactions pay out in tokens.</p>
        <ul>
          <li><b>Spend tokens.</b> Buy data, compute and research. An old laptop comes first; data centers, orbital clusters and Dyson swarms come later.</li>
          <li><b>Run training.</b> Launch a training run, watch the loss curve fall, and tap to speed it up. When it ends, your model enters the next era.</li>
          <li><b>Tap smart.</b> Fast taps build Focus, a combo multiplier. Golden Insights multiply income by seven for a short time. Hallucinations need fixing before they slip through.</li>
          <li><b>Listen to it.</b> A terminal shows what your AI thinks, and it makes more sense as you train it.</li>
          <li><b>Open-source it.</b> Release your model for permanent Citations and start a stronger run.</li>
          <li><b>Come back.</b> Compute earns while the game is closed, and a daily bonus grows over a seven-day streak.</li>
        </ul>
        <h2>Screenshots</h2>
        {shots_html(SYNAPSE_SHOTS)}
        <p>{store_button(SYNAPSE_IOS, "Download Synapse on the App Store")}</p>
        <h2 id="support">Support</h2>
        <p>Purchases, refunds, ad choices and contact are on the <a href="/synapse/">Synapse support page</a>.</p>
        <h2 id="faq">Frequently asked questions</h2>{faq_html(SYNAPSE_FAQ)}
        <p><a href="/synapse/privacy/">Synapse Privacy Policy</a> · <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Apple Standard EULA</a></p>
        <p class="breadcrumbs">Page updated <time datetime="2026-12-25">December 25, 2026</time>.</p>
    """,
    extra_links=store_button(SYNAPSE_IOS, "Get it on the App Store"),
    title="Synapse: Build Your Own AI — Idle Neural Network Game",
    description="Synapse is an idle tapper for iPhone and iPad: tap a living neural network and train it through ten eras, from Perceptron to Superintelligence. FAQ.",
    ld=app_ld(
        "synapse", "Synapse: Build Your Own AI", SYNAPSE_LEAD, SYNAPSE_IOS, "GameApplication",
        "iOS 17.0 or later, iPadOS 17.0 or later", "/assets/projects/synapse.png", SYNAPSE_SHOTS, SYNAPSE_FAQ,
        app_type=["SoftwareApplication", "VideoGame"],
        extra={
            "alternateName": "Synapse",
            "applicationSubCategory": "Idle tapper game",
            "genre": ["Simulation", "Casual"],
            "gamePlatform": ["iPhone", "iPad"],
            "playMode": "SinglePlayer",
            "contentRating": "4+",
            "inLanguage": ["en", "zh-Hans", "zh-Hant", "fr", "de", "it", "ja", "ko", "pt-BR", "ru", "es", "tr", "uk"],
            "softwareHelp": {"@type": "WebPage", "url": f"{SITE}/synapse/"},
            "publisher": {"@id": f"{SITE}/#organization"},
        },
    ),
)

# --- AutoRivio (short catalog entry: the product site, policies and support live on autorivio.com) ---
AUTORIVIO_SITE = "https://autorivio.com/"
AUTORIVIO_LEAD = ("AutoRivio is an iPhone, iPad and Mac app that helps mechanics, repair shops and car owners "
                  "work out what is wrong with a car, fix it, and run the shop around the work.")
AUTORIVIO_SHOTS = [
    ("/assets/projects/autorivio/screen-1.webp", "Likely causes of squealing brakes, ranked by likelihood with difficulty and time for each."),
    ("/assets/projects/autorivio/screen-2.webp", "A yes/no diagnostic flowchart for an overheating engine."),
    ("/assets/projects/autorivio/screen-3.webp", "Company tab with the cars in the shop and the status of each repair order."),
    ("/assets/projects/autorivio/screen-4.webp", "A repair order with its status, technician and customer updates."),
]

project_page(
    "autorivio",
    "AutoRivio",
    "/assets/projects/autorivio.png",
    [("live", "Live on the App Store"), ("", "iPhone, iPad & Mac", AUTORIVIO_IOS), ("", "Auto repair")],
    AUTORIVIO_LEAD,
    f"""
        <p>AutoRivio has its own website. Features, plans, help and policies are on <a href="{AUTORIVIO_SITE}">autorivio.com</a>; this page is the short version.</p>
        <h2>What it does</h2>
        <ul>
          <li><b>Finds a likely cause.</b> Describe the problem or enter a trouble code, then follow a yes/no flowchart that starts with the easy checks.</li>
          <li><b>Shows the repair.</b> Step-by-step guides with safety notes, tools and parts. It is general guidance, not factory repair data.</li>
          <li><b>Keeps a garage.</b> Cars with VIN details, recalls, mileage and maintenance, synced through your own iCloud.</li>
          <li><b>Runs the shop.</b> Repair orders from estimate to payment, team roles, parts inventory and reports, in sync on iPhone, iPad and Mac.</li>
        </ul>
        <p>The download is free, and so are search and likely causes. Guides, flowcharts and shop tools come with an optional subscription. There are no ads and no tracking.</p>
        <h2>Screenshots</h2>
        {shots_html(AUTORIVIO_SHOTS)}
        <p>{store_button(AUTORIVIO_IOS, "Download AutoRivio on the App Store")} <a class="btn btn-ghost" href="{AUTORIVIO_SITE}">Visit autorivio.com</a></p>
        <p><a href="https://autorivio.com/support">Support</a> · <a href="https://autorivio.com/privacy">Privacy Policy</a> · <a href="https://autorivio.com/terms">Terms of Use</a></p>
    """,
    extra_links=f'{store_button(AUTORIVIO_IOS, "Get it on the App Store")} <a class="btn btn-ghost" href="{AUTORIVIO_SITE}">autorivio.com</a>',
    title="AutoRivio by Huk Interactive",
    description="AutoRivio is the Huk Interactive app for mechanics, repair shops and car owners on iPhone, iPad and Mac. Product site, help and policies: autorivio.com.",
    # The app entity belongs to autorivio.com, so the @id and url point there and search engines see one product.
    ld=app_ld(
        "autorivio", "AutoRivio", AUTORIVIO_LEAD, AUTORIVIO_IOS, "BusinessApplication",
        "iOS 18.0 or later, iPadOS 18.0 or later, macOS", "/assets/projects/autorivio.png", AUTORIVIO_SHOTS,
        extra={"@id": "https://autorivio.com/#app", "url": AUTORIVIO_SITE},
    ),
)

# --- Nail Paradise Master (work app of one studio; policies and support live on nailparadisestudio.com) ---
NAIL_SITE = "https://nailparadisestudio.com/"
NAIL_LEAD = ("Nail Paradise Master is the work app for the master of Nail Paradise Studio, a nail studio in Phoenix, Arizona. "
             "It keeps the studio’s bookings, clients and gift cards on one iPhone.")
NAIL_SHOTS = [
    ("/assets/projects/nail-paradise-master/screen-1.webp", "Today tab: new website bookings waiting for confirmation and the appointments of the day."),
    ("/assets/projects/nail-paradise-master/screen-2.webp", "A booking with date, service and price, and buttons to confirm, mark as a no-show, decline or cancel."),
    ("/assets/projects/nail-paradise-master/screen-3.webp", "Calendar with waiting, confirmed and full days in December 2026."),
    ("/assets/projects/nail-paradise-master/screen-4.webp", "Gift cards: scan a QR code, answer requests and see issued cards."),
]

project_page(
    "nail-paradise-master",
    "Nail Paradise Master",
    "/assets/projects/nail-paradise-master.png",
    [("live", "Live on the App Store"), ("", "iOS", NAIL_IOS), ("", "Studio bookings")],
    NAIL_LEAD,
    f"""
        <p>The app is for the studio’s master only: sign-in is with the studio’s PIN, and there is no public sign-up. Clients do not need it. They book on the studio’s website, <a href="{NAIL_SITE}">nailparadisestudio.com</a>.</p>
        <h2>What it does</h2>
        <ul>
          <li><b>Today.</b> The day’s appointments and the next seven days at a glance.</li>
          <li><b>Website bookings.</b> Confirm a new booking with one tap, and the client gets an email. Move it, cancel it, or mark it as done or a no-show.</li>
          <li><b>Calendar.</b> Block a lunch break or a whole day, and the website stops offering that time.</li>
          <li><b>Clients.</b> Contacts, visit history and private notes.</li>
          <li><b>Messages.</b> A ready confirmation text opens in Messages, and an inbox collects what people send through the website.</li>
          <li><b>Gift cards.</b> Issue a card once it is paid and redeem it by scanning its QR code.</li>
        </ul>
        <p>Free, for iPhone with iOS 17 or later, in English, Ukrainian and Russian.</p>
        <h2>Screenshots</h2>
        <p>The names and contacts in the screenshots are sample data.</p>
        {shots_html(NAIL_SHOTS)}
        <p>{store_button(NAIL_IOS, "View Nail Paradise Master on the App Store")} <a class="btn btn-ghost" href="{NAIL_SITE}">Book at the studio</a></p>
        <p><a href="{NAIL_SITE}">Support and studio contacts</a> · <a href="https://nailparadisestudio.com/privacy/">Privacy Policy</a> · <a href="https://nailparadisestudio.com/terms/">Terms</a></p>
    """,
    extra_links=store_button(NAIL_IOS, "Get it on the App Store"),
    title="Nail Paradise Master — Booking App for a Nail Studio",
    description="Nail Paradise Master is the iPhone work app of Nail Paradise Studio in Phoenix, Arizona: confirm website bookings, plan the day, keep clients and gift cards.",
    ld=app_ld(
        "nail-paradise-master", "Nail Paradise Master", NAIL_LEAD, NAIL_IOS, "BusinessApplication",
        "iOS 17.0 or later", "/assets/projects/nail-paradise-master.png", NAIL_SHOTS,
        extra={"inLanguage": ["en", "uk", "ru"]},
    ),
)

# --- TAZ Repair (called Tucson Appliance Repair before; the address stays because the App Store and other sites may link to it) ---
TAZ_LEAD = ("TAZ Repair is an iPhone and iPad app for requesting appliance repair in Tucson, Arizona. "
            "Send photos and your address, get a quote, and follow the job until the machine works again.")
TAZ_SHOTS = [
    ("/assets/projects/taz-repair/screen-1.webp", "New request: pick the appliance, describe the problem, add photos and an address."),
    ("/assets/projects/taz-repair/screen-2.webp", "List of repairs: a dishwasher quote to review, an invoice for a refrigerator and a washer request in progress."),
    ("/assets/projects/taz-repair/screen-3.webp", "A repair quote with what is included, and buttons to accept or decline."),
]

project_page(
    "tucson-appliance",
    "TAZ Repair",
    "/assets/projects/taz-repair.png",
    [("live", "Live on the App Store"), ("", "iPhone & iPad", TAZ_IOS), ("", "Appliance repair")],
    TAZ_LEAD,
    f"""
        <h2>How it works</h2>
        <ul>
          <li><b>Request.</b> Pick a washer, dryer, refrigerator, freezer, dishwasher, oven, range or cooktop, describe the problem and add photos.</li>
          <li><b>Quote.</b> A technician reviews the request and sends a quote. You accept or decline it in the app before any work starts.</li>
          <li><b>Follow the job.</b> Chat about the repair and see before-and-after photos.</li>
          <li><b>Pay after the repair.</b> You pay the shop directly, by Zelle, cash or another method it lists, and mark the invoice paid.</li>
        </ul>
        <h2>Where it works</h2>
        <p>Tucson and nearby Pima County, including Oro Valley, Marana, Sahuarita, Vail and Green Valley. The app accepts requests only from the ZIP codes the shop serves.</p>
        <p>Free, for iOS and iPadOS 17 or later, in English, Spanish and 10 more languages. Not a licensed contractor.</p>
        <h2>Screenshots</h2>
        <p>The names, addresses and prices in the screenshots are examples.</p>
        {shots_html(TAZ_SHOTS)}
        <p>{store_button(TAZ_IOS, "Download TAZ Repair on the App Store")}</p>
        <p><a href="https://tucson-appliance-huk.web.app/support">Support</a> · <a href="https://tucson-appliance-huk.web.app/privacy">Privacy Policy</a> · <a href="https://tucson-appliance-huk.web.app/terms">Terms</a></p>
    """,
    extra_links=store_button(TAZ_IOS, "Get it on the App Store"),
    title="TAZ Repair — Appliance Repair App for Tucson, AZ",
    description="TAZ Repair is an iPhone and iPad app for washer, dryer, refrigerator, dishwasher and oven repair in Tucson, AZ. Send photos, get a quote, follow the job.",
    ld=app_ld(
        "tucson-appliance", "TAZ Repair", TAZ_LEAD, TAZ_IOS, "LifestyleApplication",
        "iOS 17.0 or later, iPadOS 17.0 or later", "/assets/projects/taz-repair.png", TAZ_SHOTS,
    ),
)

project_page(
    "ownerlot",
    "OwnerLot",
    "/assets/projects/ownerlot.svg",
    [("live", "Live on the App Store"), ("", "iOS", OWNERLOT_IOS), ("", "App")],
    "A marketplace for private car owners. List a vehicle, talk to buyers, keep the deal on the lot.",
    """
        <p>OwnerLot is for people selling their own car. Photos, VIN, and the listing live on the OwnerLot account. Buyers message in the app. Saved cars sit in one list.</p>
        <h2>On the lot</h2>
        <ul>
          <li>List a car with photos and VIN</li>
          <li>Chat with a buyer without handing out a personal number first</li>
          <li>Save listings and come back</li>
        </ul>
        <p>OwnerLot is live on the App Store.</p>
    """,
    app_id="6809220709",
    extra_links=f'<a class="btn btn-primary" href="{OWNERLOT_IOS}" target="_blank" rel="noopener noreferrer">Get it on the App Store</a>',
    category="LifestyleApplication",
)

project_page(
    "outflow",
    "Outflow: Subscription Tracker",
    "/assets/projects/outflow.png",
    [("", "iOS"), ("", "App")],
    "Add rent, Netflix, and the gym once. Outflow shows the monthly floor you cannot spend twice.",
    """
        <p>Outflow is a subscription tracker. Recurring bills go in. The home screen shows what leaves this month and this year. Three items stay free. The fourth opens Outflow Pro — a one-time unlock, with restore.</p>
        <h2>The point</h2>
        <p>People forget the small ones. Outflow makes the floor visible before payday, not after the statement.</p>
        <p>This project is not part of our current catalog. Questions: <a href="/contact/">Contact</a>.</p>
    """,
    category="FinanceApplication",
    hidden=True,
)

project_page(
    "invoice-sender",
    "Invoice Sender",
    "/assets/projects/invoice-sender.svg",
    [("", "iOS"), ("", "App")],
    "Write an invoice, send it, get paid. Built for freelancers who want one screen, not a suite.",
    """
        <p>Invoice Sender is a small invoicing app. Create a document, add lines, send it. The list of invoices stays on the device. No extra tabs if you do not need them.</p>
        <p>This project is not part of our current catalog. Questions: <a href="/contact/">Contact</a>.</p>
    """,
    category="BusinessApplication",
    hidden=True,
)

# --- About ---
page(
    "/about/",
    "About Huk Interactive",
    "Huk Interactive is a three-person studio in Ukraine making mobile games and apps. Meet the team and how we work.",
    f"""
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumbs"><a href="/">Home</a> / About</p>
        <h1>A small studio that still ships.</h1>
        <p class="lead">Three people in Ukraine. {TITLES_WORD} titles in the catalog — idle factories, cozy puzzles, and tools for rentals, car repair, private car sales, appliance repair, and a nail studio.</p>
      </div>
    </section>
    <section>
      <div class="container about-inner">
        <div class="prose">
          <p>Huk Interactive is an independent digital studio. We design, build, and publish our own games and apps. We also take on focused product work when it fits the same craft: clear UX, native feel, and a build you can put in a store.</p>
          <p>Our stack is practical. Unity for 3D and arcade games. SwiftUI for iOS apps. Kotlin for Android when the product needs both phones. We use version control like adults and we do not pretend a vertical slice is a launch.</p>
          <div class="values"><span>Quality</span><span>Ship it</span><span>Player-first</span></div>
        </div>
        <div class="team">
          <div class="member"><div class="avatar lead"></div><div><strong>Vitalii Huk</strong><p>Studio lead — product and vision</p></div></div>
          <div class="member"><div class="avatar art"></div><div><strong>Denis Bebrosyan</strong><p>Creative director — art and animation</p></div></div>
          <div class="member"><div class="avatar eng"></div><div><strong>Mariia Kolianovska</strong><p>Tech director — engineering and systems</p></div></div>
        </div>
      </div>
    </section>
    """,
    active="about",
)

# --- Blog ---
page(
    "/blog/",
    "Dev blog — Huk Interactive",
    "Build notes from Huk Interactive: Unity UI, animation, and how we keep projects stable.",
    """
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumbs"><a href="/">Home</a> / Blog</p>
        <h1>Dev blog</h1>
        <p class="lead">Short notes from the current builds. No recap decks — just what we actually changed.</p>
      </div>
    </section>
    <section>
      <div class="container blog-grid">
        <a class="blog-card" href="/blog/fantasy-ui-integration/"><p class="blog-meta">Feb 9, 2026 · Dev blog</p><h3>Fantasy UI that still moves when the game freezes</h3><p>Unscaled time on UI animators, and why the pause menu has to feel alive.</p></a>
        <a class="blog-card" href="/blog/bringing-the-samurai-to-life/"><p class="blog-meta">Feb 2, 2026 · Dev blog</p><h3>Bringing the samurai to life</h3><p>Death states and a trigger-based Animator so a hit never waits a frame.</p></a>
        <a class="blog-card" href="/blog/project-stability/"><p class="blog-meta">Jan 27, 2026 · Dev blog</p><h3>Stability before spectacle</h3><p>Unity Version Control, safe experiments, and a run loop we can revert.</p></a>
      </div>
    </section>
    """,
    active="blog",
)


def blog_page(slug, title, date, body):
    page(
        f"/blog/{slug}/",
        f"{title} — Huk Interactive",
        f"{title}. Dev notes from Huk Interactive, {date}.",
        f"""
    <article class="page-hero">
      <div class="container prose">
        <p class="breadcrumbs"><a href="/">Home</a> / <a href="/blog/">Blog</a> / {title}</p>
        <p class="blog-meta">{date} · Dev blog</p>
        <h1>{title}</h1>
        {body}
      </div>
    </article>
        """,
        active="blog",
    )


blog_page(
    "fantasy-ui-integration",
    "Fantasy UI that still moves when the game freezes",
    "February 9, 2026",
    """
        <p>The look of the current runner is finally one piece. We dropped in Fantasy Menus and Warrior HUD and spent the week making them belong to the same game.</p>
        <p>The hard part was the pause menu. If you pause with <code>timeScale = 0</code>, every animator that lives in scaled time dies with the world. Buttons should still fly in. We moved those UI animators to unscaled time so the menu can breathe while the samurai is frozen mid-slide.</p>
        <p>Next is a dedicated Game Over screen. High score deserves a stage, not a leftover pause panel.</p>
    """,
)

blog_page(
    "bringing-the-samurai-to-life",
    "Bringing the samurai to life",
    "February 2, 2026",
    """
        <p>We spent this week on the Synty bow-combat set inside the runner. The clip that matters most is not the pretty run. It is the death.</p>
        <p>If the fall waits on a transition, the player already tapped retry in their head and the game feels late. We added a custom trigger on the Animator so a hit becomes the falling state on the same frame. Impact first. Restart second. That is the whole feel of an endless runner.</p>
    """,
)

blog_page(
    "project-stability",
    "Stability before spectacle",
    "January 27, 2026",
    """
        <p>Game development is not only art and code. It is being able to try a wild idea and come home.</p>
        <p>We hit a useful milestone with Unity Version Control (Plastic SCM). New movement experiments live on a changeset we can revert. The run, jump, and slide stay on a known-good line while we test animation and UI. That sounds boring. It is why the next trailer will not be a lie.</p>
    """,
)

# --- Contact ---
page(
    "/contact/",
    "Contact Huk Interactive",
    "Email Huk Interactive at gubin2423@gmail.com. We usually reply within 24–48 hours. Studio based in Ukraine.",
    f"""
    <section class="page-hero">
      <div class="container">
        <p class="breadcrumbs"><a href="/">Home</a> / Contact</p>
        <h1>Contact</h1>
        <p class="lead">Press, players, and store review teams — one inbox.</p>
      </div>
    </section>
    <section>
      <div class="container split">
        <div class="policy-card">
          <p><strong>Email</strong><br /><a href="mailto:{EMAIL}">{EMAIL}</a></p>
          <p><strong>Response time</strong><br />Usually within 24–48 hours. Data access and deletion requests: within 30 days.</p>
          <p><strong>Payments</strong><br />Include the email you used to pay and the transaction ID if you have one.</p>
          <p><strong>Business</strong><br />Huk Interactive · Digital game and app studio</p>
          <p><strong>Location</strong><br />Ukraine</p>
        </div>
        <div>
          <h2>Social</h2>
          <div class="support-links">
            <a class="support-link" href="https://www.youtube.com/@HukInteractive" target="_blank" rel="noopener noreferrer">YouTube</a>
            <a class="support-link" href="https://www.instagram.com/hukinteractive/" target="_blank" rel="noopener noreferrer">Instagram</a>
            <a class="support-link" href="https://x.com/hukinteractive" target="_blank" rel="noopener noreferrer">X</a>
            <a class="support-link" href="https://discord.gg/GKa2yTp5jG" target="_blank" rel="noopener noreferrer">Discord</a>
            <a class="support-link" href="https://www.reddit.com/user/sttatrek/" target="_blank" rel="noopener noreferrer">Reddit</a>
            <a class="support-link" href="https://www.linkedin.com/groups/18048051/" target="_blank" rel="noopener noreferrer">LinkedIn</a>
          </div>
        </div>
      </div>
    </section>
    """,
    active="contact",
)

# --- Legal ---
page(
    "/privacy/",
    "Privacy Policy — Huk Interactive",
    "Privacy policy for hukinteractive.com and Huk Interactive games and apps: what we collect, Google AdSense after consent, cookies, subprocessors, retention and your rights.",
    f"""
    <section class="page-hero">
      <div class="container prose">
        <p class="breadcrumbs"><a href="/">Home</a> / Privacy Policy</p>
        <h1>Privacy Policy</h1>
        <p class="blog-meta">Effective December 25, 2026 · Previous version: December 9, 2026</p>
        <p>Huk Interactive (“we”, “our”, “us”) is an independent studio in Ukraine. We operate hukinteractive.com and publish digital games and apps. This policy explains what we collect on the website and in our games and apps, why, who helps us, how long we keep it, and how to reach us about your data.</p>

        <h2>1. Information we collect and why</h2>
        <ul>
          <li><strong>Email you send us.</strong> If you write to us, we get your email address, your name if you include it, and whatever you put in the message. We use it only to answer you and, for purchases, to sort out the payment you ask about.</li>
          <li><strong>Nothing else from the website itself.</strong> The site has no forms and no accounts. We do not use tracking pixels.</li>
          <li><strong>Visit statistics.</strong> Cloudflare Web Analytics counts page views, referring sites, countries and page speed. It sets no cookies, does not store your IP address and does not follow you to other sites; we only see totals.</li>
          <li><strong>Hosting logs.</strong> The site is hosted on Cloudflare. Like any web host, Cloudflare processes technical request data (IP address, browser and device information, the page requested, time) to deliver the page and protect the site from abuse.</li>
          <li><strong>Fonts.</strong> Pages load the Inter and Oxanium fonts from Google Fonts. Your browser requests them from Google, so Google receives your IP address and browser information for that request.</li>
          <li><strong>Ads, only if you accept.</strong> If you press “Accept” in the cookie banner, Google AdSense loads and may use cookies and similar identifiers to show and measure ads, including personalised ads. If you press “Reject” or make no choice, AdSense is not loaded at all.</li>
          <li><strong>Payments.</strong> Purchases in our apps go through the Apple App Store or Google Play. If we ever sell anything directly, the payment is handled by Stripe. We never see or store full card numbers.</li>
        </ul>

        <h2 id="cookies">2. Cookies and your consent choice</h2>
        <p>On your first visit we show a short banner with two equal buttons: “Accept” and “Reject”. Until you choose, nothing from Google ads loads, and Google’s consent signals (Consent Mode) are set to “denied”.</p>
        <ul>
          <li><strong>Accept:</strong> Google AdSense loads. Google and its partners may set cookies (for example <code>__gads</code> and <code>__gpi</code>) and use them to show ads based on your visits to this and other sites.</li>
          <li><strong>Reject:</strong> AdSense is not loaded and no advertising cookies are set by this site.</li>
        </ul>
        <p>We store your choice in your browser’s local storage under the name <code>huk-consent-v1</code>. It is not a cookie and is not sent to us. You can change your mind at any time: click <a href="/privacy/#cookies" data-cookie-settings>Cookie settings</a> (also at the bottom of every page) and pick again. If you switch from Accept to Reject, we remove the AdSense cookies this site can reach and reload the page without ads. You can also clear site data in your browser.</p>
        <p>For Google’s own controls, see <a href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer">Google Ads Settings</a> and <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">how Google uses cookies in advertising</a>. Third-party vendors, including Google, use cookies to serve ads based on a user’s prior visits to this website or other websites.</p>

        <h2>3. Our games and apps</h2>
        <p>Most of our games have no account and keep progress on your device. Apps with an account or a team, such as CrewTurn, AutoRivio and TAZ Repair, also store data on servers, as their own policies describe. Some games, such as Till: Make Change, Nook Sort, Suds &amp; Pegs, Moonlit Owls, Cozy Stays and Synapse, show ads from Google AdMob. Where the law requires it (for example in the EEA, the UK and Switzerland) these games ask for consent through Google’s consent form, and on iOS they ask your permission before using the advertising identifier (App Tracking Transparency). Purchases are processed by Apple. Apps with their own policy page: <a href="/projects/suds-and-pegs/privacy/">Suds &amp; Pegs</a>, <a href="/projects/moonlit-owls/privacy/">Moonlit Owls</a>, <a href="/projects/cozy-stays/privacy/">Cozy Stays</a>, <a href="/synapse/privacy/">Synapse</a>, <a href="/ninebox/privacy/">NineBox</a>, <a href="/neatproof/privacy/">NeatProof</a>. Policies on other addresses: <a href="https://crewturn.hukinteractive.com/privacy/">CrewTurn</a>, <a href="https://autorivio.com/privacy">AutoRivio</a>, <a href="https://tucson-appliance-huk.web.app/privacy">TAZ Repair</a>, <a href="https://nailparadisestudio.com/privacy/">Nail Paradise Master</a>. Each App Store listing also shows the app’s privacy details.</p>

        <h2>4. Who processes data for us (subprocessors)</h2>
        <ul>
          <li><strong>Cloudflare, Inc.</strong> — website hosting, content delivery, security and cookieless visit statistics.</li>
          <li><strong>Google LLC / Google Ireland Ltd.</strong> — Google AdSense ads on this website (only after you accept), Google Fonts, Google AdMob ads in some of our apps, and Gmail for our inbox.</li>
          <li><strong>Apple Inc.</strong> — App Store distribution and in-app purchases; iCloud Mail for some app support addresses.</li>
          <li><strong>Google Play</strong> — distribution and purchases for any Android release.</li>
          <li><strong>Stripe, Inc.</strong> — payment processing, only if we sell something directly.</li>
        </ul>
        <p>Links to social networks (YouTube, Instagram, X, Discord, Reddit, LinkedIn) open those services, which have their own policies. We do not embed their trackers on this site.</p>

        <h2>5. How long we keep data</h2>
        <ul>
          <li><strong>Emails:</strong> kept while the conversation is active and deleted within 24 months after the last message, unless we must keep a payment record longer by law.</li>
          <li><strong>Hosting logs:</strong> kept by Cloudflare according to Cloudflare’s own retention periods. We do not export or store them.</li>
          <li><strong>Visit statistics:</strong> only totals, kept in Cloudflare Web Analytics for up to 6 months.</li>
          <li><strong>Your consent choice:</strong> stays in your browser until you change it or clear site data.</li>
          <li><strong>Advertising data:</strong> kept by Google under Google’s policies.</li>
        </ul>

        <h2>6. Your rights: access and deletion</h2>
        <p>You can ask what data we hold about you, ask for a copy, ask us to correct it, or ask us to delete it. Email us at the address on the <a href="/contact/">Contact page</a> (<a href="mailto:{EMAIL}">{EMAIL}</a>). We answer within 30 days. We may ask you to write from the same email address so we know the request is yours. Depending on where you live, you may also complain to your local data protection authority.</p>

        <h2>7. No AI training on your data</h2>
        <p>We do not use your personal data, your messages to us, or your app content to train artificial intelligence models, and we do not let others do so on our behalf.</p>

        <h2>8. Children</h2>
        <p>This website is not directed to children under 13, and we do not knowingly collect personal information from children under 13. If you believe a child has sent us personal information, write to us and we will delete it.</p>

        <h2>9. We do not sell your data</h2>
        <p>We do not sell personal information. Ads are shown only after consent, as described above.</p>

        <h2>10. Data protection</h2>
        <p>The site is served only over HTTPS with modern security headers. We take reasonable measures to protect information. No method of transmission or storage is perfect.</p>

        <h2>11. Changes to this policy</h2>
        <p>When we change this policy, we publish the new version on this page and update the effective date at the top. Earlier versions are available on request.</p>

        <h2>12. Contact</h2>
        <p>Huk Interactive, Ukraine. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </section>
    """,
)

page(
    "/terms/",
    "Terms of Service — Huk Interactive",
    "Terms of service for the Huk Interactive website and digital products.",
    f"""
    <section class="page-hero">
      <div class="container prose">
        <p class="breadcrumbs"><a href="/">Home</a> / Terms of Service</p>
        <h1>Terms of Service</h1>
        <p class="blog-meta">Effective December 9, 2026 · Previous version: August 16, 2026</p>
        <p>By using hukinteractive.com you agree to these terms.</p>
        <h2>1. Services</h2>
        <p>Huk Interactive is an independent studio. We provide information about our games and apps, early access builds, and digital content.</p>
        <h2>2. Digital products</h2>
        <p>Products sold here or through storefronts are digital. Nothing physical is shipped.</p>
        <h2>3. Intellectual property</h2>
        <p>Games, apps, art, text, and marks belong to Huk Interactive unless we say otherwise.</p>
        <h2>4. Early access</h2>
        <p>Early builds can be unfinished or buggy. That is the point of early access.</p>
        <h2>5. Ads</h2>
        <p>The website may show third-party ads from Google AdSense, but only if you accept them in the cookie banner. You can change that choice with “Cookie settings” at the bottom of every page. Ads in our mobile games are covered by each app’s store listing and privacy details. See the <a href="/privacy/">Privacy Policy</a>.</p>
        <h2>6. Age</h2>
        <p>This website is not directed to children under 13.</p>
        <h2>7. Liability</h2>
        <p>We are not responsible for outages or issues outside our control, including hosting and storefronts.</p>
        <h2>8. Changes</h2>
        <p>We may update these terms. The date at the top is the current version.</p>
        <p>Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </section>
    """,
)

page(
    "/refund/",
    "Refund Policy — Huk Interactive",
    "Refund policy for Huk Interactive digital goods.",
    f"""
    <section class="page-hero">
      <div class="container prose">
        <p class="breadcrumbs"><a href="/">Home</a> / Refund Policy</p>
        <h1>Refund Policy</h1>
        <p class="blog-meta">Effective August 16, 2026</p>
        <p>Huk Interactive sells digital goods. Because access is instant, sales are generally final.</p>
        <p>We may consider a refund for a duplicate charge or a technical error that blocked access you already paid for.</p>
        <p>App Store and Google Play purchases follow Apple and Google refund rules. Write to <a href="mailto:{EMAIL}">{EMAIL}</a> with your payment email and transaction ID. We review requests case by case.</p>
      </div>
    </section>
    """,
)

NB_EMAIL = "gubin2423@icloud.com"

page(
    "/ninebox/privacy/",
    "Privacy Policy — NineBox",
    "Privacy policy for the NineBox iPhone and Mac app: local records, on-device OCR, and location used only during a live trip.",
    f"""
    <section class="page-hero">
      <div class="container prose">
        <p class="breadcrumbs"><a href="/">Home</a> / <a href="/ninebox/privacy/">NineBox</a> / Privacy Policy</p>
        <h1>NineBox Privacy Policy</h1>
        <p class="blog-meta">Last updated September 8, 2026</p>
        <p>NineBox is a record-keeping app published by Huk Interactive for receipts and business mileage. This policy describes what the app accesses and where that data lives.</p>
        <h2>Data we store on your devices</h2>
        <p>Receipt photos, extracted text, expense amounts, trip miles, start and end coordinates collected during an active trip, income you type in, and settings are stored in the app’s local database on your iPhone or Mac. NineBox does not operate its own account system or cloud database. Deleting the app deletes that local box unless you exported a copy.</p>
        <h2>What we do not collect</h2>
        <ul>
          <li>We do not require an email or NineBox login.</li>
          <li>We do not run our own analytics on the contents of your receipts.</li>
          <li>We do not sell personal information.</li>
          <li>We do not connect to your bank.</li>
          <li>We do not sync records through iCloud or CloudKit.</li>
        </ul>
        <h2>On-device receipt reading</h2>
        <p>Text is recognized with Apple’s Vision framework on the device. Receipt images are not sent to a NineBox server for analysis.</p>
        <h2>Location</h2>
        <p>Location is used only while you start a live trip, to measure miles. Updates stop when you end the trip. You can add miles by hand instead.</p>
        <p>When a trip starts and when it ends, NineBox may send those two coordinates to Apple’s reverse-geocoding service so it can suggest a place name. Miles themselves are measured on the device from GPS points and are not sent to Huk Interactive.</p>
        <h2>Camera and photos</h2>
        <p>The camera or photo library is used only when you choose to capture or import a receipt. Access is optional.</p>
        <h2>Purchases</h2>
        <p>Subscriptions are processed by Apple. Apple’s privacy policy applies to payment data. NineBox only learns whether your Apple ID is entitled to NineBox Pro.</p>
        <h2>Children</h2>
        <p>NineBox is not directed at children under 13.</p>
        <h2>Contact</h2>
        <p>Questions: <a href="mailto:{NB_EMAIL}">{NB_EMAIL}</a></p>
      </div>
    </section>
    """,
)

page(
    "/ninebox/terms/",
    "Terms of Use — NineBox",
    "Terms of use for the NineBox iPhone and Mac record-keeping app, including the NineBox Pro subscription.",
    f"""
    <section class="page-hero">
      <div class="container prose">
        <p class="breadcrumbs"><a href="/">Home</a> / <a href="/ninebox/terms/">NineBox</a> / Terms of Use</p>
        <h1>NineBox Terms of Use</h1>
        <p class="blog-meta">Last updated September 8, 2026</p>
        <p>By downloading or using NineBox you agree to these terms.</p>
        <h2>What NineBox is</h2>
        <p>NineBox is a record-keeping tool published by Huk Interactive. It is not a tax preparer, CPA, law firm, or financial advisor. Figures, categories, mileage rates, and “set aside” estimates are for organization only. Confirm everything with a qualified professional before you file.</p>
        <h2>Mileage rates</h2>
        <p>Business standard mileage rates follow published IRS figures by trip date, including the 2026 mid-year change. Later IRS notices may require an app update. You are responsible for using the correct method (standard mileage vs. actual expenses) for your situation.</p>
        <h2>Subscriptions</h2>
        <p>NineBox Pro is an auto-renewing subscription sold through the Apple App Store: $9.99 per month or $59.99 per year (prices may vary by storefront). The yearly plan includes a free trial where Apple offers one. Payment is charged to your Apple ID. Manage or cancel at least 24 hours before the end of the period in Apple Account settings. The free tier limits new receipts and trips per calendar month; existing records remain visible.</p>
        <h2>Your records</h2>
        <p>You own the records you enter. They stay on this device. Keep your own backups by exporting CSV or PDF. Deleting the app deletes local data.</p>
        <h2>Acceptable use</h2>
        <p>Do not use NineBox to fabricate records or to submit false information to any tax authority.</p>
        <h2>Disclaimer of warranties</h2>
        <p>NineBox is provided “as is.” We do not warrant that OCR, GPS miles, or estimates are complete or accurate.</p>
        <h2>Limitation of liability</h2>
        <p>To the maximum extent permitted by law, NineBox and its authors are not liable for tax assessments, penalties, lost deductions, or other damages arising from use of the app.</p>
        <h2>Contact</h2>
        <p><a href="mailto:{NB_EMAIL}">{NB_EMAIL}</a></p>
        <p>Apple’s Standard Licensed Application End User License Agreement also applies: <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">https://www.apple.com/legal/internet-services/itunes/dev/stdeula/</a></p>
      </div>
    </section>
    """,
)

# 404
page(
    "/404.html",
    "Page not found — Huk Interactive",
    "That page is not on hukinteractive.com.",
    """
    <section class="page-hero">
      <div class="container">
        <h1>This page is not in the build.</h1>
        <p class="lead">The URL is wrong or the page moved.</p>
        <a class="btn btn-primary" href="/">Back home</a>
        <a class="btn btn-ghost" href="/projects/">Projects</a>
      </div>
    </section>
    """,
    canonical=f"{SITE}/404.html",
)

# sitemap
urls = [
    "/",
    "/projects/",
    "/projects/print-empire/",
    "/projects/print-empire/privacy/",
    "/projects/tire-empire/",
    "/projects/till/",
    "/projects/nook-sort/",
    "/projects/suds-and-pegs/",
    "/projects/suds-and-pegs/privacy/",
    "/projects/moonlit-owls/",
    "/projects/moonlit-owls/privacy/",
    "/projects/cozy-stays/",
    "/projects/cozy-stays/privacy/",
    "/projects/synapse/",
    "/projects/crewturn/",
    "/projects/autorivio/",
    "/projects/tucson-appliance/",
    "/projects/ownerlot/",
    "/projects/nail-paradise-master/",
    "/about/",
    "/blog/",
    "/blog/fantasy-ui-integration/",
    "/blog/bringing-the-samurai-to-life/",
    "/blog/project-stability/",
    "/contact/",
    "/privacy/",
    "/terms/",
    "/refund/",
    "/ninebox/privacy/",
    "/ninebox/terms/",
]
sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
# lastmod only where the date of the last real content change is known.
LASTMOD = {
    "/projects/till/": "2026-12-21",
    **dict.fromkeys(["/", "/projects/", "/projects/cozy-stays/", "/projects/cozy-stays/privacy/", "/projects/print-empire/",
                     "/projects/tire-empire/", "/projects/moonlit-owls/", "/projects/ownerlot/", "/about/", "/privacy/",
                     "/projects/synapse/", "/projects/autorivio/", "/projects/nail-paradise-master/", "/projects/tucson-appliance/",
                     "/synapse/", "/synapse/privacy/"], "2026-12-25"),
}
for u in urls:
    lm = f"<lastmod>{LASTMOD[u]}</lastmod>" if u in LASTMOD else ""
    sitemap.append(f"  <url><loc>{SITE}{u}</loc>{lm}<changefreq>weekly</changefreq></url>")
# Hand-written app pages (not generated here) that must stay in the sitemap.
for u, freq in [
    ("/neatproof/", "monthly"),
    ("/neatproof/privacy/", "monthly"),
    ("/neatproof/terms/", "monthly"),
    ("/synapse/", "weekly"),
    ("/synapse/privacy/", "weekly"),
]:
    lm = f"<lastmod>{LASTMOD[u]}</lastmod>" if u in LASTMOD else ""
    sitemap.append(f"  <url><loc>{SITE}{u}</loc>{lm}<changefreq>{freq}</changefreq></url>")
sitemap.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
print("wrote sitemap.xml")
