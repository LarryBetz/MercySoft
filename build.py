#!/usr/bin/env python3
"""Build mercysoft.com and mercysoft.org into dist/com and dist/org.

Plain static HTML: no framework, no external requests. Edit page bodies in
pages.py, then run: python3 build.py
"""
import json, shutil, datetime
from pathlib import Path
from pages import SITES

ROOT = Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"
YEAR = datetime.date.today().year


def page_html(site, page):
    nav = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if href == page["path"] else ""}>{label}</a></li>'
        for label, href in site["nav"]
    )
    url = site["url"] + (page["path"] if page["path"] != "/" else "/")
    ld = json.dumps(site["jsonld"], indent=1)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page["title"]}</title>
<meta name="description" content="{page["description"]}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{site["name"]}">
<meta property="og:title" content="{page["title"]}">
<meta property="og:description" content="{page["description"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site["url"]}/logo.png">
<meta name="theme-color" content="#367299">
<link rel="icon" href="/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/icon-180.png">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
 <div class="wrap">
  <a class="brand" href="/"><img src="/logo.png" alt="{site["logo_alt"]}" width="540" height="111"></a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav class="nav" id="nav" aria-label="Main"><ul>{nav}<li><a class="btn small" href="/contact/">Contact</a></li></ul></nav>
 </div>
</header>
<main id="main">
{page["body"]}
</main>
<footer class="site-footer">
 <div class="wrap">
  <div><img src="/logo-white.png" alt="" width="540" height="111"><p>{site["footer_blurb"]}</p></div>
  <div><h3>Pages</h3><ul>{nav}<li><a href="/contact/">Contact</a></li></ul></div>
  <div><h3>{site["sister_label"]}</h3><ul><li><a href="{site["sister_url"]}">{site["sister_text"]}</a></li></ul></div>
  <p class="legal">&copy; {YEAR} MercySoft, LLC. All rights reserved.</p>
 </div>
</footer>
<script>
document.querySelector('.nav-toggle').addEventListener('click', function () {{
  var n = document.getElementById('nav'), open = n.classList.toggle('open');
  this.setAttribute('aria-expanded', open);
}});
</script>
</body>
</html>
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
        for page in site["pages"]:
            target = out / (page["path"].strip("/") or "") / "index.html" if page["path"] != "/404" else out / "404.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(page_html(site, page), encoding="utf-8")
        urls = "".join(f"<url><loc>{site['url']}{p['path']}</loc></url>" for p in site["pages"] if p["path"] != "/404")
        (out / "sitemap.xml").write_text(
            f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
        (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {site['url']}/sitemap.xml\n")
        for old in site.get("redirects", {}):  # keep old Remixer URLs working
            d = out / old.strip("/"); d.mkdir(parents=True, exist_ok=True)
            new = site["redirects"][old]
            (d / "index.html").write_text(f'<!DOCTYPE html><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{new}"><meta http-equiv="refresh" content="0; url={new}"><a href="{new}">This page has moved.</a>\n')
        (out / "CNAME").write_text(site["domain"] + "\n")  # GitHub Pages custom domain; ignored elsewhere
        print("built", out)


if __name__ == "__main__":
    build()
