# Design review: 2026-12-03-landing-real-estate (Keyline Properties)

Picks (design:design-system): layout `split-screen` (not in the last 4: inset-card, bento, editorial-split, centered-magazine), sections tabs listings → horizontal timeline → fee table (board 07) → photo + facts → review cards → map + hours → split form. Font `condensed` (prev mixed), shape `sharp` (prev round), mode `tinted` (prev dark). Accent coral #E2603A on warm charcoal, violet→coral gradient ground (board 05). Frame `pal-sand` (last 3: sage, midnight, cloud). Hero ui_ref 03+01+05.
Photos: reused the existing free-Unsplash `stock/estate-agency/` set (fetched via the workflow on 2026-10-13); the Unsplash search pages could not be fetched this run.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- First pass: the fee block (giant word behind 3 glass plan cards, glowing middle card) matched the safari-lodge pricing pattern, and the stepped Anton H1 with italic line above echoed the construction hero. Changed fees to a glass table of 3 rows with a glowing featured row, and set the H1 flush left with the second line in coral. Hero now reads as a 50/50 split (copy panel / photo + listing card + thumb strip), unlike the bento, centred, inset or editorial heroes.
- Fixed: hero overflowing 800px (H1 wrapped to 4 lines), rotating badge text overlapping, section gutters missing (listings/about/visit sat on the page edge), tabs and listing buttons wrapping, feature title colliding with price.
- Slide: lower tiles were washed out → stronger shade, shorter titles, added a 2-fact row to fill the about column.

## 2. design:ux-copy (§3)
- One term per thing: nav "Rentals" → "Homes to rent" (matches tabs/tile); "Get a valuation" → "Book a valuation" (all valuation CTAs say "Book … valuation").
- Supporting lines cut to ≤ 14 words (process, about, CTA). "What sellers say" → "Sellers on Keyline". No banned formulas, no "Learn more"; all CTAs verb-led; fee prices show units (of the selling price / of the monthly rent, + VAT).

## 3. design:accessibility-review (tools/a11y_check.py)
- First run: 0 contrast failures, 1 target fail (nav phone link 19px) → min-height 44px. Final: 0 failures.
- Eye check: nav glass made more opaque (0.58 → 0.72) and nav links set to full on-dark colour over the bright photo; listing/thumb labels sit on glass chips; feature listing text on a bottom scrim.
- Form now uses real <input>s with <label for>, a <button>, and a labelled form; decorative counter/badge/giant word are aria-hidden; photo divs have role="img" + aria-label.

## 4. design:design-system (audit)
- SEO: one H1 "Estate agents in Cape Town"; subline with second keyword + price fact (commission from 5% + VAT); title "Estate agents in Cape Town | Keyline Properties" (47 chars); meta description 157 chars; H2s carry keywords (Homes for sale in Cape Town, Estate agent fees in Cape Town).
- Tokens: no hex/rgba in rules after :root (mask #000 → var(--ink); glow rgba → --acc-soft; map SVG strokes → var()). Fonts: Anton, Schibsted, Instrument Serif only. Gutter 64px, sections 104–112px.
- Must-haves: nav CTA, primary CTA repeated in the form, WhatsApp button (hero + CTA), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
