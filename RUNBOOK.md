# CAAS Studios daily Reel runbook: FAQ and myth-busting tips

**Changed 2026-12-15 (Prosper): "we need to change this immediately".** Website-scroll Reels are stopped. Every day is now a short animated tip that answers a question business owners ask about websites. No filming and no face. Since 2026-12-15 each Reel has a voice-over in Prosper's own ElevenLabs voice explaining what's on screen, over amapiano-style music.
**Purpose: leads for CAAS Studios.** Local small-business owners should end up on WhatsApp. Followers come second.
Old website steps: `RUNBOOK-websites.md` (paused, don't follow).

## 1. Setup and guard
- Clone or pull `main`. Playwright, Pillow and ffmpeg are needed.
- **Posting goes through Composio** (Prosper, 2026-12-15: Metricool's plan only allows 30 posts a month). Metricool is the backup. Load `COMPOSIO_SEARCH_TOOLS`, `COMPOSIO_MANAGE_CONNECTIONS` and `COMPOSIO_MULTI_EXECUTE_TOOL` with ToolSearch, and start with one search to get a session id.
- `COMPOSIO_MANAGE_CONNECTIONS` action `list` for `instagram` and `facebook`: which are ACTIVE? The Instagram account must be prosper.builds.
- **Never post twice to one network on one day.** Instagram: `INSTAGRAM_GET_IG_USER_MEDIA` (`ig_user_id: "me"`, `since` = today 00:00 SAST as Unix seconds), plus Metricool `getScheduledPosts` (7037975) for anything non-draft today. Facebook: check the Page's videos from today if connected. If today's post is already out everywhere, tell Prosper and stop.

## 1b. Learn before you make (every run, added 2026-12-26)
Prosper, 2026-12-26: "keep improving every post… improve the hooks… find inspiration on what is trending." Each Reel must be built from what the last ones taught us.
1. `INSTAGRAM_GET_IG_USER_MEDIA` (`ig_user_id: "me"`, `limit: 15`, fields `id,caption,timestamp,like_count,comments_count,insights.metric(reach,views,ig_reels_avg_watch_time,reels_skip_rate,saved,shares)`). If the result is saved to the Composio sandbox, read it with `COMPOSIO_REMOTE_BASH_TOOL`. Also `FACEBOOK_GET_PAGE_VIDEOS` for views. Update the rows in `content/scoreboard.md` for the last 7 posts and add any missing post, including ones Prosper made himself.
2. Read `content/learnings.md`. Three days after a post, fill in the result of its experiment, then add, change or strike a rule if the last 7 posts support it.
3. Pick the topic from the queue (step 2), but you may take a later `todo` item if learnings.md says that kind of hook is working better. Say why in the commit message.
4. Choose **one** experiment for this post (one change only, e.g. a money-loss hook, a shorter 12 s cut, a side-by-side first frame, a share prompt in the last scene) and add a row to the experiment log.
5. Write 5 hooks, score them with the checklist in learnings.md, save them to `hooks.txt` in the post folder, and use the best one even if it differs from the queue's `hook`. Only a hook scoring 4 or 5.
6. **Mondays:** do a web search for this week's Instagram Reel trends and formats, add the ones that work without a face or copyrighted audio to the Trends section, and refresh the benchmarks.
Be honest about the numbers: never report growth that isn't there, and never call one post's result a trend.

## 2. Pick the topic
First `"status": "todo"` in `content/queue.json` → `queue`. One item per run. Ignore the `paused` list. Never repeat a `posted` item.
Post folder: `posts/<YYYY-MM-DD>-tip-<slug>`.
- `"prebuilt"`: copy that folder's files, change `../../../` to `../../` in motion.html, look at the frames. Follow the item's `prebuilt_note` if it says something is left to do. Otherwise, if the folder has `timing.json`, its reel.mp4 is finished, voice included: don't re-render, go to step 6 (its captions are written too).
- If this item's folder already exists with a reel.mp4 (an earlier run stopped midway), reuse it.

## 3. Write it
Each item has the `question`, a `hook` and the `answer` points. Read `content/facts.md`: anything about CAAS Studios must match it. General claims must be true and modest ("easy to miss", not "invisible"). Never invent statistics, results, reviews or offers.
Plan 4–5 scenes in **12–16 seconds**: hook → one or two points → the fix or straight answer → CTA. One idea per scene, headline of 7 words or fewer. Plain South African English, words a plumber or salon owner uses; no jargon without explaining it.

## 4. Build `motion.html`
Reference for quality and structure: `posts/_examples/07-tip/motion.html` (solid colour panels that slide over each other, huge Schibsted Grotesk headlines, one real UI visual per scene). Uses `brand/motion.css` + `brand/motion.js`. Render with `tools/motion.py`.
- **First frame:** the hook is readable at 0.0 s and something is already moving. No logo intro, no fade from black. About 80% of viewers were leaving within 3 s.
- **Show it, don't just say it:** each scene has a visual that proves the line (a search, a WhatsApp chat, a price list, a calendar, a browser bar). Not only text on a background.
- **Sizes:** hook 150–190px, headlines 110–140px, all other text ≥ 30px. Keep content between y 230 and y 1600, and x 80 to 1000, so Instagram's buttons and caption don't cover it.
- **Vary it:** don't reuse the previous post's hook colour or the same scene visuals. Rotate hook panels through lime, ink, paper, lilac and the red `--bad` (dark text on lime, paper, lilac and red).
- Invented example businesses only. No real logos, including Facebook, Google and WhatsApp logos.
- **Last scene (about 3 s):** "Need a website?" or a line that fits the topic, "WhatsApp Prosper 079 670 9827" large, then "Or comment <KEYWORD> and we'll send you …".
- **Music:** `amapiano` (a South African groove made from scratch in tools/music.py; Prosper asked for a change on 2026-12-15). Don't go back to `upbeat`. Never use copyrighted or trending songs.
- Check stills first: `python3 tools/motion.py posts/<id> --stills 0,1.5,… --out <scratch>` at every scene, and Read them. Fix overlaps, clipped words, empty screens and anything too brief to read (allow about 0.3 s per word).
- Render: `python3 tools/motion.py posts/<id> --music amapiano --cover <time the full hook is showing>`. Check that it has an audio stream. Copy `reel-cover.jpg` to `slide1.jpg` (another scheduled task links to it).

## 4b. Voice-over (Prosper's ElevenLabs voice)
1. Write `script.json`: one spoken line per scene with that scene's `page_start` and `page_end` (see `posts/_examples/07-tip/script.json`). Say what the scene shows in natural spoken words, first person as Prosper. About 40–50 words in total, so the Reel stays at 20 s or less. Spell things the way they should be said ("two thousand nine hundred and ninety-eight rand"). Don't read out the phone number; say "WhatsApp me".
2. In Composio, check that his own `elevenlabs` account is ACTIVE (`COMPOSIO_MANAGE_CONNECTIONS` action `list`; the "instant account" is not his). His cloned voice is "Prosper (my voice)", `voice_id: aWlEa0MX6OHu7UCG2Rx3` (checked 2026-12-15; KIT was only the name of an API key). Pass his account in every call: use the one with alias `kit-voice` (the older `prosper-voice` connection holds a key ID instead of a key and always fails).
3. **Entertaining, and a different tone for every Reel** (Prosper, 2026-12-15: "use my voice however with the entertaining tone", then "Vary the tone for every Reel"). Use the item's `tone`; if it has none, pick the one that fits the topic best and wasn't used in the last 4 Reels (`tone` on the items in `done`). The tone changes the wording, the tags and the pace, not only the delivery. Never open with the same joke or catchphrase as a recent Reel ("No, man!" was used on 15 Dec).
   | tone | sounds like | tags to try |
   |---|---|---|
   | `disbelief` | can't believe people put up with this | `[in disbelief]` `[laughs]` |
   | `straight-talker` | a friend who tells you the real price, no fuss | `[confidently]` `[matter-of-fact]` |
   | `detective` | working out a small mystery, then the reveal | `[whispers]` `[curious]` `[surprised]` |
   | `teasing` | playful, poking fun at a habit we all have | `[playfully]` `[chuckles]` |
   | `urgent-friend` | "stop what you're doing and check this" | `[urgently]` `[seriously]` |
   | `storyteller` | a tiny story about an invented owner | `[warmly]` `[pauses]` `[laughs]` |
   | `hype` | match-day commentator counting it down | `[excited]` `[shouting]` (one line at most) |
   | `calm-expert` | relaxed, dry humour, knows the answer | `[calmly]` `[sighs]` |
   Facts stay exact, nobody gets insulted, and it must still sound like Prosper.
   `ELEVENLABS_TEXT_TO_SPEECH` once **per line**, `model_id: "eleven_v4"`, `mp3_44100_128`, stability 0.5, similarity_boost 0.8, with one or two tags at the start or where the feeling changes. No `<break>` tags with v4. Keep tags out of script.json. Generate only when the script is final: it uses his credits.
4. **Fetch through GitHub** (Prosper approved this on 2026-12-15; the workspace can't reach the audio host). Commit and push the post folder with `script.json`, and replace the non-comment lines in `content/voice-requests.txt` with one line per clip: `posts/<id>/voice/line-1.mp3 <the s3url>`, and so on. The "Fetch voice clips" workflow commits them within about a minute: `git pull` every 10 s for up to 4 minutes. Links last an hour. It skips files that already exist, so use new names for a retake. Only use this job for his voice-over audio.
5. `python3 tools/voice.py posts/<id> clean`, then `plan` (about 20 s in total). A clip much longer than its words need may be reading the tag aloud: redo that line without it. Then time the key visual moments in motion.html to the words (see `posts/_prebuilt/how-long`: the strike lands on "No, man!" and the ticks on each item), render with `tools/motion.py`, then `python3 tools/voice.py posts/<id> mix`. Check the audio stream and that no line is cut off.
- **Never use any other voice.** If his account isn't connected, the voice isn't found, or the download is blocked, publish the Reel with music only and tell Prosper in one line what is missing.
- Never write an API key into this repo (it is public), a caption or a message.

## 5. Write three texts
- `caption.txt` (Instagram): the hook, 2–3 short lines that answer the question, then "WhatsApp Prosper on 079 670 9827, or comment <KEYWORD>…", then 5–7 hashtags mixing #smallbusinesssa #capetownbusiness #webdesignsouthafrica with topic tags.
- `caption-facebook.txt`: the same, but with the tappable link https://wa.me/27796709827 and at most 3 hashtags.
- `group-post.txt`: for Prosper to paste into local Facebook groups. Written as him: a useful tip or a question, no link, no price, no hard sell, under 90 words. Meta doesn't let tools post in groups, so he does this one himself.

## 6. Commit, push, publish
Mark the item `posted` with `"post"`, `"type": "reel"`, `"hook"`, `"hook_colour"`, `"tone"`, move it to `done`, commit and push to main. The push must succeed first. Wait until the raw.githubusercontent.com reel.mp4 URL returns 200.
**Instagram (Composio)**. It publishes straight away, so don't call publish before 10:00 SAST; peak is 10:00–11:00.
1. `INSTAGRAM_POST_IG_USER_MEDIA`: `ig_user_id: "me"`, `media_type: "REELS"`, `video_url` = the raw reel.mp4 URL, `cover_url` = the raw reel-cover.jpg URL, `share_to_feed: true`, `caption` = caption.txt. If `"me"` is refused, use 17841434383444752.
   **Write hashtags with a plain `#`. Ignore the tool's advice to send `%23`:** on 12 Dec that put a literal "%23SmallBusiness…" in the live caption.
2. `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` with the returned id as `creation_id`, `max_wait_seconds: 180`.
3. `INSTAGRAM_GET_IG_MEDIA`: check the caption reads correctly and save the permalink.

**Facebook Page (Composio)**, only if ACTIVE: `FACEBOOK_LIST_MANAGED_PAGES` with `fields: "id,name"` (never print access tokens). Use Prosper's Page **CAAS Enterprises**, `page_id: 1104044669462559` (connected 2026-12-15; the only Page on his account). If that id is missing from the list, don't post to another Page; tell Prosper. Then `FACEBOOK_CREATE_VIDEO_POST`: `page_id`, `file_url` = the raw reel.mp4 URL, `description` = caption-facebook.txt, `title` = the hook, `published: true`.

**If a publish call errors or times out**, list today's media first: it may have gone out. Only if it isn't there, retry once, then use the backup.
**Backup (Metricool)**: `createScheduledPost`, blogId 7037975, Africa/Johannesburg, now + 5 min, `autoPublish: true`, `draft: false`, `instagramData {"type":"REEL","showReelOnFeed":true}`, `videoCoverMilliseconds` = the cover time. Tell Prosper the backup was used.
If Facebook isn't connected, post to Instagram and tell Prosper in one line that Facebook still needs connecting (make a fresh link with `COMPOSIO_MANAGE_CONNECTIONS` action `add`; links expire in 10 minutes, so also say he can do it at https://dashboard.composio.dev).
Save the media ids and permalinks on the queue item and push.

## 7. Report
Send Prosper reel-cover.jpg and reel.mp4, and one short message: the topic, the tone, where it was posted, today's experiment, one line on how yesterday's Reel is doing against the benchmark (reach, skip rate), and the full group-post.txt text ready to paste.
**Mondays:** add followers vs last week and, for the past week's Reels, reach, average watch time and skip rate (`INSTAGRAM_GET_IG_MEDIA_INSIGHTS`: reach, ig_reels_avg_watch_time in ms, reels_skip_rate), against the old website Reels: about 12 people reached, 3.7 s watched, 80% skipped. Name the best topic and hook, move similar questions up the queue, and say in one line which rule in learnings.md changed this week. Ask how many WhatsApp leads came in.
If fewer than 7 `todo` items are left, add 14 more questions owners ask (pricing, time, Google, ownership, WhatsApp, trust, DIY, social media), without repeating `done`.
If something blocks you, don't publish a half-finished Reel: tell Prosper what failed and how to fix it.
