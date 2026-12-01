# Design review: 2026-12-01-ab-tattoo (Black Needle)

Choices (design:design-system, pick): layout `editorial-split` (last 4: type-giant, split-screen, inset-card, bento), sections numbered-rows → pull-quote → menu-list prices → process-accordion → review-cards → booking-bar-cta, font `serif` (Instrument Serif display + Schibsted; prev condensed), shape `soft` (10–14px; prev sharp), mode `light` (bone paper page with an ink-black hero stage; prev tinted). Accent brass #D9A441 (text on paper uses --acc-deep #7A5414); new vs the last 3 accents (lime, crimson, cobalt). Frame `pal-midnight` (last 3: espresso, none, sage).
Boards: hero = 03 (subject on matching dark ground, italic accent over a bold line with a full stop, 02/04 counter, outline arrows, dot pagination, logo + accent dot) + 01 (glass pill nav with underline, glow behind subject, toggle CTA with round knob, rotating-text badge, vertical indicators) + 06 (duotone subject over a big brass circle, small circle cut by the edge, 01 —— 03 progress line). Previous post used 05.

## SEO hero (§5)
- H1 "Tattoo studio in Woodstock, Cape Town." (only H1). Eyebrow "Black Needle · Tattoo studio in Cape Town". Subline: custom fine-line, blackwork and cover-up tattoos; free consults, small pieces from R900.
- `<title>` "Tattoo Studio in Woodstock, Cape Town | Black Needle" (52 chars); meta description 155 chars. Nav uses style words. H2s: "Tattoo styles we book in Cape Town", "Tattoo prices in Cape Town", "Book a free tattoo consult in Woodstock". Badge/dots aria-hidden.

## 1. design:design-critique
- recent_sites sheet: no other recent site has a duotone subject on a circle, numbered style rows or a dark pill booking bar. Nearest is the boutique (serif on paper, typographic price list), but its hero is an inset photo card on crimson and its rhythm is product grid → letter → menu; here it's dark hero stage → numbered rows → pull quote → prices → dark accordion → reviews → dark booking bar. Not alike.
- Fixed: dot pagination sat under the B card → moved beside the arrows and the card shifted left. Rotating badge text ran into itself → tighter tracking. H1 broke as "Cape / Town." → explicit 3-line break. Slide B rating sat on a white glove → stronger top shade; slide A photo was murky → brighter right-arm photo.

## 2. design:ux-copy
- CTAs verb-led and specific: "Book a free consult" (one term: consult, everywhere), "Book this piece", "Book fine line / blackwork / realism / a cover-up". Prices always carry a unit (/ piece, / session, / day). No banned heading formulas; supporting lines ≤ 14 words.

## 3. design:accessibility-review
- tools/a11y_check.py: 0 contrast failures, no text < 13px, no targets < 44px (logo link raised to 48px; slide A star darkened to #8A5A00).
- Check by eye: hero copy on solid ink ground; nav on dark glass; B card text on solid dark body; process photo caption on a glass plate. All readable.

## 4. design:design-system (audit)
- All colours in `:root`; no raw hex in the rules. Local fonts only. Gutter 56px, sections 112px, radius 14/10 + pills. Must-haves: nav CTA, end CTA, WhatsApp (hero, B card, booking bar), Rand prices, "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode, ui_ref.
