"""Render the specialty microsites served by GitHub Pages."""
import json
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent

def build():
    template = Template((ROOT / "templates/vertical.html").read_text())
    for source in sorted((ROOT / "content/verticals").glob("*/vertical.json")):
        fields = json.loads(source.read_text())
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
