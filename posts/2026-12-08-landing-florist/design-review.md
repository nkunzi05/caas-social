# Design review: 2026-12-08-landing-florist (Petal & Stem)

Picks (design:design-system): layout `editorial-split` (not in the last 4: type-giant, inset-card, split-screen, centered-magazine). Sections: numbered list rows (bouquets) → photo + facts → one big pull quote → menu-style typographic price list (weddings) → coverflow gallery (board 10) → split form CTA. Font `serif` (prev condensed), shape `soft` (prev sharp), mode `light` (prev tinted). Frame `pal-blush` (last 3: sky, forest, sand). Accent berry #A3245A with a pink #F08CB4 for dark grounds (last accents: #FFD23F, #3CC4B2, #E2603A). Hero ui_ref 03+01+06: paper copy column (italic accent line over the serif H1 with a full stop, 02/04 counter) beside a dark stage where the bouquet photo sits on its own black ground, blended (lighten) over a big berry circle plus a small outline circle (06), with a floating dark pill nav with accent underline, toggle CTA with round knob, rotating badge and vertical indicators (01), and 01—03 progress line plus outline arrows.
Photos: new free-Unsplash `stock/florist/` set (8 photos via the workflow). The 08:00 scheduled run could not open Unsplash (fetch approval unanswered); finished in a live session later the same day.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- At a glance it differs from all 4: the only light editorial hero (copy on paper, photo in a dark card), and new section types for the feed (numbered rows with thumbnails, dotted price menu, coverflow). No shared section order.
- Fixed: hero overflowed 820px (2-line italic + 3-line H1 clipped the counter line) → italic cut to "Picked at 5am.", H1 shortened to 2 lines. Rotating badge: inner arrow icon inherited the 128px svg size and the text overlapped itself → scoped the selector, shortened the ring text.
- Nav glass read muddy mauve-grey over paper → solid dark pill with a berry glow. Two H2s orphaned their last word → line break before the italic accent.

## 2. design:ux-copy (§3)
- One term per thing: nav "Order flowers" → "Order a bouquet" (matches hero, form button, slide).
- "Send sympathy" → "Send sympathy flowers". Studio lead cut from 21 to 13 words. Hero meta line shortened.
- No banned formulas, no "Learn more"; every CTA verb-led; prices carry units (from, per week, each, / table).

## 3. design:accessibility-review (tools/a11y_check.py)
- First run: 0 contrast failures; SMALL 12px (badge ring text) → 13px; TARGET 39px (logo link) → 44px min-height. Final: 0 failures, no small text, no small targets.
- Gallery prev/order controls changed from bare <a> to labelled <button>s. Form fields use wrapping <label>s; decorative badge, counter, progress and coverflow are aria-hidden; photo divs carry role="img" + aria-label.
- Eye check: nav text on solid dark; hero card and wedding caption on dark glass/scrim; gallery bar on dark ground; slide tiles under a top+bottom shade.

## 4. design:design-system (audit)
- SEO: one H1 "Flower delivery in Cape Town"; eyebrow "Petal & Stem · Florist in Cape Town"; subline adds "florist", "wedding and sympathy flowers" and "bouquets from R450"; title "Florist in Cape Town | Petal & Stem" (35 chars); meta description 150 chars; H2s carry keywords (Bouquets delivered in Cape Town, Wedding flower prices in Cape Town).
- Tokens: no hex or rgba in rules after :root. Fonts: Instrument Serif + Schibsted Grotesk only. Gutter 64px, sections 104–112px.
- Must-haves: nav CTA, primary CTA repeated in the order form, WhatsApp (hero + order section), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
