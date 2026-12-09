# MercySoft sites

Static sites for mercysoft.com (`dist/com`) and mercysoft.org (`dist/org`).

- Edit content in `pages.py`, styles in `src/shared/styles.css`, logos in `src/com` and `src/org`.
- Build: `python3 build.py` (Python 3.9+, no dependencies).
- Contact forms: paste each Zoho Form embed URL into `ZOHO_FORM_COM` / `ZOHO_FORM_ORG` in `pages.py`.
- Cloudflare Pages: two projects from this repo, build command `python3 build.py`,
  output `dist/com` and `dist/org`.
