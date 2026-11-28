# Pro Booking Desk

GitHub Pages serves this repository from the root of main at https://leads.ghostop.ai/. Run `python3 -m http.server 8000` from the repository root to preview the site. The homepage contains the market directory. Printed cards link to the med-spa cancellation pilot.

Each specialty has a record under `content/verticals/` and an introductory HTML fragment. Edit the record’s office scenario and ordered sections, then run `python3 build_verticals.py` and commit the generated pages. The shared layout is `templates/vertical.html`.

Each full-service studio has its own `studio.json` beside the specialty record. The same build publishes the studio directory and the five pages per agency under `/agencies/`. Edit the JSON and shared template, then regenerate. The desk stays the primary specialty offer.

For independent hosting, run `python3 build_studios.py --export /tmp/ghostop-studios` and serve the corresponding specialty directory at `<specialty>.ghostop.ai`. Each export contains its stylesheet, credited photo, and absolute links back to the original desk. After DNS, hosting, HTTPS and navigation work on a custom host, add that specialty slug to the JSON array in `content/active-studio-hosts.json` and rebuild. Existing specialty URLs and printed cards remain valid.

## Current offer: free

Owner decision, 2026-11-28: nothing is charged while the first customers are won. The $120 per shown appointment and the assisted-living tour and move-in fees are withdrawn. Every pricing section, the homepage pilot terms, the blog comparison and the top bar now say the desk is free right now. The wording was changed in `content/verticals/` and in the published pages together, so a rebuild keeps it. Do not publish a price again without the owner's say-so. A second pass the same day removed leftover fee language that contradicted the free offer: the homepage hero ("You pay per qualified visit"), the "Pay for verified attendance" step, the booking page, blog footers and the assisted-living pages (fee disclosure, invoicing and billing wording). Phrases that say something is not charged, such as "no setup fee", were kept.

Known gap, narrowed 2026-11-28: the "free 30-day trial" wording now lives in `build_verticals.py` and the assisted-living source, so a rebuild keeps it. A rebuild still changes two things that were edited by hand in the published pages only: assisted-living links that point to `owners.html`, and the example table on the HVAC page. Check those two diffs before committing a full rebuild. `build_studios.py` no longer names the founder, matching the published studio pages.

## Planned system connections

Added 2026-11-28 at the owner's request, homepage only (`index.html`, `#systems`). The owner does not want this section on specialty pages; a first version on the med-spa page was removed the same day. The section says the desk is built to work with the software a business already runs. It names Zenoti, Boulevard and Vagaro for practices and ServiceTitan, Housecall Pro and Jobber for trades as planned connections, and lists three things the software is being built to do: one record per inquiry through to payment, spend traced to paying customers, and flagging the opening a moved appointment leaves. Owner decision, 2026-11-28: the systems line reads "Can integrate with", not "planned". Keep that wording; do not relabel it. For maintainers: no connection has been built or run against a customer account yet, and each one is set up during a customer's free pilot. The line says what each product is ("booking systems such as…", "job scheduling software such as…", "and more") so an owner who does not know the names still follows it. Also by owner decision the same day, the "in development" line under the three software points was removed and the heading reads "What our software does". Which systems local businesses actually use is still unmeasured; update the names once research records it.

## "The agency charade" section

Added 2026-11-28 at the owner's request (About page, plus a lean-model line in the homepage team section). It argues that traditional agencies charge for offices and account layers while this desk runs on one operator and AI agents. One sentence was changed the same day to match the free offer: it had said the customer pays for appointments that show up after the trial. Keep the argument aimed at the agency model; do not name competitors in it.
