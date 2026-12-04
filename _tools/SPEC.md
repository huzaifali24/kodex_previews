# KodeX concept previews: how a daily campaign run uses this repo

Folders starting with `_` (`_tools/`, `_specs/`) are not published by GitHub Pages (Jekyll).
Everything else is public. Live URL of a preview: `https://huzaifali24.github.io/kodex_previews/<slug>/`

## Per-lead workflow

1. Write `_specs/<slug>.json` (format below) using only information the business has made public
   (its directory listing, Google profile or social page): name, services, area, hours, address,
   phone, email. Write the copy yourself, as a good copywriter would for that business. Never copy
   their logo, photos, reviews or long text from those pages. Never invent facts (years in business,
   awards, prices, ratings, staff names, testimonials). If you don't know it, leave it out.
2. `python3 _tools/build.py _specs/<slug>.json` builds `<slug>/index.html`.
3. `python3 _tools/screenshot.py <slug>` writes `<slug>/preview.jpg`. Open it with Read and check it:
   banner visible, photos right for the business, no broken layout, text correct and in the right language.
   If a photo is wrong for the business, set `photos` in the spec (see below) and rebuild.
4. Commit and push all of the day's previews to `main` in ONE commit (`git pull --rebase` first;
   other campaigns push to the same repo). Then confirm each live URL loads with WebFetch (the shell
   cannot reach github.io). Pages usually takes 1-3 minutes. Never send an email whose link is not live.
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
- `slug`, `lang` (`en`, `it`, `de`, `fr`, `fi`), `business_name`, `city` (town or area)
- `niche`: plain words like `florist`, `dog grooming`, `bakery`, `barber`, `hair salon`, `music school`,
  `dance school`, `tutoring`, `tailor`, `dry cleaning`, `cleaning service`, `physiotherapy`, `optician`,
  `funeral`, `cafe`. It picks the photo set (see `assets/photos/library.json` for the keys).
- `tagline`: the hero headline, 4-9 words, specific to them ("Hand-tied flowers for every Leeds occasion").
- `intro`: 1-2 sentences under the headline.
- `services`: 3-6 items of `{"title", "text"}` (`text` one sentence; optional `price` only if they publish it).
- `about`: 2-4 sentences, warm and concrete, from what is publicly known.

Optional:
- `design`: `atelier` (editorial serif, arched photo; florists, bakeries, tailors, salons, cafes),
  `studio` (bold full-photo hero; barbers, dance, music, cleaning, groomers),
  `serene` (calm, airy; physio, opticians, tutoring, funeral). Default `atelier`.
- `palette`: `rose`, `forest`, `ocean`, `charcoal`, `terracotta`, `plum`, `sage`, `midnight`.
  Vary design and palette between leads so no two previews in a day look alike.
- `eyebrow` (small label above the headline; default the city), `highlights` (up to 4 short chips),
  `about_title`, `about_points` (up to 4 short lines), `services_title`, `services_intro`,
  `gallery_title`, `closing_title`, `closing_text`, `hero_alt`.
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
