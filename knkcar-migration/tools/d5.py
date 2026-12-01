# Minimal Divi 5 block-markup builder (attribute paths taken from Divi's own module.json / conversion-outline.json)
import json, uuid
BV = "5.19.1"

def dv(v):
    return {"desktop": {"value": v}}

def _enc(a):
    j = json.dumps(a, ensure_ascii=False)
    return j.replace("--", "\\u002d\\u002d").replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")

def blk(name, attrs, inner=None, cls=None, anchor=None):
    a = json.loads(json.dumps(attrs))
    if cls or anchor:
        ha = {}
        if cls: ha["class"] = cls
        if anchor: ha["id"] = anchor
        a.setdefault("module", {}).setdefault("advanced", {})["htmlAttributes"] = dv(ha)
    a["builderVersion"] = BV
    if inner is None:
        return f"<!-- wp:divi/{name} {_enc(a)} /-->"
    return f"<!-- wp:divi/{name} {_enc(a)} -->\n" + "\n".join(inner) + f"\n<!-- /wp:divi/{name} -->"

def page(*sections):
    return "<!-- wp:divi/placeholder -->\n" + "\n".join(sections) + "\n<!-- /wp:divi/placeholder -->"

def section(inner, cls=None, anchor=None, label="Section"):
    return blk("section", {"module": {"meta": {"adminLabel": dv(label)}}}, inner, cls=cls, anchor=anchor)

def row(cols, cls=None, label="Row"):
    return blk("row", {"module": {"meta": {"adminLabel": dv(label)},
                                  "decoration": {"layout": dv({"display": "flex", "flexWrap": "wrap"})}}}, cols, cls=cls)

FLEX = {1: "24_24", 2: "12_24", 3: "8_24", 4: "6_24", 6: "4_24"}

def col(inner, flex="24_24", cls=None, phone="24_24"):
    sizing = {"desktop": {"value": {"flexType": flex}}}
    if phone and phone != flex:
        sizing["phone"] = {"value": {"flexType": phone}}
    return blk("column", {"module": {"decoration": {"sizing": sizing}}}, inner, cls=cls)

def cols(items, n, cls=None, colcls=None):
    """Lay out a list of module-lists in rows of n equal columns."""
    out = []
    for i in range(0, len(items), n):
        chunk = items[i:i + n]
        out.append(row([col(x, FLEX[n], cls=colcls) for x in chunk], cls=cls))
    return out

def text(html, cls=None):
    return blk("text", {"content": {"innerContent": dv(html)}}, cls=cls)

def heading(t, level="h2", cls=None):
    return blk("heading", {"title": {"innerContent": dv(t), "decoration": {"font": {"font": dv({"headingLevel": level})}}}}, cls=cls)

def image(m, alt="", link=None, lightbox=False, cls=None, align="center"):
    """m = {'id':..,'src':..} from media map"""
    v = {"src": m["src"], "id": str(m["id"]), "alt": alt}
    a = {"image": {"innerContent": dv(v)}, "module": {"advanced": {"align": dv(align)}}}
    if link:
        v["linkUrl"] = link
        v["linkTarget"] = "on" if link.startswith("http") else "off"
    if lightbox:
        a["image"]["advanced"] = {"lightbox": dv("on")}
    return blk("image", a, cls=cls)

def button(t, url, newwin=None, cls=None, align="center"):
    if newwin is None:
        newwin = url.startswith("http")
    return blk("button", {"button": {"innerContent": dv({"text": t, "linkUrl": url, "linkTarget": "on" if newwin else "off"})},
                          "module": {"advanced": {"alignment": dv(align)}}}, cls=cls)

def video(yt, cls=None):
    return blk("video", {"video": {"innerContent": dv({"src": f"https://www.youtube.com/watch?v={yt}"})}}, cls=cls)

def code(html, cls=None):
    return blk("code", {"content": {"innerContent": dv(html)}}, cls=cls)

def toggle(title, html, cls=None, open_=False):
    return blk("toggle", {"title": {"innerContent": dv(title), "decoration": {"font": {"font": dv({"headingLevel": "h4"})}}},
                          "content": {"innerContent": dv(html)},
                          "module": {"advanced": {"open": dv("on" if open_ else "off")}}}, cls=cls)

def social(links, cls=None):
    items = []
    for net, url in links:
        items.append(blk("social-media-follow-network", {"socialNetwork": {"innerContent": dv({"title": net, "link": url, "label": net.title()})}}))
    return blk("social-media-follow", {"button": {"innerContent": dv({"linkTarget": "on"})}}, items, cls=cls)

def contact_form(form_id, fields, button_text="Submit", success="Thank you! Your message has been sent. We will get back to you shortly.", cls=None, receiver=None):
    inner = []
    for f in fields:
        inner.append(blk("contact-field", {"fieldItem": {"innerContent": dv(f["title"]),
                                                         "advanced": {"id": dv(f["id"]), "type": dv(f["type"]),
                                                                      "required": dv("on" if f.get("required") else "off"),
                                                                      "fullwidth": dv("on" if f.get("full", True) else "off")}},
                                           "module": {"decoration": {"sizing": {"desktop": {"value": {"flexType": "24_24" if f.get("full", True) else "12_24"}},
                                                                                "phone": {"value": {"flexType": "24_24"}}}}}}))
    a = {"module": {"advanced": {"uniqueId": dv(form_id), "successMessage": dv(success)}},
         "button": {"innerContent": dv({"text": button_text})}}
    if receiver:
        a["email"] = {"advanced": {"receiver": dv(receiver)}}
    return blk("contact-form", a, inner, cls=cls)
