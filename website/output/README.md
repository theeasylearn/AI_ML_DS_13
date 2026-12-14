# Patel Trading Co. — Static Website (`output/`)

Production-ready static website for **Patel Trading Co.**, an independent furniture, home furnishings, and mattress showroom in Bhavnagar, Gujarat.

## Technology Stack

- **HTML5**: Semantic markup, Schema.org JSON-LD (`FurnitureStore`, `WebSite`, `BreadcrumbList`), Open Graph metadata.
- **CSS3**: Modular stylesheets (`css/style.css`, `css/responsive.css`, `css/custom.css`) using local `Ubuntu` `.woff2` web fonts.
- **JavaScript (ES5/ES6 Vanilla)**: Lightweight scripts (`js/main.js`, `js/custom.js`) plus local `Swiper` (`js/vendor/swiper-bundle.min.js`) for the homepage hero slider. No Node.js runtime, backend server, or build step required.

## Folder Structure

```text
output/
├── index.html                  (Homepage)
├── about-us.html               (About Patel Trading Co.)
├── collections.html            (Collections Overview — 5 groups, 11 categories)
├── modern-sofas.html           (Product Category: Modern Sofas)
├── mattresses.html             (Product Category: Mattresses)
├── upholstery-fabrics.html     (Product Category: Upholstery Fabrics)
├── curtain-fabrics.html        (Product Category: Curtain Fabrics)
├── wallpapers.html             (Product Category: Wallpapers)
├── window-blinds.html          (Product Category: Window Blinds)
├── rugs.html                   (Product Category: Rugs)
├── cushions.html               (Product Category: Cushions)
├── revolving-chairs.html       (Product Category: Revolving Chairs)
├── bedsheets.html              (Product Category: Bedsheets)
├── towels.html                 (Product Category: Towels)
├── brands.html                 (Brands: Sleepwell, King Koil, V&J Furnishings)
├── shop-by-space.html          (Room Inspiration: Living Room, Bedroom, Workspace)
├── showroom-gallery.html       (Filterable Inspiration Gallery + Lightbox)
├── contact-us.html             (Showroom Address, Map Link, Inquiry Form)
├── 404.html                    (Not Found Page)
├── css/                        (style.css, responsive.css, custom.css, vendor/)
├── js/                         (main.js, custom.js, vendor/)
├── fonts/                      (Local Ubuntu .woff2 font files)
├── images/                     (59 optimised .webp images across category folders)
├── videos/                     (2 optimised 720p .mp4 lifestyle videos)
├── favicon.ico
├── sitemap.xml
├── robots.txt
├── image-sources.md
├── video-sources.md
├── development-report.md
├── testing-report.md
└── seo-audit.md
```

## Running Locally

From inside the `output/` directory, run any static file server:

```bash
python -m http.server 8080
```

Then open `http://localhost:8080/` in your browser.

## Deploying to Standard Web Hosting

1. Upload the entire contents of the `output/` folder (keep all relative subdirectories `css/`, `js/`, `fonts/`, `images/`, `videos/` intact) to your hosting root (`public_html/`, Netlify, Cloudflare Pages, GitHub Pages, or AWS S3).
2. Configure your web server to serve `404.html` for missing routes.
3. Update the domain placeholder (`https://REPLACE-WITH-OFFICIAL-DOMAIN.example`) in `sitemap.xml` and `robots.txt` (and add `<link rel="canonical">` tags if desired) once the official domain is live.

## Updating Content, Images, and Contact Details

- **Content**: Edit the relevant `.html` file directly; shared navigation and footer markup appear identically across all 19 pages.
- **Images**: Replace `.webp` files in `output/images/<category>/` keeping matching dimensions, or update `src`, `width`, `height`, and `alt` attributes in HTML. Keep `fetchpriority="high"` on hero images and `loading="lazy"` on below-the-fold images.
- **Contact Details**: Search for `9824425808`, `+91 98244 25808`, and `Anjaney, 3rd Floor` across `output/*.html` and `output/js/custom.js` to update verified telephone, WhatsApp, email, or showroom hours.

## Pending Business Information Requiring Owner Confirmation

Per `seo.docx`, the following business items were NOT invented and require final confirmation from the business owner prior to public launch:

1. **Official Telephone & WhatsApp Number**: Public directories list conflicting numbers (`9824425808` and `9824413808`). Currently `9824425808` is wired with a confirmation note; verify the active showroom & WhatsApp Business number.
2. **Official Email Address & Showroom Operating Hours**: Not confirmed in `seo.docx`; add once verified.
3. **Exact Street Address & Google Business Profile Pin**: Directory-supported address near Victoria Park (`Anjaney, 3rd Floor, Plot No. 36, Near Water Tank, Opposite Victoria Park, Bhavnagar, Gujarat – 364002`) should be owner-verified and linked to the verified Google Business Profile URL.
4. **Brand Availability & Logo Rights**: Confirm current stock and display/logo permissions for **Sleepwell**, **King Koil**, and **V&J Furnishings** (no third-party trademark logos were used without permission).
5. **Confirmed Catalogue Scope**: Confirm availability of **Modern Sofas**, **Cushions**, and **Towels** alongside other categories, plus any delivery/installation terms and written warranty policies.
6. **Genuine Showroom Photography & Customer Reviews**: Replace stock/lifestyle imagery with verified photographs of the Bhavnagar showroom floor when ready, and add genuine customer testimonials only with customer permission.
7. **Official Website Domain**: Replace `https://REPLACE-WITH-OFFICIAL-DOMAIN.example` in `sitemap.xml` and `robots.txt` before Search Console submission.
