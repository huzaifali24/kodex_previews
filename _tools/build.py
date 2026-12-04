#!/usr/bin/env python3
"""Build a one-page concept website for a business from a JSON spec.

Usage:
    python3 _tools/build.py _specs/<slug>.json

Writes <slug>/index.html at the repo root. GitHub Pages (Jekyll) does not
publish folders starting with "_", so _tools/ and _specs/ stay private.

Design follows the frontend-design-anchors skill: each site commits to ONE
anchor (swiss, industrial, organic, lofi) and its locked tokens. No hybrids.
Content discipline: every string is real information from the spec or plain
standard UI copy. Nothing is invented to make a page look alive.

Every page carries a visible "concept preview" banner, an "illustrative
photos" note and noindex tags. See _tools/SPEC.md.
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
# Anchors and their locked tokens (from frontend-design-anchors).
# --------------------------------------------------------------------------
ANCHORS = {
    # Swiss: white, one sans family, one deliberate accent, hairline grid, left-aligned.
    "swiss": {"accents": {"red": "#E4002B", "orange": "#FF4F00", "blue": "#002FA7"}, "default": "red", "webfonts": False},
    # Industrial: black, mono only, one signal colour, 1px borders, no radius, tabular numerals.
    "industrial": {"accents": {"green": "#00E676", "red": "#FF3B30", "amber": "#FFB800", "lime": "#C6FF4A"}, "default": "amber", "webfonts": True},
    # Organic: sand surface, earth accents, Fraunces + warm sans, 16-32px radius, grain, gentle motion.
    "organic": {"accents": {"sage": "#8B9D83", "clay": "#B08B6E", "terracotta": "#C66B3D", "ochre": "#C08E3A", "moss": "#606C38"}, "default": "moss", "webfonts": True},
    # Lo-Fi: paper-yellow, colliding system fonts, rotated elements, halftone, riso misregistration, tape.
    "lofi": {"accents": {"riso": "#FF006E"}, "default": "riso", "webfonts": False},
}

NICHE_ALIASES = {
    "florist": "florist", "flower": "florist", "fiorist": "florist", "blumen": "florist", "kukka": "florist", "fleur": "florist",
    "groom": "pet", "pet": "pet", "dog": "pet", "hund": "pet", "koira": "pet", "toelett": "pet", "cane": "pet", "chien": "pet", "vet": "pet",
    "bak": "bakery", "bread": "bakery", "pastr": "bakery", "panific": "bakery", "pasticc": "bakery", "bäcker": "bakery", "leipo": "bakery", "boulang": "bakery",
    "barber": "barber", "barbier": "barber", "parturi": "barber",
    "salon": "salon", "hair": "salon", "parrucch": "salon", "coiff": "salon", "kampaam": "salon", "beauty": "salon",
    "music": "music", "musik": "music", "musiik": "music", "piano": "music", "guitar": "music", "musique": "music",
    "dance": "dance", "danza": "dance", "tanz": "dance", "tanssi": "dance", "danse": "dance", "ballet": "dance",
    "tutor": "tutoring", "ripetiz": "tutoring", "nachhilfe": "tutoring", "tukiopet": "tutoring", "lesson": "tutoring", "soutien": "tutoring",
    "tailor": "tailor", "sartor": "tailor", "schneider": "tailor", "ompelim": "tailor", "alteration": "tailor", "couture": "tailor",
    "clean": "cleaning", "laundr": "cleaning", "lavander": "cleaning", "reinigung": "cleaning", "pesula": "cleaning", "pressing": "cleaning", "siivo": "cleaning",
    "physio": "physio", "fisio": "physio", "fysio": "physio", "chiro": "physio", "massage": "physio", "kinés": "physio",
    "optic": "optician", "optik": "optician", "ottic": "optician", "eye": "optician", "opticien": "optician",
    "funeral": "funeral", "funebr": "funeral", "bestatt": "funeral", "hautaus": "funeral", "pompes": "funeral",
    "café": "cafe", "cafe": "cafe", "coffee": "cafe", "kahvi": "cafe",
}

ICON = {
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chat": '<path d="M4 5h16v11H8l-4 4z"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
}


def svg(name, size=20):
    return (f'<svg class="i" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


# Standard UI copy only. Swiss German uses "ss", never "ß".
STRINGS = {
    "en": dict(banner="Concept preview by KodeX Solution for {name}. This is not the official website of {name}.",
               banner_cta="Want it live? hello@kodexsolution.com", banner_remove="Not interested? Reply and we'll take it down.",
               services="Services", about="About", gallery="Gallery", visit="Visit", hours="Opening hours",
               address="Address", phone="Phone", call="Call", write="Email", whatsapp="WhatsApp",
               directions="Directions", closing="Get in touch",
               footer="Concept design by KodeX Solution", photos_note="Photos are illustrative stock images.", menu="Menu"),
    "it": dict(banner="Anteprima di concept realizzata da KodeX Solution per {name}. Non è il sito ufficiale di {name}.",
               banner_cta="Vuole metterlo online? hello@kodexsolution.com", banner_remove="Non le interessa? Ci risponda e lo rimuoviamo.",
               services="Servizi", about="Chi siamo", gallery="Galleria", visit="Dove siamo", hours="Orari di apertura",
               address="Indirizzo", phone="Telefono", call="Chiama", write="Scrivi", whatsapp="WhatsApp",
               directions="Indicazioni", closing="Contattaci",
               footer="Concept di KodeX Solution", photos_note="Le foto sono immagini illustrative.", menu="Menu"),
    "de": dict(banner="Konzeptvorschau von KodeX Solution für {name}. Dies ist nicht die offizielle Website von {name}.",
               banner_cta="Online schalten? hello@kodexsolution.com", banner_remove="Kein Interesse? Kurz antworten, wir entfernen sie.",
               services="Angebot", about="Über uns", gallery="Galerie", visit="Besuch", hours="Öffnungszeiten",
               address="Adresse", phone="Telefon", call="Anrufen", write="E-Mail senden", whatsapp="WhatsApp",
               directions="Route", closing="Kontakt aufnehmen",
               footer="Konzept von KodeX Solution", photos_note="Fotos sind Symbolbilder.", menu="Menü"),
    "fr": dict(banner="Aperçu conceptuel réalisé par KodeX Solution pour {name}. Ce n'est pas le site officiel de {name}.",
               banner_cta="Le mettre en ligne ? hello@kodexsolution.com", banner_remove="Pas intéressé ? Répondez-nous et nous le retirons.",
               services="Services", about="À propos", gallery="Galerie", visit="Nous trouver", hours="Horaires",
               address="Adresse", phone="Téléphone", call="Appeler", write="Écrire", whatsapp="WhatsApp",
               directions="Itinéraire", closing="Nous contacter",
               footer="Concept par KodeX Solution", photos_note="Photos d'illustration.", menu="Menu"),
    "fi": dict(banner="KodeX Solutionin konseptiluonnos yritykselle {name}. Tämä ei ole yrityksen virallinen verkkosivusto.",
               banner_cta="Haluatteko sen julki? hello@kodexsolution.com", banner_remove="Ei kiinnosta? Vastatkaa, niin poistamme sen.",
               services="Palvelut", about="Meistä", gallery="Galleria", visit="Sijainti", hours="Aukioloajat",
               address="Osoite", phone="Puhelin", call="Soita", write="Lähetä sähköpostia", whatsapp="WhatsApp",
               directions="Reittiohjeet", closing="Ota yhteyttä",
               footer="Konsepti: KodeX Solution", photos_note="Kuvat ovat havainnollistavia kuvapankkikuvia.", menu="Valikko"),
}

REQUIRED = ["slug", "lang", "business_name", "tagline", "city", "niche", "anchor", "intro", "services", "about"]


def esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def fail(msg):
    sys.exit(f"build.py: {msg}")


# --------------------------------------------------------------------------
# Photos
# --------------------------------------------------------------------------
def niche_key(niche, library):
    n = niche.lower()
    if n in library:
        return n
    for frag, key in NICHE_ALIASES.items():
        if frag in n and key in library:
            return key
    return "generic" if "generic" in library else None


def pick_photos(spec, library):
    """Deterministic per-business choice so two leads in one niche get different photos."""
    key = niche_key(spec["niche"], library) if library else None
    pool = list(library.get(key, [])) if key else []
    seed = int(hashlib.sha256(spec["slug"].encode()).hexdigest(), 16)
    if pool:
        k = seed % len(pool)
        pool = pool[k:] + pool[:k]
    land = [p for p in pool if p["w"] >= p["h"]] or pool
    port = [p for p in pool if p["h"] > p["w"]] or pool
    used = set()

    def take(cands):
        for p in cands:
            if p["file"] not in used:
                used.add(p["file"])
                return p
        return cands[0] if cands else None

    chosen = {"hero": take(land), "about": take(port), "closing": take(land)}
    chosen["gallery"] = [p for p in pool if p["file"] not in used][:4]
    by_file = {p["file"]: p for v in library.values() for p in v} if library else {}
    override = spec.get("photos") or {}
    for slot in ("hero", "about", "closing"):
        if override.get(slot) in by_file:
            chosen[slot] = by_file[override[slot]]
    if override.get("gallery"):
        chosen["gallery"] = [by_file[f] for f in override["gallery"] if f in by_file] or chosen["gallery"]
    return chosen


def img(p, cls="", sizes="100vw", eager=False):
    if not p:
        return f'<div class="ph {cls}" aria-hidden="true"></div>'
    base = "../assets/photos/" + p["file"]
    small = base.replace("-1600.jpg", "-800.jpg")
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{cls}" src="{esc(base)}" srcset="{esc(small)} 800w, {esc(base)} 1600w" sizes="{sizes}" '
            f'width="{p["w"]}" height="{p["h"]}" alt="{esc(p.get("alt", ""))}" {load}>')


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------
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
    anchor = spec["anchor"]
    if anchor not in ANCHORS:
        fail(f"anchor must be one of {sorted(ANCHORS)}")
    accents = ANCHORS[anchor]["accents"]
    accent_name = spec.get("accent", ANCHORS[anchor]["default"])
    if accent_name not in accents:
        fail(f"accent for {anchor} must be one of {sorted(accents)}")
    accent = accents[accent_name]
    services = spec["services"]
    if not (2 <= len(services) <= 6):
        fail("services needs 2-6 items")

    t = dict(STRINGS[lang], **spec.get("strings", {}))
    name = spec["business_name"]
    library = json.loads(PHOTO_LIB.read_text()) if PHOTO_LIB.exists() else {}
    ph = pick_photos(spec, library)

    phone = spec.get("phone", "")
    tel = re.sub(r"[^\d+]", "", phone)
    email = spec.get("email", "")
    wa = re.sub(r"[^\d]", "", spec.get("whatsapp", ""))
    address = spec.get("address", "")
    hours = spec.get("hours") or []
    map_q = spec.get("map_query") or (f"{name}, {address}" if address else f"{name}, {spec['city']}")
    directions = f"https://www.google.com/maps/search/?api=1&query={quote(map_q)}"

    primary = ""
    if phone:
        primary = f'<a class="btn" href="tel:{esc(tel)}">{svg("phone", 18)}<span>{esc(t["call"])} {esc(phone)}</span></a>'
    elif email:
        primary = f'<a class="btn" href="mailto:{esc(email)}">{svg("mail", 18)}<span>{esc(t["write"])}</span></a>'
    secondary = f'<a class="btn alt" href="#services"><span>{esc(t["services"])}</span>{svg("arrow", 18)}</a>'

    chips = "".join(f"<li>{esc(h)}</li>" for h in spec.get("highlights", [])[:4])
    chips_html = f'<ul class="chips">{chips}</ul>' if chips else ""

    facts = []
    if hours:
        facts.append((t["hours"], f'{esc(hours[0][0])} <span class="num">{esc(hours[0][1])}</span>'))
    if address:
        facts.append((t["address"], esc(address)))
    if phone:
        facts.append((t["phone"], f'<a href="tel:{esc(tel)}" class="num">{esc(phone)}</a>'))
    facts_html = "".join(f'<div class="fact"><dt>{esc(label)}</dt><dd>{val}</dd></div>' for label, val in facts)
    facts_html = f'<dl class="facts">{facts_html}</dl>' if facts_html else ""

    svc_html = "".join(
        f'<li class="svc reveal"><span class="n num">{i:02d}</span><div><h3>{esc(s["title"])}</h3>'
        f'<p>{esc(s.get("text", ""))}</p>'
        + (f'<p class="price num">{esc(s["price"])}</p>' if s.get("price") else "")
        + "</div></li>"
        for i, s in enumerate(services, 1))

    points = "".join(f"<li>{esc(p)}</li>" for p in spec.get("about_points", [])[:4])

    gal = ph["gallery"]
    gallery_html = ""
    if len(gal) >= 3:
        cells = "".join(f'<figure class="g g{i} reveal">{img(p, "", "(max-width: 860px) 50vw, 25vw")}</figure>'
                        for i, p in enumerate(gal[:4]))
        gallery_html = f'<section id="gallery" class="gallery"><div class="wrap"><div class="g-grid">{cells}</div></div></section>'

    hours_rows = "".join(f'<tr><th>{esc(d)}</th><td class="num">{esc(h)}</td></tr>' for d, h in hours)
    contact = []
    if address:
        contact.append(f'<li>{svg("pin")}<span>{esc(address)}</span></li>')
    if phone:
        contact.append(f'<li>{svg("phone")}<a href="tel:{esc(tel)}" class="num">{esc(phone)}</a></li>')
    if email:
        contact.append(f'<li>{svg("mail")}<a href="mailto:{esc(email)}">{esc(email)}</a></li>')
    if wa:
        contact.append(f'<li>{svg("chat")}<a href="https://wa.me/{esc(wa)}">{esc(t["whatsapp"])}</a></li>')

    closing_btns = []
    if phone:
        closing_btns.append(f'<a class="btn" href="tel:{esc(tel)}">{svg("phone", 18)}<span>{esc(phone)}</span></a>')
    if email:
        closing_btns.append(f'<a class="btn alt" href="mailto:{esc(email)}">{svg("mail", 18)}<span>{esc(t["write"])}</span></a>')

    fab = ""
    if wa:
        fab = f'<a class="fab" href="https://wa.me/{esc(wa)}" aria-label="{esc(t["whatsapp"])}">{svg("chat", 24)}</a>'
    elif phone:
        fab = f'<a class="fab" href="tel:{esc(tel)}" aria-label="{esc(t["call"])}">{svg("phone", 24)}</a>'

    loc = esc(spec.get("eyebrow") or spec["city"])
    copy = (f'<p class="loc">{loc}</p><h1>{esc(spec["tagline"])}</h1><p class="lead">{esc(spec["intro"])}</p>'
            f'<div class="actions">{primary}{secondary}</div>{chips_html}')

    # Anchor-specific hero (each anchor's differentiator lives here).
    if anchor == "swiss":
        hero = f"""
<section class="hero">
  <div class="gridlines" aria-hidden="true">{"<span></span>" * 12}</div>
  <div class="wrap hero-in">
    <p class="loc">{loc}</p>
    <h1>{esc(spec["tagline"])}</h1>
    <div class="hero-row">
      <div class="hero-copy"><p class="lead">{esc(spec["intro"])}</p><div class="actions">{primary}{secondary}</div>{chips_html}</div>
      <div class="hero-photo">{img(ph["hero"], "", "(max-width: 860px) 100vw, 55vw", True)}</div>
    </div>
    {facts_html}
  </div>
</section>"""
    elif anchor == "lofi":
        hero = f"""
<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">{copy}</div>
    <div class="collage">
      <figure class="c1"><span class="tape"></span>{img(ph["hero"], "", "(max-width: 860px) 90vw, 40vw", True)}</figure>
      <figure class="c2"><span class="tape"></span>{img(ph["about"], "", "(max-width: 860px) 60vw, 22vw")}</figure>
    </div>
  </div>
  <div class="wrap">{facts_html}</div>
</section>"""
    else:  # industrial, organic
        photo = img(ph["hero"], "", "(max-width: 860px) 100vw, 45vw", True)
        if anchor == "organic":
            photo = f'<div class="breathe">{photo}</div>'
        hero = f"""
<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-copy">{copy}</div>
    <div class="hero-photo">{photo}</div>
  </div>
  <div class="wrap">{facts_html}</div>
</section>"""

    fonts_link = '<link rel="stylesheet" href="../assets/fonts/fonts.css">' if ANCHORS[anchor]["webfonts"] else ""
    page = f"""<!DOCTYPE html>
<html lang="{esc(lang)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="googlebot" content="noindex, nofollow">
<title>{esc(name)}, {esc(spec["city"])} | Concept preview by KodeX Solution</title>
<meta name="description" content="{esc(spec["intro"])}">
{fonts_link}
<style>
:root{{--accent:{accent}}}
{CSS_BASE}
{CSS[anchor]}
</style>
</head>
<body class="a-{anchor}">
<div class="concept" role="note"><b>{esc(t["banner"].format(name=name))}</b><span>{esc(t["banner_cta"])}</span><span>{esc(t["banner_remove"])}</span></div>
<header class="nav" id="top">
  <div class="wrap nav-in">
    <a class="brand" href="#top">{esc(name)}</a>
    <input type="checkbox" id="nt" class="nt" aria-label="{esc(t["menu"])}">
    <label for="nt" class="burger">{svg("menu", 24)}</label>
    <nav class="links">
      <a href="#services">{esc(t["services"])}</a><a href="#about">{esc(t["about"])}</a>
      {f'<a href="#gallery">{esc(t["gallery"])}</a>' if gallery_html else ""}<a href="#visit">{esc(t["visit"])}</a>
      {f'<a class="btn small" href="tel:{esc(tel)}">{svg("phone", 16)}<span>{esc(t["call"])}</span></a>' if phone else ""}
    </nav>
  </div>
</header>
{hero}
<section id="services" class="services">
  <div class="wrap">
    <h2 class="reveal">{esc(spec.get("services_title") or t["services"])}</h2>
    {f'<p class="sub reveal">{esc(spec["services_intro"])}</p>' if spec.get("services_intro") else ""}
    <ol class="svc-list">{svc_html}</ol>
  </div>
</section>
<section id="about" class="about">
  <div class="wrap about-in">
    <div class="about-photo reveal">{img(ph["about"], "", "(max-width: 860px) 100vw, 45vw")}</div>
    <div class="about-copy reveal">
      <h2>{esc(spec.get("about_title") or t["about"])}</h2>
      <p>{esc(spec["about"])}</p>
      {f'<ul class="points">{points}</ul>' if points else ""}
    </div>
  </div>
</section>
{gallery_html}
<section id="visit" class="visit">
  <div class="wrap visit-in">
    <div class="visit-info reveal">
      <h2>{esc(t["visit"])}</h2>
      {f'<h3>{esc(t["hours"])}</h3><table>{hours_rows}</table>' if hours_rows else ""}
      <ul class="contact">{"".join(contact)}</ul>
      <a class="btn small" href="{esc(directions)}" target="_blank" rel="noopener">{svg("pin", 16)}<span>{esc(t["directions"])}</span></a>
    </div>
    <div class="map reveal"><iframe title="Map: {esc(name)}" loading="lazy" referrerpolicy="no-referrer"
      src="https://www.google.com/maps?q={quote(map_q)}&amp;output=embed"></iframe></div>
  </div>
</section>
<section class="closing">
  <div class="closing-photo">{img(ph["closing"])}</div>
  <div class="wrap closing-in reveal">
    <h2>{esc(spec.get("closing_title") or t["closing"])}</h2>
    {f'<p>{esc(spec["closing_text"])}</p>' if spec.get("closing_text") else ""}
    <div class="actions">{"".join(closing_btns)}</div>
  </div>
</section>
<footer class="foot">
  <div class="wrap foot-in">
    <p><b>{esc(name)}</b>, {esc(spec["city"])}</p>
    <p class="fine">{esc(t["footer"])}: <a href="https://www.kodexsolution.com">kodexsolution.com</a>. {esc(t["photos_note"])}</p>
  </div>
</footer>
{fab}
<script>
(function(){{
  var els=document.querySelectorAll('.reveal');
  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){{els.forEach(function(e){{e.classList.add('in')}});return}}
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
# CSS: structure shared by all anchors (no colours, faces or radii here).
# --------------------------------------------------------------------------
CSS_BASE = """
*,*::before,*::after{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:80px}
body{margin:0;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}a{color:inherit}
h1,h2,h3,p{margin:0}
.wrap{max-width:1240px;margin:0 auto;padding:0 32px}
.i{flex:none}
.concept{background:#000;color:#ddd;font:12.5px/1.45 Helvetica,Arial,sans-serif;padding:8px 16px;display:flex;flex-wrap:wrap;gap:2px 14px;justify-content:center;text-align:center}
.concept b{color:#fff}
.nav{position:sticky;top:0;z-index:20}
.nav-in{display:flex;align-items:center;justify-content:space-between;height:72px}
.brand{text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.links{display:flex;align-items:center;gap:28px}.links a{text-decoration:none}
.nt,.burger{display:none}
.btn{display:inline-flex;align-items:center;gap:10px;text-decoration:none;padding:15px 22px;line-height:1}
.btn.small{padding:11px 16px}
.actions{display:flex;flex-wrap:wrap;gap:12px}
.chips{list-style:none;padding:0;margin:28px 0 0;display:flex;flex-wrap:wrap;gap:8px}
.facts{margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}
.fact dt{margin-bottom:6px}.fact dd{margin:0}.fact a{text-decoration:none}
section{padding:112px 0}
.hero{padding:0;position:relative}
.svc-list{list-style:none;margin:0;padding:0}
.svc h3{margin-bottom:8px}
.about-in{display:grid;grid-template-columns:1fr 1fr;gap:72px;align-items:center}
.about-photo img,.about-photo .ph{width:100%;aspect-ratio:4/5;object-fit:cover}
.about-copy p{margin-top:22px}
.points{margin:26px 0 0;padding-left:1.2em;display:grid;gap:10px}
.g-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.g{margin:0;overflow:hidden}.g img,.g .ph{width:100%;aspect-ratio:3/4;object-fit:cover}
.visit-in{display:grid;grid-template-columns:.9fr 1.1fr;gap:48px;align-items:start}
.visit-info h3{margin:32px 0 10px}
table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:10px 0}td{text-align:right}
.contact{list-style:none;padding:0;margin:28px 0;display:grid;gap:12px}
.contact li{display:flex;gap:12px;align-items:flex-start}.contact a{text-decoration:none}
.map{min-height:440px}.map iframe{width:100%;height:100%;min-height:440px;border:0;display:block}
.closing{position:relative;overflow:hidden;isolation:isolate;padding:150px 0}
.closing-photo{position:absolute;inset:0;z-index:-1}.closing-photo img,.closing-photo .ph{width:100%;height:100%;object-fit:cover}
.closing-in p{margin-top:18px;max-width:36em}
.closing .actions{margin-top:34px}
.foot{padding:40px 0 56px}.foot-in{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px}
.fab{display:none}
.ph{min-height:240px;background:repeating-linear-gradient(45deg,rgba(128,128,128,.12) 0 10px,rgba(128,128,128,.2) 10px 20px)}
.num{font-variant-numeric:tabular-nums}
.reveal{opacity:0;transform:translateY(16px);transition:opacity .45s ease,transform .45s ease}
.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}*{animation:none!important}}
@media (max-width:860px){
  section{padding:80px 0}.wrap{padding:0 20px}
  .burger{display:grid;place-items:center;width:44px;height:44px;cursor:pointer}
  .links{position:absolute;top:72px;left:0;right:0;flex-direction:column;align-items:stretch;gap:0;padding:8px 20px 20px;display:none}
  .links a{padding:14px 0}.links .btn{margin-top:12px;justify-content:center}
  .nt:checked~.links{display:flex}
  .about-in,.visit-in{grid-template-columns:1fr;gap:36px}
  .g-grid{grid-template-columns:1fr 1fr}
  .fab{display:grid;place-items:center;position:fixed;right:18px;bottom:18px;width:58px;height:58px;z-index:30}
  .map,.map iframe{min-height:300px}
}
"""

GRAIN = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0'/></filter>"
         "<rect width='100%' height='100%' filter='url(%23n)'/></svg>\")")

CSS = {
    # ---------------------------------------------------------------- SWISS
    # Differentiator: a visible 12-column hairline grid behind the hero, with
    # services set as oversized condensed folio numerals.
    "swiss": """
body{background:#FFFFFF;color:#111;font:17px/1.55 "Helvetica Neue",Helvetica,Arial,sans-serif}
.nav{background:#FFFFFF;border-bottom:1px solid #111}
.brand{font-weight:700;font-size:19px;letter-spacing:-.01em}
.links a{font-size:15px}.links a:hover{color:var(--accent)}
.btn{background:var(--accent);color:#fff;font-weight:700;font-size:15.5px;border:1px solid var(--accent)}
.btn:hover{background:#111;border-color:#111}
.btn.alt{background:#fff;color:#111;border-color:#111}.btn.alt:hover{background:#111;color:#fff}
.links .btn{color:#fff}
.gridlines{position:absolute;inset:0;max-width:1240px;margin:0 auto;padding:0 32px;display:grid;grid-template-columns:repeat(12,1fr);pointer-events:none}
.gridlines span{border-left:1px solid #E6E6E8}.gridlines span:last-child{border-right:1px solid #E6E6E8}
.hero-in{position:relative;padding-top:56px;padding-bottom:0}
.loc{font-size:15px;font-weight:700;color:var(--accent);margin-bottom:18px}
.hero h1{font-size:clamp(48px,8.2vw,124px);line-height:.92;font-weight:700;letter-spacing:-.045em;max-width:11ch}
.hero-row{display:grid;grid-template-columns:5fr 7fr;gap:32px;margin-top:48px;align-items:end}
.lead{font-size:20px;line-height:1.45;margin-bottom:30px;max-width:26em}
.chips li{font-size:14px;padding:6px 12px;border:1px solid #111;background:#fff}
.hero-photo img,.hero-photo .ph{width:100%;aspect-ratio:3/2;object-fit:cover}
.facts{margin-top:48px;border-top:1px solid #111;border-bottom:1px solid #111;background:#fff}
.fact{padding:20px 20px 22px 0}.fact+.fact{padding-left:20px;border-left:1px solid #111}
.fact dt{font-size:13px;font-weight:700;color:var(--accent)}.fact dd{font-size:17px}
h2{font-size:clamp(40px,5.4vw,72px);line-height:.96;font-weight:700;letter-spacing:-.04em}
.services .sub{font-size:19px;margin-top:18px;max-width:34em}
.svc-list{margin-top:56px;border-top:1px solid #111}
.svc{display:grid;grid-template-columns:2fr 10fr;gap:32px;padding:30px 0;border-bottom:1px solid #111;align-items:start}
.svc .n{font-size:clamp(56px,7vw,104px);line-height:.8;font-weight:700;font-stretch:condensed;letter-spacing:-.05em;color:var(--accent)}
.svc h3{font-size:26px;font-weight:700;letter-spacing:-.02em}.svc p{max-width:40em;color:#444}
.svc .price{color:#111;font-weight:700;margin-top:10px}
.about{border-top:1px solid #111}
.about-copy p{font-size:19px;color:#333}
.points li::marker{color:var(--accent)}
.gallery{padding-top:0}
.visit{background:#F7F7F8;border-top:1px solid #111}
.visit-info h3{font-size:15px;font-weight:700;color:var(--accent)}
th,td{border-bottom:1px solid #111;font-size:16px}th{font-weight:400}
.contact .i{color:var(--accent);margin-top:3px}
.closing{color:#fff}
.closing-photo::after{content:"";position:absolute;inset:0;background:var(--accent);mix-blend-mode:multiply;opacity:.88}
.closing h2{font-size:clamp(48px,7vw,104px)}
.closing .btn{background:#fff;color:#111;border-color:#fff}.closing .btn.alt{background:transparent;color:#fff;border-color:#fff}
.foot{border-top:1px solid #111;font-size:14px}.fine{color:#555}
.fab{background:var(--accent);color:#fff}
@media (max-width:860px){.gridlines{display:none}.hero-row{grid-template-columns:1fr}.svc{grid-template-columns:1fr;gap:12px}
  .fact+.fact{padding-left:0;border-left:0;border-top:1px solid #111}.links{background:#fff;border-bottom:1px solid #111}.links a{border-bottom:1px solid #E6E6E8}}
""",
    # ----------------------------------------------------------- INDUSTRIAL
    # Differentiator: services as a full-width index whose rows invert to the
    # signal colour on hover; every number set in tabular mono.
    "industrial": """
body{background:#0B0C0A;color:#E9E9E6;font:15.5px/1.65 "IBM Plex Mono",ui-monospace,monospace}
.nav{background:#0B0C0A;border-bottom:1px solid #2A2B28}
.brand{font-weight:600;font-size:16px;text-transform:uppercase;letter-spacing:.04em}
.links a{font-size:14px;color:#A8A9A4}.links a:hover{color:var(--accent)}
.btn{background:var(--accent);color:#0B0C0A;font-weight:600;font-size:14.5px;border:1px solid var(--accent);border-radius:0}
.btn:hover{background:#0B0C0A;color:var(--accent)}
.btn.alt{background:transparent;color:#E9E9E6;border-color:#4A4B47}.btn.alt:hover{border-color:var(--accent);color:var(--accent)}
.links .btn{color:#0B0C0A}.links .btn:hover{color:var(--accent)}
.hero-in{display:grid;grid-template-columns:7fr 5fr;gap:48px;align-items:end;padding-top:72px;padding-bottom:48px}
.loc{font-size:14px;color:var(--accent);margin-bottom:22px}
.hero h1{font-size:clamp(38px,5.6vw,80px);line-height:1;font-weight:600;letter-spacing:-.03em}
.lead{font-size:17px;color:#A8A9A4;margin:24px 0 32px;max-width:34em}
.chips li{font-size:13px;padding:5px 10px;border:1px solid #4A4B47}
.hero-photo{border:1px solid #2A2B28}
.hero-photo img,.hero-photo .ph{width:100%;aspect-ratio:4/5;object-fit:cover;filter:grayscale(1) contrast(1.08)}
.facts{border:1px solid #2A2B28;margin-bottom:24px}
.fact{padding:18px 20px}.fact+.fact{border-left:1px solid #2A2B28}
.fact dt{font-size:12.5px;color:#7C7D78;text-transform:uppercase;letter-spacing:.06em}.fact dd{font-size:15px}
h2{font-size:clamp(30px,3.6vw,48px);line-height:1.05;font-weight:600;letter-spacing:-.02em}
.services .sub{color:#A8A9A4;margin-top:16px;max-width:40em}
.svc-list{margin-top:48px;border-top:1px solid #2A2B28}
.svc{display:grid;grid-template-columns:120px 1fr;gap:24px;padding:26px 16px;border-bottom:1px solid #2A2B28;transition:background .15s,color .15s}
.svc .n{font-size:15px;color:var(--accent)}
.svc h3{font-size:20px;font-weight:600}.svc p{color:#A8A9A4;max-width:52em}
.svc:hover{background:var(--accent);color:#0B0C0A}.svc:hover .n,.svc:hover p{color:#0B0C0A}
.about{border-top:1px solid #2A2B28}
.about-photo{border:1px solid #2A2B28}.about-photo img{filter:grayscale(1) contrast(1.08)}
.about-copy p{color:#A8A9A4;font-size:16.5px}
.points li::marker{color:var(--accent)}
.gallery{padding-top:0}.g{border:1px solid #2A2B28}.g img{filter:grayscale(1) contrast(1.08)}
.visit{border-top:1px solid #2A2B28}
.visit-info h3{font-size:13px;color:#7C7D78;text-transform:uppercase;letter-spacing:.06em}
th,td{border-bottom:1px solid #2A2B28;font-size:15px}th{font-weight:400;color:#A8A9A4}
.contact .i{color:var(--accent);margin-top:3px}
.map{border:1px solid #2A2B28}.map iframe{filter:grayscale(1) invert(.92) contrast(.9)}
.closing{border-top:1px solid #2A2B28}
.closing-photo img{filter:grayscale(1) contrast(1.1) brightness(.35)}
.closing h2{font-size:clamp(38px,5.6vw,80px);max-width:14ch}
.closing-in p{color:#A8A9A4}
.foot{border-top:1px solid #2A2B28;font-size:13px}.fine{color:#7C7D78}
.fab{background:var(--accent);color:#0B0C0A}
@media (max-width:860px){.hero-in{grid-template-columns:1fr}.svc{grid-template-columns:1fr;gap:8px}
  .fact+.fact{border-left:0;border-top:1px solid #2A2B28}.links{background:#0B0C0A;border-bottom:1px solid #2A2B28}.links a{border-bottom:1px solid #2A2B28}}
""",
    # -------------------------------------------------------------- ORGANIC
    # Differentiator: the hero photo sits in a soft organic blob that slowly
    # breathes; a 3% grain lies over the whole sand surface.
    "organic": """
body{background:#E8DCC7;color:#2F2A22;font:17px/1.65 "Epilogue Variable",system-ui,sans-serif;position:relative}
body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:50;opacity:.03;background-image:GRAIN}
.nav{background:rgba(232,220,199,.9);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}
.brand{font:600 22px/1.1 "Fraunces Variable",Georgia,serif;letter-spacing:-.01em}
.links a{font-size:15.5px;color:#5A5145}.links a:hover{color:var(--accent)}
.btn{background:var(--accent);color:#F3ECDF;font-weight:600;font-size:15.5px;border-radius:999px;transition:transform .4s ease}
.btn:hover{transform:translateY(-2px)}
.btn.alt{background:transparent;color:#2F2A22;box-shadow:inset 0 0 0 1.5px #2F2A22}
.links .btn{color:#F3ECDF}
.hero-in{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center;padding-top:64px;padding-bottom:64px}
.loc{font-size:15px;font-weight:600;color:var(--accent);margin-bottom:18px}
.hero h1{font:560 clamp(46px,6.4vw,88px)/.98 "Fraunces Variable",Georgia,serif;letter-spacing:-.025em;font-variation-settings:"opsz" 144,"SOFT" 100,"WONK" 1}
.lead{font-size:19px;color:#5A5145;margin:24px 0 32px;max-width:32em}
.chips li{font-size:14px;padding:7px 14px;border-radius:999px;background:#D4B895}
.hero-photo{display:grid;place-items:center}
.breathe{width:100%;overflow:hidden;border-radius:42% 58% 55% 45% / 48% 40% 60% 52%;animation:breathe 9s ease-in-out infinite;aspect-ratio:1}
.breathe img,.breathe .ph{width:100%;height:100%;object-fit:cover}
@keyframes breathe{0%,100%{border-radius:42% 58% 55% 45% / 48% 40% 60% 52%;transform:scale(1)}50%{border-radius:55% 45% 42% 58% / 40% 55% 45% 60%;transform:scale(1.02)}}
.facts{background:#D4B895;border-radius:28px;padding:8px}
.fact{padding:18px 22px}.fact dt{font-size:13.5px;font-weight:600;color:#5A5145}.fact dd{font-size:16px}
h2{font:560 clamp(36px,4.6vw,60px)/1.02 "Fraunces Variable",Georgia,serif;letter-spacing:-.02em;font-variation-settings:"opsz" 144,"SOFT" 100}
.services .sub{color:#5A5145;margin-top:16px;max-width:36em}
.svc-list{margin-top:48px;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.svc{background:#D4B895;border-radius:28px;padding:30px 28px;display:grid;gap:18px;transition:transform .45s ease}
.svc:hover{transform:translateY(-4px)}
.svc .n{font:600 15px/1 "Epilogue Variable",sans-serif;color:var(--accent)}
.svc h3{font:600 24px/1.2 "Fraunces Variable",Georgia,serif}.svc p{color:#4A4238}
.about-photo img{border-radius:28px}
.about-copy p{font-size:18.5px;color:#4A4238}
.points li::marker{color:var(--accent)}
.gallery{padding-top:0}.g{border-radius:24px}
.visit{background:#D4B895}
.visit-info h3{font-size:15px;font-weight:600;color:#5A5145}
th,td{border-bottom:1px solid rgba(47,42,34,.18);font-size:16px}th{font-weight:400;color:#5A5145}
.contact .i{color:var(--accent);margin-top:3px}
.map{border-radius:28px;overflow:hidden}.map iframe{filter:sepia(.25) saturate(.8)}
.closing{color:#F3ECDF;margin:0 32px 32px;border-radius:32px}
.closing-photo::after{content:"";position:absolute;inset:0;background:var(--accent);opacity:.82}
.closing h2{font-size:clamp(42px,5.6vw,76px);max-width:14ch}
.closing .btn{background:#F3ECDF;color:#2F2A22}.closing .btn.alt{background:transparent;color:#F3ECDF;box-shadow:inset 0 0 0 1.5px #F3ECDF}
.foot{font-size:14px}.fine{color:#5A5145}
.fab{background:var(--accent);color:#F3ECDF;border-radius:50%}
@media (max-width:860px){.hero-in{grid-template-columns:1fr;gap:40px}.closing{margin:0 12px 12px}.links{background:#E8DCC7}}
""".replace("GRAIN", GRAIN),
    # ---------------------------------------------------------------- LO-FI
    # Differentiator: a taped, rotated photo collage with halftone dots, and a
    # headline printed with riso misregistration.
    "lofi": """
body{background:#EDE4CF;color:#1A1A1A;font:17px/1.6 "Times New Roman",Times,serif}
.nav{background:#EDE4CF;border-bottom:2px solid #1A1A1A}
.brand{font:700 20px/1.1 Helvetica,Arial,sans-serif;letter-spacing:-.02em}
.links a{font:15px/1 "Courier New",Courier,monospace}.links a:hover{background:#1A1A1A;color:#EDE4CF}
.btn{background:#1A1A1A;color:#EDE4CF;font:700 15px/1 Helvetica,Arial,sans-serif;transform:rotate(-1.5deg);box-shadow:4px 4px 0 var(--accent)}
.btn:hover{transform:rotate(1deg)}
.btn.alt{background:#EDE4CF;color:#1A1A1A;border:2px solid #1A1A1A;transform:rotate(1.5deg);box-shadow:none}
.links .btn{color:#EDE4CF}.links .btn:hover{background:#1A1A1A}
.hero-in{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center;padding-top:64px;padding-bottom:56px}
.loc{font:15px/1 "Courier New",Courier,monospace;margin-bottom:20px;display:inline-block;background:#1A1A1A;color:#EDE4CF;padding:6px 10px;transform:rotate(-2deg)}
.hero h1{font:700 clamp(50px,7.6vw,112px)/.9 Helvetica,Arial,sans-serif;letter-spacing:-.04em;text-shadow:3px 0 #FF006E,-3px 0 #00FFCC}
.lead{font-size:21px;margin:26px 0 32px;max-width:28em}
.chips li{font:14px/1.2 "Courier New",Courier,monospace;padding:6px 10px;border:1.5px dashed #1A1A1A}
.chips li:nth-child(odd){transform:rotate(-2deg)}.chips li:nth-child(even){transform:rotate(2deg)}
.collage{position:relative;min-height:520px}
.collage figure{position:absolute;margin:0;background:#fff;padding:10px 10px 34px;box-shadow:0 2px 0 rgba(0,0,0,.15)}
.collage figure::after{content:"";position:absolute;inset:10px 10px 34px;background-image:radial-gradient(rgba(26,26,26,.28) 1px,transparent 1.4px);background-size:5px 5px;mix-blend-mode:multiply;pointer-events:none}
.collage img,.collage .ph{width:100%;height:100%;object-fit:cover;filter:contrast(1.1) saturate(.85)}
.c1{width:78%;height:72%;top:0;right:0;transform:rotate(4deg)}
.c2{width:52%;height:52%;bottom:0;left:0;transform:rotate(-6deg)}
.tape{position:absolute;top:-14px;left:50%;width:110px;height:30px;margin-left:-55px;background:rgba(255,0,110,.28);transform:rotate(-3deg);z-index:2}
.c2 .tape{background:rgba(0,255,204,.35);transform:rotate(5deg)}
.facts{border:2px solid #1A1A1A;transform:rotate(-.6deg);background:#EDE4CF}
.fact{padding:16px 20px}.fact+.fact{border-left:2px dashed #1A1A1A}
.fact dt{font:13px/1 "Courier New",Courier,monospace;margin-bottom:8px}.fact dd{font-size:18px}
h2{font:700 clamp(40px,5.4vw,76px)/.95 Helvetica,Arial,sans-serif;letter-spacing:-.035em;text-shadow:2px 0 #FF006E,-2px 0 #00FFCC}
.services .sub{font-size:19px;margin-top:16px;max-width:34em}
.svc-list{margin-top:48px;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:26px}
.svc{background:#fff;padding:26px 24px 30px;box-shadow:3px 3px 0 #1A1A1A;border:1.5px solid #1A1A1A}
.svc:nth-child(odd){transform:rotate(-1.5deg)}.svc:nth-child(even){transform:rotate(1.2deg)}
.svc .n{display:block;font:15px/1 "Courier New",Courier,monospace;color:#FF006E;margin-bottom:16px}
.svc h3{font:700 22px/1.15 Helvetica,Arial,sans-serif;letter-spacing:-.02em}
.about-photo{position:relative;background:#fff;padding:12px 12px 40px;transform:rotate(-2.5deg);border:1.5px solid #1A1A1A}
.about-photo::after{content:"";position:absolute;inset:12px 12px 40px;background-image:radial-gradient(rgba(26,26,26,.28) 1px,transparent 1.4px);background-size:5px 5px;mix-blend-mode:multiply}
.about-copy p{font-size:20px}
.points li{font-family:"Courier New",Courier,monospace;font-size:15.5px}
.gallery{padding-top:0}.g{background:#fff;padding:8px 8px 26px;border:1.5px solid #1A1A1A}
.g0{transform:rotate(-3deg)}.g1{transform:rotate(2deg)}.g2{transform:rotate(-1.5deg)}.g3{transform:rotate(3deg)}
.visit{border-top:2px solid #1A1A1A}
.visit-info h3{font:14px/1 "Courier New",Courier,monospace}
th,td{border-bottom:1.5px dashed #1A1A1A;font-size:17px}th{font-weight:400}
.contact .i{color:#FF006E;margin-top:3px}
.map{border:2px solid #1A1A1A;transform:rotate(.8deg)}.map iframe{filter:sepia(.35) contrast(1.05)}
.closing{background:#1A1A1A;color:#EDE4CF}
.closing-photo{opacity:.35}.closing-photo img{filter:grayscale(1) contrast(1.3)}
.closing-photo::after{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(237,228,207,.35) 1.2px,transparent 1.6px);background-size:6px 6px}
.closing h2{font-size:clamp(50px,7vw,104px)}
.closing .btn{background:#EDE4CF;color:#1A1A1A;box-shadow:4px 4px 0 #FF006E}.closing .btn.alt{background:transparent;color:#EDE4CF;border-color:#EDE4CF}
.foot{border-top:2px solid #1A1A1A;font:14px/1.5 "Courier New",Courier,monospace}
.fab{background:#1A1A1A;color:#EDE4CF;box-shadow:3px 3px 0 #FF006E}
@media (max-width:860px){.hero-in{grid-template-columns:1fr}.collage{min-height:380px}.fact+.fact{border-left:0;border-top:2px dashed #1A1A1A}
  .links{background:#EDE4CF;border-bottom:2px solid #1A1A1A}}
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
