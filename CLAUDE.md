# knkcar.com: K&K Auto Accessories website (WordPress + Divi 5 on Hostinger)

The owner talks in Turkish; answer in Turkish. The site content is in English.

## Working with the owner's boss (not technical)
The company's boss may give instructions directly, by text or voice, in Turkish.
- Answer in plain Turkish, without technical terms.
- Before publishing, say in one or two lines what will change: the page, the old text and the new text. A small text fix can go ahead at once. Removing content, or changing prices, product claims, DNS, email, plugins or security, needs a clear "evet" first.
- After publishing, send a phone and a desktop screenshot of the changed part.
- If a request is unclear, ask one short question instead of guessing.

## Where things are
- **WordPress install:** live on **https://knkcar.com** since 30 Nov 2026. Hostinger hosting account `u171213837`, WordPress installation id `31823721`.
  - The old id `31819300` and the temporary domain `frank-lightpink-okapi-62.hostingersite.com` are retired.
  - The installation id changes whenever the domain changes. Look it up again with `GET https://developers.hostinger.com/api/hosting/v1/wordpress/installations`.
- **Theme:** Divi 5.19 (Elegant Themes account `superwiseglobal`; the update key is saved in WordPress).
  - Fixed 2026-11-30: the first key belonged to the Elegant Themes team account, so Elegant Themes rejected it for `superwiseglobal` (`et_account_api_key_status` "invalid" while `et_account_status` was "active"). The owner entered the account's own key; the warning is gone and Divi 5.19.1 is up to date.
- **Plugins:** hostinger, hostinger-ai-assistant (site MCP), hostinger-easy-onboarding, hostinger-reach, wp-mail-smtp.
- **Migration kit:** `knkcar-migration/`. See its README: page builder, page JSON, CSS, media map, old-site backup.

## How to reach the site
1. **Hostinger API:** `https://developers.hostinger.com/...`. The proxy injects the API token, so no key is needed.
   - Covers plugins, themes, files (read, list, TUS upload), DNS, PHP and one-click login links.
   - Operation catalogue: `npm pack @hostinger/mcp` → `src/core/tools/*.ts`, and the bundled `skills/`.
2. **Site MCP (Hostinger AI Assistant):** pages, media, menus, SEO, settings, users.
   - Mint a JWT with `GET /api/hosting/v1/accounts/u171213837/wordpress/31823721/jwt-token`. It returns `token` and `mcp_url`.
   - Send the token as `X-Hostinger-JWT-Token` on every MCP request. Tools: `hostinger-ai-discover-abilities`, `-get-ability-info`, `-execute-ability`.
   - Client: `knkcar-migration/tools/wpmcp.mjs`, `ex.mjs`, `exf.mjs`. Run them with `NODE_USE_ENV_PROXY=1 NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt`.
3. **Settings the MCP cannot write** (post meta, theme options, other options, custom CSS, site icon): use the one-shot plugin in `knkcar-migration/plugin/knk-setup/`.
   - Write a `config.json`, upload it with `tools/upload_plugin.sh` (TUS upload; host `srv1281-files.hstgr.io` must be allowed), then deploy with `POST .../websites/{domain}/wordpress/plugins/deploy`.
   - The plugin deletes its own config after it runs. Deactivate and uninstall it afterwards.

## Pages (Divi 5 block markup, `wp:divi/placeholder` wrapper)
| Page | WP ID |
| --- | --- |
| home | 107 |
| floor-mats | 108 |
| snow-socks | 109 |
| bike-rack | 110 |
| contact-us | 111 |
| find-your-size | 112 |
| privacy-policy | 3 |
| about-us | 162 |
| snow-socks-buying-guide | 171 |
| size ("Find Your Size (Store)", the owner's copy of find-your-size for shop customers, 2026-12-02) | 243 |

Menu id 5 is assigned to `primary-menu`. "Snow Socks" (item 117) links to the product page. Its dropdown (owner, 2026-11-30) holds six custom links that jump to sections of that page, then the guide:
- Find My Size `/snow-socks/#size-finder` (218), Snow Socks vs Snow Chains `#vs-chains` (219), Why K&K Snow Socks `#why-kk` (220), Demonstration Videos `#videos` (221), Testimonials `#reviews` (222), FAQ `#faq` (223);
- "Snow Socks Buying Guide" (173) stays last; the owner did not list it, so it was kept and they were told it can be removed. The old "K&K Snow Socks" item (189) was deleted.
- Top-level order: Home 1, Floor Mats 2, Snow Socks 3 (children 4–10), Bike Racks 11, Contact US 12, Find Your Size 13.

About Us is linked from the footer, not the menu. All contact forms deliver to `info@knkcar.com` (2026-12-14: a labelled test from each of the 9 pages with a form arrived; the owner confirmed).

Site Kit by Google was installed by someone else before 2026-12-14 and adds a second Google tag `GT-TB788G6` next to GTM. The owner was asked who installed it; if it also sends to G-RZG7ZRB6JH, visits are counted twice.

The footer reads: address · info@knkcar.com (mailto) · About Us · Privacy Policy. It lives in Divi `custom_footer_credits`.

**Must-use plugin** `wp-content/mu-plugins/knk-site-tweaks.php` (source: `knkcar-migration/server/mu-plugins/`, v1.18.0) does fifteen things:
- when a page with Divi 5 markup is saved, sets Divi's builder meta, so pages created through the API need no setup plugin;
- adds Product schema (only facts published on the site) to pages 109 (snow socks), 108 (floor mats) and 110 (bike rack);
- adds the postal address, email, a customer-service ContactPoint and the official social profiles (`sameAs`: Facebook, X, Instagram, YouTube `@knkautoaccessories`) to the AIOSEO Organization schema;
- adds `Content-Signal: search=yes, ai-input=yes, ai-train=yes` to robots.txt;
- returns a Markdown version of any page when the request has `Accept: text/markdown` (sent with `no-store` and `noindex`);
- marks the Divi contact forms for WebMCP with `toolname`, `tooldescription` and `toolparamdescription`;
- renders the native tire size finder wherever a page contains `<div class="knk-sf"></div>` (v1.3.0, `knk_sf_data()`). It uses the same rule as knksnowsocks.com (tire circumference in mm sets the size, XS to 4XL) and the same per-size Amazon and Walmart links (XS and S are Amazon only); it matched knksnowsocks.com on all 162 probed tires (2026-11-30). Since 2026-11-30 it replaces the knksnowsocks.com iframe on home, snow-socks and find-your-size (`SIZE_FINDER` in `build_site.py`). Its button reads "Find My Size & Buy on Amazon or Walmart"; the result shows the size and that size's Amazon and Walmart buttons. Owner's rules (2026-11-30): no grey example tire before any input (the "Your tire:" line appears once all three values are chosen), and tire sizes are written without a space before R ("205/55R16", "33x12.5R15"), as in the tire lists. knksnowsocks.com itself still runs separately; `knksnowsocks.com` is in the network allowlist.
  - "See all tire sizes that fit <size>" under the result (v1.18.0, owner 2026-12-05: no new tab, go down and show that size's chart, web and mobile) finds the chart on the page by its file name (`chart` in `knk_sf_data()`). On Snow Socks the charts slider turns to it and the page scrolls to the section, or to the slider when the heading and the whole chart do not fit on the screen. On Find Your Size and /size/ the page scrolls to the chart in the grid; where the grid shows it three across (computers and tablets) the chart also opens large over the page. Pages without the charts (home) show it over the page. The chart gets a short red outline. XS and S have no chart, so no link;
- tightens vertical spacing (v1.5.0, `<style id="knk-spacing">` in `wp_head`) by overriding Divi 5's `:root` variables (`--section-gutter`, `--row-gutter-vertical`, `--module-gutter`, `--section-padding`). Desktop (≥981px): section padding 32px, gaps 28/20/16px. Phones and tablets: section padding 28px (hero 24/28, `knk-light` 24), gaps 24/20/16px. Divi's defaults are 54px (50px on phones) and 60/40/30px. The owner asked for less empty space on both (2026-11-30). The same style tag cuts customer reviews (`.knk-review-body`) to 5 lines;
- adds a "Read more" / "Show less" button under reviews longer than 5 lines (owner, 2026-11-30; 20 of the 28 snow-socks reviews);
- renders sliders wherever content has class `knk-vc` (v1.6.0): the YouTube video strip and click-to-play cards (local thumbnails, youtube-nocookie.com loads only on click; a card without `data-yt` just opens YouTube), the infographics slider (`knk-vc--2`, 2 per view on desktop; `.knk-zoom` images open in a lightbox), the size charts slider (`knk-vc--1 knk-vc--charts`, one per view, the images keep their own shape, so the slider is as tall as the tallest chart; 92% wide on phones so the next one peeks in) and the review slider (`knk-vc--reviews`). Arrows on desktop, swipe on phones. The HTML comes from `video_strip_html`, `gallery_slider_html`, `charts_slider_html` and `review_slider_html` in `build_site.py`. The Snow Socks hero graphic (`.knk-hero-pic`) opens the lightbox on desktop and tablets only; on phones (≤767px) the phone graphic is already full width, so a tap does nothing;
- shows a red "Find My Size & Buy on Amazon or Walmart" button fixed at the bottom right of every page (v1.9, owner 2026-11-30: always there while scrolling). On desktop it is three lines ("Find My Size" / "& Buy on" / "Amazon or Walmart"), on phones two.
  - It goes to the size finder: `#size-finder` on 109 and 112, `#find-your-size` on home, and `/snow-socks/#size-finder` elsewhere. It replaced two fixed Buy on Amazon / Walmart buttons the same day, so visitors pick their size before buying.
  - Floor mats (108) and bike rack (110) keep a "Buy on Amazon" button for their own product.
  - Phones (≤767px) get a white bar along the bottom and extra body padding; Divi's back-to-top arrow sits at 84px there. Hidden in the Visual Builder (`et_fb`). For logged-in users it sits higher (100px), clear of Hostinger's admin-only "Agent" button;
- keeps menu links that jump to a section (custom links with `#`) from being marked as the current page, widens the desktop dropdown to 280px, and gives sections with an id a 90px `scroll-margin-top` on desktop (fixed header). Divi's own smooth scroll handles menu clicks and closes the phone menu. The class `knk-tight-top` removes a section's top padding (the size finder under the hero). The separator lines in the phone menu are #dfe3ee; Divi's own were 3% black, too faint for the owner (2026-12-01);
- serves a **hidden campaign copy of the Snow Socks page** at https://knkcar.com/socks/ (owner, 2026-12-01; until 2026-12-02 it was /snowsocks-new/, which now 301-redirects to /socks/ with its query string, for a "TWC" campaign: The Weather Channel, confirmed by the owner on 2026-12-02, which runs the ad with the landing page www.knkcar.com/socks. Only people with the link should reach it).
  - One address: `www.knkcar.com/socks`, `/socks` without the slash and `/snowsocks-new/` all 301 to `https://knkcar.com/socks/` with their query string. Otherwise GA4 would split the page into several rows; `redirect_canonical` is off for this page, so the `init` handler does the host and slash redirects itself.
  - It is page 109 itself at a second address (`request` filter on the path, `redirect_canonical` off). The owner's edits to page 109 show there too.
  - It is not a separate WordPress page, so it is in no menu, sitemap, llms.txt or site search.
  - Search engines get `X-Robots-Tag: noindex, nofollow` plus a robots meta tag. Do not add it to robots.txt, or crawlers could not see the noindex. The canonical link still points to /snow-socks/.
  - An output buffer swaps every Amazon/Walmart link by product id (ASIN, Walmart item id) for the TWC link of that size (`knk_twc_links()`): size finder results, the "Why K&K" text links and image, and anything else on the page.
  - The links come from the owner's file `knkcar-migration/marketing/twc-attribution-links.csv`. It covers M, L, XL, XXL, 3XL and 4XL; XS and S have no TWC link yet and keep the normal ones.
  - Menu links that jump to a Snow Socks section stay on /socks/; the fixed button goes to its own size finder.
  - Other pages reached from the menu use the normal links.
  - Measuring it (owner asked 2026-12-01; the link went to a publisher as a direct ad):
    - GA4 page views for `/socks/`. Filter with the leading slash (`/socks` contains or begins with); plain "socks" also matches /snow-socks/. The ad link is `https://knkcar.com/socks/?utm_source=twc&utm_medium=display&utm_campaign=snowsocks-new`; the campaign name was kept from the first link so reports stay in one row.
    - The click events below.
    - Amazon Attribution (TWC campaign, one ad group per size) for clicks, detail page views, carts and sales; Walmart's affiliate report for the Walmart links;
- keeps the **in-store size page** https://knkcar.com/size/ (page 243) free of any "buy on Amazon/Walmart" (owner, 2026-12-02: "kesinlikle"): `knk_is_store_page()`. The size finder button says "Find My Size", its result shows the size only (its data carries no store links), and the fixed button says "Find My Size" and goes to `#size-finder`. The page's own Buy on Amazon/Walmart row and the Amazon link on the contact logo were removed from its content the same day;
- sends Google Analytics events for store clicks on every page, through the `gtag()` stub in Divi's head code. They reach GA4 `G-RZG7ZRB6JH`, the only property since 2026-12-05 (see open items): `click_amazon` / `click_walmart` with `size` (from the size finder result), `placement` (`size_finder`, `fixed_button`, `page`) and `link_url`. GA4 adds the page path. The size finder itself sends `size_finder` (`tire_size`, `sock_size`). To break reports down by `size` or `placement`, those parameters must be registered as custom dimensions in GA4. The manager's container also sends its own `retailer_buy_click` for the same click, and GA4 adds its automatic outbound `click`. Use one of them in reports.

**MCP server card:** `/.well-known/mcp/server-card.json` (source: `knkcar-migration/server/well-known/`). It points to the Web2Agent MCP endpoint `https://websites-agents.hostinger.com/knkcar.com/mcp`, which is Hostinger-hosted, public, and exposes one `ask` tool. Check it with `knkcar-migration/tools/probe_mcp.mjs` and `ask_mcp.mjs`; the host must be in the network allowlist.

The owner chose not to publish a phone number.

**Editing:** the owner may also edit in the Divi Visual Builder. Read the live page content (`pages-get`) and change that, rather than regenerating from `build_site.py`, which would overwrite their edits.
- Before re-uploading a page with `create_pages.mjs`, run `knkcar-migration/tools/livecheck.mjs <slug>…`. It reports "unchanged" only if the live page still matches `build/<slug>.json`; on "CHANGED", patch the live content instead.
- Or carry the owner's edit into the build. Copy the edited block's HTML from the live content into `knkcar-migration/build/owner-edits.json`, which `build_site.py` reads (`OWNER_EDITS`). Rebuild, then compare live and build block by block: only your intended change should differ.
- Done 2026-12-01 for page 109. The owner had rewritten the hero title ("Certified & Approved: Better Traction than Snow Chains" / "K&K Snow Socks for Tires" / "Be ready when winter hits! …") and both "Why K&K" bullet lists ("for 5 years straight" etc.).

**Snow Socks hero (2026-11-30):** a comparison graphic replaced the TFL video at the top of page 109 (`hero_picture_html()` in `build_site.py`, lightbox on desktop).
- **Desktop and tablets (≥768px):** the owner's square "SNOWSOCKS" design, uploaded as a 2.7 MB PNG (media 228, 1254×1254). The page uses a JPEG copy (media 229, `snow-socks-vs-traditional-chains-comparison.jpg`, 446 KB, sizes 768 and 1024). It is centred at 760px, the width of the size finder card (`.knk-hero-pic` max-width in the mu-plugin).
- Earlier the same day it was the wide "Snow Socks Versus Traditional Chains" graphic (PNG media 198, JPEG media 199), first beside a buy box. The owner removed the buy box (product photo, "LIMITED TIME OFFER: SAVE NOW!", Amazon/Walmart buttons), then swapped in the square design. Media 198/199 are now unused. Buying goes through the size finder right under the graphic.
- The sideload sources in `wp-content/uploads/knk-import/` are leftovers and can be deleted.
- **Phones (≤767px)** get a portrait version of the same square design, `<source>` in `hero_picture_html()`: socks left, chains right, five points each, close-ups with "100% Contact Surface / Maximum Traction" and "30% Contact Surface / Limited Traction". On the page it spans 94% of the screen width (`margin:-7vw` in the mu-plugin).
  - Live: v4 (media 234, `...-mobile-v4.jpg`, 1080×2176), built from the owner's original PNG; sharper and more vivid than v3.
  - v3 (media 216, built from a phone screenshot of the design) is kept because the owner may prefer it (2026-11-30). To switch back, set `PHONE_HERO = PHONE_HERO_V3` in `build_site.py` and re-upload page 109.
  - Rebuild with `python3 knkcar-migration/tools/mobile_hero.py out.jpg knkcar-migration/design/owner-square-design-original.png` (v4); without the second argument it builds v3 from `owner-square-design.jpeg`. Other inputs in `design/`: the site logo and the Barlow Condensed fonts (OFL). The photo is cut from the design, and the product bag is moved right so it fits the crop.
  - Media 213 and 215 (earlier phone versions) and `knk-import/snow-socks-vs-chains-mobile*.jpg` are unused and can be deleted.

Under the size finder, a "Turn Your Car into a Snow Beast" section holds a swipeable strip of 10 videos in the owner's order (`VIDEO_STRIP`, thumbnails media 201-210); it replaced the old two-video section. `lBtg06119XQ` (an installation video) has embedding turned off by its owner, so its card opens YouTube; its title is the thumbnail text. The TFL video in the tests section is a click-to-play card too, so the page loads no YouTube player until a click.

**Size charts (owner, 2026-12-05):** the owner's Amazon size charts replaced the old `knk-*-web-red` charts (media 41, 44, 71, 72, 89, 90, now unused) everywhere: the slider on 109, the grids on 112 and 243 (full-size `src`, so Divi's lightbox shows them sharp) and the size finder links.
- Media 252 M, 251 L, 253 XL, 254 XXL, 255 3XL, 256 4XL (`KandK_<size>_Amazon_Size_Chart.png`, 1254 px wide, heights 671–894 px). `CHARTS` in `build_site.py`.
- Read with tesseract OCR (per cell, after finding the blue grid lines) and checked against the size finder's rule. M, L and XXL agree.
  - XL chart: 9 tires the finder sizes differently: M for 215/60R15, 195/60R16, 225/50R16; L for 255/45R18, 255/40R19, 335/30R19, 225/40R20, 255/35R20; XXL for 295/35R22.
  - 3XL chart: the finder says XXL for 245/70R17 and 245/50R21. 4XL chart: the finder says 3XL for 295/45R23.
  - 11 tires are in two charts (M/XL, L/XL, XL/XXL, XXL/3XL). Repeated inside one chart: M 175/80R13, 175/80R14; L 225/30R20; XL 255/40R20, 325/35R20, 225/30R22, 255/30R22; 3XL 265/50R21.
  - The "Tire Size Compatibility List" toggles (Find Your Size, Snow Socks) agree with the finder but not with the new charts (M: 20 site-only, 23 chart-only tires; L 16/54; XL 14/95; XXL 5/56; 3XL 6/97); there is no 4XL list (the 4XL chart has 78 tires).
  - Asked the owner (2026-12-05) which source is right before changing the finder or the lists.

**Snow Socks section order (2026-11-30):** Hero, Size finder (`#size-finder`, right under the graphic at the owner's request), Videos (strip, `#videos`), Snow Socks vs. Snow Chains (`#vs-chains`), Why K&K Snow Socks (`#why-kk`), Size Charts (`#size-charts`; was "Find Your Size" with a 3-column grid until the owner asked for this heading and a slider, 2026-12-01; see "Size charts" below), Tests and reviews, Infographics (slider of 14 images), FAQ (`#faq`), Reviews (slider of 28, `#reviews`), Tire sizes (`#tire-sizes`), Contact. Backgrounds alternate grey/white from Infographics down.
- The menu order differs on purpose: FAQ stays above the reviews (the owner asked for that earlier).
- "Snow Socks vs. Snow Chains" (added for the submenu) is a table from `vs_chains_html()`. Its claims come from the owner's comparison graphic and the Buying Guide; it links to the guide.
- "Why K&K Snow Socks" is the old Best seller section with a new heading.

**YouTube section:** the Snow Socks page (109) and the Buying Guide (171) have a "Tests and reviews" section built from `TFL_TEXT`, `tfl_results_html()`, `TFL2_DESC`, `OWNER_VIDEOS` and `VIDEOS_MORE` in `build_site.py`.
- Sources: TFL's article; video titles and channels from YouTube oEmbed; the TFL numbers and the three owner-video summaries, which the owner supplied (Gemini watched the videos, 2026-11-30). Keep the sponsorship disclosure; K&K paid for the videos, so never call them "independent".
- The owner asked to leave out the Jalopnik results sentence and the Sergiu Gabor video (`NpMmu0AliG0`).
- The owner says every video is sponsored by K&K (2026-11-30), so each one is labeled "(sponsored)" / "Sponsored", except K&K's own channel videos ("our own video" / "Our video"). The video strip has a sponsorship note under it. Gemini had reported that Gen X Jefferson says the video is not sponsored; the owner's answer was used.
- Kevlar stitching and the black tread are confirmed by the owner. They are on both pages and in the Product schema (`material`, "Tread color"; mu-plugin 1.2.1).
- YouTube transcripts and the player API are blocked from the cloud container (bot check). Do not try to get around it; ask the owner to paste transcripts instead.

## Gotchas (learned the hard way)
- **Divi 5 attributes:** use `{"desktop":{"value":...}}`.
  - Columns need `phone` flexType `24_24` and rows need layout `flexWrap: wrap`, or they will not stack on phones.
  - An empty `{}` is saved as `[]`.
  - Module schemas are served at `/wp-content/themes/Divi/includes/builder-5/visual-builder/packages/module-library/src/components/<module>/{module.json,conversion-outline.json}`.
- **Divi CSS cache:** after changing global CSS or theme options, re-save the pages (`pages-update` with the same content) to clear the per-page cache. Otherwise stale CSS is served.
- **`themes-activate` ability:** it lowercases the stylesheet, so use the Hostinger API `themes/activate` with `{"theme":"Divi"}`.
- **Responses:** `pages-search` responses are huge; pass `_fields`.
- **Email:**
  - WP Mail SMTP sends through Titan: `smtp.titan.email:465` SSL, user and forced From `info@knkcar.com`. The password is stored only in WordPress.
  - knkcar.com DNS: MX, SPF and DKIM are Titan's, plus `_dmarc` `p=none`. Never overwrite them; use `overwrite:false`.
- **Caching:** the Hostinger CDN (`hcdn`) is in front of the site. Purge it with `hosting_cdn_purge-cache` if changes do not show.
  - hcdn converts images to WebP and sends phones at most 800px width (a desktop browser gets the full size). A test browser then reports a small `naturalWidth` for `srcset` images (e.g. 288). That number is density-corrected; the file itself is 800px.

## Search engines and outreach
- **IndexNow:** key file `https://knkcar.com/94e0dc506c37f0f3ee7bfc74bf25d3b4.txt` (copy in `knkcar-migration/server/indexnow-key.txt`).
  - After publishing or changing pages, `POST https://api.indexnow.org/indexnow` with `{"host","key","keyLocation","urlList"}`. The host must be in the allowlist.
  - Expect 200 or 202. This notifies Bing and others; Google does not use IndexNow.
- **Google Search Console and Bing Webmaster Tools:** they use the owner's Google or Microsoft account.
  - The Domain property's `google-site-verification=…` TXT record is on `@`, next to SPF (added 2026-11-30 with `overwrite:false`). Keep it, or the property loses verification.
  - Verified 2026-11-30. The owner resubmitted `https://knkcar.com/sitemap.xml` the same day; Google had last read it on 28 Nov 2026, from the old Builder site (13 pages). The site was imported into Bing Webmaster Tools the same day, and the owner used "Request indexing" in Search Console for home, snow-socks, snow-socks-buying-guide, find-your-size, floor-mats and bike-rack.
  - Bing URL Inspection (2026-11-30): the buying guide is indexed. A spoofed `bingbot` user agent gets 403 and a spoofed `GPTBot` gets 429 from hcdn; that is the CDN's fake-bot filter, not a block on the real crawlers. OAI-SearchBot, ChatGPT-User, PerplexityBot and ClaudeBot get 200.
  - Bing limits: titles at most 70 characters including " - K&K Auto Accessories" (23), meta descriptions 25–160. All pages were checked on 2026-11-30.
  - Neither account is reachable from here. Work from the owner's screenshots or exports (Performance queries, Pages report, Enhancements, Bing Site Scan).
  - The 6 known old paths (/, /snow-socks, /floor-mats, /bike-rack, /contact-us, /snow-socks-winter) all resolve. Other old URLs are unknown: get the old sitemap from the owner, or watch the 404s in the Pages report.
- **Review outreach drafts:** `knkcar-migration/marketing/outreach-emails.md` (target sites, email templates, rules).

## Status / open items
- Done at go-live: knkcar.com moved from the old Website Builder site (now kept at
  `rotary-powderblue-emu-builder-41.hostingersite.com`) to WordPress; Hostinger lifetime SSL + HTTP→HTTPS redirect on;
  www → apex; robots.txt allows Google; 301 `/snow-socks-winter(/)` → `/find-your-size/` (Hostinger redirects API);
  CDN purged. NOTE: disconnecting the domain from the Builder site deleted the `@` SPF and `_dmarc` TXT records —
  they were restored from `knkcar-migration/server/knkcar-dns-before-golive.json`. Always diff DNS after domain changes.
- AI: llms.txt and Web2Agent are on (Hostinger API `PATCH .../wordpress/{id}/hostinger-plugins/ai-option/status`).
  - llms.txt descriptions come from the page excerpts in `knkcar-migration/build/excerpts.json`.
  - Agent readiness scan (`/api/agent-readiness/v1/scans`), 2026-11-30: 76 (B), then 87 (B), then 99/100 (A).
  - The only missing point is the telephone, which the owner chose not to publish.
- Merged 2026-12-01 at the owner's request: PR https://github.com/ayberik/qwe/pull/1 (`claude/compassionate-goodall-bubotn` into the default branch `claude/hostinger-plugin-install-jtsf3y`). New sessions see this runbook and the kit; later work needs a new PR.
- Open: owner to check the TFL numbers against the video;
  the size charts vs the size finder and the tire lists (see "Size charts"), and the site-wide inconsistency list sent to the owner on 2026-12-05 (years as best seller 4 vs 5, "never paid" next to sponsored videos, "all vehicles … ATVs", review speeds vs the 25 mph rule, Amazon/Walmart for floor mats and bike rack, privacy policy calling the size finder embedded content, typos); waiting for the owner's decisions, and their "evet" before any claim changes;
  done: XLarge GVWR is Class 2 (owner, 2026-12-05; FAQ on 109 and Buying Guide changed to match the bullets), and the "Tier"→"Tire" infographic typo was fixed with media 247 (`knk-general-information-v2.jpg`, on 109 since 2026-12-03; carried into the build 2026-12-05);
  Google Analytics: one property since 2026-12-05.
    - It is **G-RZG7ZRB6JH**, created by the owner's manager. It is loaded by the Google Tag Manager container **GTM-W5J98RLG** in Divi's head code (Theme Options › Integration): `<script async src=".../gtm.js?id=GTM-W5J98RLG">` plus a gtag stub. It is not the standard GTM snippet, but it works.
    - The owner decided ("tek koda geçiyoruz"); the owner needs access from the manager (Property access management).
    - The owner's own `G-VYQPDB84DY` (created 2026-12-01, linked to Search Console) was removed from the mu-plugin the same day; it gets no more data.
    - Search Console must be linked again to G-RZG7ZRB6JH. That needs Editor on that property plus Search Console ownership.
    - The old Builder-site tag `G-92FV7FDJ3C` was removed from the head code by someone else before 12-05.
    - Tested on /socks/, one buy click gives one each of: `page_view`, `size_finder`, `retailer_buy_click` (container tag), `click_amazon` (mu-plugin) and `click` (GA4 outbound).
    - Google signals also sends copies to `www.google.com/g/collect` (same `_s` hit number) or `stats.g.doubleclick.net/g/collect`. They are not double counts.
    - Do not add a second GA4 tag or config for G-RZG7ZRB6JH, or an analytics plugin: that would double-count.
    - Checked 2026-12-05 against a GTM checklist the owner brought. Tools: `tools/gtm_container.py` reads the published container; `tools/gtm_click_test.js` repeats the Preview steps in Chromium. It answers Google hits locally and blocks the stores, so no test data reaches GA4, Amazon Attribution or Walmart.
      - Published container v2 holds only G-RZG7ZRB6JH. The Google tag fires on Initialization (`gtm.init`), so Tag Assistant lists it there, not under "Container Loaded". Unpublished workspace drafts cannot be seen from here.
      - There is no Conversion Linker and no Google Ads or Floodlight tag. The Google tag already stores a Google Ads click id in `_gcl_aw` (tested with a fake gclid that never left the browser). If a Google Ads conversion tag is added in GTM, add a Conversion Linker on All Pages with it.
      - The checklist suggested `.track-buy-amazon` / `.track-buy-walmart` selectors. Those classes do not exist on the site, so a trigger switched to them would count nothing.
      - Key events are listed in the tag settings (`gtm_container.py`), and hits for them carry `_c=1` (`gtm_click_test.js`). At first there was only `purchase`.
      - That evening the owner marked `retailer_buy_click` from Recent events, along with `click` and `click_amazon`. One Amazon button click then made three key events and a Walmart click made two; `click` also counts YouTube, social and TFL links.
      - On advice the owner unmarked `click` and `click_amazon` the same evening, so the key events are now `purchase` and `retailer_buy_click`. The counting method cannot be seen from here.
    - Paid campaigns planned (owner, 2026-12-05): ChatGPT, Gemini, Claude, Google and YouTube, all landing on `/snow-socks/`.
      - Checked: the www, http and no-slash variants 301 to `https://knkcar.com/snow-socks/` and keep UTM, gclid and wbraid. A visit with UTMs and a gclid sends page_view with the full URL, size_finder and retailer_buy_click, and sets `_gcl_aw`.
      - Links given to the owner. Google and YouTube use auto-tagging, with final URL `https://knkcar.com/snow-socks/` and no UTMs. Other platforms use `?utm_source=<platform>&utm_medium=cpc&utm_campaign=snowsocks-winter`, plus `utm_content` per creative.
      - Paid ChatGPT is `chatgpt`; ChatGPT's own citations arrive as `chatgpt.com`. `/socks/` stays Weather Channel only, or Amazon credits TWC.
      - Claude carries no ads (Anthropic, 2026). As known in mid-2026, the Gemini app sells no ads; ads in Google's AI Overviews and AI Mode are bought through Google Ads.
      - Google side, to do: link GA4 and Google Ads, import `retailer_buy_click` as the Google Ads conversion, and set data retention to 14 months.
      - The store links on `/snow-socks/` are the same for every visitor, so Amazon Attribution and Walmart cannot split sales by campaign. Offered: swap the links by traffic source, as `/socks/` does for TWC. That needs per-channel Amazon Attribution and Walmart links from the owner.
        - Proposed channels: Google Ads, YouTube and ChatGPT, one Amazon Attribution campaign each with one ad group per size, plus Walmart links per channel. Visitors without an ad tag keep today's links.
        - Google Ads visitors are recognized by gclid, gbraid or wbraid. Telling YouTube apart from Search needs a Final URL suffix on the YouTube campaigns (e.g. `knk_ch=youtube`).
        - Waiting for the owner's links (2026-12-05). Until then: GA4 Traffic acquisition by session source / medium, with the Event count column set to click_amazon or click_walmart, shows store clicks per channel.
      - The X-Small Amazon link (`B0CTLTDJTT?th=1`) has no Attribution tag, so its sales from the site do not show in Amazon Attribution.
      - The privacy policy (page 3) covers Google Analytics and cookies but not advertising. Google signals is on in G-RZG7ZRB6JH, and Google's advertising-features policy asks for a disclosure and an opt-out. Offered to draft an advertising section; publishing it needs the owner's "evet".
      - `https://www.knkcar.com/socks/?gtm_debug=…` 301s to `https://knkcar.com/socks/` with the parameter, so Preview connects either way.
    - `retailer_buy_click` (container v2, tag_id 9, GA4 event tag) fires on GTM "All Elements" clicks (`gtm.click`) whose Click Classes match `knk-buy__btn--(amazon|walmart)`. It sends one parameter, `link_url` = Click URL.
      - It counts the size finder result buttons and the fixed Buy on Amazon/Walmart buttons (`embed_buttons()`: find-your-size, Buying Guide).
      - It does not count text links, images linking to Amazon, or the fixed `knk-fbuy__btn--amazon` button on floor mats/bike rack.
      - **Do not rename the `knk-buy__btn--amazon` / `--walmart` classes**, and do not put child elements inside those links: the manager's trigger reads the clicked element's classes.
    - Separating traffic (owner, 2026-12-05): the Weather Channel page is told apart by page path (`/socks/`, public product page `/snow-socks/`) or by the utm campaign.
      - The owner chose a "Weather Channel" content group. A page-level `gtag('set',{content_group})` (before or after the head code) is ignored by the GTM-deployed Google tag; tested and reverted.
      - The label has to be set inside GTM by the manager: a Lookup Table variable on Page Path (`/socks/` → "Weather Channel", default "Website") as the Google tag's `content_group` parameter.
  hPanel LLMs.txt "Check validity" + Web2Agent;
  old Builder site: the owner chose to keep it for now (2026-11-30). Hostinger has no "unpublish" for Builder sites; the API's
  `DELETE /api/hosting/v1/websites/{domain}` deletes it permanently, so ask again before using it, and diff the knkcar.com DNS around it.
