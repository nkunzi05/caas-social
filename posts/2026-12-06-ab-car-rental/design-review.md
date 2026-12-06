# Design review: 2026-12-06-ab-car-rental (Coastline Rentals)

Picks (design:design-system): layout `type-giant` (not in the last 4: editorial-split, centered-magazine, split-screen, inset-card). Sections: marquee ticker → horizontal fleet scroller (featured SUV card dark) → big-number facts → step rows beside a key-handover photo → FAQ glow (board 09) → one big testimonial → giant-type CTA. Font `condensed` (prev serif), shape `sharp` (prev soft), mode `tinted` (prev light). Accent road-sign yellow #FFD23F on navy #0A1220 (new; last 3 accents teal, orange, violet). Frame `pal-sky` (last 3: forest, sand, none/cloud; light frame, dark one was last post). Hero ui_ref 03+01+04: giant "COASTLINE" behind the masked road photo.
Photos: 7 new free-Unsplash photos via the Fetch stock photos workflow (`stock/car-rental/`). The search page needed a web search first to surface photo URLs.

## 1. design:design-critique (vs last 4 via tools/recent_sites.py)
- At a glance it's the only hero with a full-width giant word behind the subject plus a yellow marquee band; no grid/section order matches the last 4.
- First render: the giant word was hidden behind the copy and card → moved it to its own band under the nav (300px, more opaque), dropped copy and B card below it, hero 1000px.
- Fleet crops showed a "Surf Outpost" sign and Japanese road text → re-cropped both. Slide A photo also had the sign → swapped A to the winding-road photo, B to the moody SUV photo (matches the site's B card).
- Tail order testimonial → FAQ → giant CTA repeated the safari site → swapped to FAQ → testimonial → CTA.
- FAQ italic "reserve" was dark-gold on navy → accent yellow.

## 2. design:ux-copy (§3)
- One verb for the main action everywhere: "Reserve" (nav, hero toggle, B card, fleet, CTA, slide). Fleet buttons now name the car: "Reserve hatchback / SUV / 7-seater / weekly".
- "Long trip / Garden Route" card was vague → "Weekly rate · 7 days or more" with R480 / day.
- Label "Why drivers come back" (4 words) → "Why drivers return". H2 "Book a car… in three steps" → "Airport car hire in three steps" (keeps one verb). Prices all carry units (/ day, a day extra, deposit).

## 3. design:accessibility-review (tools/a11y_check.py)
- First run: 1 contrast fail (slide A star #F5A524 on white, 2.0:1) → darker amber; 1 small-text flag (rotating badge 11.5px) → 13px. Final: 0 failures.
- Eye check: hero copy on solid navy; B-card text on top/bottom shade + glass panel; quote on a left-to-right navy scrim; ticker/giant words aria-hidden; photo divs role="img" + aria-label.

## 4. design:design-system (audit)
- SEO: one H1 "Car hire in Cape Town."; subline with second keyword "airport car rental" + price (from R395 a day); title "Car Hire in Cape Town | Coastline Rentals" (41 chars); meta description 154 chars (was 161, trimmed); H2s "Car hire prices in Cape Town", "Airport car hire in three steps", "Reserve a car in Cape Town this week".
- Tokens: no hex values after :root. Fonts: Anton + Instrument Serif + Schibsted only. Gutter 64px, sections 104–112px.
- Must-haves: nav CTA, CTA repeated at the end, WhatsApp (hero knob + CTA), Rand prices, footer "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode.
