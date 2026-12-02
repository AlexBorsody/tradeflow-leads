"""Render the specialist agency sites for Pages or export a standalone subdomain."""
import argparse
import json
import shutil
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent
ORIGIN = "https://probookingdesk.com"
PAGES = {"home": "", "services": "services/", "work": "work/", "studio": "studio/", "contact": "contact/"}
# The accent is decorative. Text uses the dark ink on a light paper or wash.
PALETTES = {
    "auto-shops": ("field", "#283c43", "#db8c56", "#edf1ed"),
    "med-spas": ("editorial", "#43263e", "#bb7798", "#f5eaf0"),
    "cosmetic-dentistry": ("editorial", "#193d48", "#76b9c0", "#e6f2f1"),
    "plastic-surgery": ("editorial", "#293d33", "#87a68d", "#edf2eb"),
    "therapy": ("editorial", "#483826", "#b0985a", "#f3efe5"),
    "contractors": ("field", "#23372f", "#e8975b", "#edf0e9"),
    "kitchen-bath": ("craft", "#473126", "#bd845f", "#f4ede7"),
    "plumbing": ("field", "#1d3c58", "#5fadd7", "#e7f1f6"),
    "electricians": ("field", "#322f32", "#d98c44", "#f4eee7"),
    "roofing": ("field", "#402e31", "#be6b54", "#f2ebe8"),
    "hvac": ("field", "#1b3842", "#58b9b0", "#e7f2f0"),
    "elder-law": ("craft", "#30324a", "#a997bf", "#eeedf5"),
    "assisted-living": ("editorial", "#3b3d22", "#a9b068", "#f1f1e6"),
}
GROUPS = {
    "Automotive": ("auto-shops",),
    "Practices and aesthetics": ("med-spas", "cosmetic-dentistry", "plastic-surgery", "therapy"),
    "Building and home services": ("contractors", "kitchen-bath", "hvac", "roofing", "plumbing", "electricians"),
    "Families and care": ("assisted-living", "elder-law"),
}


def active_hosts():
    """Add a slug only after HTTPS and the complete standalone site are verified."""
    path = ROOT / "content/active-studio-hosts.json"
    return set(json.loads(path.read_text())) if path.is_file() else set()


def studio_address(slug, active):
    return f"https://{slug}.ghostop.ai/" if slug in active else f"/agencies/{slug}/"


# Offer line (owner, 2026-11-28): everything is free while we win our first customers.
# It sits under every call to action on the specialty sites so the price is never a question.
FREE = "Free right now while we win our first customers."
# One label for every booking button, so a visitor always knows what the next step is.
CALL = "Book a 15-minute call"
# The same three steps open every specialty site. Plain wording on purpose (grade 6 or so).
START = (
    {"title": "1. A 15-minute call", "body": "Tell us which work you want more of. No slides."},
    {"title": "2. We build the first piece", "body": "One page, one campaign or one follow-up flow, built around that work. " + FREE},
    {"title": "3. You see what it brought in", "body": "Inquiries, booked visits and paid work in one view. Then you decide what comes next."},
)


def free_note():
    return f'<p class="free-note">{escape(FREE)}</p>'


def first_sentence(text):
    """Short summary for the home page service list, taken from the service's own copy."""
    return text.split(". ")[0].rstrip(".") + "."


def link(href, label, css="textlink"):
    return f'<a class="{css}" href="{escape(href)}">{escape(label)}</a>'


def eye(label):
    return f'<p class="eyeline">{escape(label)}</p>'


def pagehead(label, title, intro):
    return (f'<header class="pagehead"><div class="frame">{eye(label)}<h1>{escape(title)}</h1>'
            f'<p class="lede">{escape(intro)}</p></div></header>')


def rows(items):
    return '<div class="rows">' + ''.join(
        f'<article class="row"><h3>{escape(item["title"])}</h3><p>{escape(item["body"])}</p></article>'
        for item in items) + '</div>'


def panel(title, body, css="ask"):
    return f'<section class="{css}"><h3>{escape(title)}</h3><p>{escape(body)}</p></section>'


def desk_example(example):
    fields = (("Request", "request"), ("Desk check", "check"), ("Decision", "decision"))
    trace = "".join(f'<div><dt>{label}</dt><dd>{escape(example[key])}</dd></div>'
                    for label, key in fields)
    return (f'<details class="desk-example"><summary>{escape(example["title"])}</summary>'
            f'<dl>{trace}</dl></details>')


def closeout(studio, contact):
    return (f'<section class="slab closeout"><div class="frame feature"><div>{eye("Project inquiries")}'
            f'<h2>{escape(studio["question"])}</h2></div><div><p>{escape(studio["input"])}</p>'
            f'{link(contact, CALL, "btn")}{free_note()}</div></div></section>')


def visual(visual_info, studio, assets, slug):
    if not visual_info:
        return (f'<figure class="paper-board"><div class="board-rule"></div>{eye("Illustrative project")}'
                f'<strong>{escape(studio["example"]["title"])}</strong>'
                f'<p>{escape(studio["example"]["steps"][0]["title"])}</p></figure>')
    v = visual_info
    credit = link(v['url'], v['credit'], 'credit') if v.get('url') else escape(v['credit'])
    license_mark = link(v['licenseUrl'], v['license'], 'credit') if v.get('licenseUrl') else escape(v['license'])
    return (f'<figure class="photo"><img src="{assets}photos/{slug}.webp" alt="{escape(v["alt"])}" '
            f'width="760" height="560" fetchpriority="high"><figcaption>Editorial photo · {credit} · {license_mark}'
            f' · adapted</figcaption></figure>')


def home_body(studio, paths, artwork):
    ex = studio["example"]
    # Each service shows its first sentence, so the list says something without a tap.
    services = ''.join(f'<div class="row"><h3>{link(paths["services"] + "#service-" + str(i), s["title"], "service-link")}</h3>'
                       f'<p>{escape(first_sentence(s["body"]))}</p></div>'
                       for i, s in enumerate(studio['services'], 1))
    return (
        f'<section class="frame hero"><div>{eye(studio["audience"])}<h1>{escape(studio["headline"])}</h1>'
        f'<p class="lede">{escape(studio["intro"])}</p>'
        f'<p>{link(paths["services"] + "#custom-apps", "Have an idea for a custom app?")} {escape(studio["app_example"])}</p><div class="actions">'
        f'{link(paths["contact"], CALL, "btn")}{link(paths["work"], "See a sample project")}</div>{free_note()}</div>{artwork}</section>'
        f'<section class="slab"><div class="frame split"><div class="split-intro">{eye("How it starts")}'
        f'<h2>Three steps, no contract</h2></div>{rows(START)}</div></section>'
        f'<section class="slab tint"><div class="frame split"><div class="split-intro">{eye("Studio services")}'
        f'<h2>What we can build together</h2></div><div class="rows">{services}</div></div></section>'
        f'<section class="slab"><div class="frame feature"><div>{eye("Illustrative project")}<h2>{escape(ex["title"])}</h2></div>'
        f'<div><p>{escape(ex["brief"])}</p>{desk_example(studio["desk_example"])}'
        f'{link(paths["work"], "Explore the project brief")}</div></div></section>'
    )


def services_body(studio, paths):
    deliverable = studio["deliverable"]
    channels = (("Keyword research and local search", "search"),
                ("Social proof and link building", "proof"), ("Social media", "social"))
    channel_options = "".join(
        f'<details class="desk-example"><summary>{label}</summary>'
        f'<p>{escape(studio["channels"][key])}</p></details>' for label, key in channels)
    services = ''.join(
        f'<article class="service" id="service-{i}"><h2>{escape(item["title"])}</h2><p>{escape(item["body"])}</p></article>'
        for i, item in enumerate(studio['services'], 1))
    # The home-page app link lands on the scoped build offer for this specialty.
    services += ('<article class="service" id="custom-apps"><h2>Custom software for your team</h2>'
                 f'<p>{escape(studio["app_example"])}</p><p>Bring us the spreadsheet or manual step you want to replace. '
                 'You work directly with the developer. We use AI to prototype the first workflow, test it with your team '
                 'and quote the integrations and rollout once the scope is clear. That keeps overhead low.</p></article>')
    return (pagehead(studio['brand'], "Agency services", studio['intro'])
            + f'<section class="slab"><div class="frame service-grid">{services}</div></section>'
            + f'<section class="slab tint"><div class="frame split"><div>{eye("Sample deliverable")}'
            + f'<h2>{escape(deliverable["title"])}</h2></div><div><p>{escape(deliverable["scope"])}</p>'
            + panel("How to check the work", deliverable["test"], "acceptance") + '</div></div></section>'
            + '<section class="slab"><div class="frame split"><div><h2>Where to expand after the pilot</h2></div>'
            + '<div><p>We start with direct outreach and the inquiries already reaching your team. '
            + 'Once you can trace an inquiry to a visit, choose a channel to test.</p>'
            + channel_options + '</div></div></section>'
            + closeout(studio, paths["contact"]))


def work_body(studio, paths, demo, dashboard, office):
    ex = studio["example"]
    return (pagehead("Illustrative project", ex["title"], ex["brief"])
            + f'<section class="slab"><div class="frame split"><div class="split-intro">{eye("Project walkthrough")}'
            + '<h2>Inside the brief</h2>' + panel("What we would measure", ex["measure"], "measure") + '</div>'
            + rows(ex["steps"]) + '</div></section>'
            + f'<section class="slab tint"><div class="frame feature"><div>{eye("Pro Booking Desk")}<h2>Explore the booking workflow</h2></div>'
            + '<div><p>Follow a sample inquiry through the desk and inspect the fictional records in the dashboard.</p><div class="actions">'
            + link(demo, "Open the booking demo", "btn") + link(dashboard, "View sample dashboard")
            + link(office.split("/#")[0] + "/dashboard/#" + Path(dashboard).parent.name, "See the full client dashboard")
            + link(office, "Explore the GhostOp virtual office") + '</div></div></div></section>'
            + closeout(studio, paths["contact"]))


def studio_body(studio, paths, leads):
    return (pagehead("About the studio", studio["brand"], "A GhostOp agency for " + studio["audience"].lower() + ".")
            + '<section class="slab"><div class="frame split"><div><h2>The team behind the work</h2></div>'
            # Privacy: keep the founder unnamed here. The published pages were already changed
            # by hand; this keeps a rebuild from putting the name back.
            + '<div><p>Our founder built apps and grew a digital agency in New York’s Silicon Alley. '
            + 'He co-founded a fintech startup that reached a $12 million valuation and now builds applications '
            + 'that electric utilities rely on during outages.</p>'
            # Lean-model line: same point as the main site's "Why we cost less". No competitor is named.
            + '<p>There is no office lease and no layers of account managers. You work with the person who builds it.</p>'
            + '<p class="actions">' + link("https://ghostop.ai/", "Explore GhostOp’s technical work")
            + link(leads + "/#about", "Meet the team behind the booking desk") + '</p></div></div></section>'
            + f'<section class="slab tint"><div class="frame split"><div>{eye("Working together")}<h2>How the project runs</h2></div>'
            + rows(studio["approach"]) + '</div></section>' + closeout(studio, paths["contact"]))


def contact_body(studio, calendar):
    return (pagehead("Project inquiries", CALL, studio["question"])
            + '<section class="slab"><div class="frame split"><div class="split-intro"><h2>Book an introduction</h2>'
            + '<p>Choose a time on our shared GhostOp booking calendar. The first call is 15 minutes.</p>'
            + '<div class="actions">' + link(calendar, "Choose a time", "btn") + '</div>' + free_note() + '</div><div>'
            + panel("What to bring", studio["input"])
            + '<div class="row"><h3>What comes next</h3><p>We’ll agree on the business problem, who owns the current workflow, '
            + 'and what evidence would justify the investment. We can then scope the deliverables and the approvals your team needs.</p></div>'
            + '</div></div></section>')


def render_studio(slug, studio, vertical, directory, canonical_root, standalone, credits):
    template = Template((ROOT / "templates/studio.html").read_text())
    booking_path = "/" + vertical["path"].removesuffix("index.html")
    booking_base = "/" + Path(vertical["path"]).parent.as_posix() + "/"
    leads = ORIGIN if standalone else ""
    demo = leads + booking_path + "#virtual-office"
    if slug == "assisted-living":
        # The operator demo lives on owners.html. The plain path is the family-facing page.
        demo = leads + "/assisted-living/owners.html#virtual-office"
    dashboard = leads + booking_base + "dashboard.html"
    family, ink, accent, wash = PALETTES[slug]
    calendar = (ROOT / "content/booking-url.txt").read_text().strip()
    for key, page in PAGES.items():
        up = "../" if page else "./"
        paths = {name: up + suffix for name, suffix in PAGES.items()}
        assets = (up + "assets/") if standalone else "/assets/studios/"
        if key == "home":
            body = home_body(studio, paths, visual(credits.get(slug), studio, assets, slug)) + closeout(studio, paths["contact"])
            title, description = f'{studio["brand"]} | Agency for {studio["audience"]}', studio["intro"]
        elif key == "services":
            body = services_body(studio, paths)
            title, description = "Agency services | " + studio['brand'], studio['services'][0]['body']
        elif key == "work":
            body = work_body(studio, paths, demo, dashboard, leads + "/#virtual-office")
            title, description = studio["example"]["title"] + " | " + studio['brand'], studio['example']['brief']
        elif key == "studio":
            body = studio_body(studio, paths, leads)
            title, description = "The studio | " + studio["brand"], studio["approach"][0]["body"]
        else:
            body = contact_body(studio, calendar)
            title, description = "Project inquiries | " + studio['brand'], studio['input']
        nav = []
        for name, label in [("services", "Services"), ("work", "Sample work"), ("studio", "Studio"), ("contact", "Book a call")]:
            current = ' aria-current="page"' if key == name else ''
            style = ' class="inquire"' if name == "contact" else ''
            nav.append(f'<a href="{paths[name]}"{style}{current}>{label}</a>')
        page_html = template.substitute(title=escape(title), description=escape(description),
            canonical=escape(canonical_root+page), ink=ink, accent=accent, wash=wash, family=family,
            asset_root=assets, brand=escape(studio["brand"]), initial=escape(studio["brand"][0]),
            home=paths["home"], navigation="".join(nav), audience=escape(studio["audience"]), body=body, demo=demo)
        out = directory / page / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page_html)


def build_directory(studios, active):
    groups = []
    for label, slugs in GROUPS.items():
        items = ''.join(f'<article class="row"><h3>{link(studio_address(slug,active), studios[slug]["brand"],"service-link")}</h3>'
                        f'<p>{escape(studios[slug]["audience"])}</p></article>' for slug in slugs)
        groups.append(f'<section class="slab"><div class="frame split"><h2>{escape(label)}</h2><div class="rows">{items}</div></div></section>')
    body = pagehead("GhostOp", "Specialist agencies", "Choose a studio for your industry to explore its services, a sample project, and how to start an engagement.") + ''.join(groups)
    html = Template((ROOT / "templates/studio.html").read_text()).substitute(
        title="Specialist agencies | GhostOp", description="Explore GhostOp’s full-service specialist agencies by industry.",
        canonical=ORIGIN+"/agencies/", ink="#21362f", accent="#8ba98d", wash="#eef2ea", family="editorial",asset_root="/assets/studios/",
        brand="GhostOp", initial="G",home="https://ghostop.ai/",navigation=link("/#specialties","Booking desks","navlink"),
        body=body,audience="Specialist agencies",demo="/#specialties")
    (ROOT / "agencies/index.html").write_text(html)


def build_studios(export=None):
    active = active_hosts()
    credits_file = ROOT / "assets/studios/photos/credits.json"
    credits = json.loads(credits_file.read_text()) if credits_file.exists() else {}
    studios = {}
    for file in sorted((ROOT / "content/verticals").glob("*/vertical.json")):
        slug = file.parent.name
        vertical = json.loads(file.read_text())
        studio = json.loads(file.with_name("studio.json").read_text())
        studios[slug] = studio
        address = studio_address(slug, active)
        canonical_root = ORIGIN + address if address.startswith("/") else address
        directory = (export / slug) if export else (ROOT / "agencies" / slug)
        if export:
            canonical_root = f"https://{slug}.ghostop.ai/"
            assets = directory / "assets"
            assets.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "assets/studios/studio.css", assets / "studio.css")
            shutil.copyfile(ROOT / "assets/studios/tampa-bay.svg", assets / "tampa-bay.svg")
            if slug in credits:
                (assets / "photos").mkdir(exist_ok=True)
                shutil.copyfile(credits_file.parent / f"{slug}.webp", assets / "photos" / f"{slug}.webp")
        render_studio(slug, studio, vertical, directory, canonical_root, bool(export), credits)
    if not export:
        build_directory(studios, active)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, help="write one self-contained site per specialty to this directory")
    build_studios(parser.parse_args().export)
