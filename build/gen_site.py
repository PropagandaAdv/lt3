#!/usr/bin/env python3
"""Header e Footer LT3 per il Theme Builder (contenitori Flexbox + Nav Menu collegati ai menu WP).
Output: build/site/header.json, build/site/footer.json (JSON compatto, pronto per elementor_import_template).
Colori solo come globali del Kit (lt3green, lt3dark, ...): il valore HEX serve da fallback."""
import hashlib, json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
os.makedirs(OUT, exist_ok=True)
UP = "https://lt3.propagandaadv.com/wp-content/uploads/2026/12"
LOGO = (f"{UP}/lt3-logo.png", 16)
MEDU = (f"{UP}/member-of-meduspace.png", 17)
LINKEDIN = "https://www.linkedin.com/company/lt3-s.r.l."
PLATFORM = "https://lt3cm.it"
HEX = {"lt3green": "#175632", "lt3dark": "#0D2B19", "lt3mist": "#F2F6F3", "lt3white": "#FFFFFF",
       "lt3sage": "#A9C7B0", "lt3sagehv": "#8FB39A", "lt3text2": "#3E5A4A"}
_n = [0]


def rid():
    _n[0] += 1
    return hashlib.md5(f"site-{_n[0]}".encode()).hexdigest()[:7]


def px(v):
    return {"unit": "px", "size": v}


def sp(t, r=None, b=None, l=None):
    r = t if r is None else r
    b = t if b is None else b
    l = r if l is None else l
    return {"unit": "px", "top": str(t), "right": str(r), "bottom": str(b), "left": str(l), "isLinked": False}


def gap(v):
    return {"unit": "px", "size": v, "column": str(v), "row": str(v)}


def gl(**kw):
    """settings con colore HEX + riferimento al globale del Kit."""
    s, g = {}, {}
    for k, gid in kw.items():
        s[k] = HEX[gid]
        g[k] = f"globals/colors?id={gid}"
    s["__globals__"] = g
    return s


def W(wt, st):
    return {"id": rid(), "elType": "widget", "widgetType": wt, "settings": st, "elements": []}


def C(children, inner=True, **st):
    st.setdefault("content_width", "full")
    return {"id": rid(), "elType": "container", "isInner": inner, "settings": st, "elements": children}


def link(url, ext=False):
    return {"url": url, "is_external": "on" if ext else "", "nofollow": ""}


def typo(size, weight, ls=0, upper=False, lh=None, p="typography_"):
    s = {p + "typography": "custom", p + "font_family": "Outfit", p + "font_weight": str(weight), p + "font_size": px(size)}
    if ls:
        s[p + "letter_spacing"] = px(ls)
    if upper:
        s[p + "text_transform"] = "uppercase"
    if lh:
        s[p + "line_height"] = {"unit": "em", "size": lh}
    return s


def img(src, alt, width, href=None):
    st = {"image": {"url": src[0], "id": src[1], "alt": alt}, "image_size": "full", "width": px(width),
          "_element_width": "initial"}
    if href:
        st.update({"link_to": "custom", "link": link(href)})
    return W("image", st)


def nav(menu, vertical=False, color="lt3white", hover="lt3sage", size=12, tab_dropdown=True):
    st = {"menu": menu, "layout": "vertical" if vertical else "horizontal", "pointer": "none",
          "dropdown": "tablet" if tab_dropdown else "none", "toggle": "burger", "toggle_align": "right",
          "padding_horizontal_menu_item": px(0 if vertical else 10), "padding_vertical_menu_item": px(6 if vertical else 8),
          "color_dropdown_item": HEX["lt3dark"], "background_color_dropdown_item": HEX["lt3mist"],
          "toggle_color": HEX[color], **typo(size, 600, 2 if size <= 12 else 0.5, size <= 12, None, "menu_typography_"),
          **gl(color_menu_item=color, color_menu_item_hover=hover)}
    if vertical:
        st["menu_typography_font_size"] = px(size)
    return W("nav-menu", st)


def btn(text, href, ext=False, bg="lt3green", fg="lt3white", border="lt3sage", hv_bg="lt3sage", hv_fg="lt3dark",
        pad=(12, 26), icon=None, label=None):
    st = {"text": text, "link": link(href, ext), "size": "sm",
          "border_border": "solid", "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
          "border_radius": {"unit": "px", "top": "999", "right": "999", "bottom": "999", "left": "999", "isLinked": True},
          "text_padding": sp(*pad), "text_padding_mobile": sp(10, 14 if text else 12), **typo(13, 600, 0.6),
          "typography_font_size_mobile": px(12),
          **gl(background_color=bg, button_text_color=fg, border_color=border,
               button_background_hover_color=hv_bg, hover_color=hv_fg)}
    if icon:
        st["selected_icon"] = {"value": icon, "library": "fa-brands"}
    if label:
        st["_attributes"] = f"aria-label|{label}"
    return W("button", st)


HEADER_CSS = """<style>
.lt3-header{position:fixed!important;top:0;left:0;right:0;width:100%;transition:background-color .3s,box-shadow .3s}
.lt3-header.is-solid{background-color:#F2F6F3!important;box-shadow:0 1px 0 rgba(23,86,50,.14)}
.lt3-header .elementor-widget-html{display:none}
.lt3-header .elementor-widget-nav-menu{flex:0 0 auto;margin-left:auto}
.lt3-header .elementor-nav-menu--main .elementor-nav-menu{flex-wrap:nowrap;white-space:nowrap}
.lt3-header>.elementor-widget-image{flex:0 0 44px!important;width:44px!important;min-width:44px}
.lt3-header .lt3-hdr-right{margin-left:0;flex:0 0 auto;width:auto!important}
.lt3-header.is-solid .elementor-nav-menu--main a{color:#0D2B19!important}
.lt3-header.is-solid .elementor-nav-menu--main a:hover{color:#175632!important}
.lt3-header .elementor-menu-toggle{background:transparent!important;color:#FFFFFF}
.lt3-header .elementor-menu-toggle svg{fill:#FFFFFF}
.lt3-header.is-solid .elementor-menu-toggle{color:#0D2B19!important}
.lt3-header.is-solid .elementor-menu-toggle svg{fill:#0D2B19!important}
.lt3-header .elementor-nav-menu--dropdown a{color:#0D2B19!important}
.admin-bar .lt3-header{top:32px}
body:not(.elementor-page):not(:has(#sec-hero)) main#content{padding-top:112px}
@media(max-width:1024px){.lt3-header .elementor-widget-nav-menu{margin-left:0;order:3;width:44px;flex:0 0 44px}.lt3-header .lt3-hdr-right{margin-left:auto}}
@media(max-width:767px){body .e-con.lt3-badge{flex:1 1 100%!important;width:100%!important;max-width:100%!important}}
</style><script>
(function(){function s(){var h=document.querySelector('.lt3-header');if(!h)return;var hero=document.getElementById('sec-hero');
h.classList.toggle('is-solid',!hero||hero.getBoundingClientRect().bottom<140)}
document.addEventListener('DOMContentLoaded',s);addEventListener('scroll',s,{passive:true});addEventListener('resize',s);s()})();
</script>"""


def header():
    right = C([btn("", LINKEDIN, True, "lt3dark", "lt3white", "lt3sage", "lt3sage", "lt3dark", (12, 14), "fab fa-linkedin-in", "LinkedIn LT3"),
               btn("Piattaforma corsi", PLATFORM, True, pad=(12, 26))],
              flex_direction="row", flex_align_items="center", flex_gap=gap(10), flex_wrap="nowrap",
              css_classes="lt3-hdr-right", padding=sp(0))
    right["elements"].append(W("html", {"html": HEADER_CSS}))
    st = {"content_width": "full", "flex_direction": "row", "flex_justify_content": "space-between", "flex_align_items": "center",
          "flex_gap": gap(16), "flex_wrap": "nowrap", "padding": sp(18, 40), "padding_tablet": sp(16, 28), "padding_mobile": sp(12, 16),
          "css_classes": "lt3-header", "z_index": 100}
    return {"id": rid(), "elType": "container", "isInner": False, "settings": st,
            "elements": [img(LOGO, "LT3", 44, "/"), nav("menu-principale"), right]}


def txt(html, size, color, weight=400, lh=1.6):
    return W("text-editor", {"editor": html, **typo(size, weight, 0, False, lh), **gl(text_color=color)})


def badge(label):
    """Segnaposto badge: il cliente fornirà i file ufficiali."""
    return C([txt(f"<p>[DA FORNIRE LT3: badge {label}]</p>", 13, "lt3text2")], padding=sp(18, 22), css_classes="lt3-badge",
             border_border="solid", border_width={"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
             border_color="rgba(23,86,50,.28)")


def footer():
    legal = C([txt("<p><strong>LT3 S.r.l.</strong><br>Via Regina, 61 · 22012 Cernobbio (CO)<br>P.IVA 02236240137 · Tel. +39 031 511626</p>", 15, "lt3dark"),
               txt("<p>Società soggetta a direzione e coordinamento da parte di Meduspace S.p.A. Società Benefit.</p>", 14, "lt3text2")],
              flex_direction="column", flex_gap=gap(14), width={"unit": "%", "size": 34},
              width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100}, padding=sp(0))

    def menu_col(title, menu):
        return C([W("heading", {"title": title, "header_size": "div", **typo(12, 600, 2.5, True, 1.3), **gl(title_color="lt3green")}),
                  nav(menu, True, "lt3dark", "lt3green", 15, False)],
                 flex_direction="column", flex_gap=gap(10), width={"unit": "%", "size": 20},
                 width_tablet={"unit": "%", "size": 48}, width_mobile={"unit": "%", "size": 100}, padding=sp(0))

    logo_f = img(LOGO, "LT3", 150)
    logo_f["settings"]["width_tablet"] = px(130)
    logo_f["settings"]["width_mobile"] = px(100)
    top = C([logo_f, legal, menu_col("Il sito", "menu-footer"), menu_col("Trasparenza", "menu-legale")],
            flex_direction="row", flex_direction_tablet="column", flex_direction_mobile="column",
            flex_justify_content="space-between", flex_align_items="flex-start", flex_wrap="wrap",
            flex_gap=gap(48), padding=sp(0))
    badges = C([W("heading", {"title": "Riconoscimenti e appartenenze", "header_size": "div", **typo(12, 600, 2.5, True, 1.3), **gl(title_color="lt3green")}),
                C([badge("ECM Quality Network"), badge("Covadis – medaglia d'argento")], flex_direction="row", flex_wrap="wrap",
                  flex_gap=gap(16), padding=sp(0))],
               flex_direction="column", flex_gap=gap(16), padding=sp(0))
    copy = W("html", {"html": '<style>.lt3-badge{width:auto!important;flex:0 0 auto!important}</style><p style="margin:0;font:400 13px/1.5 Outfit,sans-serif;color:#3E5A4A">© <span id="lt3-year">2026</span> LT3 S.r.l. Tutti i diritti riservati.</p>'
                      '<script>document.getElementById("lt3-year").textContent=new Date().getFullYear()</script>'})
    boxed = C([top, badges, copy], inner=True, content_width="boxed", boxed_width=px(1280), flex_direction="column",
              flex_gap=gap(48), padding=sp(96, 32, 0, 32), padding_mobile=sp(64, 20, 0, 20), width={"unit": "%", "size": 100})
    band = C([img(MEDU, "Member of Meduspace", 420)], flex_direction="row", flex_justify_content="center", flex_align_items="center",
             padding=sp(48, 32), padding_mobile=sp(36, 20), border_border="solid",
             border_width={"unit": "px", "top": "1", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
             border_color="rgba(23,86,50,.14)", width={"unit": "%", "size": 100}, **gl(background_color="lt3white"),
             background_background="classic")
    st = {"content_width": "full", "flex_direction": "column", "flex_gap": gap(72), "padding": sp(0),
          "background_background": "classic", "border_border": "solid",
          "border_width": {"unit": "px", "top": "1", "right": "0", "bottom": "0", "left": "0", "isLinked": False},
          "border_color": "rgba(23,86,50,.14)", **gl(background_color="lt3mist")}
    return {"id": rid(), "elType": "container", "isInner": False, "settings": st, "elements": [boxed, band]}


if __name__ == "__main__":
    for name, fn in (("header", header), ("footer", footer)):
        data = [fn()]
        p = os.path.join(OUT, name + ".json")
        with open(p, "w") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        json.loads(open(p).read())
        print(name, os.path.getsize(p), "bytes")
