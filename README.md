# Pro Booking Desk

GitHub Pages serves this repository from the root of main at https://leads.ghostop.ai/. Run `python3 -m http.server 8000` from the repository root to preview the site. The homepage contains the market directory. Printed cards link to the med-spa cancellation pilot.

Each specialty has a record under `content/verticals/` and an introductory HTML fragment. Edit the record’s office scenario and ordered sections, then run `python3 build_verticals.py` and commit the generated pages. The shared layout is `templates/vertical.html`.

Each full-service studio has its own `studio.json` beside the specialty record. The same build publishes the studio directory and the five pages per agency under `/agencies/`. Edit the JSON and shared template, then regenerate. The desk stays the primary specialty offer.

For independent hosting, run `python3 build_studios.py --export /tmp/ghostop-studios` and serve the corresponding specialty directory at `<specialty>.ghostop.ai`. Each export contains its stylesheet, credited photo, and absolute links back to the original desk. After DNS, hosting, HTTPS and navigation work on a custom host, add that specialty slug to the JSON array in `content/active-studio-hosts.json` and rebuild. Existing specialty URLs and printed cards remain valid.

## Current offer: free

Owner decision, 2026-11-28: nothing is charged while the first customers are won. The $120 per shown appointment and the assisted-living tour and move-in fees are withdrawn. Every pricing section, the homepage pilot terms, the blog comparison and the top bar now say the desk is free right now. The wording was changed in `content/verticals/` and in the published pages together, so a rebuild keeps it. Do not publish a price again without the owner's say-so.

Known gap: several published pages carry hand edits that their sources lack, such as "free 30-day trial" where the source says "30-day pilot". Running `build_verticals.py` today would undo those edits. Bring the sources up to date before the next full rebuild. `build_studios.py` no longer names the founder, matching the published studio pages.
