# Design review: 2026-12-15-landing-gym (Ironside Gym)

Picks (design:design-system, extend): layout `bento` (last 4: inset-card, split-screen, centered-magazine, type-giant). Sections: class timetable grid → photo bento of the gym floor → progress bar chart + member quote → price bento (one large tile, three rows) → booking form + hours. Font `sans` (prev condensed), shape `round` (prev sharp), mode `dark` (prev light). Cobalt #3D5CFF + pink #FF7A9C on navy-black #0A0D1A. Frame `pal-midnight` (last 3: espresso, butter, sky). Hero ui_ref 03+01+05 (prev 04): pill nav, toggle CTA, glow, accent full stop, 01/07 pill, cut-out breaking out of a gradient tile. The `sans` pairing rules out the italic serif accent word.
Photos: reused the free-Unsplash `stock/gym/` set (RUNBOOK step 3.3). The Unsplash search wasn't approved in this unattended run. `lifter-cutout.png` is cut from `lift.jpg`: plates recoloured to pink and a small shirt logo removed.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- No structural repeat: the only tiled hero, and the only timetable and chart in the set. The photo grid differs from Velvet Room's masonry (4 tiles, one solid stat tile).
- Fixed: hero CTAs were clipped by the headline tile; "60 min" overflowed its tile; the plate recolour bled into the shirt; two pink tiles touched on the slide, so the lower row was reordered.

## 2. design:ux-copy (§3)
- "Book a free trial" for joining, "Reserve a rack" for classes, "WhatsApp a coach" for questions. Prices carry units.
- Fixed: the Saturday 17:30 slot contradicted the 14:00 closing time; "no contract" on the membership became "no fixed term" to match the 30 days' notice; orphaned words balanced.

## 3. design:accessibility-review (tools/a11y_check.py)
- 0 contrast failures, no text under 13px, no pills under 44px. Photo tiles checked by eye: text sits on a dark shade. Class colours always carry the class name. Photo divs have role="img" + aria-label.

## 4. design:design-system (audit)
- One H1 "Strength gym in Salt River, Cape Town."; title, meta description, service nav links and keyword H2s follow §5. No hex values outside :root, Schibsted Grotesk only, 56px gutter. WhatsApp, Rand prices, repeated CTA and "Concept by CAAS Studios" present.
