# MercySoft sites

Static sites for mercysoft.com (`dist/com`) and mercysoft.org (`dist/org`).

- Edit content in `pages.py`, styles in `src/shared/styles.css`, logos in `src/com` and `src/org`.
- Build: `python3 build.py` (Python 3.9+, no dependencies).
- Contact forms: paste each Zoho Form embed URL into `ZOHO_FORM_COM` / `ZOHO_FORM_ORG` in `pages.py`.
- Publishing: every push to `main` runs `.github/workflows/deploy.yml`, which builds and
  deploys `dist/com` to Pages project `mercysoft-com` and `dist/org` to `mercysoft-org`.
  Manual fallback: `npx wrangler pages deploy dist/com --project-name mercysoft-com --branch main`.
- `build.py` also writes `_headers` (CSP with script hashes, security headers) and `_redirects`.
