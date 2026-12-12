#!/usr/bin/env python3
"""
Tiny build step for the Monuverse site (optional — the generated .html files
are plain static pages and are what you deploy).

It stitches the shared <head>, header and footer from /partials into every page
in /src so they never drift apart, then writes the result to the site root.

  python3 build.py            -> production pages with clean URLs (/about)
  python3 build.py --preview  -> links ending in .html, for opening files locally

Tokens you can use inside /src pages:
  {{ic:name}}        inline icon from assets/icons.svg  (e.g. {{ic:camera}})
  {{ic:name|extra}}  icon with an extra CSS class
  {{L:page}}         link to a page: home, about, features, how-it-works,
                     who-its-for, team, download
  {{WEBAPP}}         the live web app URL
  {{SITE}}           the public URL of this marketing site
"""
import html as htmllib, json, re, sys, pathlib
from content import MONUMENTS, CITIES, FEATURES, CONFIG
from arch import arch

ROOT = pathlib.Path(__file__).parent
PREVIEW = "--preview" in sys.argv

SITE_URL = CONFIG["site_url"].rstrip("/")
WEBAPP_URL = CONFIG["webapp_url"]

PAGES = [
    ("home", "Home", "index"),
    ("about", "About", "about"),
    ("features", "Features", "features"),
    ("how-it-works", "How It Works", "how-it-works"),
    ("who-its-for", "Who It's For", "who-its-for"),
    ("team", "Team", "team"),
    ("download", "Download", "download"),
]
FILE = {k: f for k, _, f in PAGES}
FILE["design-direction"] = "design-direction"
FILE["404"] = "404"


def link(key):
    f = FILE[key]
    if PREVIEW:
        return f + ".html"
    return "/" if f == "index" else "/" + f


ICONS = dict(re.findall(r'<symbol id="([^"]+)" viewBox="0 0 24 24">(.*?)</symbol>', (ROOT / "assets/icons.svg").read_text()))


def icon(spec):
    """Icons are inlined (from assets/icons.svg) so they work everywhere, even from file://."""
    name, _, extra = spec.partition("|")
    cls = "i" + (" " + extra if extra else "")
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'


def tokens(html):
    html = re.sub(r"\{\{ic:([a-z0-9\-|_ ]+)\}\}", lambda m: icon(m.group(1)), html)
    html = re.sub(r"\{\{L:([a-z\-]+)\}\}", lambda m: link(m.group(1)), html)
    return html.replace("{{WEBAPP}}", WEBAPP_URL).replace("{{SITE}}", SITE_URL)


# ---------------------------------------------------------------- renderers
def esc(t):
    return htmllib.escape(t, quote=True)


def find_asset(folder, stem):
    """Return (relative path, width, height) of assets/<folder>/<stem>.<ext> if it exists."""
    for ext in ("webp", "png", "jpg", "jpeg"):
        f = ROOT / "assets" / folder / f"{stem}.{ext}"
        if f.exists():
            try:
                from PIL import Image
                w, h = Image.open(f).size
            except Exception:
                w, h = 1080, 2400
            return f"assets/{folder}/{stem}.{ext}", w, h
    return None


def shot_placeholder(file, caption):
    found = find_asset("screenshots", file.rsplit(".", 1)[0])
    if found:
        src, w, h = found
        return f'<img src="{src}" width="{w}" height="{h}" alt="{esc(caption)}" loading="lazy" decoding="async">'
    return (f'<!-- TODO: screenshot — replace this placeholder with <img src="assets/screenshots/{file}" width="1080" height="2400" alt="{esc(caption)}" loading="lazy"> -->\n'
            f'<div class="placeholder">{{{{ic:image}}}}<strong>TODO: Screenshot</strong><span>{esc(caption)}</span><code>assets/screenshots/{file}</code></div>')


def phone(file, caption, size=" phone--sm"):
    return f'<div class="phone{size}"><div class="phone__screen">{shot_placeholder(file, caption)}</div></div>'


def monument_cards():
    out = []
    for mid, name, city, urdu, w, h in MONUMENTS:
        out.append(f"""<li class="mon-card">
          <div class="mon-card__img"><img src="assets/monuments/{mid}-480.webp" width="{w}" height="{h}" alt="{esc(name)}, {city}" loading="lazy" decoding="async"></div>
          <div class="mon-card__body">
            <h3>{esc(name)}</h3>
            <div class="mon-card__meta"><span class="mon-card__city">{{{{ic:pin}}}} {city}</span><span class="urdu" lang="ur">{urdu}</span></div>
          </div>
        </li>""")
    return "\n        ".join(out)


def monument_list():
    by_city = {}
    for _, name, city, *_ in MONUMENTS:
        by_city.setdefault(city, []).append(esc(name))
    return "".join(f"<li><strong>{c}:</strong> {', '.join(n)}</li>" for c, n in by_city.items())


def chip_group(gid, label, options, selected=0):
    chips = "".join(f'<button class="chip" type="button" aria-pressed="{str(i == selected).lower()}">{o}</button>' for i, o in enumerate(options))
    return (f'<div><span class="label" id="{gid}">{label}</span>'
            f'<div class="chips" data-chip-group role="group" aria-labelledby="{gid}">{chips}</div></div>')


PROVINCES = [("Punjab", "Lahore, Bahawalpur, Multan, Sheikhupura", 11), ("Sindh", "Karachi", 2),
             ("Islamabad Capital Territory", "Islamabad", 1), ("Gilgit-Baltistan", "Hunza", 1)]


def feature_rows():
    out = []
    for n, f in enumerate(FEATURES):
        extra = ""
        if f["bullets"]:
            extra += '<ul class="check-list">' + "".join(f"<li>{{{{ic:check-circle}}}}<span>{b}</span></li>" for b in f["bullets"]) + "</ul>"
        if f.get("options"):
            extra += ('<div class="feature__opts">'
                      + chip_group("opt-style", "Guide style", ["Friendly", "Professional", "Storyteller"])
                      + chip_group("opt-depth", "Depth", ["Quick Visit", "Explorer", "Deep Dive"], 1)
                      + chip_group("opt-voice", "Voice", ["Friendly", "Tour Guide", "Professional", "Strict"], 1)
                      + '<p class="label" style="margin:0">Try the chips: these are the same options as in the app.</p></div>')
        if f.get("cities"):
            counts = {c: sum(1 for m in MONUMENTS if m[2] == c) for c in CITIES}
            extra += ('<ul class="city-list">' + "".join(
                f'<li>{{{{ic:pin}}}}<span>{c}</span><small>{counts[c]} monument{"s" if counts[c] > 1 else ""}</small></li>' for c in CITIES) + "</ul>")
        if f.get("offline"):
            extra += ('<ul class="pack-list">' + "".join(
                f'<li><div><strong>{p}</strong><small>{cities} · {k} monument{"s" if k > 1 else ""}</small></div><span class="offline-ok">{{{{ic:check-circle}}}} Ready offline</span></li>'
                for p, cities, k in PROVINCES) + '</ul><p class="note">{{ic:info}} Scanning, the chatbot and voice still need an internet connection.</p>')
        if f.get("themes"):
            extra += ('<div class="theme-demo"><div class="theme-demo__light"><span></span><span></span><i></i></div>'
                      '<div class="theme-demo__dark"><span></span><span></span><i></i></div></div>')
        floats = ""
        for pos, ic, t, sub in f.get("floats", []):
            floats += f'<div class="float float--{pos}" aria-hidden="true">{{{{ic:{ic}}}}}<span>{t}<small>{sub}</small></span></div>'
        if f.get("portrait"):
            floats += ('<div class="float float--tl" aria-hidden="true"><img class="guide-bubble" src="assets/guide/guide-portrait.webp" width="768" height="400" alt="" loading="lazy">'
                       '<span>Your guide<small>Narrates in a natural voice</small></span></div>')
        rev = " feature--rev" if n % 2 else ""
        navy = " feature__media--navy" if f.get("navy") else ""
        out.append(f"""<article class="feature{rev}" id="{f['id']}" aria-labelledby="{f['id']}-h">
        <div class="feature__text reveal">
          <span class="icon-badge icon-badge--lg">{{{{ic:{f['icon']}}}}}</span>
          <span class="eyebrow">{f['eyebrow']}</span>
          <h2 id="{f['id']}-h">{f['title']}</h2>
          <p class="lead">{f['lead']}</p>
          {extra}
        </div>
        <div class="feature__media{navy} reveal" style="--d:1">
          {phone(f['shot'], f['cap'])}
          {floats}
        </div>
      </article>""")
    return "\n      ".join(out)


def feature_nav():
    return "".join(f'<a class="chip" href="#{f["id"]}">{{{{ic:{f["icon"]}}}}}{f["eyebrow"]}</a>' for f in FEATURES)


def qr_svg(url):
    try:
        import qrcode
    except ImportError:
        return '<p class="placeholder">TODO: install the qrcode package and rebuild to draw the QR code</p>'
    q = qrcode.QRCode(border=2, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url)
    q.make(fit=True)
    m = q.get_matrix()
    n = len(m)
    d = "".join(f"M{x} {y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return (f'<svg class="qr" viewBox="0 0 {n} {n}" role="img" aria-label="QR code linking to {esc(url)}" shape-rendering="crispEdges">'
            f'<rect width="{n}" height="{n}" fill="#fff"/><path d="{d}" fill="#12172E"/></svg>')


def todo(text):
    return f'<span class="todo-inline">TODO: {text}</span>'


def apk_button():
    url = CONFIG["apk_url"]
    if url:
        return f'<a class="btn btn--primary btn--lg download-btn" href="{esc(url)}" data-apk>{{{{ic:download}}}} Download Monuverse APK</a>'
    return ('<!-- TODO: APK link — set apk_url in content.py (GitHub Release asset URL) -->'
            '<a class="btn btn--primary btn--lg download-btn todo-link" href="#" data-apk>{{ic:download}} Download Monuverse APK</a>')


def sha():
    v = CONFIG["apk_sha256"]
    if v:
        return f'<code id="sha">{esc(v)}</code>'
    return '<!-- TODO: set apk_sha256 in content.py (run: sha256sum monuverse-1.0.0.apk) --><code id="sha" class="todo-inline">TODO: add the APK SHA-256 checksum</code>'


def photo(key, name):
    found = find_asset("team", key)
    if found:
        src, w, h = found
        return f'<img class="member__photo" src="{src}" width="{w}" height="{h}" alt="{esc(name)}" loading="lazy">'
    return (f'<!-- TODO: add assets/team/{key}.webp (square photo) -->'
            f'<div class="member__photo placeholder">{{{{ic:user}}}}<strong>TODO</strong><code>team/{key}.webp</code></div>')


def team_cards():
    out = []
    for i, m in enumerate(CONFIG["team"]):
        role = esc(m["role"]) if m["role"] else todo("Role")
        links = ""
        for kind, label in (("github", "GitHub"), ("linkedin", "LinkedIn")):
            if m[kind]:
                links += f'<a class="icon-btn" href="{esc(m[kind])}" rel="noopener" aria-label="{esc(m["name"])} on {label}">{{{{ic:{kind}}}}}</a>'
            else:
                links += f'<a class="icon-btn todo-link" href="#" aria-label="{esc(m["name"])} on {label} (link to be added)">{{{{ic:{kind}}}}}</a>'
        out.append(f"""<li class="member card reveal" style="--d:{i}">
          {photo(m['key'], m['name'])}
          <div class="member__body">
            <h3>{esc(m['name'])}</h3>
            <p class="member__role">{role}</p>
            <div class="member__links">{links}</div>
          </div>
        </li>""")
    return "\n        ".join(out)


def repo_button():
    if CONFIG["repo_url"]:
        return f'<a class="btn btn--secondary" href="{esc(CONFIG["repo_url"])}" rel="noopener">{{{{ic:github}}}} View repository</a>'
    return ''  # private repository: no public link


def video_block():
    has_video = (ROOT / "assets/video/monuverse-demo.mp4").exists()
    poster = "assets/video/poster.jpg" if (ROOT / "assets/video/poster.jpg").exists() else "assets/video/poster-placeholder.jpg"
    todo_cls = "" if has_video else " is-todo"
    badge = "" if has_video else '<span class="video__todo">TODO: Demo video · assets/video/monuverse-demo.mp4</span>'
    note = "" if has_video else "<!-- TODO: add assets/video/monuverse-demo.mp4 (and assets/video/poster.jpg), then rebuild -->"
    caps = ' data-captions="assets/video/monuverse-demo.vtt"' if (ROOT / "assets/video/monuverse-demo.vtt").exists() else ""
    return (f'{note}<div class="video{todo_cls} reveal" data-video="assets/video/monuverse-demo.mp4" data-poster="{poster}"{caps} data-label="Monuverse demo video">'
            f'<img class="video__poster" src="{poster}" width="1280" height="720" alt="" loading="lazy">'
            f'<button class="video__play" type="button" aria-label="Play the Monuverse demo video"><span>{{{{ic:play}}}}</span></button>{badge}</div>')


def hero_screen(default_html):
    found = find_asset("screenshots", "hero")
    if found:
        src, w, h = found
        return f'<img src="{src}" width="{w}" height="{h}" alt="">'
    return default_html


def config_tokens(page):
    credits = f'<li>{esc(CONFIG["photo_credits"])}</li>' if CONFIG["photo_credits"] else ""  # omitted until known
    privacy = (f'<p>Read our <a href="{esc(CONFIG["privacy_url"])}" rel="noopener">privacy policy</a>.</p>' if CONFIG["privacy_url"] else "")
    page = re.sub(r"\{\{HERO_SCREEN\}\}(.*?)\{\{/HERO_SCREEN\}\}", lambda m: hero_screen(m.group(1)), page, flags=re.S)
    return (page.replace("{{APK_BUTTON}}", apk_button()).replace("{{SHA}}", sha())
            .replace("{{TEAM_CARDS}}", team_cards()).replace("{{REPO_BUTTON}}", repo_button())
            .replace("{{VIDEO}}", video_block()).replace("{{PHOTO_CREDITS}}", credits).replace("{{PRIVACY}}", privacy))


def expand(page):
    page = config_tokens(page)
    return (page.replace("{{MONUMENT_CARDS}}", monument_cards())
            .replace("{{MONUMENT_LIST}}", monument_list())
            .replace("{{FEATURE_ROWS}}", feature_rows())
            .replace("{{FEATURE_NAV}}", feature_nav())
            .replace("{{ARCH}}", arch())
            .replace("{{QR}}", qr_svg(f"{SITE_URL}/download")))


def write_seo_files():
    urls = "".join(f"<url><loc>{SITE_URL}/{'' if f == 'index' else f}</loc></url>" for _, _, f in PAGES)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /design-direction\nSitemap: {SITE_URL}/sitemap.xml\n")


def asset_version(path):
    """Short content hash so browsers can cache css/js for a year and still get updates."""
    import hashlib
    return hashlib.sha1((ROOT / path).read_bytes()).hexdigest()[:8]


def build():
    head = (ROOT / "partials/head.html").read_text()
    header = (ROOT / "partials/header.html").read_text()
    footer = (ROOT / "partials/footer.html").read_text()

    nav_items = []
    for key, label, _ in PAGES:
        nav_items.append(f'<li><a href="{{{{L:{key}}}}}"{{{{cur:{key}}}}}>{label}</a></li>')
    nav_html = "\n          ".join(nav_items)
    footer_links = "\n            ".join(f'<li><a href="{{{{L:{k}}}}}">{l}</a></li>' for k, l, _ in PAGES)

    for src in sorted((ROOT / "src").glob("*.html")):
        raw = src.read_text()
        m = re.match(r"\s*<!--(\{.*?\})-->\s*", raw, re.S)
        meta = json.loads(m.group(1))
        body = expand(raw[m.end():])
        name = src.stem
        path = "" if name == "index" else name
        page = (
            head.replace("{{TITLE}}", meta["title"])
            .replace("{{DESC}}", meta["desc"])
            .replace("{{URL}}", f"{SITE_URL}/{path}")
            .replace("{{EXTRA_HEAD}}", meta.get("head", ""))
            + header.replace("{{NAV}}", nav_html).replace("{{OVERLAY}}", " site-header--overlay" if meta.get("overlay") else "")
            + body
            + footer.replace("{{FOOTER_LINKS}}", footer_links)
        )
        page = config_tokens(page)
        if PREVIEW and meta.get("search"):
            page = page.replace("</title>", f'</title>\n  <meta name="claude:search" content="{esc(meta["search"])}">', 1)
        active = meta.get("active", "")
        page = re.sub(r"\{\{cur:([a-z\-]+)\}\}", lambda m: ' aria-current="page"' if m.group(1) == active else "", page)
        page = tokens(page)
        page = page.replace('href="css/styles.css"', f'href="css/styles.css?v={asset_version("css/styles.css")}"')
        page = page.replace('src="js/main.js"', f'src="js/main.js?v={asset_version("js/main.js")}"')
        if not PREVIEW:  # root-absolute paths so every URL (including the 404 page) finds its files
            page = re.sub(r'((?:src|href|srcset|data-poster|data-video)=")(assets|css|js)/', r"\1/\2/", page)
            page = re.sub(r"(, )(assets/)", r"\1/\2", page)
        if meta.get("noindex"):
            page = page.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
        (ROOT / f"{name}.html").write_text(page)
        print("built", f"{name}.html")
    write_seo_files()


if __name__ == "__main__":
    build()
