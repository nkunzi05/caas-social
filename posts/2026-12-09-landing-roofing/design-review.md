# Design review: 2026-12-09-landing-roofing (Summit Roofing)

Picks (design:design-system): layout `bento` (not in the last 4: split-screen, inset-card, type-giant, editorial-split). Sections: trust strip → bento services → glow pricing cards (board 08) → 3 big-number steps → review cards → FAQ glow rows (board 09) → split CTA with a short form. Font `condensed` (Anton caps + Schibsted, Instrument Serif italic accent; prev serif), shape `round` (28px tiles, full pills; prev soft), mode `tinted` (pale hi-vis lime page; prev light). Frame `pal-midnight` (last 3: forest, sky, blush; dark frame due). Accent hi-vis lime #C6F432 with a cobalt glow (last accents #A3245A, #FFD23F, #3CC4B2). Hero ui_ref 03+01+05: dark cobalt-gradient stage tile with the roofer masked into the glow, italic "Dry before winter." over a stepped Anton H1 ending in a full stop, vertical 01/07 progress pill (05), floating dark pill nav with lime underline, toggle CTA with round knob, rotating guarantee badge (01). Photos: existing free-Unsplash `stock/roofing/` set (6 photos), reused per RUNBOOK.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- At a glance it differs from all 4: the only bento hero (stage + rating + badge + slot tiles), the only tinted lime page, and a bento services grid instead of rows or 3 cards. No shared section order.
- Fixed: nav CTA wrapped into a blob and widened the page to 1567px (class `.cta` clashed with the CTA section) → renamed `.navcta`, nav nowrap, phone number replaced by "Storm line 24/7". Hero photo used a luminosity blend (purple wash) and sat under the H1 → photo narrowed to the right 380px with a radial mask and a glow halo, H1 70→62px. Rating tile had dead space → added a 5★/4★ bar breakdown. Ring text overlapped itself → textLength fit. CTA H2 orphaned "TOWN" → shorter heading.

## 2. design:ux-copy (§3)
- "From leak to guarantee in three visits" used the banned "From A to B" formula and was inaccurate → "Three steps to a dry roof in Cape Town".
- Guarantee claim contradicted pricing ("on every job" vs 2-year repair guarantee) → "10-year guarantee on new work" everywhere (trust strip, badge, steps).
- One term per thing: leak repair priced "per leak" in both services and pricing; primary CTA is "Book a free inspection" in nav, hero, pricing, CTA band, form and slide. "See all prices" → "See roofing prices"; slide "Get a quote" → "Get a torch-on quote".
- Supporting lines trimmed to ≤14 words (services lead, process lead, leak tile, CTA band). Units on every price (/ m², per leak, each, / m, from).

## 3. design:accessibility-review (tools/a11y_check.py)
- First run: 3 FAIL (decorative 150px step numerals 01–03 at 1.2:1) → moved to CSS `content: attr(data-n)`, aria-hidden. Final: 0 contrast failures, no text under 13px, no targets under 44px.
- FAQ questions changed from divs to `<button aria-expanded>`. Photo tiles carry role="img" + aria-label; badge, progress pill and numerals are aria-hidden; star rows have aria-labels.
- Eye check: hero copy sits on the dark side of the gradient stage; photo tile labels/captions under a top+bottom scrim or dark glass; FAQ rows and pricing on solid dark; CTA photo under scrim.

## 4. design:design-system (audit)
- SEO: one H1 "Roof repairs & waterproofing in Cape Town."; eyebrow "Summit Roofing · Roofer in Cape Town"; subline adds "roof leaks", "torch-on" and "free roof inspection in 48 hours"; title "Roof Repairs in Cape Town | Summit Roofing" (42 chars); meta description 155 chars; H2s carry keywords (Roof repairs and waterproofing in Cape Town, Roofing prices in Cape Town). Nav uses service words.
- Tokens: no hex or rgba in rules after :root. Fonts: Anton, Schibsted Grotesk, Instrument Serif only. Gutter 56px, sections 110px.
- Must-haves: nav CTA, primary CTA repeated in the CTA band and form, WhatsApp (hero, FAQ, CTA band), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
