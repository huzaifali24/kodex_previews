# KodeX concept previews: how a daily campaign run uses this repo

Folders starting with `_` (`_tools/`, `_specs/`) are not published by GitHub Pages (Jekyll).
Everything else is public. Live URL of a preview: `https://huzaifali24.github.io/kodex_previews/<slug>/`

## Per-lead workflow

1. Write `_specs/<slug>.json` (format below) using only information the business has made public
   (its directory listing, Google profile or social page): name, services, area, hours, address,
   phone, email. Write the copy yourself, as a good copywriter would for that business, following the content discipline of the frontend-design-anchors skill: plain standard UI copy, no filler labels, no twee lines. Never copy
   their logo, photos, reviews or long text from those pages. Never invent facts (years in business,
   awards, prices, ratings, staff names, testimonials). If you don't know it, leave it out.
2. `python3 _tools/build.py _specs/<slug>.json` builds `<slug>/index.html`.
3. `python3 _tools/screenshot.py <slug>` writes `<slug>/preview.jpg`. Open it with Read and check it:
   banner visible, photos right for the business, no broken layout, text correct and in the right language.
   If a photo is wrong for the business, set `photos` in the spec (see below) and rebuild.
4. Commit and push all of the day's previews to `main` in ONE commit (`git pull --rebase` first;
   other campaigns push to the same repo). Then confirm each live URL loads with WebFetch (the shell
   cannot reach github.io). If WebFetch is unavailable or needs an approval nobody can give in an
   unattended run, use GitHub's own deployment status instead: run
   `gh api repos/huzaifali24/kodex_previews/pages/builds/latest --jq '.status,.commit'` until it
   shows `built` for your commit SHA (or check the latest github-pages deployment status is
   `success` for that SHA). A `built`/`success` status for your commit counts as live. Pages usually takes 1-3 minutes. Never send an email whose link is not live.
5. Email the business with `send_email` using both `text` and `html` bodies. The HTML shows the
   screenshot with a normal image tag pointing at the published file:
   `<a href="LIVE_URL"><img src="LIVE_URL/preview.jpg" width="560" alt="Preview of your website"></a>`.
   Never paste base64 image data into the email call.

## Rules that never change

- Never remove or weaken the "concept preview, not the official website" banner, the
  "photos are illustrative" note or the `noindex` tags. They keep a preview from passing as the
  business's real site.
- Slug: lowercase business name + town, hyphens only, e.g. `bloom-and-stem-leeds`.
- Takedown: if a business declines, opts out or asks for removal, delete `<slug>/` and
  `_specs/<slug>.json` in that day's commit.
- Expiry: delete any preview older than 30 days whose business has not replied positively.
- Paid client: their real site is built and hosted on their own domain; then delete the preview here.

## Spec format (`_specs/<slug>.json`)

Required:
- `anchor` (see above), `slug`, `lang` (`en`, `it`, `de`, `fr`, `fi`), `business_name`, `city` (town or area)
- `niche`: plain words like `florist`, `dog grooming`, `bakery`, `barber`, `hair salon`, `music school`,
  `dance school`, `tutoring`, `tailor`, `dry cleaning`, `cleaning service`, `physiotherapy`, `optician`,
  `funeral`, `cafe`. It picks the photo set (see `assets/photos/library.json` for the keys).
- `tagline`: the hero headline, 4-9 words, specific to them ("Hand-tied flowers for every Leeds occasion").
- `intro`: 1-2 sentences under the headline.
- `services`: 3-6 items of `{"title", "text"}` (`text` one sentence; optional `price` only if they publish it).
- `about`: 2-4 sentences, warm and concrete, from what is publicly known.

- `anchor`: the design direction, from the frontend-design-anchors skill. Pick ONE per business and
  lean unexpected (a Swiss florist or an Industrial bakery is more memorable than the safe pairing).
  Never mix two. Vary the anchor between leads so no two previews in a day look alike.
  - `swiss`: white, Helvetica, one accent, visible hairline grid, giant service numerals.
    `accent`: `red` | `orange` | `blue`.
  - `industrial`: black, IBM Plex Mono, one signal colour, 1px borders, mono photos, rows invert on hover.
    `accent`: `green` | `red` | `amber` | `lime`.
  - `organic`: sand surface, Fraunces + Epilogue, earth accent, rounded, grain, breathing hero photo.
    `accent`: `sage` | `clay` | `terracotta` | `ochre` | `moss`.
  - `lofi`: paper-yellow, Times/Helvetica/Courier colliding, taped rotated photo collage, halftone,
    riso-misregistered headlines. `accent`: `riso`.

Optional:
- `eyebrow` (small label above the headline; default the city), `highlights` (up to 4 short chips),
  `about_title`, `about_points` (up to 4 short lines), `services_title`, `services_intro`,
  `closing_title`, `closing_text`.
- `hours`: list of `[day(s), hours]`. `address`, `phone`, `email`, `whatsapp` (digits with country code),
  `map_query` (defaults to name + address).
- `photos`: override automatic choice with library file names, e.g.
  `{"hero": "florist/abc-1600.jpg", "about": "...", "closing": "...", "gallery": ["...", "..."]}`.
- `strings`: override any fixed label.

Site language = the language the business's own customers use (Italian in Italy, Finnish in Finland,
German/French/Italian in Switzerland by region, English in the US and UK). Swiss German: write "ss", never "ß".

## Photos

`assets/photos/<niche>/<id>-1600.jpg` (+ `-800.jpg`) are free Unsplash photos (Unsplash License: free for
commercial use, no attribution required). `library.json` lists them per niche. Photos without
identifiable faces were preferred, so no one can mistake a stock photo for the business's own staff.
The build picks a different combination per business automatically.

## Optional spec fields for website-revamp leads

A lead that already has a website (see "Optional track: website revamp" in each campaign doc) uses the
same spec and build, plus two optional fields that the build ignores:

- `"revamp": true`
- `"current_url"`: the address of their current site

Everything else is unchanged: write the copy yourself, never copy their logo, photos, reviews or long
text, keep the concept-preview banner and the `noindex` tags, and email only an address the business
published itself.

## LEAD SELECTION AND SAFETY RULES (set by Huzaifa/Claude on 2026-12-28; they OVERRIDE the daily-volume wording in any campaign prompt)

Why: over about 216 emails, about 6 percent bounced (12 percent in the week to 26 Dec, mostly Gmail "no such user"), and the replies so far came from shops with real walk-in or online customers. Quality beats volume.

Volume: send 3 new-lead emails a day (target), 2 acceptable, 1 or 0 only if nothing passed within the search budget if a third does not pass every check below. This replaces the "at least 3, target 5" floor. Never send a lead that fails a check just to reach 3. Follow-ups are unchanged.

Email address checks (all required, for every new lead):
1. Copy the address character by character from a page you loaded in THIS run (the business's own site, Google profile, active Facebook/Instagram page, or a chamber/directory page). Never guess, build or infer an address (no info@ or first-name guesses). Re-read the source once to confirm the spelling.
2. Add two fields to the spec (the build ignores them): `"email_source"` (the page URL) and `"activity_signal"` (one short factual line proving the business is active, e.g. "Facebook post 3 Dec 2026" or "Google reviews dated Nov 2026").
3. Skip the lead if the page says closed, moved or "no longer monitored", or if the address comes only from a directory page that is more than 12 months old. ACTIVITY SIGNAL (relaxed 2026-12-29 because unattended runs cannot open Facebook, Instagram or Google profiles, and 0 to 1 leads a day passed): any ONE dated sign inside the last 12 months that you can actually load is enough, namely a copyright or "updated" year of 2025 or 2026 on the business's own page, a post, news item or special dated in the last 12 months, hours or prices that mention 2026, a review or listing snapshot dated in the last 12 months (for example Birdeye, Yelp, a chamber directory), or a directory listing updated in 2025 or 2026. Record it in `activity_signal`. If the only evidence is a copyright year of 2024 or earlier, skip. Do not spend more than 12 searches or page checks per day looking for leads: if fewer than 2 qualify by then, send what passed and stop (the run must finish inside its 20-25 minute limit).
4. Before building, search INBOX for the address and its domain (a Returned mail or auto-reply naming it) and search INBOX.Sent for it. Skip anything that bounced, auto-replied "not monitored", opted out, or was already emailed.
5. Bounce breaker: in the replies step, count today's Returned-mail messages that name addresses emailed by YOUR region in the last 24 hours. If 2 or more, send at most 2 new emails today and double-check each source page; say so in the summary.

Lead preference (when choosing among qualifying leads): businesses that sell to the public or win jobs from local search and where one customer is worth a lot (trades such as plumbing, electrical, heating, roofing, landscaping, painting, cleaning, removals, auto repair and detailing; photographers, tutors, bookkeepers, shops with a real product range). Hobby-scale or seasonal sellers and businesses with no sign of recent customers come last. The evidence for niches is thin (2 interested replies in 216 emails), so keep a mix and record `niche` honestly.

Data minimisation for `_specs` (this repo is public): put only what the preview site itself shows from the business's own published details. No staff or owner names beyond what the business itself puts on its public page, no home addresses of sole traders (use the town only), no notes, no personal phone number unless the business publishes it as its business number, no reply text, no outreach status. On a decline, opt-out or closure, delete `<slug>/` and `_specs/<slug>.json` the same day (already required above).
