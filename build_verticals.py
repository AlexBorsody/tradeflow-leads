"""Render the specialty microsites served by GitHub Pages."""
import json
from collections import Counter
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent

def render_dashboard(requests):
    stages = ["New", "Following up", "Scheduled", "Attended", "Attended"]
    channels = ["Search", "Referral", "Website", "Search", "Referral"]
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


def build():
    template = Template((ROOT / "templates/vertical.html").read_text())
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
        output.write_text(template.substitute(fields))

if __name__ == "__main__":
    build()
