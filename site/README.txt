Civic Landing site v22, December 3, 2026. Drag this whole folder to Cloudflare Pages.
New in v22: illustrations on the New Haven and watts pages and their homepage cards. New in v21: a map on record/new-haven.html (OpenStreetMap tiles). New in v20: counts reconciled (49 local measures), record/towns/ (252 town pages, 7 state pages, index), record/new-haven.html, record/press.html, record/feed.xml, watts correction, sitemap of 363 URLs.

CIVIC LANDING — CLOUDFLARE PAGES STATIC SITE
=============================================

No build system, dependencies, remote fonts, or frameworks.

TO DEPLOY
1. Unzip this archive.
2. In Cloudflare: Workers & Pages > Create application > Pages > Upload assets.
3. Upload the contents of this folder (index.html must be at deployment root), or drag-and-drop this folder if supported.
4. Assign custom domain civiclanding.com (and www if desired). Confirm DNS/HTTPS in Cloudflare.

REQUIRED BEFORE ANNOUNCING SITE
- Public contact is info@civiclanding.com. You said you will configure Cloudflare Email Routing
  to forward it to justinneuman@gmail.com. THIS FORWARDING IS NOT CONFIGURED BY THE SITE.
  Verify delivery from another mailbox before relying on it. Outbound replies may come
  from your personal Gmail address; the site does not attempt to configure outbound mail.
- Review the founder biography and service commitments for accuracy before going public.
- The Host Town Protocol is positioned as an approach/intended operating standard, not a claim of completed projects.
- Fees deliberately omitted until validated.

FILES
index.html                 Homepage + meta/structured data
style.css                  Colors, typography, responsive design
script.js                  Mobile menu / current year
logo-mark.svg              Scalable threshold symbol
favicon.svg                Browser icon
new-england-landscape.jpg  Crop of supplied Civic Landing brand board background
social-preview.png         1200x630 sharing image
robots.txt, sitemap.xml    Basic discovery
_headers                   Security and cache directives on Cloudflare Pages

BRAND COLORS
Charcoal #1F2B35, Slate #33424E, Olive #7A8070, Stone #B8B5AA, Paper #F5F3EE.
Typography is system-based: Avenir Next/Inter/Helvetica Neue/Arial; Georgia for editorial headings.
The artwork and mark are adapted from your generated Civic Landing branding material.

SITE EDITING
All copy is in index.html. Most visual settings are at the beginning of style.css.
No contact form backend is required; all contact CTAs use mailto:info@civiclanding.com.
The Founder and Selected Writing sections link to justinneuman.com, The Hedgehog Review, and VTDigger.

v3 (2026-11-09): THE RECORD
- New folder record/ holds three pages: index.html (project tracker), agreements.html (host agreement library), sites.html (site inventory), plus record.css and data/ (CSV and JSON downloads).
- Homepage changes: "Data Center Tracker" added as the first nav item; a tracker section with a live map sits directly under the hero; Leaflet and record/record.css linked in the head. No existing copy was changed.
- Map: Leaflet 1.9.4 is bundled in record/vendor (no CDN). The base map (state and county outlines, U.S. Census) is bundled in record/vendor/basemap.js. No map service, no API key. Markers sit at town centers, geocoded offline.
- Record pages reuse style.css, the site header, footer and script.js, so the look matches.
- Deploy exactly as before: upload the contents of this folder. index.html at the root, record/ beside it.

--- v4, November 19, 2026 ---
New in /record/:
  anchors.html           Towns that lost an anchor employer: 49 events, ranked, with map and filters
  anchors/<town>.html    48 town pages (sources, site status, links to tracker and site inventory)
  costs.html             What the fights cost: 11 cases, three ledgers
  anchors.js, data/anchors.csv, data/anchors.json, data/costs.json
Changed: record sub-navigation on all record pages, two new links under the homepage tracker, sitemap.xml, record.css (appended).
Deploy: drag the whole folder into Cloudflare Pages as before.

--- v5, November 19, 2026 ---
Homepage: new dark section "RESEARCH: The Regional Record" (id="research") directly under the tracker, six panels linking to the six datasets.
Navigation: "Research" added on every page. Record pages now carry the eyebrow "Research · The Regional Record".

--- v6, November 19, 2026 ---
New: record/worked.html ("What worked?"), 35 case pages (record/worked-*.html), worked.js, data/worked.csv and .json. Seventh panel on the homepage. "What worked" added to the record sub-navigation.

--- v7, November 19, 2026 ---
Removed research working notes from all pages and data files (412 edits).
Tracker updates verified Nov 19: Jay ME revived (proposed); Lansing NY ban passed 3-2, protest petition pending; Concord NH size updated; Cromwell CT site tour and revised plan; added Sutton MA (Kraft Group) and Swansea MA (inference facility). 48 proposals.

--- v8, November 19, 2026 ---
New: record/data-workshop.html (model bylaw page), data-workshop-bylaw.docx, definitions.csv/.json; "Data workshop" in the record sub-navigation; panel 08 on the homepage.
Corrections: North Berwick ME ban failed 738-1,698 (was shown as adopted); NY S9144 not in effect; Lysander NY and Templeton MA moratorium terms ended; Shutesbury MA moratorium expired, prohibition remains; Peru ME result added. Towns with a measure in effect: 45.

--- v9, November 23, 2026 ---
New: record/open-questions.html (15 open questions, each linked to its dataset); "Open questions" in the record sub-navigation; link under the Regional Record section on the homepage.
