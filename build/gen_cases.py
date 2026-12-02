#!/usr/bin/env python3
"""Template Theme Builder per le Case History: card (loop-item), archivio e singola.
Tutti i contenuti arrivano dai campi ACF (gruppo "Case History – dettagli") e dalla tassonomia `area`
tramite tag dinamici di Elementor Pro. Nessun campo per nome o logo del cliente.
Uso: python3 -I gen_cases.py <ID_template_loop_item>   ->  build/cases/*.json"""
import json, os, sys, urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_site as g  # noqa: E402  (helper condivisi: C, W, gl, typo, sp, gap, px, link, btn, txt, rid)

KEYS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cases_acf_keys.json")))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cases")
os.makedirs(OUT, exist_ok=True)
LOOP_ID = sys.argv[1] if len(sys.argv) > 1 else "0"
GRID_ID = "c4a5e01"  # id fisso del Loop Grid: il filtro tassonomia lo referenzia


def tag(name, settings=None):
    s = urllib.parse.quote(json.dumps(settings or {}, separators=(",", ":")))
    return f'[elementor-tag id="{g.rid()}" name="{name}" settings="{s}"]'


def acf(field):
    return tag("acf-text", {"key": f"{KEYS[field]}:{field}"})


def label(text=None, dyn=None, color="lt3green", size=12):
    st = {"title": text or "", "header_size": "div", **g.typo(size, 600, 2.5, True, 1.3), **g.gl(title_color=color)}
    if dyn:
        st["__dynamic__"] = {"title": dyn}
    return g.W("heading", st)


def heading(text, size, tag_="h2", color="lt3dark", tab=None, mob=None, dyn=None, link_dyn=None, cls=None):
    st = {"title": text or "", "header_size": tag_, **g.typo(size, 300, -1.2, False, 1.08), **g.gl(title_color=color)}
    if tab:
        st["typography_font_size_tablet"] = g.px(tab)
    if mob:
        st["typography_font_size_mobile"] = g.px(mob)
    dd = {}
    if dyn:
        dd["title"] = dyn
    if link_dyn:
        dd["link"] = link_dyn
    if dd:
        st["__dynamic__"] = dd
    if cls:
        st["_css_classes"] = cls
    return g.W("heading", st)


def small(dyn, color="lt3text2", size=14):
    return g.W("text-editor", {"editor": "", "__dynamic__": {"editor": dyn}, **g.typo(size, 400, 0, False, 1.5), **g.gl(text_color=color)})


def body(text, size=18, color="lt3text2", width=None, dyn=None):
    st = {"editor": f"<p>{text}</p>" if text else "", **g.typo(size, 400, 0, False, 1.6), **g.gl(text_color=color)}
    if dyn:
        st["__dynamic__"] = {"editor": dyn}
    if width:
        st.update({"_element_width": "initial", "_element_custom_width": g.px(width)})
    return g.W("text-editor", st)


def photo(dyn, cls, href_dyn=None, size="large"):
    st = {"image": {"url": "", "id": ""}, "image_size": size, "width": {"unit": "%", "size": 100},
          "_css_classes": cls, "__dynamic__": {"image": dyn}}
    if href_dyn:
        st["link_to"] = "custom"
        st["__dynamic__"]["link"] = href_dyn
    return g.W("image", st)


def row(children, gp=12, wrap=True, align="center"):
    return g.C(children, flex_direction="row", flex_wrap="wrap" if wrap else "nowrap", flex_align_items=align,
               flex_gap=g.gap(gp), padding=g.sp(0))


def col(children, gp=16, **kw):
    return g.C(children, flex_direction="column", flex_gap=g.gap(gp), padding=g.sp(0), **kw)


CSS = """<style>
.lt3-case-img{background:#E1E9E3;aspect-ratio:4/3;overflow:hidden}
.lt3-case-img img{width:100%;height:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.lt3-case-img .elementor-widget-container{height:100%}
.lt3-case-card{height:100%}
.lt3-cases .elementor-widget-html{display:none}
.lt3-pill .elementor-button{transition:background-color .25s,color .25s,border-color .25s}
body.post-type-archive-case_history:not(.tax-area) .lt3-pill-all .elementor-button,body.term-events .lt3-pill-events .elementor-button,body.term-communication .lt3-pill-communication .elementor-button,body.term-scientific .lt3-pill-scientific .elementor-button,body.term-global-care .lt3-pill-global-care .elementor-button{background:#175632;color:#fff;border-color:#175632}
</style>"""


def pill(text, href, slug):
    return g.W("button", {"text": text, "link": g.link(href), "size": "sm", "_css_classes": f"lt3-pill lt3-pill-{slug}",
                          "border_border": "solid", "border_width": {"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
                          "border_radius": {"unit": "px", "top": "999", "right": "999", "bottom": "999", "left": "999", "isLinked": True},
                          "text_padding": g.sp(12, 20), **g.typo(12, 600, 2, True, 1.2), "background_color": "rgba(0,0,0,0)",
                          "button_text_color": g.HEX["lt3dark"], "border_color": "rgba(23,86,50,.28)",
                          "button_background_hover_color": g.HEX["lt3green"], "hover_color": g.HEX["lt3white"],
                          "hover_border_color": g.HEX["lt3green"]})


def css_widget():
    return g.W("html", {"html": CSS})


# ---------------------------------------------------------------- card (loop-item)
def loop_item():
    card = g.C([
        photo(tag("post-featured-image", {"fallback": {"url": "", "id": ""}}), "lt3-case-img", tag("post-url")),
        row([g.C([], width=g.px(10), min_height=g.px(10), background_background="classic", padding=g.sp(0),
                 **g.gl(background_color="lt3green")),
             label(dyn=tag("post-terms", {"taxonomy": "area", "separator": " · "}))], 12, False),
        heading("", 30, "h3", tab=26, mob=26, dyn=tag("post-title"), link_dyn=tag("post-url")),
        row([small(acf("tipologia")), small(acf("luogo")), small(acf("anno"))], 14),
        g.btn("Leggi il caso", "#", False, "lt3white", "lt3green", "lt3green", "lt3green", "lt3white", (12, 22)),
    ], flex_direction="column", flex_gap=g.gap(16), padding=g.sp(0), css_classes="lt3-case-card")
    # il pulsante punta all'URL dell'articolo corrente
    btn = card["elements"][-1]
    btn["settings"]["__dynamic__"] = {"link": tag("post-url")}
    return [card]


# ---------------------------------------------------------------- archivio
def archive():
    hero = g.C([
        g.C([label(dyn=tag("archive-title", {"include_context": "no"}), color="lt3sage"),
             heading("Il metodo, raccontato dai progetti.", 64, "h1", "lt3white", 46, 36),
             body("Una selezione di lavori in cui eventi, comunicazione e area scientifica hanno collaborato. "
                  "Lavoriamo con aziende farmaceutiche di primo livello: per riservatezza raccontiamo il lavoro svolto, non i committenti.",
                  18, "lt3sage", 640)],
            content_width="boxed", boxed_width=g.px(1280), flex_direction="column", flex_gap=g.gap(20),
            padding=g.sp(0), width={"unit": "%", "size": 100})],
        inner=False, flex_direction="column", padding=g.sp(168, 32, 96, 32), padding_mobile=g.sp(128, 20, 64, 20),
        background_background="classic", **g.gl(background_color="lt3dark"))

    pills = row([pill("Tutti", "/case-history/", "all")] +
                [pill(n, f"/area/{sl}/", sl) for n, sl in (("Events", "events"), ("Communication", "communication"),
                                                            ("Scientific", "scientific"), ("Global Care", "global-care"))], 10)
    grid = g.W("loop-grid", {"template_id": int(LOOP_ID), "_skin": "post", "columns": 3, "columns_tablet": 2,
                              "columns_mobile": 1, "post_query_post_type": "current_query",
                              "pagination_type": "numbers", "column_gap": g.px(32), "row_gap": g.px(48),
                              "enable_nothing_found_message": "yes",
                              "nothing_found_message_text": "Nessun progetto in questa area, per ora."})
    filt = pills
    listing = g.C([g.C([filt, grid, css_widget()], content_width="boxed", boxed_width=g.px(1280), flex_direction="column",
                       flex_gap=g.gap(48), padding=g.sp(0), width={"unit": "%", "size": 100})],
                  inner=False, flex_direction="column", css_classes="lt3-cases", padding=g.sp(96, 32), padding_mobile=g.sp(64, 20),
                  background_background="classic", **g.gl(background_color="lt3mist"))
    return [hero, listing, cta()]


def cta():
    return g.C([g.C([heading("Hai un progetto in mente?", 46, "h2", "lt3white", 34, 30),
                     g.btn("Parliamone", "/contatti/", False, "lt3white", "lt3dark", "lt3white", "lt3sage", "lt3dark", (16, 32))],
                    content_width="boxed", boxed_width=g.px(1280), flex_direction="column", flex_gap=g.gap(28), padding=g.sp(0),
                    width={"unit": "%", "size": 100})],
               inner=False, flex_direction="column", padding=g.sp(112, 32), padding_mobile=g.sp(72, 20),
               background_background="classic", **g.gl(background_color="lt3dark"))


# ---------------------------------------------------------------- singola
def single():
    def block(title, field):
        return col([label(title), body("", 20, "lt3dark", dyn=acf(field))], 12, width={"unit": "%", "size": 100})

    meta = row([col([label("Tipologia", size=11), small(acf("tipologia"), "lt3dark", 16)], 6),
                col([label("Luogo", size=11), small(acf("luogo"), "lt3dark", 16)], 6),
                col([label("Anno", size=11), small(acf("anno"), "lt3dark", 16)], 6),
                col([label("Partecipanti", size=11), small(tag("acf-number", {"key": f"{KEYS['partecipanti']}:partecipanti"}), "lt3dark", 16)], 6)],
               40, True, "flex-start")
    head = g.C([g.C([row([g.C([], width=g.px(10), min_height=g.px(10), background_background="classic", padding=g.sp(0),
                               **g.gl(background_color="lt3sage")),
                          label(dyn=tag("post-terms", {"taxonomy": "area", "separator": " · "}), color="lt3sage")], 12, False),
                     heading("", 64, "h1", "lt3white", 46, 34, dyn=tag("post-title"))],
                    content_width="boxed", boxed_width=g.px(1280), flex_direction="column", flex_gap=g.gap(20), padding=g.sp(0),
                    width={"unit": "%", "size": 100})],
               inner=False, flex_direction="column", padding=g.sp(168, 32, 96, 32), padding_mobile=g.sp(128, 20, 64, 20),
               background_background="classic", **g.gl(background_color="lt3dark"))
    gallery = row([photo(tag("acf-image", {"key": f"{KEYS[f'galleria_{i}']}:galleria_{i}"}), "lt3-case-img")
                   for i in (1, 2, 3)], 24, False)
    gallery["elements"] = [w for w in gallery["elements"]]
    content = g.C([g.C([photo(tag("post-featured-image", {"fallback": {"url": "", "id": ""}}), "lt3-case-img"), meta,
                        block("La sfida", "sfida"), block("Cosa abbiamo fatto", "cosa_abbiamo_fatto"),
                        block("Il risultato", "risultato"), gallery, css_widget()],
                       content_width="boxed", boxed_width=g.px(1280), flex_direction="column", flex_gap=g.gap(56),
                       padding=g.sp(0), width={"unit": "%", "size": 100})],
                  inner=False, flex_direction="column", padding=g.sp(96, 32), padding_mobile=g.sp(64, 20),
                  background_background="classic", **g.gl(background_color="lt3mist"))
    back = g.btn("Tutti i casi", "/case-history/", False, "lt3white", "lt3green", "lt3green", "lt3green", "lt3white", (14, 28))
    content["elements"][0]["elements"].append(back)
    return [head, content, cta()]


if __name__ == "__main__":
    for name, fn in (("loop-item", loop_item), ("archive", archive), ("single", single)):
        data = fn()
        p = os.path.join(OUT, name + ".json")
        with open(p, "w") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        json.loads(open(p).read())
        print(name, os.path.getsize(p), "bytes")
