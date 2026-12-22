#!/usr/bin/env python3
"""Build mercysoft.com and mercysoft.org into dist/com and dist/org.

Plain static HTML: no framework, no external scripts. Edit page bodies in
pages.py, then run: python3 build.py

Follows Google's Modern Web Guidance (developer.chrome.com/docs/modern-web-guidance):
semantic HTML, popover-based mobile menu (no JS), AVIF/WebP images, speculation
rules for instant page loads, and a hash-based Content-Security-Policy in _headers.
"""
import base64, datetime, hashlib, json, re, shutil
from pathlib import Path
from pages import SITES

ROOT = Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"
YEAR = datetime.date.today().year

# Prefetch same-site pages when the user hovers or starts to tap a link.
SPECULATION_RULES = json.dumps({
    "prefetch": [{"where": {"href_matches": "/*"}, "eagerness": "moderate"}]
})


def picture(name, alt, w, h, attrs="", dark=None):
    """Logo as <picture> with AVIF/WebP and PNG fallback (Modern Web Guidance: modern formats).
    `dark` names a variant used when the visitor prefers a dark color scheme."""
    dark_src = ""
    if dark:
        dark_src = (f'<source srcset="/{dark}.avif" type="image/avif" media="(prefers-color-scheme: dark)">'
                    f'<source srcset="/{dark}.webp" type="image/webp" media="(prefers-color-scheme: dark)">')
    return (f'<picture>{dark_src}<source srcset="/{name}.avif" type="image/avif">'
            f'<source srcset="/{name}.webp" type="image/webp">'
            f'<img src="/{name}.png" alt="{alt}" width="{w}" height="{h}"{attrs}></picture>')


def page_html(site, page):
    links = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if href == page["path"] else ""}>{label}</a></li>'
        for label, href in site["nav"]
    )
    contact_current = ' aria-current="page"' if page["path"] == "/contact/" else ""
    url = site["url"] + page["path"]
    ld = json.dumps(site["jsonld"], indent=1)
    lw, lh = site["logo_size"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="text-scale" content="scale">
<title>{page["title"]}</title>
<meta name="description" content="{page["description"]}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{site["name"]}">
<meta property="og:title" content="{page["title"]}">
<meta property="og:description" content="{page["description"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site["url"]}/logo.png">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0f1a22" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/icon-180.png">
<link rel="stylesheet" href="/styles.css">
<script type="speculationrules">{SPECULATION_RULES}</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
 <div class="wrap">
  <a class="brand" href="/">{picture("logo", site["logo_alt"], lw, lh, dark="logo-white")}</a>
  <nav class="nav" aria-label="Main">
   <button class="nav-toggle" type="button" popovertarget="site-menu" aria-controls="site-menu">Menu</button>
   <ul id="site-menu" class="site-menu" popover>{links}<li><a class="btn small" href="/contact/"{contact_current}>Contact</a></li></ul>
  </nav>
 </div>
</header>
<main id="main">
{page["body"]}
</main>
<footer class="site-footer">
 <div class="wrap">
  <div>{picture("logo-white", "", lw, lh, ' loading="lazy"')}<p>{site["footer_blurb"]}</p></div>
  <nav aria-label="Footer"><h2>Pages</h2><ul>{links}<li><a href="/contact/">Contact</a></li></ul></nav>
  <div><h2>{site["sister_label"]}</h2><ul><li><a href="{site["sister_url"]}">{site["sister_text"]}</a></li></ul></div>
  <p class="legal">&copy; {YEAR} MercySoft, LLC. All rights reserved. <a href="/privacy/">Privacy</a> <a href="/terms/">Terms</a></p>
 </div>
</footer>
</body>
</html>
"""


def script_hashes(html_files):
    """sha256 hashes of every executable inline <script> (JSON-LD is data, not executed)."""
    hashes = set()
    for f in html_files:
        for attrs, body in re.findall(r"<script([^>]*)>(.*?)</script>", f.read_bytes().decode("utf-8"), re.S):
            if "application/ld+json" in attrs or "src=" in attrs:
                continue
            hashes.add("'sha256-" + base64.b64encode(hashlib.sha256(body.encode()).digest()).decode() + "'")
    return " ".join(sorted(hashes))


def headers_file(hashes):
    csp = "; ".join([
        "default-src 'self'",
        # Cloudflare Web Analytics (cookieless) beacon is injected by Pages.
        f"script-src 'self' {hashes} https://static.cloudflareinsights.com",
        "style-src 'self'",
        "img-src 'self' data:",
        "frame-src https://forms.zohopublic.com",
        "connect-src 'self' https://cloudflareinsights.com",
        "object-src 'none'",
        "base-uri 'none'",
        "form-action 'none'",
        "frame-ancestors 'none'",
        "require-trusted-types-for 'script'",
        "upgrade-insecure-requests",
    ])
    # HSTS starts at 1 day so a rollback to the old host stays possible; raise to
    # max-age=31536000 once the new hosting has been stable for a few weeks.
    return f"""/*
  Content-Security-Policy: {csp}
  Strict-Transport-Security: max-age=86400
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
"""


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    for key, site in SITES.items():
        out = DIST / key
        out.mkdir(parents=True)
        for f in (SRC / "shared").iterdir():
            shutil.copy(f, out / f.name)
        for f in (SRC / key).iterdir():
            shutil.copy(f, out / f.name)
        pages = []
        for page in site["pages"]:
            target = out / "404.html" if page["path"] == "/404" else out / page["path"].strip("/") / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(page_html(site, page).encode("utf-8"))  # LF on every OS so CSP hashes match
            pages.append(target)
        urls = "".join(f"<url><loc>{site['url']}{p['path']}</loc></url>" for p in site["pages"] if p["path"] != "/404")
        (out / "sitemap.xml").write_text(
            f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
        (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {site['url']}/sitemap.xml\n")
        # Old Remixer URLs: permanent redirects served by Cloudflare Pages.
        (out / "_redirects").write_text("".join(f"{old} {new} 301\n" for old, new in site.get("redirects", {}).items()))
        (out / "_headers").write_text(headers_file(script_hashes(pages)))
        print("built", out)


if __name__ == "__main__":
    build()
