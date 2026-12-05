"""Render the specialty microsites served by GitHub Pages."""
import json
from collections import Counter
from html import escape
from pathlib import Path
from string import Template

from build_studios import active_hosts, build_studios, studio_address

ROOT = Path(__file__).resolve().parent

def render_dashboard(requests):
    stages = ["New", "Following up", "Scheduled", "Attended", "Attended"]
    channels = ["Search", "Referral", "Online inquiry", "Search", "Referral"]
    actions = ["Check fit", "Await reply", "Confirm time", "Review outcome", "Review outcome"]
    rows = []
    for i, (stage, channel, action) in enumerate(zip(stages, channels, actions)):
        request = escape(requests[i % len(requests)])
        rows.append(f'<tr data-stage="{stage}"><th scope="row">#{101+i}</th><td>{request}</td>'
                    f'<td>{channel}</td><td>{stage}</td><td>{action}</td></tr>')
    totals = {"Inquiries": len(rows), "Awaiting booking": stages.count("New") + stages.count("Following up"),
              "Scheduled": stages.count("Scheduled"), "Attended": stages.count("Attended")}
    template = Template((ROOT / "templates/dashboard.html").read_text())
    return template.substitute(
        rows="\n".join(rows),
        metrics="".join(f"<div><strong>{n}</strong><span>{label}</span></div>" for label, n in totals.items()),
        options="".join(f"<option>{stage}</option>" for stage in dict.fromkeys(stages)),
        sources=" · ".join(f"{channel} ({n})" for channel, n in Counter(channels).items()),
    )


def render_agency_pages(output, agency, dashboard, studio_link, agency_services):
    template = Template((ROOT / "templates/agency-page.html").read_text())
    base = "/" + output.parent.relative_to(ROOT).as_posix() + "/"
    home = base if output.name == "index.html" else base + output.name
    routes = {"Client acquisition": "acquisition.html", "Dashboard": "dashboard.html", "Pilot call": "pilot.html"}
    links = " ".join(f'<a href="{base}{path}">{name}</a>' for name, path in routes.items() if name != "Pilot call")
    a = {key: escape(value) for key, value in agency.items()}
    calendar_url = (ROOT / "content/booking-url.txt").read_text().strip()
    acquisition = (f'<p class="section-lead">{a["acquisition"]}</p>'
                   f'<h2>{a["test_question"]}</h2><p>{a["test_source"]}</p>'
                   f'<h2>What happens after the inquiry</h2><p>{a["handoff"]}</p>'
                   f'<h2>How to judge the pilot</h2><p>{a["test_measure"]}</p>'
                   f'<p><a href="{base}dashboard.html">Explore the sample lead dashboard</a> · '
                   '<a href="/#virtual-office">See the virtual office in action</a></p>'
                   f'<a class="btn" href="{base}pilot.html">Discuss a campaign</a>'
                   f'<p>{studio_link}</p>')
    # Wording note: the published pages say "free 30-day trial" (changed by hand on 2026-11-28).
    # Keep this string in step with them so a rebuild does not revert it.
    acquisition += ('<details class="pilot-terms"><summary>What if our team already works these inquiries?</summary>'
                    '<p>Start with three recent requests and check the current owner, last contact and appointment record. '
                    'If your team already follows through and the visits happen, we pass on recovery. '
                    'Where a gap remains, the pilot gives one desk daily ownership and a written attendance rule. '
                    'Follow-up ends on reply, opt-out or the agreed end date. Extending a sequence beyond the '
                    'free 30-day trial requires continued terms.</p></details>')
    booking = (f'<p class="section-lead">{a["prepare"]}</p>'
               '<p>We’ll choose one service, one source of demand and one outcome to measure. '
               'Bring aggregate figures and leave individual client details out of the booking.</p>'
               f'<iframe title="Pilot call scheduler" src="{calendar_url}?gv=true" width="100%" height="650"></iframe>'
               f'<p><a href="{calendar_url}">Open the booking calendar</a></p>')
    pages = [
        ("Client acquisition", a["headline"], a["acquisition"], acquisition),
        ("Dashboard", "Your lead dashboard", "Explore sample inquiries, sources and outcomes.",
         dashboard.replace("<details ", "<details open ", 1)),
        ("Pilot call", "Book a 15-minute pilot call", a["prepare"], booking),
    ]
    for title, headline, description, body in pages:
        page = template.substitute(title=title, headline=headline, description=description,
                                   body=body, specialty=a["specialty"], home=home, links=links, agency_services=agency_services)
        (output.parent / routes[title]).write_text(page)
    return links, home


def build():
    template = Template((ROOT / "templates/vertical.html").read_text())
    active = active_hosts()
    for source in sorted((ROOT / "content/verticals").glob("*/vertical.json")):
        fields = json.loads(source.read_text())
        fields["dashboard"] = render_dashboard(fields.pop("sample_requests"))
        output = ROOT / fields.pop("path")
        fields["navigation"] = " ".join(
            f'<a href="{url}">{label}</a>' for label, url in fields.pop("nav").items()
        )
        fields["intro"] = source.with_name("intro.html").read_text().strip()
        fields["sections"] = "\n".join(section["html"] for section in fields["sections"])
        output.parent.mkdir(parents=True, exist_ok=True)
        studio = json.loads(source.with_name("studio.json").read_text())
        url = studio_address(source.parent.name, active)
        fields["studio_link"] = (f'<a href="{escape(url)}">Explore {escape(studio["brand"])}, '
                                 f'the full-service agency for {escape(studio["audience"].lower())}</a>')
        fields["agency_services"] = (f'<a href="{escape(url)}services/">Explore SEO, paid search and custom apps for '
                                    f'{escape(studio["audience"].lower())} <span aria-hidden="true">→</span></a>')
        links, home = render_agency_pages(output, fields["agency"], fields["dashboard"], fields["studio_link"], fields["agency_services"])
        fields["navigation"] = links
        fields["home"] = home
        fields["specialty"] = escape(fields["agency"]["specialty"])
        page = template.substitute(fields).replace('href="/book/"', 'href="pilot.html"')
        output.write_text(page)
        # Older printed and shared links must still reach the assisted living sales page.
        if source.parent.name == "assisted-living":
            output.with_name("owners.html").write_text(page)
    build_studios()

if __name__ == "__main__":
    build()
