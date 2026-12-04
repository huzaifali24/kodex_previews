#!/usr/bin/env python3
"""Build a polished one-page concept website for a business from a JSON spec.

Usage:
    python3 _tools/build.py _specs/<slug>.json

Writes <slug>/index.html at the repo root. GitHub Pages (Jekyll) does not
publish folders starting with "_", so _tools/ and _specs/ stay private.

Every page carries a visible "concept preview" banner, an "illustrative
photos" note and noindex tags, so it can never be mistaken for the business's
official site or compete with it in search. See _tools/SPEC.md.
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
PHOTO_LIB = ROOT / "assets" / "photos" / "library.json"

# --------------------------------------------------------------------------
# Designs: three genuinely different looks, each with its own type pairing.
# --------------------------------------------------------------------------
DESIGNS = {
    "atelier": {"display": "'Fraunces Variable', Georgia, serif", "body": "'Inter Variable', system-ui, sans-serif"},
    "studio": {"display": "'Bricolage Grotesque Variable', system-ui, sans-serif", "body": "'Inter Variable', system-ui, sans-serif"},
    "serene": {"display": "'Cormorant Garamond', Georgia, serif", "body": "'Manrope Variable', system-ui, sans-serif"},
}

# name: (background, surface, ink, muted, accent, on-accent, soft accent tint)
PALETTES = {
    "rose":     ("#fbf6f3", "#ffffff", "#2a1c1f", "#6e5a5f", "#b23a62", "#ffffff", "#f5e1e8"),
    "forest":   ("#f4f6f1", "#ffffff", "#17261c", "#56655a", "#2c6a45", "#ffffff", "#dfece2"),
    "ocean":    ("#f2f6f9", "#ffffff", "#10202e", "#506273", "#1b6a98", "#ffffff", "#dbe9f3"),
    "charcoal": ("#f5f4f1", "#ffffff", "#151515", "#5c5c5c", "#c8902e", "#151515", "#f1e5cc"),
    "terracotta": ("#fbf5ef", "#ffffff", "#2b1b12", "#6f5949", "#b65a32", "#ffffff", "#f5e0d3"),
    "plum":     ("#f7f4f8", "#ffffff", "#221829", "#64596a", "#5f3a7d", "#ffffff", "#e9e0f0"),
    "sage":     ("#f5f6f2", "#ffffff", "#20271f", "#5e665c", "#5b7a5a", "#ffffff", "#e2e9df"),
    "midnight": ("#f3f4f7", "#ffffff", "#121826", "#545c6e", "#2f4a8a", "#ffffff", "#dde3f2"),
}

# Niche -> photo library key (see assets/photos/library.json).
NICHE_ALIASES = {
    "florist": "florist", "flower": "florist", "fiorist": "florist", "blumen": "florist", "kukka": "florist", "fleur": "florist",
    "groom": "pet", "pet": "pet", "dog": "pet", "hund": "pet", "koira": "pet", "toelett": "pet", "cane": "pet", "chien": "pet",
    "bak": "bakery", "bread": "bakery", "pastr": "bakery", "panific": "bakery", "pasticc": "bakery", "bäcker": "bakery", "leipo": "bakery", "boulang": "bakery",
    "barber": "barber", "barbier": "barber", "parturi": "barber",
    "salon": "salon", "hair": "salon", "parrucch": "salon", "coiff": "salon", "kampaam": "salon", "beauty": "salon",
    "music": "music", "musik": "music", "musiik": "music", "piano": "music", "guitar": "music", "musique": "music",
    "dance": "dance", "danza": "dance", "tanz": "dance", "tanssi": "dance", "danse": "dance", "ballet": "dance",
    "tutor": "tutoring", "ripetiz": "tutoring", "nachhilfe": "tutoring", "tukiopet": "tutoring", "lesson": "tutoring", "school": "tutoring", "soutien": "tutoring",
    "tailor": "tailor", "sartor": "tailor", "schneider": "tailor", "ompelim": "tailor", "alteration": "tailor", "couture": "tailor",
    "clean": "cleaning", "laundr": "cleaning", "lavander": "cleaning", "reinigung": "cleaning", "pesula": "cleaning", "pressing": "cleaning", "siivo": "cleaning",
    "physio": "physio", "fisio": "physio", "fysio": "physio", "chiro": "physio", "massage": "physio", "kinés": "physio",
    "optic": "optician", "optik": "optician", "ottic": "optician", "eye": "optician", "opticien": "optician",
    "funeral": "funeral", "funebr": "funeral", "bestatt": "funeral", "hautaus": "funeral", "pompes": "funeral",
    "vet": "pet", "café": "cafe", "cafe": "cafe", "coffee": "cafe", "kahvi": "cafe",
}

# Monoline icons (24px grid, stroke = currentColor).
ICON = {
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "chat": '<path d="M4 5h16v11H8l-4 4z"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
}


def svg(name, size=20):
    return (f'<svg class="i" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


# --------------------------------------------------------------------------
# Labels in each site language. Swiss German uses "ss", never "ß".
# --------------------------------------------------------------------------
STRINGS = {
    "en": dict(
        banner="Concept preview by KodeX Solution for {name}. This is not the official website of {name}.",
        banner_cta="Want it live? hello@kodexsolution.com", banner_remove="Not interested? Reply and we'll take it down.",
        nav_services="Services", nav_about="About", nav_gallery="Gallery", nav_visit="Visit", nav_contact="Contact",
        call="Call us", email="Email us", whatsapp="WhatsApp", directions="Get directions", see_services="See our services",
        services_eyebrow="What we do", services_title="Services", about_eyebrow="Our story", gallery_eyebrow="A closer look",
        gallery_title="Inside {name}", visit_eyebrow="Visit us", visit_title="Opening hours & location",
        hours="Opening hours", address="Address", phone="Phone", email_label="Email",
        closing="We'd love to hear from you", footer="Concept design by KodeX Solution",
        photos_note="Photos are illustrative stock images.", menu="Menu"),
    "it": dict(
        banner="Anteprima di concept realizzata da KodeX Solution per {name}. Non è il sito ufficiale di {name}.",
        banner_cta="Vuole metterlo online? hello@kodexsolution.com", banner_remove="Non le interessa? Ci risponda e lo rimuoviamo.",
        nav_services="Servizi", nav_about="Chi siamo", nav_gallery="Galleria", nav_visit="Dove siamo", nav_contact="Contatti",
        call="Chiamaci", email="Scrivici", whatsapp="WhatsApp", directions="Indicazioni", see_services="Scopri i servizi",
        services_eyebrow="Cosa facciamo", services_title="I nostri servizi", about_eyebrow="La nostra storia",
        gallery_eyebrow="Uno sguardo da vicino", gallery_title="Dentro {name}", visit_eyebrow="Vieni a trovarci",
        visit_title="Orari e posizione", hours="Orari di apertura", address="Indirizzo", phone="Telefono", email_label="Email",
        closing="Saremo felici di sentirti", footer="Concept di KodeX Solution",
        photos_note="Le foto sono immagini illustrative.", menu="Menu"),
    "de": dict(
        banner="Konzeptvorschau von KodeX Solution für {name}. Dies ist nicht die offizielle Website von {name}.",
        banner_cta="Online schalten? hello@kodexsolution.com", banner_remove="Kein Interesse? Kurz antworten, wir entfernen sie.",
        nav_services="Angebot", nav_about="Über uns", nav_gallery="Galerie", nav_visit="Besuch", nav_contact="Kontakt",
        call="Anrufen", email="E-Mail schreiben", whatsapp="WhatsApp", directions="Route planen", see_services="Unser Angebot",
        services_eyebrow="Was wir tun", services_title="Unser Angebot", about_eyebrow="Über uns",
        gallery_eyebrow="Einblicke", gallery_title="Bei {name}", visit_eyebrow="Besuchen Sie uns",
        visit_title="Öffnungszeiten & Standort", hours="Öffnungszeiten", address="Adresse", phone="Telefon", email_label="E-Mail",
        closing="Wir freuen uns auf Sie", footer="Konzept von KodeX Solution",
        photos_note="Fotos sind Symbolbilder.", menu="Menü"),
    "fr": dict(
        banner="Aperçu conceptuel réalisé par KodeX Solution pour {name}. Ce n'est pas le site officiel de {name}.",
        banner_cta="Le mettre en ligne ? hello@kodexsolution.com", banner_remove="Pas intéressé ? Répondez-nous et nous le retirons.",
        nav_services="Services", nav_about="À propos", nav_gallery="Galerie", nav_visit="Nous trouver", nav_contact="Contact",
        call="Appeler", email="Écrire un e-mail", whatsapp="WhatsApp", directions="Itinéraire", see_services="Découvrir nos services",
        services_eyebrow="Ce que nous faisons", services_title="Nos services", about_eyebrow="Notre histoire",
        gallery_eyebrow="En images", gallery_title="Chez {name}", visit_eyebrow="Venez nous voir",
        visit_title="Horaires et adresse", hours="Horaires d'ouverture", address="Adresse", phone="Téléphone", email_label="E-mail",
        closing="Au plaisir de vous accueillir", footer="Concept par KodeX Solution",
        photos_note="Photos d'illustration.", menu="Menu"),
    "fi": dict(
        banner="KodeX Solutionin konseptiluonnos yritykselle {name}. Tämä ei ole yrityksen virallinen verkkosivusto.",
        banner_cta="Haluatteko sen julki? hello@kodexsolution.com", banner_remove="Ei kiinnosta? Vastatkaa, niin poistamme sen.",
        nav_services="Palvelut", nav_about="Meistä", nav_gallery="Galleria", nav_visit="Löydä meidät", nav_contact="Yhteystiedot",
        call="Soita", email="Lähetä sähköpostia", whatsapp="WhatsApp", directions="Reittiohjeet", see_services="Katso palvelut",
        services_eyebrow="Mitä teemme", services_title="Palvelumme", about_eyebrow="Tarinamme",
        gallery_eyebrow="Kuvagalleria", gallery_title="Tervetuloa: {name}", visit_eyebrow="Tervetuloa",
        visit_title="Aukioloajat ja sijainti", hours="Aukioloajat", address="Osoite", phone="Puhelin", email_label="Sähköposti",
        closing="Ota yhteyttä, autamme mielellämme", footer="Konsepti: KodeX Solution",
        photos_note="Kuvat ovat havainnollistavia kuvapankkikuvia.", menu="Valikko"),
}

REQUIRED = ["slug", "lang", "business_name", "tagline", "city", "niche", "intro", "services", "about"]


def esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def fail(msg):
    sys.exit(f"build.py: {msg}")


def niche_key(niche, library):
    n = niche.lower()
    if n in library:
        return n
    for frag, key in NICHE_ALIASES.items():
        if frag in n and key in library:
            return key
    return "generic" if "generic" in library else next(iter(library), None)


def pick_photos(spec, library):
    """Deterministic, per-business photo choice so two leads in the same niche differ."""
    override = spec.get("photos") or {}
    key = niche_key(spec["niche"], library) if library else None
    pool = list(library.get(key, [])) if key else []
    seed = int(hashlib.sha256(spec["slug"].encode()).hexdigest(), 16)
    if pool:
        k = seed % len(pool)
        pool = pool[k:] + pool[:k]
    landscape = [p for p in pool if p["w"] >= p["h"]] or pool
    portrait = [p for p in pool if p["h"] > p["w"]] or pool

    def take(cands, used):
        for p in cands:
            if p["file"] not in used:
                used.add(p["file"])
                return p
        return cands[0] if cands else None

    used = set()
    hero = take(landscape, used)
    about = take(portrait, used)
    closing = take(landscape, used)
    gallery = [p for p in pool if p["file"] not in used][:5]
    chosen = {"hero": hero, "about": about, "closing": closing, "gallery": gallery}
    by_file = {p["file"]: p for v in library.values() for p in v} if library else {}
    for slot in ("hero", "about", "closing"):
        if override.get(slot) in by_file:
            chosen[slot] = by_file[override[slot]]
    if override.get("gallery"):
        chosen["gallery"] = [by_file[f] for f in override["gallery"] if f in by_file] or chosen["gallery"]
    return chosen


def img(p, cls="", sizes="100vw", eager=False, alt=None):
    if not p:
        return f'<div class="ph {cls}" aria-hidden="true"></div>'
    base = "../assets/photos/" + p["file"]
    small = base.replace("-1600.jpg", "-800.jpg")
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{cls}" src="{esc(base)}" srcset="{esc(small)} 800w, {esc(base)} 1600w" sizes="{sizes}" '
            f'width="{p["w"]}" height="{p["h"]}" alt="{esc(alt if alt is not None else p.get("alt", ""))}" {loading}>')


def initials(name):
    words = [w for w in re.split(r"[\s&\-]+", re.sub(r"\(.*?\)", "", name)) if w and w[0].isalnum()]
    return "".join(w[0] for w in words[:2]).upper() or name[:1].upper()


def build(spec):
    for k in REQUIRED:
        if not spec.get(k):
            fail(f"spec is missing '{k}'")
    slug = spec["slug"]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        fail("slug must be lowercase letters, digits and hyphens")
    lang = spec["lang"]
    if lang not in STRINGS:
        fail(f"lang must be one of {sorted(STRINGS)}")
    design = spec.get("design", "atelier")
    if design not in DESIGNS:
        fail(f"design must be one of {sorted(DESIGNS)}")
    palette = spec.get("palette", {"atelier": "rose", "studio": "charcoal", "serene": "sage"}[design])
    if palette not in PALETTES:
        fail(f"palette must be one of {sorted(PALETTES)}")
    services = spec["services"]
    if not (2 <= len(services) <= 6):
        fail("services needs 2-6 items")

    t = dict(STRINGS[lang], **spec.get("strings", {}))
    name = spec["business_name"]
    library = json.loads(PHOTO_LIB.read_text()) if PHOTO_LIB.exists() else {}
    photos = pick_photos(spec, library)
    bg, surface, ink, muted, accent, on_accent, soft = PALETTES[palette]
    fonts = DESIGNS[design]

    phone = spec.get("phone", "")
    tel = re.sub(r"[^\d+]", "", phone)
    email = spec.get("email", "")
    whatsapp = re.sub(r"[^\d]", "", spec.get("whatsapp", ""))
    address = spec.get("address", "")
    map_q = spec.get("map_query") or (f"{name}, {address}" if address else f"{name}, {spec['city']}")
    directions = f"https://www.google.com/maps/search/?api=1&query={quote(map_q)}"

    def actions(primary_class="btn"):
        out = []
        if phone:
            out.append(f'<a class="{primary_class}" href="tel:{esc(tel)}">{svg("phone", 18)}<span>{esc(t["call"])}</span></a>')
        elif email:
            out.append(f'<a class="{primary_class}" href="mailto:{esc(email)}">{svg("mail", 18)}<span>{esc(t["email"])}</span></a>')
        out.append(f'<a class="btn ghost" href="#services"><span>{esc(t["see_services"])}</span>{svg("arrow", 18)}</a>')
        return "".join(out)

    chips = "".join(f"<li>{svg('check', 16)}<span>{esc(h)}</span></li>" for h in spec.get("highlights", [])[:4])

    info_bits = []
    hours = spec.get("hours") or []
    if hours:
        info_bits.append(f'<div class="info-item">{svg("clock")}<div><b>{esc(t["hours"])}</b>'
                         f'<span>{esc(hours[0][0])}: {esc(hours[0][1])}</span></div></div>')
    if address:
        info_bits.append(f'<div class="info-item">{svg("pin")}<div><b>{esc(t["address"])}</b><span>{esc(address)}</span></div></div>')
    if phone:
        info_bits.append(f'<div class="info-item">{svg("phone")}<div><b>{esc(t["phone"])}</b>'
                         f'<a href="tel:{esc(tel)}">{esc(phone)}</a></div></div>')
    info_bar = f'<div class="info-bar">{"".join(info_bits)}</div>' if info_bits else ""

    service_cards = "".join(
        f'<article class="svc reveal"><span class="num">{i:02d}</span><h3>{esc(s["title"])}</h3>'
        f'<p>{esc(s.get("text", ""))}</p>' + (f'<span class="price">{esc(s["price"])}</span>' if s.get("price") else "") + '</article>'
        for i, s in enumerate(services, 1))

    about_points = "".join(f"<li>{svg('check', 18)}<span>{esc(p)}</span></li>" for p in spec.get("about_points", [])[:4])

    gallery = photos["gallery"]
    gallery_html = ""
    if len(gallery) >= 3:
        cells = "".join(f'<figure class="g{i} reveal">{img(p, sizes="(max-width: 760px) 100vw, 33vw")}</figure>'
                        for i, p in enumerate(gallery[:5]))
        gallery_html = f"""
<section id="gallery" class="gallery">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">{esc(t["gallery_eyebrow"])}</span>
    <h2>{esc(spec.get("gallery_title") or t["gallery_title"].format(name=name))}</h2></div>
    <div class="g-grid g-{min(len(gallery), 5)}">{cells}</div>
  </div>
</section>"""

    hours_rows = "".join(f"<tr><th>{esc(d)}</th><td>{esc(h)}</td></tr>" for d, h in hours)
    contact_rows = []
    if address:
        contact_rows.append(f'<li>{svg("pin")}<span>{esc(address)}</span></li>')
    if phone:
        contact_rows.append(f'<li>{svg("phone")}<a href="tel:{esc(tel)}">{esc(phone)}</a></li>')
    if email:
        contact_rows.append(f'<li>{svg("mail")}<a href="mailto:{esc(email)}">{esc(email)}</a></li>')
    if whatsapp:
        contact_rows.append(f'<li>{svg("chat")}<a href="https://wa.me/{esc(whatsapp)}">{esc(t["whatsapp"])}</a></li>')

    visit_html = f"""
<section id="visit" class="visit">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">{esc(t["visit_eyebrow"])}</span><h2>{esc(t["visit_title"])}</h2></div>
    <div class="visit-grid">
      <div class="card reveal">
        {f'<h3>{esc(t["hours"])}</h3><table>{hours_rows}</table>' if hours_rows else ""}
        <ul class="contact-list">{"".join(contact_rows)}</ul>
        <a class="btn small" href="{esc(directions)}" target="_blank" rel="noopener">{svg("pin", 18)}<span>{esc(t["directions"])}</span></a>
      </div>
      <div class="map reveal"><iframe title="Map" loading="lazy" referrerpolicy="no-referrer"
        src="https://www.google.com/maps?q={quote(map_q)}&amp;output=embed"></iframe></div>
    </div>
  </div>
</section>"""

    closing_actions = []
    if phone:
        closing_actions.append(f'<a class="btn light" href="tel:{esc(tel)}">{svg("phone", 18)}<span>{esc(phone)}</span></a>')
    if email:
        closing_actions.append(f'<a class="btn outline-light" href="mailto:{esc(email)}">{svg("mail", 18)}<span>{esc(t["email"])}</span></a>')

    fab = ""
    if whatsapp:
        fab = f'<a class="fab" href="https://wa.me/{esc(whatsapp)}" aria-label="{esc(t["whatsapp"])}">{svg("chat", 24)}</a>'
    elif phone:
        fab = f'<a class="fab" href="tel:{esc(tel)}" aria-label="{esc(t["call"])}">{svg("phone", 24)}</a>'

    hero_alt = spec.get("hero_alt")
    page = f"""<!DOCTYPE html>
<html lang="{esc(lang)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="googlebot" content="noindex, nofollow">
<title>{esc(name)} · {esc(spec["city"])} | Concept preview by KodeX Solution</title>
<meta name="description" content="{esc(spec["intro"])}">
<link rel="stylesheet" href="../assets/fonts/fonts.css">
<style>
:root{{--bg:{bg};--surface:{surface};--ink:{ink};--muted:{muted};--accent:{accent};--on-accent:{on_accent};--soft:{soft};
--display:{fonts["display"]};--body:{fonts["body"]};--r:18px;--max:1180px}}
{CSS_BASE}
{CSS_DESIGN[design]}
</style>
</head>
<body class="d-{design}">
<div class="concept" role="note"><b>{esc(t["banner"].format(name=name))}</b><span>{esc(t["banner_cta"])}</span><span>{esc(t["banner_remove"])}</span></div>

<header class="nav" id="top">
  <div class="wrap nav-in">
    <a class="brand" href="#top"><span class="mono">{esc(initials(name))}</span><span class="bname">{esc(name)}</span></a>
    <input type="checkbox" id="nt" class="nt" aria-label="{esc(t["menu"])}">
    <label for="nt" class="burger">{svg("menu", 24)}</label>
    <nav class="links">
      <a href="#services">{esc(t["nav_services"])}</a><a href="#about">{esc(t["nav_about"])}</a>
      {f'<a href="#gallery">{esc(t["nav_gallery"])}</a>' if gallery_html else ""}<a href="#visit">{esc(t["nav_visit"])}</a>
      {f'<a class="btn small" href="tel:{esc(tel)}">{svg("phone", 16)}<span>{esc(t["call"])}</span></a>' if phone else ""}
    </nav>
  </div>
</header>

<section class="hero">
  <div class="hero-media">{img(photos["hero"], "hero-img", eager=True, alt=hero_alt)}</div>
  <div class="wrap hero-in">
    <div class="hero-copy">
      <span class="eyebrow">{esc(spec.get("eyebrow") or spec["city"])}</span>
      <h1>{esc(spec["tagline"])}</h1>
      <p class="lead">{esc(spec["intro"])}</p>
      <div class="actions">{actions()}</div>
      {f'<ul class="chips">{chips}</ul>' if chips else ""}
    </div>
    <div class="hero-side">{img(photos["about"], "side-img", sizes="(max-width: 900px) 100vw, 40vw")}</div>
  </div>
  {info_bar}
</section>

<section id="services" class="services">
  <div class="wrap">
    <div class="head reveal"><span class="eyebrow">{esc(t["services_eyebrow"])}</span>
      <h2>{esc(spec.get("services_title") or t["services_title"])}</h2>
      {f'<p class="sub">{esc(spec["services_intro"])}</p>' if spec.get("services_intro") else ""}</div>
    <div class="svc-grid n{len(services)}">{service_cards}</div>
  </div>
</section>

<section id="about" class="about">
  <div class="wrap about-grid">
    <div class="about-media reveal">{img(photos["about"], "about-img", sizes="(max-width: 900px) 100vw, 45vw")}</div>
    <div class="about-copy reveal">
      <span class="eyebrow">{esc(t["about_eyebrow"])}</span>
      <h2>{esc(spec.get("about_title") or name)}</h2>
      <p>{esc(spec["about"])}</p>
      {f'<ul class="points">{about_points}</ul>' if about_points else ""}
    </div>
  </div>
</section>
{gallery_html}
{visit_html}

<section class="closing">
  <div class="closing-media">{img(photos["closing"], "closing-img", alt="")}</div>
  <div class="wrap closing-in reveal">
    <h2>{esc(spec.get("closing_title") or t["closing"])}</h2>
    {f'<p>{esc(spec["closing_text"])}</p>' if spec.get("closing_text") else ""}
    <div class="actions">{"".join(closing_actions)}</div>
  </div>
</section>

<footer class="foot">
  <div class="wrap foot-in">
    <div><span class="mono sm">{esc(initials(name))}</span> <b>{esc(name)}</b> · {esc(spec["city"])}</div>
    <div class="fine">{esc(t["footer"])} · <a href="https://www.kodexsolution.com">kodexsolution.com</a> · {esc(t["photos_note"])}</div>
  </div>
</footer>
{fab}
<script>
(function(){{
  var els=document.querySelectorAll('.reveal');
  if(!('IntersectionObserver' in window)||window.matchMedia('(prefers-reduced-motion: reduce)').matches){{
    els.forEach(function(e){{e.classList.add('in')}});return;}}
  var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{rootMargin:'0px 0px -8% 0px'}});
  els.forEach(function(e){{io.observe(e)}});
  document.querySelectorAll('.links a').forEach(function(a){{a.addEventListener('click',function(){{document.getElementById('nt').checked=false}})}});
}})();
</script>
</body>
</html>
"""
    out_dir = ROOT / slug
    out_dir.mkdir(exist_ok=True)
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    return out_dir / "index.html"


# --------------------------------------------------------------------------
# Styles
# --------------------------------------------------------------------------
CSS_BASE = """
*,*::before,*::after{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.65 var(--body);-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
img{display:block;max-width:100%;height:auto}a{color:inherit}
.wrap{max-width:var(--max);margin:0 auto;padding:0 28px}
.i{flex:none}
.concept{background:#0f0f10;color:#d9d9d9;font:12.5px/1.45 system-ui,sans-serif;padding:8px 16px;display:flex;flex-wrap:wrap;gap:2px 14px;justify-content:center;text-align:center}
.concept b{color:#fff;font-weight:600}
.nav{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:saturate(1.4) blur(14px);-webkit-backdrop-filter:saturate(1.4) blur(14px);border-bottom:1px solid color-mix(in srgb,var(--ink) 8%,transparent)}
.nav-in{display:flex;align-items:center;justify-content:space-between;height:72px}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;min-width:0}
.mono{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:12px;background:var(--accent);color:var(--on-accent);font:700 15px/1 var(--body);letter-spacing:.04em;flex:none}
.mono.sm{width:28px;height:28px;border-radius:8px;font-size:11px;vertical-align:middle;margin-right:6px}
.bname{font:600 19px/1.15 var(--display);letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.links{display:flex;align-items:center;gap:28px}
.links a{text-decoration:none;font-size:15px;color:var(--muted);transition:color .2s}.links a:hover{color:var(--ink)}
.links .btn{color:var(--on-accent)}
.nt,.burger{display:none}
.btn{display:inline-flex;align-items:center;gap:10px;background:var(--accent);color:var(--on-accent);text-decoration:none;font:600 15.5px/1 var(--body);
  padding:15px 24px;border-radius:999px;border:1.5px solid var(--accent);transition:transform .2s,box-shadow .2s,background .2s}
.btn:hover{transform:translateY(-1px);box-shadow:0 10px 24px -10px color-mix(in srgb,var(--accent) 70%,transparent)}
.btn.small{padding:11px 18px;font-size:14.5px}
.btn.ghost{background:transparent;color:var(--ink);border-color:color-mix(in srgb,var(--ink) 22%,transparent)}
.btn.ghost:hover{border-color:var(--ink);box-shadow:none}
.btn.light{background:#fff;color:#111;border-color:#fff}.btn.outline-light{background:transparent;color:#fff;border-color:rgba(255,255,255,.55)}
.actions{display:flex;flex-wrap:wrap;gap:12px}
.eyebrow{display:inline-flex;align-items:center;gap:10px;font:600 12.5px/1 var(--body);letter-spacing:.16em;text-transform:uppercase;color:var(--accent);margin-bottom:18px}
.eyebrow::before{content:"";width:22px;height:1.5px;background:currentColor}
h1,h2,h3{font-family:var(--display);margin:0;letter-spacing:-.02em;text-wrap:balance}
h2{font-size:clamp(32px,4.4vw,52px);line-height:1.06;font-weight:600}
h3{font-size:21px;line-height:1.25;font-weight:600}
.head{max-width:720px;margin-bottom:48px}.head .sub{color:var(--muted);font-size:18px;margin:16px 0 0}
section{padding:112px 0}
.hero{position:relative;padding:0}
.lead{font-size:19.5px;line-height:1.6;color:var(--muted);max-width:34em;margin:22px 0 34px}
.chips{list-style:none;padding:0;margin:30px 0 0;display:flex;flex-wrap:wrap;gap:10px}
.chips li{display:inline-flex;align-items:center;gap:8px;font-size:14px;padding:8px 14px;border-radius:999px;background:var(--surface);box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 8%,transparent)}
.chips .i{color:var(--accent)}
.info-bar{position:relative;z-index:2;max-width:var(--max);margin:0 auto;padding:0 28px;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:0}
.info-item{display:flex;gap:14px;align-items:flex-start;padding:24px 26px;background:var(--surface)}
.info-item .i{color:var(--accent);margin-top:2px}
.info-item b{display:block;font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:600;margin-bottom:4px}
.info-item span,.info-item a{font-size:15.5px;text-decoration:none}
.svc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}
.svc{position:relative;background:var(--surface);border-radius:var(--r);padding:34px 30px 32px;box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 7%,transparent);transition:transform .3s,box-shadow .3s}
.svc:hover{transform:translateY(-4px);box-shadow:0 0 0 1px color-mix(in srgb,var(--ink) 7%,transparent),0 24px 48px -28px color-mix(in srgb,var(--ink) 40%,transparent)}
.svc .num{display:block;font:500 13px/1 var(--body);letter-spacing:.12em;color:var(--accent);margin-bottom:22px}
.svc p{color:var(--muted);margin:10px 0 0}.svc .price{display:inline-block;margin-top:18px;font-weight:600;font-size:15px}
.about-grid{display:grid;grid-template-columns:1fr 1fr;gap:72px;align-items:center}
.about-media img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:var(--r)}
.about-copy p{font-size:18px;color:var(--muted);margin:22px 0 0}
.points{list-style:none;padding:0;margin:28px 0 0;display:grid;gap:14px}
.points li{display:flex;gap:12px;align-items:flex-start}.points .i{color:var(--accent);margin-top:3px}
.g-grid{display:grid;gap:14px;grid-template-columns:repeat(6,1fr);grid-auto-rows:220px}
.g-grid figure{margin:0;overflow:hidden;border-radius:14px}
.g-grid img{width:100%;height:100%;object-fit:cover;transition:transform .8s cubic-bezier(.2,.7,.2,1)}
.g-grid figure:hover img{transform:scale(1.04)}
.g-5 .g0{grid-column:span 3;grid-row:span 2}.g-5 .g1,.g-5 .g2{grid-column:span 3}.g-5 .g3,.g-5 .g4{grid-column:span 3}
.g-5 .g1{grid-column:4/7}.g-5 .g2{grid-column:4/7}.g-5 .g3{grid-column:1/4}.g-5 .g4{grid-column:4/7}
.g-4 .g0{grid-column:span 4;grid-row:span 2}.g-4 .g1{grid-column:span 2}.g-4 .g2{grid-column:span 2}.g-4 .g3{grid-column:span 6}
.g-3 .g0{grid-column:span 4;grid-row:span 2}.g-3 .g1,.g-3 .g2{grid-column:span 2}
.visit{background:var(--soft)}
.visit-grid{display:grid;grid-template-columns:.9fr 1.1fr;gap:24px}
.card{background:var(--surface);border-radius:var(--r);padding:36px}
.card h3{margin-bottom:12px}
table{width:100%;border-collapse:collapse;margin-bottom:26px}
th,td{text-align:left;padding:11px 0;border-bottom:1px solid color-mix(in srgb,var(--ink) 8%,transparent);font-size:15.5px}
th{font-weight:500;color:var(--muted)}td{text-align:right}
.contact-list{list-style:none;padding:0;margin:0 0 28px;display:grid;gap:14px}
.contact-list li{display:flex;gap:12px;align-items:flex-start}.contact-list .i{color:var(--accent);margin-top:3px}
.contact-list a{text-decoration:none;font-weight:500}
.map{border-radius:var(--r);overflow:hidden;min-height:420px;background:var(--surface)}
.map iframe{width:100%;height:100%;min-height:420px;border:0;display:block;filter:grayscale(.2) contrast(1.02)}
.closing{position:relative;color:#fff;padding:150px 0;overflow:hidden;isolation:isolate}
.closing-media{position:absolute;inset:0;z-index:-1}
.closing-media img,.closing-media .ph{width:100%;height:100%;object-fit:cover}
.closing-media::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,12,.55),rgba(10,10,12,.72))}
.closing-in{text-align:center;max-width:820px}
.closing h2{font-size:clamp(36px,5.2vw,64px)}.closing p{font-size:19px;opacity:.85;margin:20px auto 0;max-width:36em}
.closing .actions{justify-content:center;margin-top:36px}
.foot{padding:40px 0 56px;border-top:1px solid color-mix(in srgb,var(--ink) 8%,transparent);font-size:14.5px}
.foot-in{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;align-items:center}
.fine{color:var(--muted);font-size:13.5px}
.fab{display:none}
.ph{background:linear-gradient(135deg,var(--soft),color-mix(in srgb,var(--accent) 35%,var(--soft)))}
.reveal{opacity:0;transform:translateY(18px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}
.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}}
@media (max-width:900px){
  section{padding:80px 0}.wrap{padding:0 20px}
  .burger{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;cursor:pointer}
  .links{position:absolute;top:72px;left:0;right:0;flex-direction:column;align-items:stretch;gap:0;background:var(--bg);padding:8px 20px 20px;
    border-bottom:1px solid color-mix(in srgb,var(--ink) 8%,transparent);display:none}
  .links a{padding:14px 0;font-size:17px;color:var(--ink);border-bottom:1px solid color-mix(in srgb,var(--ink) 6%,transparent)}
  .links .btn{margin-top:14px;justify-content:center;border-bottom:0}
  .nt:checked~.links{display:flex}
  .about-grid,.visit-grid{grid-template-columns:1fr;gap:36px}
  .g-grid{grid-template-columns:1fr 1fr;grid-auto-rows:170px}
  .g-grid figure{grid-column:auto!important;grid-row:auto!important}.g-grid .g0{grid-column:1/-1!important;grid-row:span 2!important}
  .fab{display:grid;place-items:center;position:fixed;right:18px;bottom:18px;width:58px;height:58px;border-radius:50%;background:var(--accent);color:var(--on-accent);
    box-shadow:0 12px 28px -8px rgba(0,0,0,.4);z-index:30}
  .info-bar{grid-template-columns:1fr;padding:0}
  .map,.map iframe{min-height:300px}
}
"""

CSS_DESIGN = {
    # Editorial: warm paper, serif headline, tall arched photo on the right.
    "atelier": """
.hero{background:var(--bg)}
.hero-media{display:none}
.hero-in{display:grid;grid-template-columns:1.05fr .95fr;gap:64px;align-items:center;padding-top:64px;padding-bottom:88px}
.hero h1{font-size:clamp(44px,6.4vw,84px);line-height:.98;font-weight:560;font-variation-settings:"opsz" 144,"SOFT" 50}
.hero-side{position:relative}
.hero-side img,.hero-side .ph{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:999px 999px 22px 22px}
.hero-side::after{content:"";position:absolute;inset:auto -18px -18px auto;width:42%;aspect-ratio:1;border-radius:50%;border:1.5px solid var(--accent);opacity:.35;z-index:-1}
.info-bar{margin-top:-40px;border-radius:var(--r);overflow:hidden;box-shadow:0 30px 60px -40px color-mix(in srgb,var(--ink) 50%,transparent)}
.info-bar .info-item+.info-item{border-left:1px solid color-mix(in srgb,var(--ink) 7%,transparent)}
.services .svc{background:transparent;box-shadow:none;border-top:1.5px solid color-mix(in srgb,var(--ink) 14%,transparent);border-radius:0;padding:28px 4px 8px}
.services .svc:hover{transform:none;box-shadow:none;border-top-color:var(--accent)}
.services .svc h3{font-size:24px}
.about-media img{border-radius:22px 22px 999px 999px}
@media (max-width:900px){.hero-in{grid-template-columns:1fr;gap:40px;padding-top:40px;padding-bottom:64px}.info-bar{margin-top:0;border-radius:0}
  .info-bar .info-item+.info-item{border-left:0;border-top:1px solid color-mix(in srgb,var(--ink) 7%,transparent)}}
""",
    # Bold modern: full-bleed photo hero, white type, dark info strip, bento services.
    "studio": """
body{font-size:16px}
.hero{min-height:min(92vh,860px);display:flex;flex-direction:column;justify-content:flex-end;color:#fff;isolation:isolate}
.hero-media{position:absolute;inset:0;z-index:-1}
.hero-media img,.hero-media .ph{width:100%;height:100%;object-fit:cover}
.hero-media::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,8,10,.82) 0%,rgba(8,8,10,.55) 45%,rgba(8,8,10,.15) 100%),linear-gradient(0deg,rgba(8,8,10,.6),transparent 40%)}
.hero-in{display:block;padding-top:120px;padding-bottom:72px}
.hero-side{display:none}
.hero .eyebrow{color:#fff;opacity:.85}
.hero h1{font-size:clamp(46px,7.4vw,104px);line-height:.94;font-weight:700;letter-spacing:-.035em;max-width:13ch}
.hero .lead{color:rgba(255,255,255,.82);max-width:32em}
.hero .btn.ghost{color:#fff;border-color:rgba(255,255,255,.45)}
.hero .chips li{background:rgba(255,255,255,.1);box-shadow:0 0 0 1px rgba(255,255,255,.18);color:#fff;backdrop-filter:blur(6px)}
.hero .chips .i{color:var(--accent)}
.info-bar{max-width:none;padding:0;background:var(--ink)}
.info-bar .info-item{background:transparent;color:#fff;padding:26px 28px}
.info-bar .info-item b{color:rgba(255,255,255,.55)}
.info-bar .info-item+.info-item{border-left:1px solid rgba(255,255,255,.1)}
h2{font-weight:700;letter-spacing:-.03em}
.svc-grid{grid-template-columns:repeat(6,1fr)}
.svc{grid-column:span 2;background:var(--surface);border-radius:22px;padding:36px 32px}
.svc-grid.n2 .svc,.svc-grid.n4 .svc{grid-column:span 3}
.svc-grid.n5 .svc:nth-child(-n+2){grid-column:span 3}
.svc:first-child{background:var(--ink);color:#fff}.svc:first-child p{color:rgba(255,255,255,.7)}
.svc .num{font-size:44px;font-family:var(--display);font-weight:700;letter-spacing:-.04em;margin-bottom:28px;opacity:.9}
.about{background:var(--surface)}
.about-media img{border-radius:24px}
.visit{background:var(--bg)}
@media (max-width:900px){.svc-grid{grid-template-columns:1fr}.svc,.svc-grid .svc{grid-column:auto!important}
  .hero{min-height:auto}.hero-in{padding-top:96px;padding-bottom:48px}.info-bar .info-item+.info-item{border-left:0;border-top:1px solid rgba(255,255,255,.1)}}
""",
    # Calm and airy: centred hero over a soft panorama, rounded photos, gentle cards.
    "serene": """
body{font-size:16.5px}
h1,h2,h3{font-weight:600;letter-spacing:-.01em}
h2{font-size:clamp(36px,4.8vw,58px);line-height:1.04}
h3{font-size:25px}
.hero{background:linear-gradient(180deg,var(--soft),var(--bg) 70%);padding-top:0}
.hero-media{order:2;max-width:var(--max);margin:0 auto;padding:0 28px}
.hero-media img,.hero-media .ph{width:100%;aspect-ratio:21/9;object-fit:cover;border-radius:28px}
.hero{display:flex;flex-direction:column}
.hero-in{order:1;display:block;text-align:center;padding-top:88px;padding-bottom:56px;max-width:900px}
.hero-side{display:none}
.hero .eyebrow::before{display:none}
.hero h1{font-size:clamp(46px,6.8vw,92px);line-height:.98}
.hero .lead{margin-left:auto;margin-right:auto}
.hero .actions,.hero .chips{justify-content:center}
.info-bar{order:3;margin-top:-56px;width:calc(100% - 112px);max-width:980px;border-radius:22px;overflow:hidden;box-shadow:0 30px 60px -36px color-mix(in srgb,var(--ink) 45%,transparent);padding:0}
.info-bar .info-item+.info-item{border-left:1px solid color-mix(in srgb,var(--ink) 7%,transparent)}
.services{padding-top:120px}
.svc{border-radius:24px;text-align:left}
.svc .num{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--soft);color:var(--accent);letter-spacing:0;font-weight:600}
.about-media img{border-radius:999px 999px 28px 28px}
.g-grid figure{border-radius:22px}
.card,.map{border-radius:26px}
@media (max-width:900px){.hero-in{padding-top:56px}.hero-media img{aspect-ratio:4/3}.info-bar{width:auto;margin:24px 20px 0;max-width:none}
  .info-bar .info-item+.info-item{border-left:0;border-top:1px solid color-mix(in srgb,var(--ink) 7%,transparent)}}
""",
}


def main():
    if len(sys.argv) != 2:
        fail("usage: python3 _tools/build.py _specs/<slug>.json")
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = build(spec)
    print(f"built {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
