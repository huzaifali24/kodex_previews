# Designed outreach email (set by Huzaifa on 2026-12-26: "don't send the simple email")

All campaigns send first emails, follow-ups and close-outs with `_tools/email_template.html` (a fashion-brand style layout:
off-white frame, black header rule, serif headline, one big preview image, one black button, short price line, clean footer).
Read the file, replace each `{{PLACEHOLDER}}` with plain text or simple inline HTML, and pass the result as the `html` body of send_email.
Always also send a `text` body with the same words and the preview link (no template tags).

Placeholders
- LANG: en, it, fr, de ...  SUBJECT: the subject line.
- PREHEADER: one line (under 90 characters) shown in the inbox list after the subject.
- LABEL: short tag at the top right, e.g. "Free concept site" (translate for the lead's language).
- HEADLINE: under 8 words, names the business, e.g. "Annie's Chocolates, online." Never a claim you cannot support.
- BODY: 1-3 short paragraphs as `<p style='margin:0 0 14px'>...</p>`. Greeting first. Use only verified facts about the business. In the Reviews gap block, open with the verified review fact. In the Revamp block, name 1-2 verified observations politely.
- PREVIEW_URL: the live preview page. IMAGE_URL: PREVIEW_URL + "preview.jpg" (confirm it loads). IMAGE_ALT: "Preview of the <business> website".
- BUTTON_TEXT: "View your website" (translate). PRICE_LINE: the local price from the campaign doc, e.g. "On your own domain from $300 one-time, changes included."
- CLOSING_QUESTION: one clear question. Follow-ups use a different angle (Block 3: three things the site does for them, the price, "reply YES and I will send the next steps").
- FOOTER: the legal footer from the campaign doc (sender address "Garden West Area, Karachi, 74500, Pakistan", opt-out line, and any region-specific lines such as CASL / data source / controller).

Rules
- Keep the copy short and human. The design carries the polish; do not add extra images, extra buttons or a second link block.
- One image only (the preview screenshot) and no tracking pixels. The legal footer and opt-out line are never removed.
- Text-only fallbacks are not used any more, except when the image URL does not load: then send the same layout without the image row.

## Branding (set 2026-12-26)
The template uses the KodeX brand: black header band with the logo (`https://huzaifali24.github.io/kodex_previews/brand/kodex_logo.png`, white and neon green #32FF00), a neon green rule, a neon green button with black text, and a black footer band. Do not change these colours or swap the logo. The logo URL is fixed (not a placeholder); never inline it as base64.
