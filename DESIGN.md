---
version: alpha
name: "K&K Auto Accessories (knkcar.com)"
description: |
  The look of knkcar.com, the website of K&K Auto Accessories (snow socks, floor mats, bike racks),
  built on WordPress + Divi 5. Deep K&K Navy and K&K Red from the shield logo, on white and light-grey
  bands. Wide geometric Krona One headings, friendly Jost body text, DM Sans for buttons and labels.
  Compact spacing, white rounded cards, one red action per view. Products are sold on Amazon and Walmart,
  so every page leads the visitor to the right size and then to the store. All values below were measured
  on the live site on 2026-12-03 (1440px desktop and 390px phone).

colors:
  primary: "#101a6e"
  primary-hover: "#1b2a9e"
  on-primary: "#ffffff"
  secondary: "#d7262e"
  secondary-hover: "#b81e25"
  on-secondary: "#ffffff"
  ink: "#1d1e20"
  muted: "#5d6478"
  surface: "#ffffff"
  surface-grey: "#eaeaea"
  surface-light: "#f4f4f4"
  surface-tint: "#f4f6fb"
  surface-tint-strong: "#eef1f7"
  hairline: "#dfe3ee"
  border: "#dddddd"
  border-table: "#d9d9d9"
  input-fill: "#f5f5f5"
  on-navy-accent: "#ff8a90"
  on-navy-muted: "#cfd5ff"
  footer-bottom: "#0c1452"
  star: "#f5a623"
  success: "#20a84a"
  amazon: "#131921"
  amazon-accent: "#ff9900"
  walmart: "#0071dc"
  walmart-accent: "#ffc220"
  scrim: "rgba(10, 14, 40, 0.92)"

typography:
  display-hero:
    fontFamily: Krona One
    fontSize: 36px
    fontWeight: 400
    lineHeight: 1.25
  headline-xl:
    fontFamily: Krona One
    fontSize: 38px
    fontWeight: 400
    lineHeight: 1.3
  headline-lg:
    fontFamily: Krona One
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.3
  headline-md:
    fontFamily: Krona One
    fontSize: 24px
    fontWeight: 400
    lineHeight: 1.3
  headline-sm:
    fontFamily: Krona One
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.3
  title-card:
    fontFamily: Krona One
    fontSize: 19px
    fontWeight: 400
    lineHeight: 1.3
  title-toggle:
    fontFamily: Krona One
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.3
  size-result:
    fontFamily: Krona One
    fontSize: 32px
    fontWeight: 400
    lineHeight: 1.2
  body-hero:
    fontFamily: Jost
    fontSize: 22px
    fontWeight: 400
    lineHeight: 1.4
  body-lead:
    fontFamily: Jost
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.6
  body-list:
    fontFamily: Jost
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.6
  body-md:
    fontFamily: Jost
    fontSize: 17px
    fontWeight: 400
    lineHeight: 1.6
  body-sm:
    fontFamily: Jost
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  caption:
    fontFamily: Jost
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
  meta:
    fontFamily: Jost
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.6
  nav:
    fontFamily: Jost
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1
  label-eyebrow:
    fontFamily: DM Sans
    fontSize: 13px
    fontWeight: 700
    lineHeight: 1.6
    letterSpacing: 0.08em
  label-button:
    fontFamily: DM Sans
    fontSize: 16px
    fontWeight: 700
    lineHeight: 1.2
  label-button-lg:
    fontFamily: DM Sans
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.3
  label-offer:
    fontFamily: DM Sans
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0.03em
  ui-title:
    fontFamily: DM Sans
    fontSize: 15px
    fontWeight: 700
    lineHeight: 1.35
  ui-meta:
    fontFamily: DM Sans
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
  ui-select:
    fontFamily: DM Sans
    fontSize: 17px
    fontWeight: 700
    lineHeight: 1.2

rounded:
  xs: 6px
  sm: 8px
  md: 10px
  lg: 12px
  xl: 14px
  full: 9999px

spacing:
  xxs: 4px
  xs: 6px
  sm: 8px
  md: 10px
  module-gap: 16px
  row-gap: 20px
  section-gutter: 28px
  section-gutter-phone: 24px
  section-y: 32px
  section-y-phone: 28px
  hero-top: 40px
  hero-bottom: 50px
  hero-top-phone: 24px
  hero-bottom-phone: 28px
  card-padding: 22px
  finder-padding: 24px
  finder-padding-phone: 16px
  row-max: 1080px
  row-narrow: 900px
  finder-max: 760px
  header-height: 80px
  scroll-offset: 90px
  phone-cta-bar: 66px

components:
  button-primary:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.label-button}"
    rounded: "{rounded.md}"
    padding: 12px 28px
  button-primary-hover:
    backgroundColor: "{colors.secondary-hover}"
    textColor: "{colors.on-secondary}"
  button-secondary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-button}"
    rounded: "{rounded.md}"
    padding: 12px 28px
  button-secondary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.on-primary}"
  button-outline:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.label-button}"
    rounded: "{rounded.md}"
    padding: 12px 28px
  button-amazon:
    backgroundColor: "{colors.amazon}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-button}"
    rounded: "{rounded.md}"
    height: 52px
  button-amazon-stripe:
    backgroundColor: "{colors.amazon-accent}"
    height: 3px
  button-walmart:
    backgroundColor: "{colors.walmart}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-button}"
    rounded: "{rounded.md}"
    height: 52px
  button-walmart-stripe:
    backgroundColor: "{colors.walmart-accent}"
    height: 3px
  fixed-cta:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.label-button}"
    rounded: "{rounded.md}"
    padding: 8px 20px
    height: 50px
  fixed-cta-phone-bar:
    backgroundColor: "{colors.surface}"
    height: "{spacing.phone-cta-bar}"
  size-finder-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "{spacing.finder-padding}"
    width: "{spacing.finder-max}"
  size-finder-mode:
    backgroundColor: "{colors.surface-tint}"
    textColor: "{colors.primary}"
    typography: "{typography.ui-title}"
    rounded: "{rounded.md}"
    padding: 10px 6px
  size-finder-mode-active:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
  size-finder-mode-active-note:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-navy-muted}"
  size-finder-select:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.ui-select}"
    rounded: "{rounded.md}"
    height: 48px
  size-finder-select-border:
    backgroundColor: "{colors.hairline}"
    height: 2px
  size-finder-go:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.label-button-lg}"
    rounded: "{rounded.md}"
    height: 54px
  size-finder-label:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.muted}"
    typography: "{typography.ui-meta}"
  size-finder-result:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.size-result}"
  size-scale-pill:
    backgroundColor: "{colors.surface-tint-strong}"
    textColor: "{colors.muted}"
    rounded: "{rounded.xs}"
  size-scale-pill-active:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    rounded: "{rounded.xs}"
  section-white:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
  section-grey:
    backgroundColor: "{colors.surface-grey}"
    textColor: "{colors.ink}"
  section-light:
    backgroundColor: "{colors.surface-light}"
    textColor: "{colors.ink}"
  section-navy:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
  eyebrow:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.label-eyebrow}"
  eyebrow-on-navy:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-navy-accent}"
    typography: "{typography.label-eyebrow}"
  heading:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.headline-lg}"
  heading-hero:
    backgroundColor: "{colors.surface-grey}"
    textColor: "{colors.primary}"
    typography: "{typography.display-hero}"
  link-inline:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.body-md}"
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: "{spacing.card-padding}"
  buy-box:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.xl}"
    padding: 24px
  offer-line:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.label-offer}"
  review-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.xl}"
    padding: "{spacing.card-padding}"
  review-stars:
    textColor: "{colors.star}"
  review-meta:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.muted}"
    typography: "{typography.meta}"
  review-more:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.ui-title}"
  faq-toggle:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.title-toggle}"
    rounded: "{rounded.md}"
    padding: 20px
  faq-toggle-border:
    backgroundColor: "{colors.border}"
    height: 1px
  faq-toggle-icon:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
  slider-arrow:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    rounded: "{rounded.full}"
    size: 42px
  slider-arrow-hover:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    size: 42px
  video-thumb:
    backgroundColor: "{colors.primary}"
    rounded: "{rounded.lg}"
  video-play:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    rounded: "{rounded.lg}"
    width: 64px
    height: 44px
  video-title:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.ui-title}"
  video-meta:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.muted}"
    typography: "{typography.ui-meta}"
  zoom-frame:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
  lightbox:
    backgroundColor: "{colors.scrim}"
    textColor: "{colors.on-primary}"
  table-header:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
    padding: 10px 12px
  table-cell:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    padding: 10px 12px
  table-cell-compact:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.caption}"
    padding: 8px 6px
  table-check:
    textColor: "{colors.success}"
  table-border:
    backgroundColor: "{colors.border-table}"
    height: 1px
  header:
    backgroundColor: "{colors.surface}"
    height: "{spacing.header-height}"
  nav-link:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.nav}"
  nav-link-current:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.secondary}"
    typography: "{typography.nav}"
  nav-dropdown:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.nav}"
    width: 280px
  nav-dropdown-top-line:
    backgroundColor: "{colors.primary}"
    height: 3px
  phone-menu-divider:
    backgroundColor: "{colors.hairline}"
    height: 1px
  input:
    backgroundColor: "{colors.input-fill}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: 16px
  input-placeholder:
    backgroundColor: "{colors.input-fill}"
    textColor: "{colors.muted}"
  social-icon:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.full}"
    size: 44px
  social-icon-hover:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    rounded: "{rounded.full}"
    size: 44px
  footer:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
  footer-bottom:
    backgroundColor: "{colors.footer-bottom}"
    textColor: "{colors.on-primary}"
    typography: "{typography.caption}"
---

# K&K Auto Accessories: design system for knkcar.com

Read this before you add, rebuild or restyle anything on knkcar.com. The tokens above are the
values the live site uses; the sections below say how to use them. Where a rule comes from the
owner, it says so. Those rules are decisions, not suggestions: change them only when the owner asks.

## Overview

knkcar.com is the US website of K&K Auto Accessories. It shows three product lines (snow socks,
floor mats, bike racks). Snow socks are the main product and get the most pages and tools. Nothing
is sold on the site itself: products are sold on Amazon and Walmart. So every page has one job:
help a driver pick the right product and size, then send them to the store.

The look comes from the shield logo: deep **K&K Navy** and **K&K Red** with white. It should feel
like a dependable American auto-accessories brand: bold, plain, practical and trustworthy. It is
not luxury, not playful, and not a tech start-up.

- **Headings** use Krona One, a wide geometric display face that reads like lettering on a badge.
- **Body text** uses Jost, a friendly geometric sans.
- **Buttons, labels and the size finder** use DM Sans, a compact UI sans.

Pages are compact: the owner asked for less empty space on desktop and on phones (2026-11-30).
They are built from full-width bands, mostly alternating light grey and white, with white rounded
cards inside. **Red is the
action colour**: it marks the one thing to do next (find my size, buy). **Navy carries the brand**:
headings, the menu, secondary buttons, the footer.

The site must work as well on a phone as on a desktop. The owner reviews both, so every change is
checked at about 390px and 1440px wide.

**Platform.** The site runs WordPress with the Divi 5 theme. The owner also edits pages in the Divi
Visual Builder. A new design therefore has to be expressed with Divi 5 modules plus the existing
`knk-` CSS classes. Do not paste in a separate front-end framework; see
"Where the rules live" near the end.

## Colors

The palette has two brand colours, two working greys, and store colours that appear only on store
buttons.

- **K&K Navy `#101a6e` (`primary`):** the brand colour. Use it for the menu, the hero H1, feature
  titles, FAQ questions, secondary buttons, slider arrows, social icons, table header rows, the
  footer and the navy band on the home page (`knk-navy`). Hover shade: `#1b2a9e`.
- **K&K Red `#d7262e` (`secondary`):** the action colour. Use it for the main call to action
  ("Find My Size & Buy on Amazon or Walmart", "Buy Now", "View All Size Charts"). It also marks the
  current menu item, eyebrow labels, links in running text, the active size on the size scale and
  the video play button. Hover shade: `#b81e25`.
- **Ink `#1d1e20`:** all body text and plain headings (H2–H4 outside the hero).
- **Muted slate `#5d6478`:** secondary text such as video channel lines, size finder labels,
  notes under sliders, review meta lines and form placeholders. It is the only grey for secondary
  text.
- **Surfaces:** white `#ffffff` (cards, white bands), grey `#eaeaea` (`knk-grey` bands and the
  hero), light `#f4f4f4` (`knk-light` strips). Inside the size finder: tint `#f4f6fb` (mode
  buttons) and `#eef1f7` (size scale pills).
- **Lines:** hairline `#dfe3ee` (size finder fields, dividers, phone menu separators), border
  `#dddddd` (FAQ toggles), table border `#d9d9d9`.
- **On the navy band:** eyebrow pink `#ff8a90`; small notes inside navy chips lavender `#cfd5ff`.
  Headings, text and links on navy are white.
- **Footer:** navy, with a bottom bar of navy plus 25% black (`#0c1452`).
- **Stars:** `#f5a623`, used only for the ★★★★★ row on reviews.
- **Check green `#20a84a`:** only for the ✓ marks in the comparison table (the ✗ marks are red).
- **Store colours (store buttons only):** Amazon `#131921` with an orange `#ff9900` bottom stripe;
  Walmart `#0071dc` with a yellow `#ffc220` bottom stripe.

**Contrast (WCAG AA needs 4.5:1 for normal text):**

| Pair | Ratio | Use |
| --- | --- | --- |
| Navy on white | 15.1 | any size |
| Ink on white / on grey | 16.7 / 13.9 | any size |
| White on navy | 15.1 | any size |
| Red on white | 5.0 | OK, including small text |
| White on red | 5.0 | OK for buttons |
| **Red on grey `#eaeaea`** | **4.2** | **headings and large text only; small red text goes on white** |
| Muted slate on white / on grey | 5.9 / 4.9 | OK |
| Pink on navy | 6.7 | OK |
| White on Walmart blue | 4.8 | OK |
| Stars on white | 2.0 | decorative only, never as the only signal |
| Check green on white | 3.1 | bold ✓ symbols only, never text |

Never introduce a colour that is not listed here. That includes Divi's default blue `#2ea3f2` and
plain black buttons.

## Typography

There are three families, each with one job. All three are Google Fonts loaded by Divi: Krona One
400; Jost 400, 500 and 700 with italics; DM Sans as a variable font.

- **Krona One: headings only.** It has a single weight (400). Never set it bold or italic, never
  use it for body text, and keep it to one or two lines.
- **Jost: body text and the menu.** Use regular weight for reading and bold (700) for emphasis and
  menu links. Its italic is used for hero lead lines and the home tagline.
- **DM Sans: interface text.** Use it for buttons, eyebrow labels, the size finder, video titles,
  the "Read more" button and the buy-box offer line. Mostly bold (700).

| Token | Use | Desktop | Phone (≤980px) |
| --- | --- | --- | --- |
| `display-hero` | H1 in a page hero (`.knk-title`), navy | Krona One 36/1.25 | 26px |
| `headline-xl` | Plain H1 (Find Your Size, About Us) | Krona One 38/1.3 | 28px |
| — | Home brand line H1 (`.knk-intro h1`), navy | Krona One 30 | 30px |
| `headline-lg` | H2 section heading | Krona One 32/1.3 | 25px |
| — | Contact section title | Krona One 40 | 30px |
| `headline-md` | H3 | Krona One 24/1.3 | 20px |
| `title-card` | Product card title | Krona One 19 | 19px |
| `headline-sm` | H4 and feature titles | Krona One 18 | 18px |
| `title-toggle` | FAQ question, navy | Krona One 16 | 16px |
| `size-result` | Size finder result ("Medium"), navy | Krona One 32 | 26px (≤600px) |
| `body-hero` | Hero pre-line and sub-line | Jost 22/1.4 | 17px |
| `body-lead` | Lead paragraph (`knk-lead`) | Jost 20/1.6 | 20px |
| `body-list` | Bullet lists (`knk-bullets`) | Jost 18/1.6 | 18px |
| `body-md` | Paragraphs | Jost 17/1.6 | 17px |
| `body-sm` | Review text | Jost 16/1.6 | 16px |
| `caption` | Notes, tables, footer | Jost 14/1.6 | 14px |
| `meta` | Reviewer name and date | Jost 13 | 13px |
| `nav` | Menu and dropdown links | Jost 15 bold | phone menu 14px |
| `label-eyebrow` | Eyebrow above an H2, red, UPPERCASE | DM Sans 13 bold, +0.08em | same |
| `label-button` | Buttons | DM Sans 16 bold | same |
| `label-button-lg` | Size finder button | DM Sans 18 bold | 16px (≤600px) |
| `label-offer` | Buy-box offer line, red | DM Sans 18 bold, +0.03em | same |
| `ui-title` | Video titles, size finder modes, "Read more" | DM Sans 15 bold | same |
| `ui-meta` | Video channel line, field labels | DM Sans 13 medium | same |

**Writing rules that show up in the type:**

- Headings use Title Case ("Turn Your Car into a Snow Beast", "Tire Size Compatibility List").
  Eyebrows are typed in normal case; CSS makes them uppercase.
- **Tire sizes have no space before R:** "205/55R16", "33x12.5R15", as in the tire lists (owner,
  2026-11-30).
- Sizes are written XS, S, M, L, XL, XXL, 3XL, 4XL.

## Layout

The page is a stack of full-width **sections** (bands). Each holds one or more Divi **rows**, and
each row holds columns of modules.

- **Row width:** 80% of the screen, at most 1080px. A narrow row (`knk-narrow`) is at most 900px;
  use it for text, FAQs, tables and section heads. The size finder card and the Snow Socks hero
  graphic are at most 760px wide and centred. On a 390px phone, rows are 312px wide.
- **Section padding** (set in the site plugin): 32px top and bottom on desktop and 28px on phones
  and tablets. Hero sections (`knk-hero`) use 40/50px on desktop and 24/28px on phones; `knk-light`
  strips use 24px on phones. Add `knk-tight-top` to remove the top padding of a section that
  continues the one above it (for example the size finder under the hero).
- **Gaps:** between rows in a section 28px on desktop and 24px on phones; between a row's
  vertical items 20px; between modules 16px. Divi's own defaults (54px sections, 60/40/30px gaps)
  are too airy for this site, so do not bring them back.
- **Band rhythm:** the hero is grey (`knk-grey`), and the size finder under it continues the same
  grey. Further down, grey and white bands alternate; on Snow Socks that starts at Infographics,
  while the five sections from Videos to Tests are all white and are separated only by their
  headings. The home page has one navy band for the size finder (`knk-navy`). The contact section
  at the bottom of a page is grey.
- **Section heads** are a centred H2 in a narrow row (`knk-center knk-section-head`), with an
  optional intro paragraph. A red eyebrow (`knk-eyebrow-txt`) above the H2 is used sparingly, for
  tool and evidence sections ("Fitment Tool", "Tests and reviews", "About Us"); most Snow Socks
  sections have none.
- **Anchors:** sections linked from the menu get an `id` (`size-finder`, `videos`, `vs-chains`,
  `why-kk`, `size-charts`, `faq`, `reviews`, `tire-sizes`, `contact`; `find-your-size` on the
  home page). On desktop they have a 90px `scroll-margin-top` so the fixed header does not cover
  the heading.
- **Header:** white, 80px high, fixed while scrolling on desktop, with a thin shadow line below.
  The logo (about 67×56px) sits left and the menu right.
- **Fixed call to action:** a red "Find My Size & Buy on Amazon or Walmart" button stays at the
  bottom right on every page, 20px from the edges (owner, 2026-11-30). Floor Mats and Bike Rack
  pages show a "Buy on Amazon" button there instead. On phones it becomes a full-width white bar
  (66px plus the safe area), and the page gets matching bottom padding so nothing hides behind it.

**Snow Socks page order** (owner): Hero → Size finder → Videos → Snow Socks vs. Snow Chains →
Why K&K Snow Socks → Size Charts → Tests and reviews → Infographics → FAQ → Reviews → Tire sizes →
Contact. The size finder stays directly under the hero graphic.

## Elevation & Depth

Depth is soft. The site's flat bands are lifted only where something matters.

- **Cards** (`knk-card`, review cards): `0 4px 18px rgba(0,0,0,.06)`. On a grey band, `knk-card`
  columns drop the shadow (white on grey is enough); review cards keep it.
- **Size finder card:** the strongest shadow, `0 8px 28px rgba(0,0,0,.18)`, because it is the main
  tool on the page.
- **Buy box:** `0 6px 24px rgba(16,26,110,.08)` (a navy-tinted shadow).
- **Fixed CTA:** `0 6px 18px rgba(0,0,0,.28)`. The phone bar casts `0 -3px 14px rgba(0,0,0,.14)`
  upwards.
- **Header:** a 1px line `rgba(0,0,0,.1)`. **Dropdown:** `0 2px 5px rgba(0,0,0,.1)` with a 3px navy
  top line.
- **Video play button:** `0 4px 14px rgba(0,0,0,.35)` so it stays visible on any thumbnail.
- **Lightbox:** a near-black navy scrim, `rgba(10,14,40,.92)`.

Do not stack shadows, add glows or gradients, or put a shadow on text.

## Shapes

Corners are rounded but firm. Nothing is square and nothing is a pill.

- **Buttons, selects, FAQ toggles and size finder modes: 10px** (`rounded.md`). All buttons use
  10px, the contact form's Submit button included, so do not make pill buttons or square buttons.
- **Images, video thumbnails, embeds and the hero graphic: 12px** (`rounded.lg`). The play button
  is a 64×44px rounded rectangle with a 12px radius, not a circle.
- **Cards, the size finder card and review cards: 14px** (`rounded.xl`, CSS `--knk-radius`).
- **Form fields: 8px. Size scale pills: 6px.**
- **Circles:** slider arrows (42px, navy outline) and social icons (44px, navy fill).

## Components

### Header and menu
- Desktop: links in Jost 15px bold navy; the current page is red. The dropdown is white and 280px
  wide, with a 3px navy top line; its links are Jost 15px bold navy. Links that jump to a section
  (`#…`) are never marked as the current page.
- Phone: a navy hamburger opens a white panel with a 3px navy top line. Links are Jost 14px navy,
  with `#dfe3ee` separator lines (the owner found Divi's own too faint). The current item is bold
  on a 3% grey background.

### Hero
- A grey band with three centred lines: a pre-line (`.knk-pre`, Jost 22px), the H1 (`.knk-title`,
  Krona One 36px navy), and a sub-line (`.knk-sub`, Jost 22px). On Snow Socks both lines are bold
  italic (owner's text).
- Below it come the hero image (Snow Socks: the owner's comparison graphic, 760px, with a lightbox
  on desktop and tablet; on phones a portrait version at 94% width) or a two-column layout with a
  video and a buy box (Floor Mats, Bike Rack).
- The home page starts with a full-width logo banner (`knk-hero-banner`, 150–290px high), then the
  brand line: an H1 in navy 30px with a red italic tagline.

### Buttons
| Variant | Look | Use |
| --- | --- | --- |
| Primary (`knk-btn knk-btn--red`) | red, white DM Sans 16 bold, 12×28px, 10px radius | the next step: size, buy |
| Secondary (`knk-btn`) | navy, hover `#1b2a9e` | "Read the Snow Socks Buying Guide" and other navigation; the contact form's Submit button has the same look (`.knk-form .et_pb_contact_submit`) |
| Outline (`knk-btn--outline`) | 2px navy border, navy text | a quiet alternative next to a primary (defined, not used yet) |
| Buy on Amazon (`knk-buy__btn--amazon`) | `#131921` + 3px orange bottom stripe, 52px high | Amazon links only |
| Buy on Walmart (`knk-buy__btn--walmart`) | `#0071dc` + 3px yellow bottom stripe, 52px high | Walmart links only |
| Fixed CTA (`knk-fbuy`) | red, 3 lines on desktop ("Find My Size" / "& Buy on" / "Amazon or Walmart"), 2 on phones | site plugin only |

Divi's arrow icon on buttons is turned off. Store buttons sit side by side (`.knk-buy`, 10px gap,
at least 160px each) and wrap on narrow screens.

### Size finder (`<div class="knk-sf"></div>`)
The most important tool on the site; the site plugin renders it wherever that placeholder appears.
- A white card (14px radius, 24px padding, 16px on phones, the strongest shadow), at most 760px.
- Two mode buttons, Metric "205/55R16" and Inch "33x12.5R15". Unselected: tint `#f4f6fb` with a
  2px `#dfe3ee` border and navy text. Selected: solid navy with white text.
- Three selects in a row: 48px high, 2px `#dfe3ee` border, DM Sans 17px bold; the focus border is
  navy.
- **No example tire is shown before input** (owner). The "Your tire: 205/55R16" line appears only
  once all three values are chosen.
- The red button "Find My Size & Buy on Amazon or Walmart" is full width and 54px high.
- Result (for example 205/55R16): "Your K&K Snow Socks size for 205/55R16" (muted, 13px
  uppercase), the size name in Krona One 32px navy ("Medium"), an XS–4XL scale with the active
  size in red, then that size's Amazon and Walmart buttons (XS and S: Amazon only) and the link
  "See all tire sizes that fit Medium".
- On the home page the card sits on the navy band; on Snow Socks it sits on the grey band under
  the hero.

### Cards
- Product cards (`knk-card`, home page): white, 14px radius, 22px padding. Inside: a product image
  with a 12px radius (`knk-card-img`), a red DM Sans eyebrow (`knk-eyebrow`, 14px), a Krona One
  19px title (`knk-card-title`) and a navy button (`knk-btn`).
- Buy box (`knk-buybox`, Floor Mats and Bike Rack): a white card with the product photo, a red
  DM Sans offer line ("LIMITED TIME OFFER: …") and a red "BUY NOW" button.

### Sliders (`knk-vc`, from the site plugin)
- One horizontal track with scroll-snap. Desktop shows round navy-outline arrows (42px, top right),
  which fill navy on hover and fade to 30% at the ends. Phones hide the arrows and swipe instead;
  the next card peeks in at 86% width (92% for size charts).
- Per view on desktop: videos 3, infographics 2 (`knk-vc--2`), size charts 1
  (`knk-vc--1 knk-vc--charts`), reviews 3 (`knk-vc--reviews`). On tablets (≤980px) videos and
  reviews show 2.
- **Video cards:** a 16:9 local thumbnail (12px radius) with a red rounded play button, the title
  (DM Sans 15px bold, at most 2 lines) and a meta line (DM Sans 13px muted, for example "The Fast
  Lane Car · Sponsored"). YouTube loads only after a click (`youtube-nocookie.com`). Under the strip:
  "Videos marked sponsored were paid for by K&K Auto Accessories."
- **Zoom images** (`knk-zoom`): a white 16:10 frame (12px radius, card shadow, contain-fit). A click
  opens the lightbox.

### Reviews
- White review cards with ★★★★★ in `#f5a623` (20px), a Krona One 16px title, Jost 16px text cut
  to 5 lines, and the reviewer and date in 13px muted (`#5d6478`).
- Reviews longer than 5 lines get a red underlined "Read more" / "Show less" button (DM Sans 15px
  bold).

### FAQ toggles (`knk-toggle`)
White boxes with a 1px `#dddddd` border, 10px radius, 20px padding and 12px between them. The
question is Krona One 16px navy, and so is the open/close "+" icon; the answer is body text.

### Tables
Two table styles come from `build_site.py`. Both have a navy header row with white bold text,
`#d9d9d9` cell borders and a horizontal scroll container.
- **Compact** (`_table_compact()`, used by "Snow Socks vs. Snow Chains"): 8×6px cells, Jost
  14px/1.35, no minimum width, so it fits a phone. The cells start with a bold green ✓ (`#20a84a`)
  or a red ✗.
- **Wide** (`_table()`, the TFL test results and the Buying Guide): 10×12px cells, 15px text and a
  560px minimum width, so on phones it scrolls sideways instead of squeezing.

### Text blocks
- Bullet lists (`knk-bullets`): Jost 18px, 10px between items; links red and underlined.
- Warnings (`knk-warning`): red text, for example extended-fit notes.
- Links in running text: red and underlined, so they do not depend on colour alone. `knk.css`
  underlines every link without a class inside a Divi text module
  (`.et_pb_text_inner a:not([class])`); buttons and widgets carry a class and are left alone.

### Contact section
A grey band with a centred title (Krona One 40px), the logo (at most 300px), the Divi contact form
and round navy social icons (44px) that turn red on hover. Form fields are `#f5f5f5` with an 8px
radius and DM Sans ink text. Their muted `#5d6478` placeholders are the only field labels, so keep
them dark enough to read. The Submit button looks like the secondary (navy) button. All forms
deliver to info@knkcar.com. **No phone number** is shown (owner's choice).

### Footer
A navy band with a darker bottom bar. White Jost 14px: address · info@knkcar.com · About Us ·
Privacy Policy, with links bold and underlined. It is set in Divi `custom_footer_credits`.

## Do's and Don'ts

### Do
- Keep **one red action per view**. Red is the size-and-buy path; secondary actions are navy or
  outline.
- Put the size finder directly under the hero on product pages, and send "buy" intent through it,
  so visitors choose a size before they reach a store.
- Reuse the existing classes (`knk-grey`, `knk-narrow`, `knk-section-head`, `knk-eyebrow-txt`,
  `knk-card`, `knk-btn`, `knk-buy`, `knk-bullets`, `knk-toggle`, `knk-vc`) before writing new CSS.
- Keep grey and white bands alternating where a page already alternates, and start each section
  with a centred H2 (add an eyebrow only for tool or evidence sections).
- Use real K&K product photos and the owner's graphics. Give every image alt text that describes
  the product.
- Store links open in a new tab with `rel="noopener sponsored"`, using the URL forms
  `https://www.amazon.com/dp/ASIN…`, `https://www.walmart.com/ip/ID…` or Walmart's `goto.walmart.com`
  affiliate link. The site plugin tracks clicks by these hostnames (GA4 `click_amazon` /
  `click_walmart`), and the hidden campaign page swaps links by ASIN or item id.
- Label every paid video "Sponsored" or "(sponsored)", and K&K's own videos "Our video".
- Write menu labels and page titles in Title Case ("Contact Us").
- Check every change on a phone (≤767px) and a desktop before calling it done.

### Don't
- Don't add colours, fonts or font weights that are not listed here. No Divi blue `#2ea3f2`, no
  black buttons, and no bold or italic Krona One.
- Don't put small red text (under 18px bold or 24px regular) directly on a grey band; use navy or
  place it on a white card.
- Don't use pill-shaped or square buttons, or store colours on anything but store buttons.
- Don't add another fixed or sticky element; the fixed CTA owns the bottom of the screen.
- Don't restore Divi's default spacing, or add empty spacer modules.
- Don't load YouTube players on page load; use the click-to-play cards.
- Don't show an example tire in the size finder before the visitor chooses one, and don't put a
  space before R in tire sizes.
- Don't call the sponsored videos "independent" (K&K paid for them).
- Don't copy another brand's look, logo or typefaces. Borrow ideas only.

## Responsive Behavior

| Width | What changes |
| --- | --- |
| ≥981px (desktop) | Fixed header with the full menu; section padding 32px; sliders show 3 / 2 / 1 per view with arrows; fixed CTA at the bottom right; anchors offset 90px |
| ≤980px (tablet and phone) | Hamburger menu; headings step down (H1 28, hero H1 26, H2 25, H3 20, hero lines 17, contact title 30); section padding 28px (hero 24/28); video and review sliders show 2 per view |
| ≥768px | Square Snow Socks hero graphic, 760px, opens the lightbox |
| ≤767px (phone) | Portrait hero graphic at 94% width with no lightbox; the fixed CTA becomes a full-width bottom bar (two lines); body padding 66px plus the safe area; Divi's back-to-top arrow moves to 84px |
| ≤600px | Sliders show one card at 86% (charts 92%) so the next one peeks in, with no arrows; the size finder tightens (16px padding, 6px field gaps, 16px button text, 26px result) |

- Columns stack on phones: every Divi column needs phone `flexType` `24_24`, and rows need
  `flexWrap: wrap`.
- Touch targets are at least 44px: selects 48px, buttons 50–54px, social icons 44px, arrows 42px
  (desktop only).
- Wide tables scroll sideways inside their container; the page never scrolls sideways.
- The Hostinger CDN serves WebP and sends phones images at most 800px wide. Always use media library
  images with `srcset` sizes.

## Where the rules live

| Layer | Source in this repo | On the site |
| --- | --- | --- |
| Colour variables, type, buttons, cards, sections, forms | `knkcar-migration/build/knk.css` | WordPress Additional CSS (`custom_css` post 113; `--knk-navy`, `--knk-red`, `--knk-ink`, `--knk-grey`, `--knk-light`, `--knk-radius`). Divi copies it into each page's cached CSS, so after a change re-save every page (see `CLAUDE.md`) |
| Spacing, size finder, sliders, lightbox, fixed CTA, menu tweaks, "Read more" | `knkcar-migration/server/mu-plugins/knk-site-tweaks.php` | must-use plugin |
| Page structure and class names | `knkcar-migration/tools/build_site.py` | Divi 5 block markup per page |
| Header, footer text, fonts | Divi Theme Options | `custom_footer_credits`, Google Fonts |

The owner edits pages in the Visual Builder, so start from the live content, not from
`build_site.py`; see `CLAUDE.md`. When the owner changes the look, update this file in the same
change.

## Agent Prompt Guide

**Quick reference:** navy `#101a6e`, red `#d7262e`, ink `#1d1e20`, muted `#5d6478`, grey band
`#eaeaea`, light `#f4f4f4`, hairline `#dfe3ee`. Krona One headings, Jost text, DM Sans UI. Radius 10
(buttons), 12 (images), 14 (cards). Sections 32px (desktop) / 28px (phone). Rows max 1080px, narrow
900px.

**Example prompts:**
- "Add a 'How to install' section to the Snow Socks page after the videos: a white band, a narrow
  row, eyebrow 'Installation', H2, three `knk-card` steps with 12px-radius photos and Jost text. No
  new colours."
- "Make a campaign landing page from the Snow Socks blocks: hero with the comparison graphic, the
  size finder right below, three reviews in the review slider, the FAQ, then contact. Keep the
  fixed CTA."
- "Restyle the floor mats buy box to match the size finder card: same shadow, 14px radius, and the
  Amazon button style for the store link."

## Known inconsistencies

None are open. The seven found on 3 Dec 2026 were fixed the same day, with the owner's OK:

1. **Contact form "Submit" button** (every contact section): was black `#000`, Jost 20px medium,
   8px radius, a leftover from the old site. Now the secondary (navy) button: DM Sans 16px bold,
   10px radius, 12×28px.
2. **Two muted greys:** review meta lines were `#666`; now `#5d6478`, like all other secondary text.
3. **Links in running text:** links in plain paragraphs were not underlined (for example "Snow
   Socks Buying Guide" under the comparison table). Now every in-text link is underlined.
4. **FAQ toggle icon:** was Divi's light grey `#ccc` (1.6:1 on white). Now navy.
5. **Form fields:** typed text was `#999` and the placeholders were the browser's default grey
   (`#757575` in Chrome, lighter in other browsers). Now typed text is ink and placeholders are
   muted `#5d6478`.
6. **Menu label "Contact US":** now "Contact Us", like the other items. The page title and the
   browser title changed with it.
7. **Infographic typo:** "Tier" for "Tire" inside the general-information infographic. The site now
   shows a corrected copy (media 247, 1600px). The original (media 67, 2560px) still has the typo,
   so the designer should fix the source file.

## Known Gaps

- Hover and focus states were taken from the CSS, not tested by hand on every element.
- Divi's own global colours and presets in the Visual Builder were not checked against this palette.
- There is no dark mode, and no email or Amazon/Walmart storefront design is covered here.
- The About Us, Privacy Policy and 404 pages follow the same tokens but were not measured
  separately.
