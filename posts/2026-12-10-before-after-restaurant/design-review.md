# Design review: 2026-12-10-before-after-restaurant (Ember Kitchen)

Picks (design:design-system): layout `dark-mono` (not in the last 4: inset-card, type-giant, editorial-split, bento). Sections: menu tabs with a typographic steak price list → group-braai outline cards (featured first, accent outline) → one big testimonial → gallery coverflow (board 10) → hours + map → giant-type CTA. Font `mixed` (prev condensed), shape `sharp` (prev round), mode `dark` (prev tinted). Accent ember #FF6A2B on charcoal #120D0A (new; last accents lime, plum, yellow, teal). Frame `pal-sand` (last 3: sky, blush, midnight). Hero ui_ref 03+01+04 (prev 05, 06).
Photos: reused the existing free-Unsplash `stock/restaurant/` set (6 photos, fetched via the workflow earlier), per RUNBOOK step 3.3.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- Only fully dark site in the set; no light sections, hairline outline cards, sharp corners.
- First pass hero (giant word across the top, headline below, photo card right) read too close to Coastline Rentals' type-giant hero → moved EMBER to the bottom edge, cut off behind a soft-masked cut-out of the grill with an ember glow, copy top-left, badge top-right.
- Fixed: rotating badge rendered a stray oversized flame (svg selector too broad → `.badge > svg`); hard top edge on the hero photo (mask widened); giant word too dark to read; "Victoria Rd" map label under the directions button; chip crowding the hero CTAs (moved onto the photo). Phone: stage made taller to remove the empty gap above the CTA, giant word lightened.

## 2. design:ux-copy (§3)
- One term for the main action everywhere: "Book a table" (nav, hero, phone, CTA band). Group CTAs made specific: "Book the fire feast / Book backyard braai / Book the lamb spit".
- Cut two supporting lines to ≤ 14 words (menu intro, CTA band). Labels 1–2 words. Prices carry units (300g, / guest, from R165). No banned formulas, no "Learn more" (only the deliberate BEFORE phone has "Read More").

## 3. design:accessibility-review (tools/a11y_check.py)
- First run: 1 contrast/size fail (10px badge text on the phone) → badge enlarged, 13px text; 4 target fails (nav links 43px) → min-height 44px. Final: 0 failures.
- Eye check: nav on dark glass; hero copy on solid dark ground left of the masked photo; chip, menu caption and gallery bar on dark glass; map labels on a solid panel. Giant words, counter, arrows, badge aria-hidden; photo divs have role="img" + aria-label; "Most booked" chip has words.

## 4. design:design-system (audit)
- SEO: one H1 "Braai restaurant in Cape Town."; subline with second keywords (steaks, boerewors, lamb chops, Woodstock) + price (mains from R165); title "Braai restaurant in Cape Town | Ember Kitchen" (45 chars); meta description 157 chars; H2 "Steak & braai prices in Cape Town".
- Tokens: no hex in rules after :root (mask `#000` changed to `black`). Fonts: Schibsted + Instrument Serif italic + Anton only. Gutter 64px, sections 112–120px.
- Must-haves: nav CTA, CTA repeated in the giant-type band, WhatsApp (hero + CTA band), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
