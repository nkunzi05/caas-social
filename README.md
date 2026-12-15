# caas-social

Automated Instagram content for **CAAS Studios** (@prosper.builds).

Every day at about 09:47 (Cape Town time) a scheduled Claude task takes the next question from `content/queue.json`, makes a 12–16 second animated tip Reel, and publishes it through Composio to Instagram (and Facebook once connected), with Metricool as backup. It also writes a short post for Prosper to paste into local Facebook groups.

Steps: [`RUNBOOK.md`](RUNBOOK.md). Prices and claims the videos may use: [`content/facts.md`](content/facts.md). Reference video: `posts/_examples/07-tip/`. The earlier website-scroll Reels are paused (`RUNBOOK-websites.md`).

To change what gets posted, edit `content/queue.json` — reorder, delete or add items.
This repo must stay **public**: Instagram and Facebook download the videos from here.
