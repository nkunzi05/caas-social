# Design review: 2026-12-12-landing-plumber (FlowRight Plumbing)

Picks (design:design-system, extend): layout `split-screen` (not in the last 4: editorial-split, bento, dark-mono, inset-card). Sections: fixed-price list (typographic rows, Rand + units) → service-area map (dark, suburb ETA chips, 24/7 hours card) → four giant-number process → review split + cert badges → photo CTA band. Font `mixed` (bold Schibsted + Instrument Serif italic accents; prev serif), shape `sharp` (4px; prev round), mode `light` (prev two tinted). Frame `pal-espresso` (dark frame due; last 3: midnight, sand, sage). Accent signal red #C42019 on charcoal #111316 with #FF8075 for dark grounds (last accents: lime, orange, violet). Hero ui_ref 03+01+05: solid red copy panel with italic "Burst pipe at 2am?" over the bold H1 with a full stop, 02/04 counter, dot pagination, logo letter + dot (03); floating glass pill nav with accent underline, toggle CTA with round knob, rotating-text badge (01); photo collage on a red→plum gradient slab with glow, vertical 01/07 progress pill, glass ETA tile (05).
Photos: existing free-Unsplash `stock/plumber/` set (4) + `stock/cleaning/kitchen.jpg` for the CTA band. This run could not open Unsplash (fetch approval unanswered), so no new photos were requested; the layout was planned around 5 photos.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- First render's hero put the cut-out plumber on a big accent circle: same composition as the florist and salon heroes (circle behind subject). Rebuilt the stage as a board-05 collage (gradient slab + main photo with a soft bottom mask + two framed photos), so no circle hero repeats.
- Rest of the page differs from all 4: only solid-colour split hero in the feed, and new section types (dotted price rows, area map with ETA chips, giant numbered steps). No shared section order.
- Fixed: rotating badge clipped at the panel seam → moved inside the stage; progress pill overlapped the lower photo → collage nudged left; "PIRB-registered plumbers" line crowded the ETA tile → removed (it's in the cert row).

## 2. design:ux-copy (§3)
- "From leak to fixed in four steps" used the banned "From A to B" formula → "A dry floor in four steps".
- One term per thing: nav "Call a plumber" → "Call a plumber now" (matches hero + CTA band); geysers named "fitted/swap/new" → "geyser replacement" everywhere; slide button → "Book a new geyser" (also stopped it wrapping).
- Area lead (15 words) and CTA subline (17) cut to 13 each. All CTAs verb-led; every price has a unit (from, per hour, call-out).

## 3. design:accessibility-review (tools/a11y_check.py)
- First run: 1 FAIL, "02/04" counter dark on red 3.16:1 → white (passes). Final: 0 contrast failures, no text under 13px, no pills under 44px.
- Decorative hero arrows were focusable links inside aria-hidden → plain spans. Badge, dots, progress and map SVG are aria-hidden; photo divs carry role="img" + aria-label; stars are aria-hidden next to a text rating.
- Eye check: nav on dark glass; ETA tile and map labels on glass chips; badge on a solid dark disc; price-photo caption on a scrim; CTA copy over a solid→scrim gradient; slide tiles under top+bottom shade.

## 4. design:design-system (audit)
- SEO: one H1 "Emergency plumber in Cape Town."; eyebrow "FlowRight Plumbing · Plumber in Cape Town"; subline adds "burst pipes, geysers and blocked drains" and "fixed call-out from R450"; title "Emergency plumber in Cape Town | FlowRight Plumbing" (51 chars); meta description 158 chars (trimmed from 162); H2s carry keywords ("Plumbing prices in Cape Town", "A plumber in your suburb within the hour"). Nav links are service words.
- Tokens: no hex or rgba in rules after :root (SVG fills switched to var() too). Fonts: Schibsted Grotesk + Instrument Serif only. Gutter 56px, sections 112px.
- Must-haves: nav CTA, primary CTA repeated in the CTA band, WhatsApp (hero + band), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
