# Pro Booking Desk

GitHub Pages serves this repository from the root of main at https://leads.ghostop.ai/. Run `python3 -m http.server 8000` from the repository root to preview the site. The homepage contains the market directory. Printed cards link to the med-spa cancellation pilot.

Each specialty has a record under `content/verticals/` and an introductory HTML fragment. Edit the record’s office scenario and ordered sections, then run `python3 build_verticals.py` and commit the generated pages. The shared layout is `templates/vertical.html`.

Each full-service studio has its own `studio.json` beside the specialty record. The same build publishes the studio directory and the five pages per agency under `/agencies/`. Edit the JSON and shared template, then regenerate. The desk stays the primary specialty offer.

For independent hosting, run `python3 build_studios.py --export /tmp/ghostop-studios` and serve the corresponding specialty directory at `<specialty>.ghostop.ai`. Each export contains its stylesheet, credited photo, and absolute links back to the original desk. After DNS, hosting, HTTPS and navigation work on a custom host, add that specialty slug to the JSON array in `content/active-studio-hosts.json` and rebuild. Existing specialty URLs and printed cards remain valid.

## Current offer: free

Owner decision, 2026-11-28: nothing is charged while the first customers are won. The $120 per shown appointment and the assisted-living tour and move-in fees are withdrawn. Every pricing section, the homepage pilot terms, the blog comparison and the top bar now say the desk is free right now. The wording was changed in `content/verticals/` and in the published pages together, so a rebuild keeps it. Do not publish a price again without the owner's say-so.

Known gap: several published pages carry hand edits that their sources lack, such as "free 30-day trial" where the source says "30-day pilot". Running `build_verticals.py` today would undo those edits. Bring the sources up to date before the next full rebuild. `build_studios.py` no longer names the founder, matching the published studio pages.

## Planned system connections

Added 2026-11-28 at the owner's request: the homepage (`#systems`) and the med-spa page (`#systems`, a `systems` section in `content/verticals/med-spas/vertical.json`) say the desk is built to work with the practice's booking system and name Zenoti, Boulevard and Vagaro as planned connections. None is built yet, so the copy says "planned, not live yet", in line with the rule in AGENTS.md to label proposed integrations. Move a name out of the planned list only after that connection has run against a real practice account. The three were chosen because each publishes an API or webhooks a practice can grant access to; which systems local practices actually use is still unmeasured.
The homepage `#systems` section also lists three things the software is being built to do: one record per inquiry through to payment, spend traced to paying customers, and flagging the opening a moved appointment leaves. They are labelled as in development. Reword them as finished only after a pilot practice has used them.
