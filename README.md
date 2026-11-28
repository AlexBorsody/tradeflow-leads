# Pro Booking Desk

GitHub Pages serves this repository from the root of main at https://leads.ghostop.ai/. Run `python3 -m http.server 8000` from the repository root to preview the site. The homepage contains the market directory. Printed cards link to the med-spa cancellation pilot.

Each specialty has a record under `content/verticals/` and an introductory HTML fragment. Edit the record’s office scenario and ordered sections, then run `python3 build_verticals.py` and commit the generated pages. The shared layout is `templates/vertical.html`.

Each full-service studio has its own `studio.json` beside the specialty record. The same build publishes the studio directory and the five pages per agency under `/agencies/`. Edit the JSON and shared template, then regenerate. The desk stays the primary specialty offer.

For independent hosting, run `python3 build_studios.py --export /tmp/ghostop-studios` and serve the corresponding specialty directory at `<specialty>.ghostop.ai`. Each export contains its stylesheet, credited photo, and absolute links back to the original desk. After DNS, hosting, HTTPS and navigation work on a custom host, add that specialty slug to the JSON array in `content/active-studio-hosts.json` and rebuild. Existing specialty URLs and printed cards remain valid.
