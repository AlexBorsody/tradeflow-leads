# GhostOp Booking Desk

GitHub Pages serves this repository from the root of main at https://leads.ghostop.ai/. Run `python3 -m http.server 8000` from the repository root to preview the site. The homepage contains the market directory. Printed cards link to the med-spa cancellation pilot.

Each specialty has a record under `content/verticals/` and an introductory HTML fragment. Edit the record’s office scenario and ordered sections, then run `python3 build_verticals.py` and commit the generated pages. The shared layout is `templates/vertical.html`.
