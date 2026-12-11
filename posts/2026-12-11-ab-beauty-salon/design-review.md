# Design review: 2026-12-11-ab-beauty-salon (Velvet Room)

Picks (design:design-system): layout `inset-card` (not in the last 4: type-giant, editorial-split, bento, dark-mono). Sections: treatment tabs → gallery masonry → founder quote → price comparison table (board 08 featured glow column + toggle) → horizontal timeline → split booking form. Font `serif` (prev mixed), shape `round` (prev sharp), mode `tinted` (pale lilac page; prev dark). Accent violet #6B3FD4 + lilac #C9B5FF on aubergine #150F1E (last 3 accents magenta, lime, orange). Frame `pal-sage` (last 3: blush, midnight, sand). Hero ui_ref 03+01+06: floating white pill nav above a rounded inset hero card, nails photo as a violet duotone inside a big accent circle, smaller circle cut by the card edge, italic "quietly polished" over the H1 with a full stop, 01 — 03 counter, dots, outline arrows, rotating "Book online · Walk-ins welcome" badge, toggle CTA with a WhatsApp knob.
Photos: 4 existing + 4 new free-Unsplash photos via the Fetch stock photos workflow (`stock/beauty-salon/`).

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- It's the only inset rounded hero card with the nav floating outside it, and the only duotone-circle subject.
- First order (trust strip → services → dark price band with toggle and highlighted middle) followed the roofing site → removed the trust strip and moved prices after the gallery and founder quote.
- The grey photo backdrop showed as a rectangle inside the circle → clipped the subject to the circle as a luminosity duotone and reframed it on the nails (it was hidden behind the B card).
- The subline ran onto the circle edge → narrowed it to 370px. The eyebrow wrapped → shortened it to "Nail salon in Cape Town".

## 2. design:ux-copy (§3)
- "Gel nails, done slowly." read like a long wait → "Gel nails that last three weeks."
- One term for the booking: "slot" (nav, hero, form, footer); cards say "Book gel mani" on slide and site; plan buttons name the plan ("Book Velvet ritual" instead of "Book the ritual").
- "Rooibos & shade" was vague → "Choose your shade". Price note rewritten: "Prices include VAT. Soak-off of our own gel is always free." All prices carry units (per visit, / month, / 75 min).

## 3. design:accessibility-review (tools/a11y_check.py)
- 0 contrast failures, no text under 13px, no pills under 44px, on every run.
- Eye check: hero copy sits on solid aubergine; B-card text on top/bottom shade + glass panel; gallery captions on a bottom scrim; hours on dark glass; slide B text on a gradient shade. Photo divs have role="img" + aria-label; the rotating badge and footer wordmark are aria-hidden.

## 4. design:design-system (audit)
- SEO: one H1 "Nail salon in Sea Point."; subline with a second keyword (BIAB, pedicures) + price (gel manicure from R320); title "Nail Salon in Sea Point, Cape Town | Velvet Room" (48 chars); meta description 157 chars; H2s "Nail salon prices in Sea Point", "Your first gel manicure in Sea Point", "Book a nail slot in Sea Point this week".
- Tokens: no hex or rgba values after :root (last glow shadow moved to --glow-sh). Fonts: Instrument Serif + Schibsted only. Gutter 64px, sections 104px.
- Must-haves: nav CTA, CTA repeated at the end (form + footer), WhatsApp (hero knob + form), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
