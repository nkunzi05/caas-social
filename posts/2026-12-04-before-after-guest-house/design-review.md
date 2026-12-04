# Design review: 2026-12-04-before-after-guest-house (Stillwater Lodge)

Picks (design:design-system): layout `inset-card` (not in the last 4: split-screen, centered-magazine, editorial-split, bento). Sections: trust strip → room cards (featured Pool Suite first, board 08 glow) → masonry gallery → hosts' quote + facts → FAQ list → booking form card. Font `serif` (prev condensed), shape `soft` (prev sharp), mode `light` (prev tinted). Accent pool teal #3CC4B2 on deep teal-black #0A1D1E (new; last accents lime, gold, violet, coral). Frame `pal-forest` (last 3: sand, cloud, midnight; dark frame due). Hero ui_ref 03+01+06.
Photos: reused the existing free-Unsplash `stock/guesthouse/` set (7 photos, fetched via the workflow earlier), per RUNBOOK step 3.3.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- New site is the only one with an inset rounded hero card on a light page, and an arch-cropped photo on a big accent circle (board 06): no match to the last 4 heroes (full-bleed dark heroes).
- First pass: three room cards with the dark featured card in the middle repeated the "middle card dark" pattern (safari pricing, construction table). Moved the featured Pool Suite first and made it the widest column.
- Fixed: rooms / gallery / FAQ sections had lost their 64px gutter (padding shorthand overrode .wrap); trust-strip pills wrapped into two columns; hosts photo showed a city skyline (wrong for Franschhoek) → swapped to the lounge armchair photo; gallery skyline photo swapped for the Pool Suite.
- Slide: italic accent line overlapped the photo fade → moved down; subline orphan fixed.

## 2. design:ux-copy (§3)
- Room CTAs made consistent and specific: "Book Garden Room / Book Pool Suite / Book the Cottage". One term for the main CTA everywhere: "Check your dates" (nav, hero, form, slide).
- Booking lead cut to 12 words; "Free cancellation up to 7 days before". Labels 1–2 words; prices carry units (per night, for two / up to four). No banned formulas, no "Learn more".

## 3. design:accessibility-review (tools/a11y_check.py)
- First run: 2 contrast fails on the deliberate BEFORE phone (11px tagline, "Read More" button) → 13px/#666 and darker button; 2 target fails (logo links 38px) → min-height 44px. Final: 0 failures.
- Eye check: nav on dark glass over the dark hero; hero copy on the solid dark card; room/gallery captions on glass pills; form uses labelled inputs and a <button>; decorative counter/arrows/indicators aria-hidden; photo divs have role="img" + aria-label.

## 4. design:design-system (audit)
- SEO: one H1 "Guest house in Franschhoek"; subline with second keyword + price (from R1,850 a night); title "Guest house in Franschhoek | Stillwater Lodge" (45 chars); meta description 156 chars (was 165, cut); H2s carry the keyword.
- Tokens: no hex in rules after :root. Fonts: Instrument Serif + Schibsted only. Gutter 64px, sections 104–112px.
- Must-haves: nav CTA, primary CTA repeated in the booking card, WhatsApp (hero + booking), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
