# Design review: 2026-12-02-monitor-safari-lodge (Thornveld Safari Lodge)

Choices (design:design-system, extend/pick): layout `centered-magazine` (first use; last 4 were editorial-split, bento, inset-card, split-screen), sections panorama-strip → zigzag-rows → horizontal-timeline → pricing-glass (board 07) → testimonial-carousel → faq-glow (board 09) → giant-type-cta, font `mixed` (bold Schibsted + Instrument Serif italic accent; prev serif), shape `round` (28/20px + full pills; prev soft), mode `dark` (dusk plum-black throughout; prev light). Accent dusk violet #B9A2FF with amber #F2B66D as --acc-2; new vs the last 3 accents (brass, lime, crimson). Monitor frame: blurred pool-sunset photo, violet DM pill.
Boards: hero = 03 (lion on a matching black ground, italic "Sleep where the lions call." over a bold H1 with a full stop, 02/04 counter, outline arrows, dot pagination, logo + accent dot) + 01 (glass pill nav with underline, violet glow behind the lion, toggle CTA with round calendar knob, rotating-text badge, vertical indicators) + 04 (giant THORNVELD behind the subject, corner labels, glass feature card + stat card with avatar stack). Previous post used 06. Sections: pricing 07, FAQ 09.
Inspiration: siteinspire had no hospitality/lodge site this run (hotels category returned no listing). Borrowed only the upright + italic headline pairing mood from Chambres d'Amis (https://www.siteinspire.com/website/13657-chambres-damis).

## 1. design:design-critique
- recent_sites sheet: the only centred hero with a central subject (the other 4 are left copy / right subject or inset card), the only panorama strip and zig-zag rows. Nearest overlaps: architect's horizontal timeline (here 6 time-stamped stops with icons, different order) and construction's featured-middle price columns (here glass cards over a giant word). Not alike at a glance.
- Fixed: rotating badge clipped the subline → moved below it; lion sat below the monitor crop → hero tightened (H1 76→72px, giant word and subject up 90px, hero 1040→960px); Family Villa unit wrapped → units on their own line under every price; ghost words raised to 12–20% so they read.

## 2. design:ux-copy
- One term: "Check your dates" everywhere (nav, hero toggle, row 04, final CTA; plan buttons "Check Tented/Kraal/Villa dates"). "WhatsApp the lodge" both times.
- Fixed: Kraal row showed the Tented price → row made generic ("Suites that open onto the bush", from R8,200). Room count made consistent ("four suites and a villa", 12 guests). Four supporting lines cut to ≤14 words; labels cut to ≤3 words ("Daily rhythm", "Book your stay"). Every price has a unit (/ person / night, / villa / night, per vehicle). No banned heading formulas.

## 3. design:accessibility-review
- tools/a11y_check.py: 0 contrast failures, no text <13px, no targets <44px. One failure on the first run (decorative "RATES", 1.45:1) → made CSS-generated (::before) as §5 asks.
- Check by eye: nav and hero cards on dark glass; strip captions on a bottom shade; plan cards are glass over a near-black page; CTA text on a 55–85% dark scrim. All readable.

## 4. design:design-system (audit)
- §5 SEO: one H1 "Private game lodge in the Greater Kruger."; eyebrow "Thornveld Safari Lodge · Private game lodge, Greater Kruger"; subline 19 words with "from R8,200 per person per night"; title "Private Game Lodge in the Greater Kruger | Thornveld" (52); meta description 158 chars; nav uses service words; H2s carry "safari lodge … Greater Kruger"; giant words aria-hidden.
- Tokens: all colours in :root; fixed 2 raw #000 masks and an inline gradient → --mask, --shade-cta. Local fonts only. Gutter 64px, sections 120px (CTA band was 130 → 120). Must-haves: nav CTA, end CTA, WhatsApp (hero + end), Rand prices, "Concept by CAAS Studios". Queue item records layout, sections, font, shape, mode, ui_ref.
