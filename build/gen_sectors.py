#!/usr/bin/env python3
"""Pagine dei tre settori (Events, Communication, Scientific) con struttura comune:
testata, servizi, [blocchi extra Scientific], approccio, case history correlate (Loop Grid per area), FAQ (Accordion con schema FAQPage), CTA.
Tipografia dal Kit (H1–H4, testo, pulsanti) e classi riutilizzabili dal CSS del sito (lt3-label, lt3-lead, lt3-copy, lt3-btn-*, lt3-grid*, lt3-svc, lt3-faq).
Copy: proposta per il cliente. Solo fatti verificati (AGENAS, Co.Ge.A.P.S., Comitato Scientifico, KPI del prototipo); il resto è segnaposto [DA FORNIRE LT3: ...].
Uso: python3 -I gen_sectors.py   ->  build/sectors/<slug>.json e cta.json"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_site as g   # noqa: E402
import gen_home as h   # noqa: E402  (lean)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sectors")
os.makedirs(OUT, exist_ok=True)
UP = "https://lt3.propagandaadv.com/wp-content/uploads/2026/12"
TERM = {"events": 6, "communication": 7, "scientific": 8}
HERO = {"events": (f"{UP}/lt3-testata-events-sala-congressuale.webp", 108),
        "communication": (f"{UP}/lt3-testata-communication-studio.webp", 109),
        "scientific": (f"{UP}/lt3-testata-scientific-simulazione.webp", 110)}
SIM = (f"{UP}/lt3-simulazione-modello-anatomico.webp", 111)


# ---------------------------------------------------------------- elementi base (lean: la tipografia è nel Kit e nelle classi)
def L(text, color="lt3green"):
    return g.W("heading", {"title": text, "header_size": "div", "_css_classes": "lt3-label", **g.gl(title_color=color)})


def H(text, tag="h2", color="lt3dark", cls=None):
    st = {"title": text, "header_size": tag, **g.gl(title_color=color)}
    if cls:
        st["_css_classes"] = cls
    return g.W("heading", st)


def P(html, cls="lt3-copy", color="lt3text2"):
    return g.W("text-editor", {"editor": html, "_css_classes": cls, **g.gl(text_color=color)})


def B(text, href, cls=""):
    st = {"text": text, "link": g.link(href)}
    if cls:
        st["_css_classes"] = cls
    return g.W("button", st)


def col(children, gp=18, **kw):
    kw.setdefault("padding", g.sp(0))
    return g.C(children, flex_direction="column", flex_gap=g.gap(gp), **kw)


def row(children, gp=16, **kw):
    kw.setdefault("padding", g.sp(0))
    kw.setdefault("flex_align_items", "center")
    return g.C(children, flex_direction="row", flex_wrap="wrap", flex_gap=g.gap(gp), **kw)


def sec(children, bg, pt=120, pb=120, gp=56, **kw):
    inner = g.C(children, content_width="boxed", boxed_width=g.px(1280), flex_direction="column", flex_gap=g.gap(gp),
                padding=g.sp(0), width={"unit": "%", "size": 100})
    st = {"content_width": "full", "flex_direction": "column", "padding": g.sp(pt, 32, pb, 32),
          "padding_tablet": g.sp(96, 28), "padding_mobile": g.sp(64, 20), "background_background": "classic",
          **g.gl(background_color=bg), **kw}
    return {"id": g.rid(), "elType": "container", "isInner": False, "settings": st, "elements": [inner]}


def svc(n, title, text, dark=False):
    return col([L(n, "lt3sage" if dark else "lt3green"), H(title, "h3", "lt3white" if dark else "lt3dark", "lt3-h3s"),
                P(f"<p>{text}</p>", "lt3-copy", "lt3sage" if dark else "lt3text2")], 14,
               css_classes="lt3-svc-dark" if dark else "lt3-svc")


def grid(items, n=2):
    return g.C(items, flex_direction="column", css_classes=f"lt3-grid{n}", padding=g.sp(0))


# ---------------------------------------------------------------- sezioni
def hero(slug, label, title, lead):
    url, mid = HERO[slug]
    inner = g.C([L(label, "lt3sage"), H(title, "h1", "lt3white"), P(f"<p>{lead}</p>", "lt3-lead", "lt3sage"),
                 row([B("Progettiamo con noi", "/contatti/", "lt3-btn-white"), B("Scopri il metodo", "/metodo/", "lt3-btn-line")], 14)],
                content_width="boxed", boxed_width=g.px(1280), flex_direction="column", flex_gap=g.gap(24), padding=g.sp(0),
                width={"unit": "%", "size": 100})
    st = {"content_width": "full", "flex_direction": "column", "css_classes": "lt3-pagehero",
          "padding": g.sp(176, 32, 112, 32), "padding_tablet": g.sp(144, 28, 88, 28), "padding_mobile": g.sp(120, 20, 64, 20),
          "background_background": "classic", "background_image": {"url": url, "id": mid}, "background_position": "center center",
          "background_size": "cover", "background_overlay_background": "gradient",
          "background_overlay_color": "rgba(13,43,25,.74)", "background_overlay_color_b": "rgba(13,43,25,.12)",
          "background_overlay_gradient_angle": {"unit": "deg", "size": 90}, "background_overlay_color_stop": {"unit": "%", "size": 0},
          "background_overlay_color_b_stop": {"unit": "%", "size": 78}, "min_height": {"unit": "vh", "size": 62},
          "flex_justify_content": "flex-end", **g.gl(background_color="lt3dark")}
    return {"id": g.rid(), "elType": "container", "isInner": False, "settings": st, "elements": [inner]}


def services(label, title, items, n=2):
    return sec([col([L(label), H(title, "h2")], 16),
                grid([svc(f"0{i}", t, d) for i, (t, d) in enumerate(items, 1)], n)], "lt3mist")


def approach(text):
    return sec([g.C([col([L("Il metodo", "lt3sage"), H("Un unico metodo: Global Care.", "h2", "lt3white")], 16,
                         width={"unit": "%", "size": 46}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100}),
                     col([P(f"<p>{text}</p>", "lt3-copy", "lt3sage"), B("Scopri il metodo", "/metodo/", "lt3-btn-line")], 24,
                         width={"unit": "%", "size": 46}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100})],
                    flex_direction="row", flex_direction_tablet="column", flex_direction_mobile="column",
                    flex_justify_content="space-between", flex_gap=g.gap(48), padding=g.sp(0))], "lt3dark", 112, 112)


def cases(slug, name):
    grid_w = g.W("loop-grid", {"template_id": 79, "_skin": "post", "columns": 3, "columns_tablet": 2, "columns_mobile": 1,
                                "posts_per_page": 3, "post_query_post_type": "case_history", "post_query_include": ["terms"],
                                "post_query_include_term_ids": [TERM[slug]], "column_gap": g.px(32), "row_gap": g.px(48)})
    return sec([row([col([L("Case History"), H("Progetti recenti", "h2")], 16), B("Tutti i casi dell'area", f"/area/{slug}/", "lt3-link")], 24,
                    flex_justify_content="space-between", flex_align_items="flex-end"), grid_w], "lt3mist", 112, 112)


def faq(items):
    tabs = [{"_id": g.rid(), "tab_title": q, "tab_content": f"<p>{a}</p>"} for q, a in items]
    acc = g.W("accordion", {"tabs": tabs, "title_html_tag": "h3", "faq_schema": "yes", "icon_align": "right", "_css_classes": "lt3-faq",
                            "selected_icon": {"value": "fas fa-plus", "library": "fa-solid"},
                            "selected_active_icon": {"value": "fas fa-minus", "library": "fa-solid"}})
    return sec([col([L("Domande frequenti"), H("Le domande che ci fanno più spesso.", "h2")], 16), acc], "lt3mist", 112, 128)


def cta():
    return sec([col([H("Hai un progetto in mente?", "h2", "lt3white"), B("Parliamone", "/contatti/", "lt3-btn-white")], 28)], "lt3dark", 112, 112)


# ---------------------------------------------------------------- contenuti
PAGES = {
    "events": dict(
        label="Events", name="Events",
        title="Eventi scientifici, dall'ideazione alla chiusura.",
        lead="Congressi medico-scientifici, residenziali, convention e format esperienziali per il mondo Pharma: seguiamo ogni evento dall'ideazione alla logistica, fino alla chiusura.",
        svc_label="Cosa facciamo", svc_title="Quattro formati, una sola cura del dettaglio.",
        services=[("Congressi medico-scientifici", "Dalla struttura del programma all'accoglienza dei partecipanti."),
                  ("Residenziali", "Eventi di più giorni, pensati per il confronto e l'approfondimento."),
                  ("Convention", "Momenti di incontro per aziende e team, costruiti attorno al messaggio."),
                  ("Format esperienziali", "Idee e formati nuovi per coinvolgere il pubblico in modo diverso.")],
        approach="Ogni evento nasce da un brief condiviso e da un progetto scientifico. Logistica, comunicazione e contenuti lavorano insieme dall'idea alla chiusura.",
        faq=[("Che tipi di eventi progettate?", "Congressi medico-scientifici, residenziali, convention e format esperienziali, per aziende del settore farmaceutico."),
             ("Vi occupate anche della logistica?", "Sì. Seguiamo l'evento dall'ideazione alla logistica fino alla chiusura."),
             ("Un evento può prevedere crediti ECM?", "Sì, quando il programma lo richiede: LT3 è Provider accreditato AGENAS e la progettazione scientifica può erogare crediti ECM."),
             ("Quanti eventi realizzate?", "In media 330 eventi l'anno negli ultimi tre anni, con 11.396 partecipanti nell'ultimo anno."),
             ("Come si inizia?", "Con un brief: raccontateci obiettivi, pubblico e tempi dalla pagina Contatti o chiamando il +39 031 511626.")]),
    "communication": dict(
        label="Communication", name="Communication",
        title="Comunicazione scientifica e di marca per il Pharma.",
        lead="Materiali medico-scientifici, campagne di prodotto, progetti editoriali e digitali: contenuti accurati nel merito e chiari nella forma.",
        svc_label="Cosa facciamo", svc_title="Contenuti per ogni canale, dallo stesso progetto.",
        services=[("Materiali medico-scientifici", "Contenuti accurati per informare e formare i professionisti della salute."),
                  ("Campagne di prodotto", "Messaggi di marca coerenti, costruiti insieme all'area scientifica."),
                  ("Progetti editoriali", "Pubblicazioni e percorsi di contenuto con un filo conduttore chiaro."),
                  ("Progetti digitali", "Contenuti pensati per il web e per i canali digitali.")],
        approach="La comunicazione è progettata insieme alla parte scientifica e agli eventi: lo stesso messaggio, coerente su ogni canale.",
        faq=[("Che cosa comprende la comunicazione di LT3?", "Materiali medico-scientifici, campagne di prodotto, progetti editoriali e progetti digitali per il mondo Pharma."),
             ("Chi cura la parte scientifica dei contenuti?", "La comunicazione è progettata insieme all'area scientifica di LT3, che opera con un Comitato Scientifico indipendente."),
             ("La comunicazione può accompagnare un evento?", "Sì. Comunicazione, eventi e area scientifica lavorano sullo stesso progetto: è il metodo Global Care."),
             ("Come si avvia un progetto?", "Con un brief: scriveteci dalla pagina Contatti o chiamate il +39 031 511626.")]),
    "scientific": dict(
        label="Scientific", name="Scientific",
        title="Progettazione scientifica e alta formazione.",
        lead="Provider accreditato AGENAS, con un Comitato Scientifico indipendente. Progettiamo percorsi di formazione residenziali, FAD e sul campo, e ne curiamo accreditamento e rendicontazione a Co.Ge.A.P.S.",
        svc_label="Cosa facciamo", svc_title="Dalla progettazione alla rendicontazione.",
        services=[("Progettazione scientifica", "Percorsi costruiti sulle più recenti evidenze della letteratura, con il Comitato Scientifico."),
                  ("Accreditamento e rendicontazione", "Crediti ECM come Provider accreditato AGENAS, con rendicontazione diretta a Co.Ge.A.P.S."),
                  ("Formazione residenziale, FAD e sul campo", "Modalità diverse, per portare l'apprendimento dove serve."),
                  ("Alta formazione", "Corsi di simulazione hands-on e percorsi blended.")],
        approach="La progettazione scientifica è il cuore di ogni progetto: dà solidità agli eventi, ai contenuti e ai percorsi di formazione, e può erogare crediti ECM.",
        faq=[("LT3 può erogare crediti ECM?", "Sì: LT3 è Provider accreditato AGENAS e rendiconta direttamente a Co.Ge.A.P.S."),
             ("Chi garantisce l'indipendenza scientifica?", "Il Comitato Scientifico indipendente di LT3."),
             ("Quali modalità formative proponete?", "Formazione residenziale, FAD e sul campo, oltre all'alta formazione con simulazione hands-on e corsi blended."),
             ("Che cos'è la simulazione hands-on?", "Corsi pratici su manichini e preparati anatomici, per esercitare il gesto clinico in un contesto controllato."),
             ("Dove si svolgono i corsi di simulazione?", "[DA FORNIRE LT3: location e centri partner di simulazione]"),
             ("Dove si accreditano e si seguono i corsi?", "I corsi ECM sono gestiti sulla piattaforma Ippocrates, raggiungibile da lt3cm.it.")]),
}


def scientific_extra():
    alta = sec([col([L("Alta formazione"), H("Simulazione e corsi blended.", "h2")], 16),
                grid([svc("01", "Simulazione hands-on", "Si esercita il gesto clinico in un contesto controllato, su manichini e preparati anatomici."),
                      svc("02", "Corsi blended", "Un percorso che combina formazione a distanza e pratica in presenza, per portare l'apprendimento sul lavoro.")], 2)],
               "lt3white", 112, 112)
    pic = g.W("image", {"image": {"url": SIM[0], "id": SIM[1], "alt": "Mani guantate che reggono un modello anatomico del cuore, con uno stetoscopio su un telo verde in un laboratorio di simulazione"},
                        "image_size": "full", "width": {"unit": "%", "size": 100},
                        "image_border_radius": {"unit": "px", "top": "2", "right": "2", "bottom": "2", "left": "2"}})
    sim = sec([g.C([col([pic], 0, width={"unit": "%", "size": 46}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100}),
                    col([L("Simulazione"), H("Dove facciamo simulazione.", "h2"),
                         P("<p>[DA FORNIRE LT3: elenco delle location e dei centri partner dove LT3 realizza i corsi di simulazione]</p>", "lt3-copy", "lt3text2")], 20,
                        width={"unit": "%", "size": 46}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100})],
                   flex_direction="row", flex_direction_tablet="column", flex_direction_mobile="column", flex_align_items="center",
                   flex_justify_content="space-between", flex_gap=g.gap(48), padding=g.sp(0))], "lt3mist", 112, 112)
    return [alta, sim]


def write(name, els):
    p = os.path.join(OUT, name + ".json")
    with open(p, "w") as f:
        json.dump(h.lean(els), f, ensure_ascii=False, separators=(",", ":"))
    json.loads(open(p).read())
    print(name, os.path.getsize(p), "bytes")


if __name__ == "__main__":
    for slug, d in PAGES.items():
        els = [hero(slug, d["label"], d["title"], d["lead"]), services(d["svc_label"], d["svc_title"], d["services"])]
        if slug == "scientific":
            els += scientific_extra()
        els += [approach(d["approach"]), cases(slug, d["name"]), faq(d["faq"])]
        write(slug, els)
    write("cta", [cta()])
