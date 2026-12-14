# Design review: 2026-12-14-ab-electrician (LiveWire Electrical)

Picks (design:design-system): layout `type-giant` (not in the last 4: dark-mono, inset-card, split-screen, centered-magazine). Sections: marquee ticker → horizontal service scroller → three big numbers → pricing with giant word behind glass cards (board 07, featured middle card + weekday/after-hours toggle) → FAQ glow rows (board 09) → split CTA + giant-type "SWITCH ON" footer word. Font `condensed` (Anton + Schibsted; prev serif), shape `sharp` (2–4px; prev round), mode `light` (paper page with graphite hero/price/FAQ stage; prev tinted). Accent electric yellow #FFD21F with dark ink #14130E (last 3 accents teal, red, violet), graphite #101216. Frame `pal-sky` (last 3: sage, espresso, butter). Hero ui_ref 03+01+04: giant "LIVEWIRE" word in yellow ghost behind a soft-masked electrician portrait with a yellow glow, italic "switched on" over the bold H1 with a full stop, 01 / 05 counter, outline arrows, dots, logo letter + accent dot, floating glass nav with accent underline, toggle CTA with a WhatsApp knob, rotating "COC certified · Open 24/7" badge, vertical indicators, glass 45-min stat card with avatar stack, corner labels. Hero booking card = version B from slide1.
Photos: reused the existing free-Unsplash `stock/electrician/` set (8 photos, credits in stock/CREDITS.txt); no new downloads needed.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- At a glance it's the only giant-word hero, the only yellow marquee band, the only horizontal card scroller and the only big-number row; section order differs from all four.
- First render: the portrait read as a rectangle and covered the headline column → narrowed and re-masked it as a cut-out between the copy and the B card.
- Giant word was nearly invisible (graphite on graphite) → yellow ghost. Corner label collided with "switched on" → moved under the counter. Eyebrow wrapped → "LiveWire · Electrician in Cape Town". Stat card was clipped by the B card → moved left.
- The yellow H2 highlight covered the descenders of the line above → highlight is now its own inline block with a gap.
- Tried a yellow "PRICES" word behind the plans; it showed as stray yellow blocks between cards → back to a faint white ghost.

## 2. design:ux-copy (§3)
- One term per thing: "call-out" (nav, hero, B card, plan, CTA) and "backup power" (nav, service card, plan, marquee and FAQ; "inverter installs" / "backup system" renamed).
- Supporting lines cut to ≤ 14 words (services intro, FAQ side note, CTA line). "30 min labour" was vague → "30 min included" (slide + site).
- CTAs are verb-led and specific: "Book call-out", "Book a call-out today", "Book a COC test", "Get a backup quote", "Send a photo on WhatsApp". All prices carry units (/ call-out, / house, / install, per board, per point). Hero counter fixed to 05 services.

## 3. design:accessibility-review (tools/a11y_check.py)
- 0 contrast failures, no pills under 44px; the rotating badge was 12.5px → 13px, now no text under 13px.
- Outline plan buttons had a 16% border (WCAG 1.4.11) → border uses --on-dark-2.
- Eye check: nav on dark glass; hero copy on solid graphite; stat card on dark glass; B card text on top/bottom shade + glass panel; plan cards on dark glass; CTA photo caption on a bottom scrim; slide B on a gradient shade. Photo divs have role="img" + aria-label; giant words, marquee and badge are aria-hidden.

## 4. design:design-system (audit)
- SEO: one H1 "Electrician in Cape Town."; subline with second keywords (COC certificates, DB board upgrades, southern suburbs) + price (call-outs from R650); title "Electrician in Cape Town | LiveWire Electrical" (46 chars); meta description 157 chars; H2s "Electrical work in Cape Town", "Electrician prices in Cape Town", "Book an electrician in Cape Town".
- Tokens: no hex or rgba values after :root. Fonts: Anton, Schibsted Grotesk, Instrument Serif (italic accent) only. Gutter 56px, sections 104px.
- Must-haves: nav CTA, CTA repeated at the end, WhatsApp (hero knob, FAQ, CTA), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
