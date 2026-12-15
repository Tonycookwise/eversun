# AGENTS.md — Eversun Brand Website (Handoff Guide)

> This file is the handoff briefing for any AI coding agent (Codex, etc.) taking over this project. Read it fully before making changes.

## Project Overview

A static B2B brand showcase website for **Yangjiang Eversun Housewares Co., Ltd.** (kitchenware manufacturer/exporter, Yangjiang, Guangdong, China). Pure HTML/CSS/JS — no build step, no framework, no dependencies.

- **Live site**: https://www.yjeversun.com
- **GitHub repo**: https://github.com/Tonycookwise/eversun (branch `main`)
- **Hosting**: GitHub Pages, `Deploy from a branch` → `main` / root. Custom domain `www.yjeversun.com` configured with Enforce HTTPS.
- **DNS**: `www` CNAME → `tonycookwise.github.io`; apex A records → GitHub Pages IPs (185.199.108-111.153)

## File Structure

| Path | Purpose |
|------|---------|
| `index.html` | Single-page brand site. All CSS/JS inline. Manufacturer and private label hero, 8 product categories, OEM/ODM, About (building and 3 interior photos), quality and compliance, trade shows, buyer FAQs, and an email-draft inquiry form. |
| `Eversun_Catalog_2026.html` | Full product e-catalog (~742KB). 139 pages, 2611 entries, 17 collections. Responsive sidebar, code/collection search, image preview, product inquiry links and URL-based page navigation. Uses `images/p003_00.jpg`-style assets (~2600 files, compressed from original PPT export). |
| `images/` | All site + catalog images (~42MB, ~2600 files). Site photos: `logo.png`, `office.jpg`, `showroom.jpg`, `office-2.jpg`, 8 category JPGs, `canton-fair-1.jpg` ~ `canton-fair-4.jpg`, `favicon.png` is at repo root. Catalog images follow `pXXX_XX.jpg` naming from original PPT page/slide indices. |
| `CNAME` | GitHub Pages custom domain file (`www.yjeversun.com`). Do not delete or edit. |
| `favicon.png` | 32×32, generated from `images/logo.png`. |

## Design System

- **Brand colors**: forest green `#1B4332` (primary), gold `#C9972C` (accent), white `#FFFFFF` (main background; legacy `--cream` variable now maps to white). Subtle pale-green section backgrounds remain for separation. Check `:root` CSS variables in `index.html`.
- **Fonts**: Playfair Display (display numbers/titles) + system sans-serif.
- **Style**: card-based layout, `border-radius`, restrained gold accents, generous spacing and editorial serif headings. Content stays visible without scroll-triggered animations; reduced-motion preferences are respected.

## Content Facts (do not change without owner approval)

- Email: `tony@yjeversun.com` · Phone: `+86 152 1935 9767` (normalized from the existing catalog in the owner-authorized refresh). WhatsApp link uses `8615219359767`; account registration remains to be confirmed. No WeChat placeholder.
- Compliance references displayed: FDA, LFGB, amfori BSCI, ISO 9001, BRCGS (no CE/RoHS). Keep testing, audit and certification language distinct; request applicable product/site documentation. See `docs/content-review.md`.
- 8 product categories: Kitchen Utensils, Tea Infusers, Bakeware, Silicone Tools, Kitchen Gadgets, Food Tongs, BBQ Tools, Knives & Scissors. Six link directly to catalog pages. The other two (Kitchen Gadgets and Food Tongs) have no dedicated catalog section, so the cards open a category inquiry instead of sending buyers to page 1.
- The desktop hero uses `images/kitchen-gadgets.jpg` with a three-line subtitle and two links to products and quotes. On mobile the quote button stays in the header and the form precedes the contact list. Catalog inquiries show the selected product above the form and in the draft.
- Trade shows (`#trade-shows`) follow Quality. Keep the original 4 photos at `#cantonfair` and 7 photos at `#autumn-2026` (3 overview/display views and 4 details). The October invitation is archived in a disclosure below the gallery. Optimized gallery images are `images/canton-fair-2026-autumn-*.jpg`; `-small` files are thumbnails.

## Workflow for Changes

```bash
git add <files>
git commit -m "clear message"
git push            # SSH auth via ~/.ssh/id_ed25519, already configured on owner's Mac
```

GitHub Pages redeploys automatically in 1–2 minutes. Verify with `curl -sI https://www.yjeversun.com/...`. Note: CDN may cache up to 10 min (`cache-control: max-age=600`); use a `?cb=$(date +%s)` query param to bust cache when verifying images.

## Known Quirks / Warnings

1. **Loose root-level JPGs** (`BBQ Tools.jpg`, `Bakeware.jpg`, `Kithen Gadgets.jpg` — note the typo — etc.) are **untracked duplicates** of files already in `images/`. Do NOT add them to git; the site does not reference them. (Note: `Kithen Gadgets.jpg` filename typo is intentional to match original source, ignore it.)
2. `images/` contains ~2600 catalog images. When adding/renaming catalog images, grep `Eversun_Catalog_2026.html` for `src="images/` references first and copy only what's referenced.
3. Catalog images are the **compressed versions** (1200px). Original uncompressed versions (~1.2GB) must never be pushed — repo bloat / GitHub size limits.
4. `.workbuddy/` and `.DS_Store` are gitignored.
5. Git user identity on this machine: `Tonycookwise <tony@yjeversun.com>`.

## Typical Tasks You May Be Asked To Do

- Swap a photo: replace the JPG in `images/` (same filename, ≤1200px, <400KB), push.
- Edit text/sections: edit `index.html` (sections are commented), push.
- Update catalog entries: edit `Eversun_Catalog_2026.html` — product titles appear in sidebar nav buttons and section titles; update both consistently. JavaScript derives product/category data from the DOM. Homepage links use `?page=N`; search uses `?q=...`. Preserve product codes, page numbers and image associations.
- Keep single-file architecture (inline CSS/JS) unless owner requests otherwise.

## September 2026 refresh notes

- `robots.txt` and `sitemap.xml` reference the two public HTML pages. Both pages have canonical, social preview and favicon metadata.
- Inquiry flow is intentionally an email draft plus copy fallback, not server delivery. Never show “sent” without a real successful send response.
- `docs/content-review.md` records business facts awaiting verification; `docs/product-code-review.csv` lists repeated codes. Do not delete those products without source confirmation.
- Catalog search renders up to 60 results at a time with “Show more”. Product previews use a native dialog. Mobile collections use a drawer; normal keyboard input must not trigger pagination.
- Keep all CSS/JS inline and do not add build dependencies. CNAME and favicon.png remain protected.
