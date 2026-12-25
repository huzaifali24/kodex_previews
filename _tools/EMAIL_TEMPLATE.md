# CURRENT OFFER: CHRISTMAS DEAL (set by Huzaifa on 2026-12-26, valid until 2027-01-05)
50% off ALL KodeX services. This OVERRIDES every price in any campaign doc, spec file or prompt (including "from $300" style lines and the doc's section 4 price) for every email you write: first emails, follow-ups, close-outs and replies to leads. Use the halved price and always show the original next to it:
- US: complete site from $150 (usually $300). UK: from £125 (usually £250). Italy: da €175 (di solito €350). Australia: from A$225 (usually A$450). Canada, if ever re-enabled: from CA$200 (usually CA$400).
- PRICE_LINE example: "Christmas deal: 50% off all services. Complete site from $150 instead of $300, one-time. Offer ends 5 January 2027." Translate for Italian leads (data: "L'offerta termina il 5 gennaio 2027").
- CTA_TITLE or PILL may mention the deal, for example "Christmas deal: 50% off". Keep the rest of the copy factual; no extra urgency claims, no other discounts, no invented terms.
- If a lead says yes during the offer period, quote the halved price and tell Huzaifa in the summary. After 2027-01-05, stop mentioning the deal and use the normal price from the doc again.

# KodeX designed email (used by every campaign email)

File: `_tools/email_template.html` (dark KodeX brand, based on Huzaifa's own blank template of 2026-12-26). Replace every `{{PLACEHOLDER}}`. Send the filled html as the html body, and the same words plus the preview link as the text body. All images are hosted at `https://huzaifali24.github.io/kodex_previews/brand/` (logo, 9 work thumbnails): never inline base64. The logo, brand colours (#32FF00 on black), section order, work grid, services grid and stats are fixed; do not edit them.

Sections: logo, hero (pill, headline, intro, button), free preview in a browser frame, 3 problem/solution cards, green call-to-action band (reply button + WhatsApp), closing question and signature, our work, our services, stats, footer.

## Placeholders
- LANG: en or it. SUBJECT: the email subject (names the business). PREHEADER: one line, under 90 characters.
- PILL: short caps line, e.g. "WE BUILT A FREE SITE FOR <BUSINESS>".
- HEADLINE_START / HEADLINE_END: two short halves; the second renders neon green. About 10 words total.
- INTRO: 1-2 sentences, human and plain, using only verified facts about the business.
- BUTTON_TEXT: e.g. "View your website". PREVIEW_URL: the live link (LIVE_URL). PREVIEW_NOTE: e.g. "Concept preview, not live". PREVIEW_HOST: the preview domain/path shown in the frame.
- IMAGE_URL: LIVE_URL/preview.jpg (must be live, confirm before sending). IMAGE_ALT: describes the preview.
- PROBLEM_1..3 / SOLUTION_1..3: three pairs. Problems must be true for any business with no website or a weak one (for example "People who search your name find only a listing") or a verified fact you checked. Never invent a statistic, a review count, a competitor or something about the business you did not verify. Solutions say concretely what the demo site does (use real services, hours, phone from the spec file).
- CTA_TITLE: e.g. "Want this live for <BUSINESS>?". PRICE_LINE: the local price from the campaign doc. CTA_BUTTON: e.g. "Yes, send the next steps".
- BUSINESS_ENC: business name URL-encoded (%20 for spaces, no apostrophes or ampersands) used in the mailto and WhatsApp links.
- CLOSING_QUESTION: one clear question.
- FOOTER: mandatory legal line: "This is a one-time promotional email from KodeX Solution, Garden West Area, Karachi 74500, Pakistan. Reply \"stop\" and we will not email you again." (translate for Italian). Never remove it or the opt-out.

## Rules
- Fixed English words in the template (PROBLEM 01, OUR SOLUTION 01, YOUR FREE PREVIEW, Built from your real business details, PROBLEM -> SOLUTION, What it costs you..., OUR WORK, Clients we have worked with, WHAT WE DO, Our services, See all services, stat labels, "Or message us on WhatsApp") must be translated to the lead's language for Italian leads.
- Follow-ups and close-outs use the same layout with a different angle in the headline, intro and the three pairs; the close-out may drop the problem/solution pairs by replacing each with one short line. Never more than 2 follow-ups per lead.
- No tracking pixels, no attachments. Keep the filled html under 100 KB (Gmail clips larger).
- If IMAGE_URL does not load, do not send; wait for the push to be live.
