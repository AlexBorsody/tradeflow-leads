# Pro Booking Desk

GitHub Pages serves this repository from the root of main at https://probookingdesk.com/. Run `python3 -m http.server 8000` from the repository root to preview the site. Wellness uses the root and construction uses /construction/. Each has its own services and booking pages. Keep Tampa Bay in the badge. Earlier picker notes below describe the retired homepage. Printed cards link to the med-spa cancellation pilot.

Each specialty has a record under `content/verticals/` and an introductory HTML fragment. Edit the record’s office scenario and ordered sections, then run `python3 build_verticals.py` and commit the generated pages. The shared layout is `templates/vertical.html`.

Each full-service studio has its own `studio.json` beside the specialty record. The same build publishes the studio directory and the five pages per agency under `/agencies/`. Edit the JSON and shared template, then regenerate. The desk stays the primary specialty offer.

Keep every agency microsite under `/agencies/<specialty>/` on probookingdesk.com. The homepage tiles open the booking sales pages. Each sales page links directly to its matching agency. Keep `content/active-studio-hosts.json` empty.

Homepage specialty picker (`index.html`, `details.specialty-picker`; styles in `assets/office/home.css`). Owner decision, 2026-11-28: keep the tiles collapsed so they do not fill the page, but make the closed state stand out. The summary is a full-width navy band with a "Pick your specialty" label, the "Explore specialties" heading, a one-line list of the verticals and an orange Show/Hide button. If you add or remove a vertical tile, update that one-line list too.

Update, 2026-11-28: the owner said the navy band looked like a divider, not an expandable section. The closed picker is now a contained card (page width, rounded corners, border and shadow, orange left accent) with a row of photo chips previewing six specialties plus a "+6 more" chip, and an orange pill "Show specialties" button with a chevron. The card lifts on hover. The chips hide once open. If you change the tile count, update the "+N more" chip too.

Owner decision, 2026-11-28: the line under the homepage lab ("Browser rehearsal with sample data" and the "Download the same rules for n8n" link) was removed. `demo.js` still builds the workflow but only attaches it if `#download-flow` exists.

Footer GhostOp link (owner, 2026-11-28): every footer badge row has a "GhostOp.ai" pill next to the Chamber Member pill, same pill style; templates included.

Header GhostOp button (owner, 2026-11-28): the "Part of GhostOp.ai" button sits in the header next to the logo on every page (`.ghostop-brand-group`; styled by `assets/ghostop-brand.css` on Pro Booking Desk pages, inline on agency microsites). The strip under the header now holds only the Made in Tampa Bay seal, 55px, right-aligned with the nav. Templates match, so rebuilds keep it.

Header brand strip and footer (owner, 2026-11-28): the owner preferred the earlier strip under the header, so the "Part of GhostOp.ai" badge and Made in Tampa Bay seal sit there again (removed from inside the header), now inside the page container (`.wrap` on main pages, `.frame` on agency microsites) so the right edge matches the nav. Footers are the sitemap links plus the Chamber and Tampa Bay icons; the footer brand name and the "small studio network" line were removed.

Footer badge row (`.bay-signature`, owner 2026-11-28): on pages that load `styles.css` it carries the `wrap` class so the Chamber pill and Made in Tampa Bay seal line up with the footer text instead of hugging the screen edges. The seal is 64px square on every page (it was a 96x21 box that squashed the round seal). GhostOp is linked from the header badge and once in the footer network line.

## Current offer: free

Lead with direct access to creative and technical producers. Explain savings through the work agents take on, such as keyword sorting and reporting. The homepage introduces managed search ads as optional phase 2 after the recovery pilot. Agree on the budget, payer and stopping point before any spend.

Owner decision, 2026-11-28: nothing is charged while the first customers are won. The $120 per shown appointment and the assisted-living tour and move-in fees are withdrawn. Every pricing section, the homepage pilot terms, the blog comparison and the top bar now say the desk is free right now. The wording was changed in `content/verticals/` and in the published pages together, so a rebuild keeps it. Do not publish a price again without the owner's say-so. A second pass the same day removed leftover fee language that contradicted the free offer: the homepage hero ("You pay per qualified visit"), the "Pay for verified attendance" step, the booking page, blog footers and the assisted-living pages (fee disclosure, invoicing and billing wording). Phrases that say something is not charged, such as "no setup fee", were kept.

Known gap, narrowed 2026-11-28: the "free 30-day trial" wording now lives in `build_verticals.py` and the assisted-living source, so a rebuild keeps it. A rebuild still changes two things that were edited by hand in the published pages only: assisted-living links that point to `owners.html`, and the example table on the HVAC page. Check those two diffs before committing a full rebuild. `build_studios.py` no longer names the founder, matching the published studio pages.

## Planned system connections

Added 2026-11-28 at the owner's request, homepage only (`index.html`, `#systems`). The owner does not want this section on specialty pages; a first version on the med-spa page was removed the same day. The section says the desk is built to work with the software a business already runs. It names Zenoti, Boulevard and Vagaro for practices and ServiceTitan, Housecall Pro and Jobber for trades as planned connections, and lists three things the software is being built to do: one record per inquiry through to payment, spend traced to paying customers, and flagging the opening a moved appointment leaves. Owner decision, 2026-11-28: the systems line reads "Can integrate with", not "planned". Keep that wording; do not relabel it. For maintainers: no connection has been built or run against a customer account yet, and each one is set up during a customer's free pilot. The line says what each product is ("booking systems such as…", "job scheduling software such as…", "and more") so an owner who does not know the names still follows it. Also by owner decision the same day, the "in development" line under the three software points was removed and the heading reads "What our software does". Which systems local businesses actually use is still unmeasured; update the names once research records it.

## "The agency charade" section

Added 2026-11-28 at the owner's request (About page, plus a lean-model line in the homepage team section). It argues that traditional agencies charge for offices and account layers while this desk runs on one operator and AI agents. One sentence was changed the same day to match the free offer: it had said the customer pays for appointments that show up after the trial. Keep the argument aimed at the agency model; do not name competitors in it. Reworked later the same day from research the owner asked for: shorter sentences and plainer words (reading grade about 8.7 down to about 6, since Unbounce's benchmark data ties 5th to 7th grade copy to higher conversion), a side-by-side list of what an old-style agency bills for and what a customer gets here (meta-analyses find comparison helps a new brand most, and that it costs credibility when it turns into an attack, so the lists stick to facts), and the price stated plainly (Nielsen Norman Group finds price is the first thing business buyers look for). The page's existing button stays the only call to action. `/tmp`-style scripts were not added to the repo; to recheck the reading grade, run any Flesch-Kincaid tool on the section text.

## Style rule: no em dashes

Owner rule, 2026-11-28: no em dashes anywhere on the site, in copy, titles, scripts or generated pages. Use a period, comma or colon. The last one (the workflow name in `assets/office/demo.js`) was removed that day. Check before committing with `grep -rIl '—\|&mdash;' .`.

## Join our team page

Added 2026-11-28 at the owner's request: `/join/` (hand-built from the booking page shell) and a "Join our team" pill in the footer of every page and in `templates/vertical.html`, next to the GhostOp pill. Owner rule: the page only invites people to get in touch. It says nothing about pay, shares or terms; he discusses those with each person himself. Do not add them. `templates/studio.html` and `templates/agency-page.html` do not carry the footer pills, so a rebuild of those pages would drop the link along with the other pills.

## Seal placement and Chamber badge (2026-11-29)

Owner rules, both applied to every page, `templates/` and the build scripts:

- The Made in Tampa Bay seal must not add white space. The strip under the header now has zero height and the 55px seal hangs 8px into the space that was already there, right-aligned with the nav. Do not give that strip padding or height again. `styles.css` reserves room on the right of the agency link band so its text clears the seal.
- The Tampa Bay Chamber of Commerce pill and its image are removed until the owner confirms he has been accepted as a member. Do not restore them before then. Earlier notes in this file that mention a Chamber pill describe the footer before this change. The unused `.chamber-member` styles are left in `styles.css` for when the badge returns.

Checked in headless Chrome at 390px and 1280px on the homepage, a specialty page, a studio page, the booking page and the join page.

## Agency and custom software positioning

Keep booking recovery as the entry offer. The homepage and specialty pages introduce full-service search marketing and custom development. Each studio.json supplies an illustrative app_example for its home and services pages. The #custom-apps link opens that studio’s build offer. Scope custom work individually. The client login is a future product.

## Social integration options (2026-12-06)

The hand-built homepage has `#integrations` cards for Meta Business Suite, Buffer and Manychat. Keep these as scoped integration options, not claims of already-connected customer accounts or unrestricted DM access. The section uses the shared responsive card grid. Provider plan limits and fine print were removed at the owner’s request (2026-12-06). Keep them off. Keep this section off specialty pages per the homepage-only integration rule.

## Audio editions

Field Notes lives at /podcast/. Each episode keeps its own permanent URL, MP3, transcript and RSS GUID. Match the enclosure length to the delivered file and verify byte ranges after deployment. Tag links from episode notes before publication.
