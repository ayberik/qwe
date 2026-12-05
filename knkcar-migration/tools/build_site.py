import json, re, sys, os, html as H
sys.path.insert(0, os.path.dirname(__file__))
from d5 import *
from bs4 import BeautifulSoup

S = os.path.join(os.path.dirname(__file__), "..")
ST = json.load(open(f"{S}/build/structure.json"))
MEDIA_FILE = f"{S}/build/media-map.json"
MEDIA = json.load(open(MEDIA_FILE))
# Text the owner changed in the Divi Visual Builder, copied from the live pages so a rebuild keeps it.
OWNER_EDITS = json.load(open(os.path.join(os.path.dirname(MEDIA_FILE), "owner-edits.json")))

SIZES_DB = json.load(open(os.path.join(os.path.dirname(MEDIA_FILE), "..", "build", "media-sizes.json")))

def _sized(m, size):
    """Swap the image URL for a smaller WordPress-generated size (srcset still lists every size)."""
    if not size:
        return m
    cand = SIZES_DB.get(str(m["id"]), {}).get("sizes", {}).get(size)
    return {"id": m["id"], "src": cand["url"]} if cand and cand.get("url") else m

def M(part, size="medium_large"):
    hits = [v for u, v in MEDIA.items() if u.split("/")[-1].startswith(part)]
    if len(hits) != 1:
        raise KeyError(f"{part}: {len(hits)} matches")
    return _sized(hits[0], size)

def MU(url, size="medium_large"):
    return _sized(MEDIA[url], size)

# Copy fixes for K&K's own text (customer reviews are left exactly as written).
COPY_FIXES = [
    ("Thank You for Chosing K&amp;K Auto Accesories!", "Thank you for choosing K&amp;K Auto Accessories!"),
    ("Our Support Team Will get back to you in under 2 hours!", "Our support team will get back to you in under 2 hours!"),
    ("<h3>Get in touch</h3>", "<h1>Get in touch</h1>"),
    ("Vinly-Coated", "Vinyl-Coated"),
    ("We are commited our customers to travel with confidence, we prioritize",
     "We are committed to helping our customers travel with confidence, and we prioritize"),
    ("that tend rust over time", "that tend to rust over time"),
    ("25mp/h", "25 mph"),
    # GVWR (owner, 2026-12-05): XLarge is Class 2, as in the owner's "Why K&K" bullets (the old FAQ answer said Class 1).
    ("Our sizes between Medium and XLarge are <strong>GVWR-rated Class 1</strong>, for loads up to 6000 lbs, and XXLarge is <strong>GVWR-rated Class 2</strong>",
     "Our Medium and Large sizes are <strong>GVWR-rated Class 1</strong>, for loads up to 6000 lbs, and XLarge and XXLarge are <strong>GVWR-rated Class 2</strong>"),
]

def fix_copy(h):
    for a, b in COPY_FIXES:
        h = h.replace(a, b)
    h = re.sub(r"design K&amp;K\s*\.", "design from K&amp;K.", h)
    h = re.sub(r"(?<=\S) +,(?=\s)", ",", h)  # stray space before a comma
    return h

for _page in ST.values():
    for _sec in _page:
        for _e in _sec["els"]:
            if "html" in _e:
                _e["html"] = fix_copy(_e["html"])

def sec(page, sid):
    return next(s for s in ST[page] if s["id"] == sid)

def el(page, sid, i):
    return sec(page, sid)["els"][i]

def strip_h(h):
    """Turn h1/h3/h6 wrappers used as body text into paragraphs."""
    return re.sub(r"<(/?)h[1-6]>", r"<\1p>", h)

AMAZON_SS = "https://www.amazon.com/dp/B0BH7KFYBG?maas=maas_adg_59FE15701F19E3B449ABA3AB97731085_afap_abs&ref_=aa_maas&tag=maas"
WALMART_SS = "https://www.walmart.com/ip/2207145545"
AMAZON_STORE = "https://www.amazon.com/stores/page/19B3B61C-95D1-49C5-8EFA-3DAD9DC6160E?ingress=2&visitId=3c04451c-23e8-47cd-8392-fe3690d5826e&ref_=ast_bln"
SOCIAL = [("twitter", "https://twitter.com/knk_accessories"),
          ("facebook", "https://www.facebook.com/profile.php?id=100090759360831"),
          ("instagram", "https://www.instagram.com/knk_accessory")]
LOGO = M("1-logo-min")
LOGO_FULL = M("1-logo-min", None)

FORM_TO = "info@knkcar.com"

FIELDS = [
    {"id": "Name", "title": "Name", "type": "input", "full": False},
    {"id": "Last_Name", "title": "Last name", "type": "input", "full": False},
    {"id": "Email", "title": "Your email", "type": "email", "required": True},
    {"id": "Message", "title": "Message", "type": "text", "required": True},
]

def contact_section(form_id, title="Contact Us"):
    left = [heading(title, "h2", cls="knk-contact-title"),
            text("<p>If you're interested in hearing more about the way we work, have a business proposal, or are interested in making a purchase, we'd love to hear from you.</p>"
                 "<p><strong>Address:</strong><br>506 Shaw Rd Unit 303<br>Sterling, VA 20166</p>"
                 '<p><strong>Email:</strong> <a href="mailto:info@knkcar.com">info@knkcar.com</a></p>', cls="knk-contact-text"),
            image(LOGO, "K&K Auto Accessories logo", link=AMAZON_STORE, cls="knk-contact-logo"),
            social(SOCIAL, cls="knk-social")]
    right = [contact_form(form_id, FIELDS, cls="knk-form", receiver=FORM_TO)]
    return section([row([col(left, "10_24", cls="knk-contact-left"), col(right, "14_24")])], cls="knk-grey knk-contact", anchor="contact", label="Contact")

def hero_title(pre, title, sub, pre_em=True):
    pre_h = f"<strong><em>{pre}</em></strong>" if pre_em else pre
    return text(f'<p class="knk-pre">{pre_h}</p><h1 class="knk-title">{title}</h1><p class="knk-sub"><strong><em>{sub}</em></strong></p>' if pre_em else
                f'<p class="knk-pre">{pre_h}</p><h1 class="knk-title">{title}</h1><p class="knk-sub">{sub}</p>', cls="knk-hero-title")

def embed_buttons(amazon, walmart):
    return code(f'<div class="knk-buy">'
                f'<a class="knk-buy__btn knk-buy__btn--amazon" href="{H.escape(amazon)}" target="_blank" rel="noopener sponsored">Buy on Amazon</a>'
                f'<a class="knk-buy__btn knk-buy__btn--walmart" href="{H.escape(walmart)}" target="_blank" rel="noopener sponsored">Buy on Walmart</a></div>')

def canva(design):
    return code(f'<div class="knk-embed"><iframe loading="lazy" src="https://www.canva.com/design/{design}/watch?embed" allowfullscreen allow="fullscreen" title="K&amp;K video"></iframe></div>')

# Native size finder, rendered by the mu-plugin (knk_sf_data); it replaced the knksnowsocks.com iframe on 2026-11-30.
SIZE_FINDER = ('<div class="knk-sf"><noscript><p>Please turn on JavaScript to use the size finder, or see our '
               '<a href="/find-your-size/">size charts</a>.</p></noscript></div>')
SIZE_INTRO = "<p>Check your tire sidewall (e.g. 215/55R17) and select it below, or consult our complete size charts for instant compatibility.</p>"
AMAZON_SS_AFF = "https://www.amazon.com/dp/B0BH7KFYBG?maas=maas_adg_E308CDE15B95A00B53C1C62EBD35EA41_afap_abs&ref_=aa_maas&tag=maas"
WALMART_SS_AFF = "https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_327768740_g92ue_dd3cn71_4E073520639443659208E76FFBA695A0&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F2207145545%3FselectedSellerId%3D101114559%26selectedOfferId%3D4E073520639443659208E76FFBA695A0"
# Size charts: the owner's Amazon size charts since 2026-12-05 (media 251-256; the old knk-*-web-red charts are unused).
CHARTS = ["KandK_M_Amazon_Size_Chart", "KandK_L_Amazon_Size_Chart", "KandK_XL_Amazon_Size_Chart",
          "KandK_XXL_Amazon_Size_Chart", "KandK_3XL_Amazon_Size_Chart", "KandK_4XL_Amazon_Size_Chart"]
SIZES = list(zip(CHARTS, ["Medium", "Large", "XLarge", "XXLarge", "3XLarge", "4XLarge"]))

# The old site's text list put these under Medium; the size finder and the Medium chart image say Large (owner, 2026-11-30).
MEDIUM_TO_LARGE = ["165/80R15", "175/75R15", "235/45R17", "265/40R17", "235/40R18"]

def _tire_key(t):
    w, rest = t.split("/")
    a, r = rest.split("R")
    return (float(r), float(w), float(a))

def tire_size_toggles():
    tire = BeautifulSoup(sec("snow-socks", "z_HqpW")["els"][1]["html"], "lxml")
    lists = []
    for p in tire.find_all("p"):
        st = p.find("strong")
        if not st: continue
        name = st.get_text(strip=True).rstrip(":").strip()
        st.extract()
        lists.append([name, p.get_text(" ", strip=True).lstrip(":").strip()])
    for item in lists:
        sizes = [x.strip() for x in item[1].split(",")]
        if "for Medium Size" in item[0]:
            kept = [x for x in sizes if x not in MEDIUM_TO_LARGE]
            assert len(kept) == len(sizes) - len(MEDIUM_TO_LARGE), "Medium list changed"
            item[1] = ", ".join(kept)
        elif "for Large Size" in item[0]:
            item[1] = ", ".join(sorted(sizes + MEDIUM_TO_LARGE, key=_tire_key))
    return [toggle(name, f"<p>{H.escape(lst)}</p>", cls="knk-toggle") for name, lst in lists]

# ---------------------------------------------------------------- HOME
def build_home():
    intro = el("home", "zQcQKD", 0)["html"].replace("<p>K&amp;K Auto Accessories<br/>", "<h1>K&amp;K Auto Accessories</h1><p>")
    cards = [
        ("main-image-3", "/floor-mats", "PREMIUM FLOOR MATS", "Stylish, colorful automotive floor mats to let your vehicle stand out in the crowd", "Shop Floor Mats"),
        ("ekran-gapra1-4nta1-4sa1-4-2024-11-13-163512", "/snow-socks", "SNOW SOCKS - SMART ALTERNATIVE TO SNOW CHAINS", "Maximize Traction with Snow Socks for Winter Driving", "Shop Snow Socks"),
        ("main-ALpngBlXkGIbLoQl", "/bike-rack", "TRUNK-MOUNT BIKE RACKS", "Trunk-mount bike racks. Secure, durable, no rust, no mess!", "Shop Bike Racks"),
    ]
    card_cols = [[image(M(img), label.title(), link=link, cls="knk-card-img"),
                  heading(label, "h6", cls="knk-eyebrow"),
                  heading(title, "h3", cls="knk-card-title"),
                  button(btn, link, cls="knk-btn")] for img, link, label, title, btn in cards]
    return page(
        section([row([col([image(M("baala--ksa--z-2", None), "K&K Auto Accessories - Celebrating 40 years", cls="knk-hero-banner")])], cls="knk-full")], cls="knk-grey knk-banner", label="Hero"),
        section([row([col([text(intro, cls="knk-intro")])], cls="knk-narrow")] + cols(card_cols, 3, colcls="knk-card"), cls="knk-grey", label="Products"),
        section([row([col([text('<p class="knk-eyebrow-txt">Fitment Tool</p><h2>Find Your Snow Socks Size</h2>' + SIZE_INTRO, cls="knk-center knk-section-head")])], cls="knk-narrow"),
                 row([col([code(SIZE_FINDER)])]),
                 row([col([button("View All Size Charts", "/find-your-size/", cls="knk-btn knk-btn--red")])]),
                 row([col([text('<p style="text-align:center;margin-top:6px">New to snow socks? <a href="/snow-socks-buying-guide/" '
                                'style="color:#fff;text-decoration:underline;font-weight:700">Read the Snow Socks Buying Guide</a></p>')])])],
                cls="knk-navy", anchor="find-your-size", label="Find your size"),
        section([row([col([image(M("autocare-logo"), "Auto Care Association"), heading("Proud member of the<br>Auto Care Association", "h3", cls="knk-caption")], "10_24"),
                      col([image(M("aapex-expo"), "AAPEX Expo")], "14_24")], cls="knk-partners")], label="Partners"),
        contact_section("knk_home_form"),
    )

# ---------------------------------------------------------------- FLOOR MATS
def build_floor_mats():
    hero_txt = el("floor-mats", "zffEFW", 0)["html"]
    gallery = ["81luyw6xz5l", "910kmwihahl", "91q9ipwqajl", "a1tasepalnl"]
    feats = [("2e214826", "Water, snow, mud and debris are contained and will not leak through into the vehicle’s interior.", "Spilled drink contained on a K&K floor mat"),
             ("a23fc63e", "Simply cut through the lines until you find the perfect fitment!", "Trimming a K&K floor mat with scissors along the trim lines"),
             ("d7577a68", "Specially designed anti-slip back surface and clips catches the ground carpet of your car and gives you non-slip experience", "Anti-slip back surface and clips of a K&K floor mat")]
    amazon = "https://www.amazon.com/dp/B08TLMFHQZ?ref=myi_title_dp&th=1"
    return page(
        section([row([col([hero_title("Any Model, One Solution:", "K&amp;K Automotive Universal Fit Floor Mats", "Flooring the World, One Car at a Time.", pre_em=False)])]),
                 row([col([canva("DAFwY8wde04")], "14_24"),
                      col([image(M("91nx5uovuxs"), "K&K Universal Fit Floor Mats", link=amazon),
                           text("<p>LIMITED TIME OFFER: $20 OFF</p>", cls="knk-offer"),
                           button("BUY NOW", amazon, cls="knk-btn knk-btn--red")], "10_24", cls="knk-buybox")])],
                cls="knk-grey knk-hero", label="Hero"),
        section(cols([[image(M(g), "K&K Sapphire floor mats", lightbox=True)] for g in gallery], 2, cls="knk-narrow"), label="Gallery"),
        section(cols([[image(M(img), alt, cls="knk-card-img"), text(f"<p>{t}</p>", cls="knk-feature")] for img, t, alt in feats], 3, colcls="knk-card")
                + [row([col([image(M("ekran-gapra1-4nta1-4sa1-4-2023-10-05", "large"), "K&K floor mat models comparison", lightbox=True)])], cls="knk-narrow")], label="Features"),
        contact_section("knk_floormats_form"),
    )

# ---------------------------------------------------------------- BIKE RACK
def build_bike_rack():
    P = "bike-rack"
    hero_txt = el(P, "zqNTd2", 0)["html"]
    amazon = "https://www.amazon.com/dp/B0FBWZRZVB?maas=maas_adg_D33D2CD7467747B60AE64FC03C89DD9B_afap_abs&ref_=aa_maas&tag=maas"
    s = sec(P, "snowsock")["els"]
    feature_sections = []
    for i, sid in enumerate(["z5lCXk", "zcLpnG", "zxWUui", "zqmTQi", "zaryg6", "zDP217"]):
        els = sec(P, sid)["els"]
        img = next(e for e in els if e["t"] == "img")
        txts = [e["html"] for e in els if e["t"] == "text"]
        title = BeautifulSoup(txts[0], "lxml").get_text(" ", strip=True)
        body = "".join(strip_h(t) for t in txts[1:])
        body = body.replace("<p><strong>(Extended", '<p class="knk-warning"><strong>(Extended')
        media = MU(img["src"])
        img_col = col([image(media, title, lightbox=True, cls="knk-round")], "12_24")
        txt_col = col([heading(title, "h2", cls="knk-feature-title"), text(body, cls="knk-feature")], "12_24", cls="knk-vcenter")
        feature_sections.append(section([row([img_col, txt_col] if i % 2 == 0 else [txt_col, img_col], cls="knk-feature-row")],
                                        cls="knk-grey" if i % 2 else None, label=title[:40]))
    return page(
        section([row([col([hero_title("Premium Trunk-Mount Bicycle Carrier", "K&amp;K Automotive Cross-Country Trunk Bike Rack", "Carry your bikes with confidence!")])]),
                 row([col([canva("DAFwcEicA74")], "14_24"),
                      col([image(M("51a3plen6vl"), "K&K Cross-Country Trunk Bike Rack", link=amazon),
                           text("<p>LIMITED TIME OFFER</p>", cls="knk-offer"),
                           button("BUY NOW!", amazon, cls="knk-btn knk-btn--red")], "10_24", cls="knk-buybox")])],
                cls="knk-grey knk-hero", label="Hero"),
        section([row([col([heading("Quick &amp; Easy Installation Instructions", "h2", cls="knk-center")])]),
                 row([col([canva("DAFwb9s7QPk")])], cls="knk-narrow")], label="Installation"),
        section([row([col([image(M("3-Yan6kz7XylIyXMkb"), "K&K bike rack on a sedan", lightbox=True, cls="knk-round")], "12_24"),
                      col([image(M("5-m5Kl3rPBRJTQ8n3W"), "K&K bike rack on a car trunk", lightbox=True, cls="knk-round")], "12_24")]),
                 row([col([heading(BeautifulSoup(s[2]["html"], "lxml").get_text(" ", strip=True), "h3", cls="knk-center"),
                           text(strip_h(s[3]["html"]), cls="knk-center knk-lead")])], cls="knk-narrow"),
                 row([col([text(s[4]["html"], cls="knk-feature")], "8_24", cls="knk-card"),
                      col([text(s[5]["html"], cls="knk-feature")], "8_24", cls="knk-card"),
                      col([text(s[6]["html"], cls="knk-feature")], "8_24", cls="knk-card")])], label="Compatibility"),
        *feature_sections,
        contact_section("knk_bikerack_form"),
    )

# ---------------------------------------------------------------- SNOW SOCKS
def parse_reviews():
    raw = sec("snow-socks", "znVeT6")
    soup = BeautifulSoup(open(f"{S}/source-site/html/snow-socks.html").read(), "lxml")
    box = soup.find("section", id="znVeT6").select_one(".text-box")
    lines = [" ".join(p.get_text(" ", strip=True).split()) for p in box.find_all("p")]
    lines = [l for l in lines if l]
    head = lines[:2]
    reviews, cur = [], None
    for l in lines[2:]:
        if l.startswith("👤"):
            if cur: reviews.append(cur)
            m = re.match(r"👤\s*(.*?)\s*⭐+\s*(.*)$", l)
            rest0 = re.sub(r"^on (Amazon|Walmart)\.com$", "", m.group(2)).strip()
            cur = {"name": m.group(1).replace(" on Amazon.com", ""), "rest": [rest0] if rest0 else []}
        elif cur is not None:
            cur["rest"].append(l)
    reviews.append(cur)
    out = []
    for r in reviews:
        rest = " ".join(r["rest"]) if len(r["rest"]) == 1 else None
        if rest:  # everything on one line
            m = re.match(r"(.*?)\s*((?:Size: .*?)?(?:Verified Purchase )?Reviewed in .*? on (?:Amazon|Walmart)\.com)\s*(.*)$", rest)
            title, meta, body = m.group(1), m.group(2), m.group(3)
        else:
            title, meta, body = r["rest"][0], r["rest"][1], " ".join(r["rest"][2:])
        out.append({"name": r["name"], "title": title, "meta": meta.replace("ProVerified", "Pro · Verified"), "body": body})
    return head, out

def review_card(r):
    return [text(f'<p class="knk-stars">★★★★★</p><h4>{H.escape(r["title"])}</h4><p class="knk-review-body">{H.escape(r["body"])}</p>'
                 f'<p class="knk-review-meta"><strong>{H.escape(r["name"])}</strong><br>{H.escape(r["meta"])}</p>', cls="knk-review")]

def parse_pairs(h):
    """<p><strong>Q</strong></p><p>A</p>... -> [(q, a_html)]"""
    soup = BeautifulSoup(h, "lxml")
    out = []
    for p in soup.find_all("p"):
        t = p.get_text(" ", strip=True)
        if not t: continue
        st = p.find("strong")
        if st and st.get_text(strip=True) == t.strip():
            out.append([t, ""])
        elif out:
            out[-1][1] += f"<p>{p.decode_contents().strip()}</p>"
    return out

def build_snow_socks():
    P = "snow-socks"
    hero_txt = el(P, "zemdtw", 0)["html"]
    best = sec(P, "snowsock")["els"]
    sizes = CHARTS
    size_names = ["Medium", "Large", "XLarge", "XXLarge", "3XLarge", "4XLarge"]
    gallery = [("revizyon-1b", "K&K Snow Socks vs other snow socks: 2X thicker, 4X stronger, reusable"),
               ("warnings", "K&K Snow Socks usage warnings"),
               ("user-reviews", "K&K Snow Socks five-star customer reviews"),
               ("snow-socks-vs-chains-vs-other-socks", "Snow socks vs snow chains vs other snow socks comparison"),
               ("rwd-information", "Installing snow socks on a rear-wheel drive vehicle"),
               ("intallation", "K&K Snow Socks installation instructions"),
               ("information-mnl6", "K&K Snow Socks key features"),
               ("knk-general-information-v2", "K&K Snow Socks: ready for snow in 5 minutes"),  # v2 (media 247, 2026-12-03): "Tier" typo fixed
               ("fwd-information", "Installing snow socks on a front-wheel drive vehicle"),
               ("box-content", "K&K Snow Socks box contents"),
               ("4wd-information", "Installing snow socks on a 4WD or AWD vehicle"),
               ("snow-socks-vs-snow-tires", "Snow socks vs snow tires comparison"),
               ("snow-socks-vs-other-socks-dWx", "K&K Snow Socks vs other snow socks comparison"),
               ("snow-socks-vs-chains-YbNZ", "Snow socks vs snow chains comparison")]
    head, reviews = parse_reviews()
    tire_toggles = tire_size_toggles()
    faq = parse_pairs(sec(P, "zxZwjT")["els"][1]["html"])
    OWN = OWNER_EDITS.get("snow-socks", {})
    return page(
        section([row([col([text(OWN["hero_title"], cls="knk-hero-title") if "hero_title" in OWN else
                           hero_title("Better Traction than Snow Tires or Snow Chains:", "K&amp;K Auto Accessories - Automotive Snow Socks for Tires", "Best snow socks on the market! Sold more than 100K units in the USA")])]),
                 row([col([code(hero_picture_html())])])],
                cls="knk-grey knk-hero", label="Hero"),
        section([row([col([code(SIZE_FINDER)])])], cls="knk-grey knk-tight-top", anchor="size-finder", label="Size finder"),
        section([row([col([heading("Turn Your Car into a Snow Beast", "h2", cls="knk-center"),
                           text(el(P, "zcerBQ", 1)["html"], cls="knk-center knk-lead")])]),
                 row([col([code(video_strip_html())])])], anchor="videos", label="Videos"),
        section([row([col([heading("Snow Socks vs. Snow Chains", "h2", cls="knk-center"),
                           text("<p>Snow chains are metal links fitted around the tire; snow socks are textile covers that slip over it. "
                                "Here is how K&amp;K Snow Socks compare.</p>", cls="knk-center knk-lead"),
                           text(vs_chains_html())])], cls="knk-narrow")],
                anchor="vs-chains", label="Snow socks vs chains"),
        section([row([col([heading("Why K&amp;K Snow Socks", "h2", cls="knk-center")])]),
                 row([col([image(M("ekran-gapra1-4nta1-4sa1-4-2024-11-13-164625"), "K&K Snow Socks", link=AMAZON_SS)], "9_24"),
                      col([text(OWN.get("why_1", best[0]["html"]), cls="knk-bullets")], "15_24", cls="knk-vcenter")]),
                 row([col([text(OWN.get("why_2", best[2]["html"]), cls="knk-bullets")])])], anchor="why-kk", label="Best seller"),
        section([row([col([heading("Size Charts", "h2", cls="knk-center")])]),
                 row([col([code(charts_slider_html(sizes, size_names))])])], anchor="size-charts", label="Size charts"),
        section([row([col([text('<p class="knk-eyebrow-txt">Tests and reviews</p><h2>K&amp;K Snow Socks tested on YouTube</h2>',
                                cls="knk-center knk-section-head")])], cls="knk-narrow"),
                 row([col([code(single_video_html("aUuV6Yljcx4", VIDEO_STRIP[0][2]))], "12_24", cls="knk-vcenter"),
                      col([text("<h3>TFL: Snow Socks EXPOSED</h3>" + TFL_TEXT, cls="knk-feature")], "12_24", cls="knk-vcenter")]),
                 row([col([text(tfl_results_html(), cls="knk-feature"),
                           text("<h3>TFL: Snow Tires vs. Chains vs. Snow Socks</h3>" + TFL2_TEXT, cls="knk-feature"),
                           text(owner_videos_html() + videos_more_html(), cls="knk-bullets"),
                           button("Read the Snow Socks Buying Guide", "/snow-socks-buying-guide/", cls="knk-btn")])], cls="knk-narrow")],
                label="Tests and reviews"),
        section([row([col([code(gallery_slider_html(gallery))])])], cls="knk-grey", label="Infographics"),
        section([row([col([heading("Frequently Asked Questions", "h2", cls="knk-center")] + [toggle(q, a, cls="knk-toggle") for q, a in faq])], cls="knk-narrow")],
                anchor="faq", label="FAQ"),
        section([row([col([text(f'<h2>{H.escape(head[0])}</h2><p>{H.escape(head[1])}</p>', cls="knk-center knk-section-head")])])]
                + [row([col([code(review_slider_html(reviews))])])], cls="knk-grey", anchor="reviews", label="Reviews"),
        section([row([col([heading("Tire Size Compatibility List", "h2", cls="knk-center")] + tire_toggles)], cls="knk-narrow")], anchor="tire-sizes", label="Tire sizes"),
        contact_section("knk_snowsocks_form"),
    )

# ---------------------------------------------------------------- FIND YOUR SIZE
def build_find_your_size():
    return page(
        section([row([col([text('<p class="knk-eyebrow-txt">Fitment Tool</p><h1>Find Your Size</h1>' + SIZE_INTRO, cls="knk-center knk-section-head")])], cls="knk-narrow"),
                 row([col([code(SIZE_FINDER)])]),
                 row([col([embed_buttons(AMAZON_SS_AFF, WALMART_SS_AFF)])], cls="knk-narrow")],
                cls="knk-grey knk-hero", anchor="size-finder", label="Size finder"),
        section([row([col([heading("Snow Socks Size Charts", "h2", cls="knk-center")])])]
                + cols([[heading(nm, "h4", cls="knk-center"), image(M(sz, None), f"K&K Snow Socks size chart - {nm}", lightbox=True)] for sz, nm in SIZES], 3, colcls="knk-card"),
                anchor="size-charts", label="Size charts"),
        section([row([col([heading("Tire Size Compatibility List", "h2", cls="knk-center")] + tire_size_toggles())], cls="knk-narrow")],
                cls="knk-grey", anchor="tire-sizes", label="Tire sizes"),
        contact_section("knk_findsize_form"),
    )

# ---------------------------------------------------------------- PRIVACY POLICY
PRIVACY_HTML = """<p><em>Last updated: November 30, 2026</em></p>
<p>This Privacy Policy explains how K&amp;K Auto Accessories (“K&amp;K”, “we”, “us”) collects, uses and protects information when you visit knkcar.com (the “Website”).</p>
<h2>1. Who we are</h2>
<p>K&amp;K Auto Accessories<br>506 Shaw Rd Unit 303<br>Sterling, VA 20166, USA<br>Email: <a href="mailto:info@knkcar.com">info@knkcar.com</a></p>
<h2>2. Information we collect</h2>
<h3>Information you give us</h3>
<p>When you use a contact form on the Website, we collect your name, last name (optional), email address and the content of your message.</p>
<h3>Information collected automatically</h3>
<ul><li><strong>Analytics:</strong> We use Google Analytics to understand how visitors use the Website. Google Analytics uses cookies to collect information such as the pages you visit, how long you stay, the website that referred you, your browser and device type, and your approximate location (city or country).</li>
<li><strong>Server logs:</strong> Our hosting provider automatically records technical information such as your IP address, browser type and the date and time of your visit, for security and troubleshooting.</li></ul>
<h3>Embedded content from other websites</h3>
<p>Some pages include embedded content, such as YouTube videos, Canva presentations and our tire size finder. Embedded content behaves in the same way as if you had visited the other website, and those websites may collect data about you, use cookies and track your interaction with the embedded content.</p>
<h2>3. How we use your information</h2>
<ul><li>To answer your questions and requests, including product support, orders, and business or wholesale inquiries.</li>
<li>To understand how the Website is used and to improve it.</li>
<li>To keep the Website secure and working properly.</li></ul>
<p>We do not sell your personal information.</p>
<h2>4. Who we share information with</h2>
<p>We share information only with service providers that help us run the Website and our business:</p>
<ul><li><strong>Hostinger</strong> – website hosting</li>
<li><strong>Titan</strong> – the email service we use to receive and answer contact form messages</li>
<li><strong>Google</strong> – Google Analytics</li></ul>
<p>We may also disclose information if required by law.</p>
<h2>5. Purchases and links to other websites</h2>
<p>Our products are sold through retailers such as Amazon and Walmart. When you click a “Buy” link, you leave our Website, and the retailer’s own privacy policy applies to your visit and purchase. Some of these links include tracking or affiliate parameters that let the retailer know you came from our Website.</p>
<h2>6. Cookies and your choices</h2>
<p>You can block or delete cookies in your browser settings. You can also opt out of Google Analytics by installing the <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics Opt-out Browser Add-on</a>.</p>
<h2>7. How long we keep information</h2>
<p>We keep contact form messages for as long as needed to answer your request and for our normal business records. Google Analytics data is kept for the retention period set in our Google Analytics account.</p>
<h2>8. Your rights</h2>
<p>Depending on where you live (for example, Virginia, California or another U.S. state with a consumer privacy law), you may have the right to request access to, correction of, or deletion of your personal information, and to opt out of certain uses of it. To make a request, email us at <a href="mailto:info@knkcar.com">info@knkcar.com</a>. We will not discriminate against you for exercising your rights.</p>
<h2>9. Children’s privacy</h2>
<p>The Website is not directed to children under 13, and we do not knowingly collect personal information from children.</p>
<h2>10. Security</h2>
<p>We take reasonable measures to protect your information, but no method of transmission over the internet or of electronic storage is completely secure.</p>
<h2>11. Changes to this policy</h2>
<p>We may update this Privacy Policy from time to time. The “Last updated” date at the top shows when it was last changed.</p>
<h2>12. Contact us</h2>
<p>If you have questions about this Privacy Policy, contact us at <a href="mailto:info@knkcar.com">info@knkcar.com</a> or write to K&amp;K Auto Accessories, 506 Shaw Rd Unit 303, Sterling, VA 20166, USA.</p>"""

def build_privacy():
    return page(
        section([row([col([heading("Privacy Policy", "h1", cls="knk-center")])], cls="knk-narrow")], cls="knk-grey knk-hero", label="Title"),
        section([row([col([text(PRIVACY_HTML, cls="knk-legal")])], cls="knk-narrow")], label="Policy"),
    )

# ---------------------------------------------------------------- ABOUT US
def build_about():
    products = [
        ("ekran-gapra1-4nta1-4sa1-4-2024-11-13-163512", "/snow-socks/", "Snow Socks",
         "Textile snow socks for tires: a smart, EN 16662-1 certified alternative to snow chains. Designed in Canada and manufactured in Europe, with more than 100K units sold in the USA."),
        ("main-image-3", "/floor-mats/", "Floor Mats",
         "Universal-fit, trim-to-fit floor mats that keep water, snow, mud and debris off your vehicle’s interior."),
        ("main-ALpngBlXkGIbLoQl", "/bike-rack/", "Bike Racks",
         "Cross-country trunk-mount bike racks that carry two bikes securely. No rust, no mess."),
    ]
    cards = [[image(M(img), title, link=link, cls="knk-card-img"), text(f"<h3>{title}</h3><p>{body}</p>", cls="knk-feature"),
              button(f"Explore {title}", link, cls="knk-btn")] for img, link, title, body in products]
    commitment = ("<h2>Our commitment</h2><ul>"
                  "<li><strong>100% customer satisfaction:</strong> always free returns.</li>"
                  "<li><strong>Genuine reviews only:</strong> never paid or fake reviews.</li>"
                  "<li><strong>Fast support:</strong> our support team gets back to you in under 2 hours.</li>"
                  "<li><strong>Trusted by drivers:</strong> K&amp;K Snow Socks have been a best-seller on Amazon and Walmart for 4 years straight.</li>"
                  "</ul>")
    return page(
        section([row([col([text('<p class="knk-eyebrow-txt">About Us</p><h1>About K&amp;K Auto Accessories</h1>'
                                '<p>Celebrating 40 years of excellence in design and manufacturing.</p>', cls="knk-center knk-section-head")])], cls="knk-narrow")],
                cls="knk-grey knk-hero", label="Title"),
        section([row([col([text("<h2>Global brand, local service</h2>"
                                "<p>K&amp;K Auto Accessories celebrates 40 years of excellence in design and manufacturing. "
                                "Our high quality products are sold globally in more than 20 countries.</p>"
                                "<p>In the United States you can reach us at 506 Shaw Rd Unit 303, Sterling, VA 20166, "
                                'or by email at <a href="mailto:info@knkcar.com">info@knkcar.com</a>.</p>', cls="knk-feature")], "14_24", cls="knk-vcenter"),
                      col([image(LOGO, "K&K Auto Accessories logo")], "10_24")])], label="Who we are"),
        section([row([col([heading("What we make", "h2", cls="knk-center")])])] + cols(cards, 3, colcls="knk-card"),
                cls="knk-grey", label="Products"),
        section([row([col([text(commitment, cls="knk-bullets")], "14_24", cls="knk-vcenter"),
                      col([image(M("autocare-logo"), "Auto Care Association"),
                           heading("Proud member of the<br>Auto Care Association", "h3", cls="knk-caption")], "10_24")])],
                label="Commitment"),
        contact_section("knk_about_form"),
    )

# ---------------------------------------------------------------- SNOW SOCKS BUYING GUIDE
TFL_URL = "https://tflcar.com/2024/03/snow-socks-braking-acceleration-durability-test/"
NOTE_STYLE = 'style="font-size:14px;margin-top:10px"'
# Hero image chosen by the owner (2026-11-30); a JPEG copy (media 199) of their PNG (media 198), which is 7x heavier.
HERO_VS = {"id": 229, "src": "https://knkcar.com/wp-content/uploads/2026/11/snow-socks-vs-traditional-chains-comparison-1024x1024.jpg"}
# Video strip under the Snow Socks hero, in the owner's order (2026-11-30). Titles and channels from YouTube oEmbed;
# thumbnails were sideloaded into the media library (media 201-210) so nothing loads from YouTube until a click.
# lBtg06119XQ has embedding turned off by its owner (oEmbed 401), so its card opens YouTube; its title is the thumbnail text.
VIDEO_STRIP = [
    ("aUuV6Yljcx4", "The Fast Lane Car", "Snow Socks EXPOSED! Do These Things Really Work? These Are the Surprising Results!", "sponsored"),
    ("sPkM1CL4oGY", "The Fast Lane Car", "Snow Tires vs. Chains vs. Snow Socks: One of THESE Provides The Best Snow Traction!", "sponsored"),
    ("b_ldArlzgNE", "CyberTruckOne", "Tesla Model Y Winter Tires? Do you have AWD? Don't spend the money! Snow Socks!", "sponsored"),
    ("95Z9RQkiif0", "The Fast Lane Car", "Crazy Result: Here's How I Turned My Toyota 4Runner Into a Snow BEAST For Cheap!", "sponsored"),
    ("lBtg06119XQ", "", "Learn What Not To Do and How To Install", "sponsored-external"),
    ("L81e73_m2Co", "Alexandria Amazon Finds", "K&K Automotive Snow Socks Review", "sponsored"),
    ("R2RPDAlphzc", "K&K Auto Accessories", "K&K Snow Socks", "own"),
    ("9kwPGfUJPTE", "K&K Auto Accessories", "K&K Automotive Snow Socks: Smart Alternative to Snow Chains", "own"),
    ("z9aenyjdKbY", "Future Marketing", "K&K Auto Accessories Snow Socks for Tires", "sponsored"),
    ("K23-10RxGA8", "Kurt of Trades", "Snow Tires VS Snow Socks", "sponsored"),
]
def _yt_thumb(v):
    return f"https://knkcar.com/wp-content/uploads/2026/11/yt-{v}-768x432.jpg"

def _yt_media(v, title, external=False):
    attr = "" if external else f' data-yt="{v}"'
    return (f'<div class="knk-vc__media"{attr}><a class="knk-vc__play" href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener" '
            f'aria-label="Play video: {H.escape(title)}"><img src="{_yt_thumb(v)}" alt="" loading="lazy" width="768" height="432">'
            '<span class="knk-vc__btn" aria-hidden="true"></span></a></div>')

def video_strip_html():
    cards = ""
    for v, channel, title, kind in VIDEO_STRIP:
        ext = kind.endswith("external")
        meta = " &middot; ".join(x for x in (H.escape(channel), "Our video" if kind == "own" else "Sponsored", "Opens on YouTube" if ext else "") if x)
        cards += (f'<div class="knk-vc__item">{_yt_media(v, title, ext)}'
                  f'<p class="knk-vc__title">{H.escape(title)}</p><p class="knk-vc__meta">{meta}</p></div>')
    return ('<div class="knk-vc" role="region" aria-label="K&amp;K Snow Socks videos"><div class="knk-vc__bar">'
            '<button type="button" class="knk-vc__nav" data-dir="-1" aria-label="Previous videos">&#8249;</button>'
            '<button type="button" class="knk-vc__nav" data-dir="1" aria-label="Next videos">&#8250;</button></div>'
            f'<div class="knk-vc__track">{cards}</div></div>'
            '<p class="knk-vc__note">Videos marked sponsored were paid for by K&amp;K Auto Accessories.</p>')

def _strip(label, items_html, mod=""):
    """Horizontal slider shell shared by the image and review sliders (CSS/JS in the mu-plugin, class knk-vc)."""
    return (f'<div class="knk-vc {mod}" role="region" aria-label="{label}"><div class="knk-vc__bar">'
            '<button type="button" class="knk-vc__nav" data-dir="-1" aria-label="Previous">&#8249;</button>'
            '<button type="button" class="knk-vc__nav" data-dir="1" aria-label="Next">&#8250;</button></div>'
            f'<div class="knk-vc__track">{items_html}</div></div>')

def charts_slider_html(parts, names):
    """The size charts, one per view (owner, 2026-12-01). They keep their own shape; a click opens the full size.
    Since 2026-12-05 they are the owner's Amazon size charts: PNGs 1254 px wide, each with its own height."""
    items = ""
    for part, nm in zip(parts, names):
        full = M(part, None)
        db = SIZES_DB[str(full["id"])]
        lg = db["sizes"]["large"]
        sizes = [(db["sizes"][s]["url"], db["sizes"][s]["w"]) for s in ("et-pb-image--responsive--phone", "medium_large", "large")]
        sizes.append((full["src"], db["w"]))
        assert len({u for u, w in sizes}) == 4 and [w for u, w in sizes] == [480, 768, 1024, 1254], part
        srcset = ", ".join(f"{u} {w}w" for u, w in sizes)
        items += (f'<div class="knk-vc__item"><a class="knk-zoom" href="{full["src"]}">'
                  f'<img src="{lg["url"]}" srcset="{srcset}" sizes="(min-width: 981px) 1080px, 92vw" '
                  f'width="{lg["w"]}" height="{lg["h"]}" alt="K&amp;K Snow Socks size chart - {nm}" loading="lazy"></a></div>')
    return _strip("K&amp;K Snow Socks size charts", items, "knk-vc--1 knk-vc--charts")

def gallery_slider_html(gallery):
    items = ""
    for g, alt in gallery:
        big, full = M(g, "large"), M(g, None)
        items += (f'<div class="knk-vc__item"><a class="knk-zoom" href="{full["src"]}">'
                  f'<img src="{big["src"]}" alt="{H.escape(alt)}" loading="lazy"></a></div>')
    return _strip("K&amp;K Snow Socks infographics", items, "knk-vc--2")

def review_slider_html(reviews):
    items = "".join(
        f'<div class="knk-vc__item"><div class="knk-review knk-review-card"><p class="knk-stars">★★★★★</p><h4>{H.escape(r["title"])}</h4>'
        f'<p class="knk-review-body">{H.escape(r["body"])}</p>'
        f'<p class="knk-review-meta"><strong>{H.escape(r["name"])}</strong><br>{H.escape(r["meta"])}</p></div></div>'
        for r in reviews)
    return _strip("Customer reviews", items, "knk-vc--reviews")

def single_video_html(v, title):
    return f'<div class="knk-vc knk-vc--single">{_yt_media(v, title)}</div>'

# Phones get a portrait version of the same graphic with larger text (media 213, made 2026-11-30 from the owner's PNG).
UP = "https://knkcar.com/wp-content/uploads/2026/11/"
# Phone hero graphic (tools/mobile_hero.py). v4 (media 234) is made from the owner's original PNG; v3 (media 216) from a
# screenshot of it. The owner asked to keep v3 in case they prefer it (2026-11-30): set PHONE_HERO = PHONE_HERO_V3 to go back.
PHONE_HERO_V3 = {"name": "snow-socks-vs-traditional-chains-mobile-v3", "h": 2177, "h768": 1548, "h480": 968}
PHONE_HERO_V4 = {"name": "snow-socks-vs-traditional-chains-mobile-v4", "h": 2176, "h768": 1547, "h480": 967}
PHONE_HERO = PHONE_HERO_V4

def hero_picture_html():
    p = PHONE_HERO
    d, m = UP + "snow-socks-vs-traditional-chains-comparison", UP + p["name"]
    return (f'<a class="knk-zoom knk-hero-pic" href="{d}.jpg"><picture>'
            f'<source media="(max-width: 767px)" srcset="{m}-480x{p["h480"]}.jpg 480w, {m}-768x{p["h768"]}.jpg 768w, {m}.jpg 1080w" '
            f'sizes="100vw" width="1080" height="{p["h"]}">'
            f'<img src="{d}-768x768.jpg" srcset="{d}-768x768.jpg 768w, {d}-1024x1024.jpg 1024w, {d}.jpg 1254w" '
            f'sizes="(min-width: 768px) 760px, 100vw" width="1024" height="1024" fetchpriority="high" alt="{H.escape(HERO_VS_ALT)}">'
            '</picture></a>')

HERO_VS_ALT = ("K&K Snow Socks vs traditional snow chains: K&K Snow Socks install in about 5 minutes, are lightweight and easy to store, "
               "quiet, safe for tires and rims and ABS & ESC compatible, with 100% contact surface for maximum traction; snow chains are "
               "complicated, heavy, loud, can damage tires and rims and have about 30% contact surface.")
SPONSORED_HERO = f'<p {NOTE_STYLE}><em>TFL test video, sponsored by K&amp;K Auto Accessories.</em></p>'
SPONSORED_TWO = f'<p {NOTE_STYLE}><em>Both videos were sponsored by K&amp;K Auto Accessories.</em></p>'
MENSGEAR_URL = "https://mensgear.net/kk-auto-accessories-snow-socks-pro-series/"
TFL_TEXT = ("<p>In March 2024, TFL (The Fast Lane) tested K&amp;K Snow Socks against AutoSock snow socks and ISSE and Goodyear textile snow chains. "
            "The test car was a Ford Bronco Sport (AWD) on severe-snow (3PMSF) rated Falken Wildpeak A/T3W all-terrain tires, on hard-packed snow "
            "in the Colorado mountains at about 10,000 ft.</p>"
            "<p>TFL measured braking from 25 mph on a downhill slope, acceleration uphill, and durability on a 15-minute round trip over a winding "
            "mountain road with snow, slush and pavement. TFL rated K&amp;K Snow Socks the best performers of the group.</p>"
            "<p><em>Disclosure: K&amp;K Auto Accessories commissioned this comparison.</em></p>"
            f'<p><a href="{TFL_URL}" target="_blank" rel="noopener">Read TFL&rsquo;s test: &ldquo;Snow Socks EXPOSED: Do These Things Really Work?&rdquo;</a></p>')

TFL2_VIDEO_URL = "https://www.youtube.com/watch?v=sPkM1CL4oGY"
TFL2_DESC = ("<p>In a second Colorado test, also sponsored by K&amp;K Auto Accessories, TFL compared snow tires, all-season tires, K&amp;K Snow Socks on two and on all four wheels, "
             "and snow chains.</p>")
TFL2_TEXT = TFL2_DESC + f'<p><a href="{TFL2_VIDEO_URL}" target="_blank" rel="noopener">Watch on YouTube: &ldquo;Snow Tires vs. Chains vs. Snow Socks&rdquo;</a></p>'
# TFL results and owner-video summaries: supplied by the owner (Gemini summary of the videos, 2026-11-30); titles/channels checked with oEmbed.
def tfl_results_html():
    rows = [["<strong>K&amp;K Snow Socks Pro Series</strong>", "<strong>77.3 ft</strong>", "10.28 s", "<strong>Good</strong>"],
            ["AutoSock", "92.1 ft", "<strong>10.05 s</strong>", "OK"],
            ["ISSE Classic", "101.2 ft", "11.55 s", "OK"],
            ["Tires only", "168.7 ft", "12.33 s", "&ndash;"],
            ["Goodyear Textile Snow Chains", "229.0 ft", "13.72 s", "Poor"]]
    return ("<h3>TFL test results</h3>"
            + _table_compact(["", "Braking from 25 mph", "Uphill acceleration", "Durability"], rows)
            + "<p>Shorter distances and times are better. K&amp;K Snow Socks stopped in the shortest distance: 14.8 ft shorter than AutoSock "
              "and 91.4 ft shorter than the tires alone. AutoSock accelerated 0.23 s quicker. K&amp;K was the only set rated Good for durability.</p>"
              "<p>K&amp;K Snow Socks are made from a thicker fabric with Kevlar stitching, and their black tread hides dirt.</p>")

OWNER_VIDEOS = [
    ("b_ldArlzgNE", "CyberTruckOne", "Tesla Model Y", " (sponsored)",
     "On a steep, snow-packed hill in Eldorado Canyon near Boulder, Colorado, an AWD Tesla Model Y on all-season tires could not pull away "
     "from a stop, even in Slip Start mode. With K&amp;K Snow Socks on all four wheels, it pulled away and climbed easily, even from a stop "
     "on the steepest part of the hill. Each sock took under two minutes to fit."),
    ("K23-10RxGA8", "Kurt of Trades", "Subaru Impreza on Blizzak winter tires", " (sponsored)",
     "K&amp;K Snow Socks went over Bridgestone Blizzak winter tires on an AWD Subaru Impreza. The host expected little difference, but braking "
     "downhill on a steep, icy driveway was better with the socks than on the winter tires alone. All four took about five minutes to fit, "
     "and the socks showed no tears or wear afterwards."),
    ("3GXuwGxZDaI", "Gen X Jefferson", "Rear-wheel-drive Toyota 4Runner", " (sponsored)",
     "The owner bought K&amp;K Snow Socks (3XLarge) for the rear wheels on a truck-driver friend&rsquo;s advice and reports great grip on snowy roads."),
]
def owner_videos_html():
    items = "".join(f'<li><strong>{car}</strong> &ndash; <a href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener">{ch}</a>{note}: {body}</li>'
                    for v, ch, car, note, body in OWNER_VIDEOS)
    return f"<h3>Real-world videos</h3><ul>{items}</ul>"

# More YouTube videos featuring K&K Snow Socks (titles/channels from YouTube oEmbed; no claims beyond the titles)
VIDEOS_MORE = [
    ("95Z9RQkiif0", "The Fast Lane Car", "Crazy Result: Here&rsquo;s How I Turned My Toyota 4Runner Into a Snow BEAST For Cheap!"),
    ("-Bo6scp2qR4", "JJ Yosh / Backpacking Kitty", "Car Got Stuck in Snow. Now what?"),
    ("pvUUBo7lzUg", "ATZ Aram Five", "KnK Automotive Snow Socks for tires &ndash; Review 2023"),
    ("L81e73_m2Co", "Alexandria Amazon Finds", "K&amp;K Automotive Snow Socks Review"),
    ("z42jsyleHxw", "Home Cool Gadgets", "K&amp;K Automotive Snow Socks for Tires"),
    ("IJBmllB0ou4", "K&amp;K Auto Accessories", "K&amp;K Automotive Snow Socks &ndash; Smart Alternative to Snow Chains"),
]
def videos_more_html():
    items = "".join(f'<li><a href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener">{t}</a> &ndash; {c}'
                    f'{" (our own video)" if c.startswith("K&amp;K") else " (sponsored)"}</li>'
                    for v, c, t in VIDEOS_MORE)
    return f"<h3>More videos</h3><ul>{items}</ul><p><em>Videos marked sponsored were paid for by K&amp;K Auto Accessories.</em></p>"

TD = 'style="border:1px solid #d9d9d9;padding:10px 12px;vertical-align:top"'
TH = 'style="border:1px solid #d9d9d9;padding:10px 12px;background:#101a6e;color:#fff;text-align:left"'

def _table(headers, rows):
    h = "".join(f"<th {TH}>{x}</th>" for x in headers)
    b = "".join("<tr>" + "".join(f"<td {TD}>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div style="overflow-x:auto;-webkit-overflow-scrolling:touch"><table style="width:100%;min-width:560px;border-collapse:collapse;font-size:15px">'
            f'<thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')

def _table_compact(headers, rows):
    """Small table that fits a phone: no minimum width, tighter cells."""
    td = 'style="border:1px solid #d9d9d9;padding:8px 6px;vertical-align:top"'
    th = 'style="border:1px solid #d9d9d9;padding:8px 6px;background:#101a6e;color:#fff;text-align:left"'
    h = "".join(f"<th {th}>{x}</th>" for x in headers)
    b = "".join("<tr>" + "".join(f"<td {td}>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div style="overflow-x:auto;-webkit-overflow-scrolling:touch"><table style="width:100%;border-collapse:collapse;font-size:14px;line-height:1.35">'
            f'<thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')

def vs_chains_html():
    ok = '<span style="color:#20a84a;font-weight:700">&#10003;</span> '
    no = '<span style="color:#d7262e;font-weight:700">&#10007;</span> '
    rows = [("Installation", "About 5 minutes: slip them over the drive tires", "Complicated and time-consuming: metal links to fit and tension"),
            ("Weight and storage", "Lightweight; packs flat in a zippered bag", "Heavy and bulky"),
            ("Ride", "Quiet and smooth", "Loud and vibrating"),
            ("Tires and rims", "Safe for tires and rims", "Can damage tires and rims"),
            ("Vehicle electronics", "Compatible with ABS, ASR, ESC, ESP and TCS", "Can interfere with vehicle electronics"),
            ("Low-clearance vehicles", "Compatible (SAE Class S)", "Often not suitable &ndash; check your owner&rsquo;s manual"),
            ("Contact surface", "100%: maximum traction", "About 30%: limited traction")]
    return (_table_compact(["", "K&amp;K Snow Socks", "Snow chains"], [[f"<strong>{a}</strong>", ok + b, no + c] for a, b, c in rows])
            + '<p style="margin-top:14px">Comparing snow socks, snow chains and winter tires? Read the '
              '<a href="/snow-socks-buying-guide/">Snow Socks Buying Guide</a>.</p>')

def build_buying_guide():
    criteria = [
        ("Certification and legal acceptance",
         "<p>Look for snow socks that are certified and accepted where traction devices are required. K&amp;K Snow Socks are "
         "<strong>EN 16662-1</strong> and <strong>DAkkS certified</strong> (independently tested in EU labs), comply with "
         "<strong>California Vehicle Code (CVC) Section 605</strong> and are <strong>Approved Alternate Traction Devices (ATD)</strong> per the "
         "Colorado Department of Transportation (Ref #5501-22). They are accepted as a legal alternative to snow chains on mountain passes "
         "and at chain checkpoints. Rules can change, so always check the requirements where you drive.</p>"),
        ("The right size for your tires",
         "<p>Snow socks must fit your tire snugly. Read your tire size on the sidewall (for example 215/55R17) and check the size charts. "
         'K&amp;K Snow Socks come in six sizes, from Medium to 4XLarge. <a href="/find-your-size/">Find your size</a>.</p>'),
        ("Your vehicle type and load rating",
         "<p>K&amp;K Snow Socks are made for passenger cars, SUVs, vans, minivans, pickup trucks, light commercial vehicles and 4x4s. "
         "The Medium and Large sizes are GVWR-rated Class 1 (loads up to 6,000 lbs), XLarge and XXLarge are Class 2 (up to 10,000 lbs) and "
         "3XLarge and 4XLarge are Class 4 (up to 16,000 lbs).</p>"),
        ("Low wheel-well clearance",
         "<p>Many modern cars, such as some Subaru and Tesla models and performance vehicles, leave little room between the tire and the "
         "wheel well, so metal chains may not fit. K&amp;K Snow Socks are <strong>SAE Class S</strong> traction devices, compatible with "
         "low or restricted wheel-well clearance vehicles.</p>"),
        ("Safe for your car&rsquo;s electronics",
         "<p>K&amp;K Snow Socks are safe for ABS, ASR, ESC, ESP and TCS systems and do not damage tires or rims. No vibration, no rust, no mess.</p>"),
        ("Quick installation and storage",
         "<p>A pair goes on in about 5 minutes. The kit includes a pair of snow socks, a zippered storage bag, a pair of gloves and a wet "
         "carrying bag, so it packs flat in the trunk. The socks are durable, tear-resistant, washable and reusable.</p>"),
        ("Durable materials",
         "<p>Snow socks wear quickly on bare pavement, so fabric and stitching matter. K&amp;K Snow Socks are made from a thicker, "
         "high-tensile technical fabric with Kevlar stitching. In TFL&rsquo;s 15-minute durability run over snow, slush and pavement, "
         "they were the only set rated Good. Their black tread also hides dirt.</p>"),
    ]
    compare = _table(
        ["", "Snow socks (K&amp;K)", "Snow chains", "Winter tires"],
        [["Best for", "Occasional snow and ice, emergencies, chain-control checkpoints", "Heavy snow and ice", "Regular winter driving all season"],
         ["Fitting", "About 5 minutes, slip over the drive tires", "Longer: metal links to fit and tension", "Mounted for the whole season"],
         ["Low-clearance vehicles", "Compatible (SAE Class S)", "Often not suitable &ndash; check your owner&rsquo;s manual", "Yes"],
         ["Speed", "Up to 25 mph", "Low speeds only", "Normal driving"],
         ["Dry pavement", "Remove when the road is clear", "Remove when the road is clear", "Fine"],
         ["Storage", "Packs flat in a zippered bag", "Heavy metal kit", "A second set of tires to store"]])
    usage = ("<ul>"
             "<li><strong>Front-wheel drive:</strong> install on the front tires.</li>"
             "<li><strong>Rear-wheel drive:</strong> install on the rear tires.</li>"
             "<li><strong>AWD, 4WD or 4x4:</strong> install on the front or rear tires depending on conditions; all four tires give maximum traction.</li>"
             "<li>Put them on <strong>before</strong> road conditions get worse and remove them when the road is free of ice and snow.</li>"
             "<li>Do not exceed <strong>25 mph</strong>, and adjust your speed to the conditions.</li>"
             "</ul>")
    why = ("<ul>"
           "<li>A best-seller on Amazon and Walmart for 4 years straight, with more than 100K units sold in the USA.</li>"
           "<li>Designed in Canada and manufactured in Europe.</li>"
           "<li>100% customer satisfaction: always free returns, never paid or fake reviews.</li>"
           "<li>40 years of excellence in design and manufacturing; sold in more than 20 countries.</li>"
           "</ul>")
    faqs = [
        ("Are snow socks legal where snow chains are required?",
         "<p>K&amp;K Snow Socks comply with state regulations and can be used where snow chains are required. They are EN 16662-1 and DAkkS "
         "certified, comply with California Vehicle Code (CVC) Section 605 and are Approved Alternate Traction Devices (ATD) per the Colorado "
         "Department of Transportation (Ref #5501-22). Always check the current rules where you drive.</p>"),
        ("How fast can I drive with snow socks?",
         "<p>Do not exceed 25 mph, to avoid damaging the snow socks, and adjust your speed to the road conditions.</p>"),
        ("Can I drive on dry roads with snow socks?",
         "<p>No. Snow socks are made for snow and ice. Remove them when the road is clear; driving on dry pavement damages them.</p>"),
        ("Which tires should get the snow socks?",
         "<p>The drive tires: front tires on front-wheel drive vehicles, rear tires on rear-wheel drive vehicles. On AWD, 4WD or 4x4 vehicles "
         "you can use either axle; installing snow socks on all four tires gives the most traction.</p>"),
        ("Do snow socks fit low-clearance cars like Subaru or Tesla?",
         "<p>Yes. K&amp;K Snow Socks are SAE Class S traction devices, compatible with low or restricted wheel-well clearance vehicles such as "
         "Subaru, Tesla and performance vehicles.</p>"
         "<p>In a CyberTruckOne video sponsored by K&amp;K, an AWD Tesla Model Y on all-season tires could not pull away on a steep, snow-packed hill; "
         "with K&amp;K Snow Socks on all four wheels it climbed easily.</p>"),
        ("Are snow socks safe with ABS and stability control?",
         "<p>Yes. K&amp;K Snow Socks are compatible with ABS, ASR, ESC, ESP and TCS and do not damage the vehicle&rsquo;s electronic stability "
         "and brake systems.</p>"),
    ]
    return page(
        section([row([col([text('<p class="knk-eyebrow-txt">Buying Guide</p><h1>Snow Socks Buying Guide: How to Choose the Best Snow Socks for Your Tires</h1>'
                                "<p>Snow socks are textile covers that slip over your drive tires to add grip on snow and ice. They are a lighter, quicker "
                                "alternative to snow chains for winter trips and emergencies. Here is what to look for when you choose a pair, and how "
                                "K&amp;K Snow Socks measure up.</p>", cls="knk-center knk-section-head")])], cls="knk-narrow"),
                 row([col([button("Find Your Size", "/find-your-size/", cls="knk-btn knk-btn--red"),
                           embed_buttons(AMAZON_SS, WALMART_SS)])], cls="knk-narrow")],
                cls="knk-grey knk-hero", label="Intro"),
        section([row([col([heading("What to look for in snow socks", "h2")] +
                          [text(f"<h3>{i}. {t}</h3>{b}", cls="knk-legal") for i, (t, b) in enumerate(criteria, 1)])], cls="knk-narrow")],
                label="Criteria"),
        section([row([col([heading("Snow socks vs. snow chains vs. winter tires", "h2", cls="knk-center"), text(compare)])], cls="knk-narrow")],
                cls="knk-grey", label="Comparison"),
        section([row([col([heading("How to use snow socks", "h2"), text(usage, cls="knk-bullets")])], cls="knk-narrow")], label="Usage"),
        section([row([col([text('<p class="knk-eyebrow-txt">Tests and reviews</p><h2>Tested by TFL and reviewed on YouTube</h2>',
                                cls="knk-center knk-section-head"),
                           text("<h3>TFL: Snow Socks EXPOSED</h3>" + TFL_TEXT + tfl_results_html()
                                + "<h3>TFL: Snow Tires vs. Chains vs. Snow Socks</h3>" + TFL2_TEXT
                                + f'<p>K&amp;K Snow Socks were also reviewed by <a href="{MENSGEAR_URL}" target="_blank" rel="noopener">Men&rsquo;s Gear</a>.</p>'
                                + owner_videos_html() + videos_more_html(), cls="knk-bullets")])], cls="knk-narrow")],
                cls="knk-grey", label="Tests and reviews"),
        section([row([col([heading("Why drivers choose K&amp;K Snow Socks", "h2"), text(why, cls="knk-bullets"),
                           button("See K&amp;K Snow Socks", "/snow-socks/", cls="knk-btn", align="left")])], cls="knk-narrow")],
                label="Why K&K"),
        section([row([col([heading("Snow socks FAQ", "h2", cls="knk-center")] + [toggle(q, a, cls="knk-toggle") for q, a in faqs])], cls="knk-narrow")],
                cls="knk-grey", anchor="faq", label="FAQ"),
        contact_section("knk_guide_form"),
    )

# ---------------------------------------------------------------- CONTACT US
def build_contact():
    t = el("contact-us", "zXZD9Q", 1)["html"] + '<p><strong>Email:</strong> <a href="mailto:info@knkcar.com">info@knkcar.com</a></p>'
    return page(section([row([col([image(LOGO, "K&K Auto Accessories logo", cls="knk-contact-logo"),
                                   text(t, cls="knk-center knk-section-head"),
                                   contact_form("knk_contact_form", FIELDS, cls="knk-form", receiver=FORM_TO)])], cls="knk-narrow")],
                        cls="knk-grey knk-contact", label="Contact"))

PAGES = {
    "home": ("Home", build_home, "K&K Auto Accessories - Premium Car Accessories, Snow Socks", "Stay Safe on Winter Roads with Snow Socks For Tire. Introducing Our Luxury Car Floor Mat Designed to Elevate the Quality of Your Car. Shop now!"),
    "floor-mats": ("Floor Mats", build_floor_mats, "K&K Automotive Universal Fit Floor Mats", "K&K Automotive Universal Fit Floor Mats. Any model, one solution: all-weather, trim-to-fit car floor mats with anti-slip backing."),
    "snow-socks": ("Snow Socks", build_snow_socks, "Snow Socks for Tires: Ultimate Traction", "K&K Snow Socks: an EN 16662-1 certified, Colorado DOT-approved alternative to snow chains. Fits low-clearance cars and goes on in about 5 minutes."),
    "bike-rack": ("Bike Racks", build_bike_rack, "K&K Automotive Cross-Country Trunk Bike Rack", "K&K Automotive Cross-Country Trunk Bike Rack: premium trunk-mount bicycle carrier. Secure, durable, no rust, no mess!"),
    "contact-us": ("Contact US", build_contact, "Contact US", "Get in touch with K&K Auto Accessories. Our support team will get back to you in under 2 hours."),
    "about-us": ("About Us", build_about, "About Us", "K&K Auto Accessories: 40 years of excellence in design and manufacturing. Snow socks, floor mats and bike racks sold in more than 20 countries."),
    "snow-socks-buying-guide": ("Snow Socks Buying Guide", build_buying_guide, "Best Snow Socks for Tires: Buying Guide", "How to choose snow socks for your tires: certification, sizing, low-clearance cars, socks vs. chains vs. winter tires, and TFL test results."),
    "privacy-policy": ("Privacy Policy", build_privacy, "Privacy Policy", "How K&K Auto Accessories collects, uses and protects information when you visit knkcar.com, including contact forms and Google Analytics."),
    "find-your-size": ("Find Your Size", build_find_your_size, "Snow Socks Size Chart & Tire Size Finder", "Find the right K&K Snow Socks size for your tires: use the tire size finder, the size charts and the tire size compatibility list."),
}

# Featured image per page: All in One SEO uses it as the social-share picture.
FEATURED = {"snow-socks-buying-guide": "snow-socks-urun-resim-2", "floor-mats": "91nx5uovuxs", "snow-socks": "snow-socks-urun-resim-2", "bike-rack": "51a3plen6vl", "find-your-size": "snow-socks-urun-resim-2"}

if __name__ == "__main__":
    os.makedirs(f"{S}/build", exist_ok=True)
    for slug, (title, fn, seo_t, seo_d) in PAGES.items():
        c = fn()
        doc = {"slug": slug, "title": title, "content": c, "seo_title": seo_t, "seo_desc": seo_d}
        if slug in FEATURED:
            doc["featured"] = M(FEATURED[slug], None)["id"]
        json.dump(doc, open(f"{S}/build/{slug}.json", "w"), ensure_ascii=False)
        print(slug, len(c), c.count("wp:divi/") // 2)
