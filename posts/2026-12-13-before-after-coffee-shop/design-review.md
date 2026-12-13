# Design review: 2026-12-13-before-after-coffee-shop (Kettle & Crumb)

Picks (design:design-system, extend): layout `centered-magazine` (not in the last 4: split-screen, inset-card, dark-mono, bento). Sections: two-column menu price list → zig-zag rows → order-ahead in three big numbers (dark band) → testimonial carousel → hours strip → centred CTA. Font `serif` (prev mixed), shape `round` (prev sharp), mode `tinted` (pale jade page; prev light). Accent jade #0E7C66 + mint #6FD9BC on green-black #0B1512 (new; last 3 accents ember, violet, red). Frame `pal-butter` (last 3: sand, sage, espresso). Hero ui_ref 03+01+06 (prev 05).
Photos: reused the existing free-Unsplash `stock/coffee-shop/` set (6 photos, fetched through the workflow earlier), per RUNBOOK step 3.3. The Unsplash search fetch for extra photos wasn't approved in this unattended run, so no new photos were added.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- The only centred hero in the set: a centred serif H1, then a three-photo strip with the cup cut out on a big jade circle (board 06). All four previous heroes are left-aligned (bento grid, left copy + right subject, inset card, red split panel).
- First pass: the "Ready in 6 min" chip and the 01 — 03 progress line overlapped the left photo card → cards moved up, chip centred under the cup, progress line and dots moved to the bottom edge.
- The order-ahead steps first rendered as three boxed cards with big numerals, too close to the roofing site's step cards → redrawn as open columns with ringed serif numerals joined by a dashed line.
- Fixed orphans: menu intro ("dairy."), CTA headline ("are."), zig-zag headings (balanced wrapping). Phone: stage made taller to close the empty gap above the CTA.

## 2. design:ux-copy (§3)
- One term for the main action everywhere: "Order ahead" (nav, hero, phone, steps band, final CTA), plus "Order on WhatsApp". Step 1 changed to "Pick your drink" to match its line.
- Cut three zig-zag lines to ≤ 14 words; labels 1–2 words; no banned heading formulas; no "Learn more" (only the deliberate BEFORE phone has "Read More"). Prices carry units (180ml, 350ml, R165 / 250g, +R8 oat milk, from R40).

## 3. design:accessibility-review (tools/a11y_check.py)
- First run: 2 fails on the slide (BEFORE tagline 2.94:1 → darkened to #6f6150; rotating badge text read as 1:1 → colour set with the fill). Review avatars bumped to 19px bold. Final: 0 contrast failures, no text under 13px, no pills under 44px.
- Eye check: nav on dark glass; hero copy on the solid dark ground; photo-card tags and the chip on dark glass; giant numerals, counter, dots, badge and the faded side review cards aria-hidden; photo divs have role="img" + aria-label; "Most ordered" chip has words.

## 4. design:design-system (audit)
- SEO: one H1 "Coffee shop in Observatory, Cape Town."; subline with second keywords (specialty coffee, croissants, Salt River) + price (flat whites from R38); title "Coffee shop in Observatory, Cape Town | Kettle & Crumb" (54 chars); meta description 151 chars; H2 "Coffee & pastry prices in Observatory".
- Tokens: no hex values in rules after :root. Fonts: Instrument Serif + Schibsted Grotesk only. Gutter 64px, sections 112–120px.
- Must-haves: nav CTA, CTA repeated at the end, WhatsApp (hero, steps band, final CTA), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
