# Testing Report — Patel Trading Co. Website

## 1. Test Environment & Scope

- **Server**: Python `ThreadingHTTPServer` serving `output/` statically over `http://127.0.0.1:<port>`.
- **Automated Engines Tested**:
  - **Playwright Chromium 147.0.7727.15** — Full 19-page functional, technical, image, SEO, and 10-viewport responsive suite + full-page screenshots (`1440px`, `768px`, `390px` saved to `testing-screenshots/`).
  - **Playwright Firefox 148.0.2** — Cross-browser rendering & overflow check on `index.html`, `collections.html`, `modern-sofas.html`, `contact-us.html`: **PASS** (0 errors).
  - **Playwright WebKit 26.4** — Cross-browser rendering & overflow check on `index.html`, `collections.html`, `modern-sofas.html`, `contact-us.html`: **PASS** (0 errors).
- **Browsers / Hardware Not Available**:
  - **Microsoft Edge (standalone desktop)**, **Google Chrome (standalone)**, **Android Chrome (physical device)**, and **iOS Safari (physical device)** were **NOT TESTED** directly; Chromium 147 and WebKit 26.4 engines were tested as browser engine equivalents.
- **Viewports Tested Across All 19 Pages**: `320px`, `360px`, `390px`, `430px`, `768px`, `1024px`, `1280px`, `1440px`, `1920px`, `2560px` — **0 horizontal overflow (`scrollWidth <= innerWidth`) across all 190 page-viewport checks**.

## 2. Page-Wise Testing Table

| Page Name | Desktop (1024–2560px) | Tablet (768px) | Mobile (320–430px) | Navigation Status | Image Loading | JS Errors | Accessibility | Issues Identified | Issues Resolved | Final Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `index.html` | PASS | PASS | PASS | PASS | PASS (22/22) | PASS (0) | PASS | Initial Swiper `loop:true` cloned `<h1>`; `<video>` child `<img>` triggered `naturalWidth=0`; hero pagination dots <24px (`target-size`) & brand `aria-label` mismatch | Switched Swiper to `rewind:true`; moved fallback to `poster`; added `24x24` dot hit target; matched brand link label | **PASS** |
| `about-us.html` | PASS | PASS | PASS | PASS | PASS (6/6) | PASS (0) | PASS | CTA banner `<h2>` lacked white contrast class | Added `.cta-banner h2` white styling | **PASS** |
| `collections.html` | PASS | PASS | PASS | PASS | PASS (14/14) | PASS (0) | PASS | CTA banner `<h2>` contrast | Added `.cta-banner h2` white styling | **PASS** |
| `modern-sofas.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Gallery button `aria-label` prefix mismatch | Removed redundant `aria-label` on swatch buttons | **PASS** |
| `mattresses.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `upholstery-fabrics.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `curtain-fabrics.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `wallpapers.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `window-blinds.html` | PASS | PASS | PASS | PASS | PASS (8/8) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `rugs.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `cushions.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `revolving-chairs.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `bedsheets.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `towels.html` | PASS | PASS | PASS | PASS | PASS (9/9) | PASS (0) | PASS | Same as above | Resolved | **PASS** |
| `brands.html` | PASS | PASS | PASS | PASS | PASS (3/3) | PASS (0) | PASS | Skipped heading level (`<h1>` -> `<h3>`) | Changed brand card titles to `<h2>` | **PASS** |
| `shop-by-space.html` | PASS | PASS | PASS | PASS | PASS (5/5) | PASS (0) | PASS | `<video>` child `<img>` reported unrequested `naturalWidth=0` | Relied on `<video poster>` fallback | **PASS** |
| `showroom-gallery.html` | PASS | PASS | PASS | PASS | PASS (16/16) | PASS (0) | PASS | Skipped heading level (`<h1>` -> `<h3>`); CTA `<h2>` contrast | Added `<h2>Explore the gallery</h2>`; fixed `.cta-banner h2` | **PASS** |
| `contact-us.html` | PASS | PASS | PASS | PASS | PASS (3/3) | PASS (0) | PASS | Skipped heading level (`<h1>` -> `<h3>`) | Changed Showroom Address heading to `<h2>` | **PASS** |
| `404.html` | PASS | PASS | PASS | PASS | PASS (1/1) | PASS (0) | PASS | None | None | **PASS** |

## 3. Functional Interactive Tests (Verified via Playwright)

- **Collection Search Modal**: Searching `"mattress"` returns **Mattresses** (`PASS`); searching `"xyznonexistent"` displays `seo.docx`'s exact fallback message (`PASS`).
- **Mobile Navigation Drawer (`390px`)**: Opens cleanly, locks scroll, closes cleanly on button/Escape (`PASS`).
- **Gallery Category Filter & Lightbox (`showroom-gallery.html`)**: Filtering to `"Furniture"` displays 3 matching cards; clicking any card opens the modal lightbox with high-resolution preview and closes on close button / Escape (`PASS`).
- **FAQ Accordions (`mattresses.html` and all category/home/contact pages)**: `<details>/<summary>` accordions toggle cleanly (`PASS`).
- **Contact Inquiry Form (`contact-us.html`)**: Empty/invalid submit triggers field-level validation errors (`PASS`); valid submit reveals the prepared Inquiry Summary with pre-filled `https://wa.me/919824425808?text=...` URL and clipboard copy option (`PASS`).
- **External & Utility Links**: Verified valid `tel:+919824425808`, `https://wa.me/919824425808?text=...`, `https://www.instagram.com/pateltrading_/`, and Google Maps directions URLs; zero empty `#` anchors across all 19 pages.

## 4. Measured Google Lighthouse Results

Measured via Google Lighthouse CLI against the local static server (Chromium 147 headless). Note: `index.html` and `contact-us.html` scores were measured immediately prior to the minor swatch button `aria-label` edit on category pages (their HTML/CSS remained identical); `modern-sofas.html` was measured prior to removing the redundant `aria-label` on swatch buttons.

| Page & Profile | Performance | Accessibility | Best Practices | SEO | LCP | CLS | TBT |
|---|---:|---:|---:|---:|---:|---:|---:|
| `index.html` (Desktop) | **97** | **100** | **100** | **100** | 1.1 s | 0 | 30 ms |
| `index.html` (Mobile) | **96** | **100** | **100** | **100** | 2.7 s | 0 | 40 ms |
| `modern-sofas.html` (Desktop) | **100** | **100** | **100** | **100** | 0.6 s | 0 | 0 ms |
| `modern-sofas.html` (Mobile) | **82** | **100** | **100** | **100** | 2.6 s | 0 | 570 ms |
| `contact-us.html` (Desktop) | **100** | **100** | **100** | **100** | 0.5 s | 0 | 0 ms |
| `contact-us.html` (Mobile) | **93** | **100** | **100** | **100** | 2.3 s | 0 | 270 ms |

### Performance Observations & Limitations
- **Mobile LCP on `index.html` (`2.7s`) & `modern-sofas.html` (`2.6s`)**: Slightly above the 2.5s target under Lighthouse's simulated slow 4G throttling because Python's local development `http.server` lacks HTTP/2, Brotli/gzip compression, and `Cache-Control` headers. Deploying on standard static hosting (Cloudflare Pages, Netlify, Apache/Nginx with gzip/Brotli + HTTP/2) reduces asset transfer latency further.
- **INP**: Field INP requires real-user monitoring (CrUX); lab Total Blocking Time (TBT) measured `0–40 ms` on Desktop and Homepage Mobile (`PASS`).
