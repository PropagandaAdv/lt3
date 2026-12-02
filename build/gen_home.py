#!/usr/bin/env python3
"""Home LT3 per Elementor (contenitori Flexbox). Output: build/home/*.json (una sezione per file).
Decisioni della call applicate: overlay verde più leggero, slide 03 con ospedale soleggiato (dissolvenza sopra il video),
posizionamento sui tre pilastri (logistica/eventi, comunicazione, progettazione scientifica), card che rimandano alle pagine.
Colori solo come globali del Kit. Font: ereditato dal Kit (Outfit)."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_site as g  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "home")
os.makedirs(OUT, exist_ok=True)
UP = "https://lt3.propagandaadv.com/wp-content/uploads/2026/12"
M = {  # Media Library dello staging
    "poster": (f"{UP}/lt3-hero-poster.webp", 18), "meso": (f"{UP}/lt3-hero-meso.webp", 87),
    "sun": (f"{UP}/lt3-hero-ospedale-soleggiato.webp", 90), "video": f"{UP}/lt3-hero-scrub.mp4",
    "events": (f"{UP}/lt3-anima-events-foyer.webp", 91), "comm": (f"{UP}/lt3-anima-communication-digitale.webp", 92),
    "sci": (f"{UP}/lt3-anima-scientific.webp", 20)}


def T(size, weight, ls=0, upper=False, lh=None, tab=None, mob=None, p="typography_"):
    s = {p + "typography": "custom", p + "font_weight": str(weight), p + "font_size": g.px(size)}
    if tab:
        s[p + "font_size_tablet"] = g.px(tab)
    if mob:
        s[p + "font_size_mobile"] = g.px(mob)
    if ls:
        s[p + "letter_spacing"] = g.px(ls)
    if upper:
        s[p + "text_transform"] = "uppercase"
    if lh:
        s[p + "line_height"] = {"unit": "em", "size": lh}
    return s


def label(text, color="lt3green", cls=None):
    st = {"title": text, "header_size": "div", **T(12, 600, 2.5, True, 1.3), **g.gl(title_color=color)}
    if cls:
        st["_css_classes"] = cls
    return g.W("heading", st)


def head(text, size, tag="h2", color="lt3dark", tab=None, mob=None, ls=-1.2, lh=1.08, cls=None):
    st = {"title": text, "header_size": tag, **T(size, 300, ls, False, lh, tab, mob), **g.gl(title_color=color)}
    if cls:
        st["_css_classes"] = cls
    return g.W("heading", st)


def para(html, size=18, color="lt3text2", weight=400, mob=None, width=None, cls=None, lh=1.6):
    st = {"editor": html, **T(size, weight, 0, False, lh, None, mob), **g.gl(text_color=color)}
    if width:
        st.update({"_element_width": "initial", "_element_custom_width": g.px(width)})
    if cls:
        st["_css_classes"] = cls
    return g.W("text-editor", st)


def col(children, gp=18, **kw):
    kw.setdefault("padding", g.sp(0))
    return g.C(children, flex_direction="column", flex_gap=g.gap(gp), **kw)


def rowc(children, gp=12, wrap=True, align="center", **kw):
    kw.setdefault("padding", g.sp(0))
    return g.C(children, flex_direction="row", flex_wrap="wrap" if wrap else "nowrap", flex_align_items=align,
               flex_gap=g.gap(gp), **kw)


def marker(color="lt3green", size=10):
    return g.C([], width=g.px(size), min_height=g.px(size), background_background="classic", padding=g.sp(0),
               **g.gl(background_color=color))


def linkbtn(text, href, color="lt3green"):
    return g.W("button", {"text": text, "link": g.link(href), "background_color": "rgba(0,0,0,0)",
                          "text_padding": g.sp(0), "border_border": "solid", "border_color": g.HEX[color],
                          "border_width": {"unit": "px", "top": "0", "right": "0", "bottom": "1", "left": "0", "isLinked": False},
                          "border_radius": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
                          **T(13, 600, 2, True, 1.2), **g.gl(button_text_color=color, hover_color="lt3sagehv")})


def section(css_id, children, bg, pt=144, pb=144, boxed=True, **kw):
    inner = g.C(children, content_width="boxed", boxed_width=g.px(1280), flex_direction="column", flex_gap=g.gap(72),
                padding=g.sp(0), width={"unit": "%", "size": 100}) if boxed else None
    st = {"css_id": css_id, "_element_id": css_id, "content_width": "full", "flex_direction": "column",
          "padding": g.sp(pt, 32, pb, 32), "padding_tablet": g.sp(112, 28), "padding_mobile": g.sp(72, 20),
          "background_background": "classic", **g.gl(background_color=bg), **kw}
    return {"id": g.rid(), "elType": "container", "isInner": False, "settings": st, "elements": [inner] if inner else children}


def lean(node):
    """Toglie i HEX già coperti da un globale del Kit e i flag isLinked: stesso risultato, JSON più corto."""
    if isinstance(node, list):
        return [lean(x) for x in node]
    if isinstance(node, dict):
        glob = node.get("__globals__") or {}
        out = {}
        for k, v in node.items():
            if k in glob and isinstance(v, str) and v.startswith("#"):
                continue
            if k == "isLinked":
                continue
            out[k] = lean(v)
        return out
    return node


def write(name, el):
    p = os.path.join(OUT, name + ".json")
    with open(p, "w") as f:
        json.dump([lean(el)], f, ensure_ascii=False, separators=(",", ":"))
    json.loads(open(p).read())
    print(name, os.path.getsize(p), "bytes")


# ---------------------------------------------------------------- HERO
HERO_CSS = """<style>
#sec-hero .lt3-stage{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden;align-self:flex-start;width:100%}
#sec-hero .lt3-stage>.elementor-widget-html{position:absolute;inset:0;margin:0;z-index:0}
#sec-hero .lt3-stage>.elementor-widget-html .elementor-widget-container{position:absolute;inset:0}
#sec-hero .lt3-media{position:absolute;inset:0;background:#0D2B19 url(__POSTER__) center/cover no-repeat}
#sec-hero .lt3-vid,#sec-hero .lt3-sun{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
#sec-hero .lt3-vid{opacity:0;transition:opacity .6s}
#sec-hero .lt3-media.ok .lt3-vid{opacity:1}
#sec-hero .lt3-sun{opacity:0;will-change:opacity,transform}
#sec-hero .lt3-scrim{position:absolute;inset:0;opacity:0;transition:opacity .6s;background:linear-gradient(90deg,rgba(13,43,25,.7) 0%,rgba(13,43,25,.42) 36%,rgba(13,43,25,0) 64%),linear-gradient(0deg,rgba(13,43,25,.4) 0%,rgba(13,43,25,0) 38%)}
#sec-hero .lt3-load{position:absolute;left:0;right:0;bottom:0;height:2px;background:rgba(169,199,176,.25);transition:opacity .6s}
#sec-hero .lt3-load i{display:block;height:100%;width:0;background:#A9C7B0}
#sec-hero .lt3-hint{position:absolute;left:50%;bottom:28px;transform:translateX(-50%);font:600 11px/1 Outfit,sans-serif;letter-spacing:.3em;color:#F2F6F3;transition:opacity .4s}
#sec-hero .lt3-cap{position:absolute;left:clamp(24px,6vw,96px);bottom:13vh;max-width:min(560px,40vw);opacity:0;transform:translateY(28px);transition:opacity .7s ease,transform .7s ease;pointer-events:none;z-index:2;text-shadow:0 1px 14px rgba(13,43,25,.45)}
#sec-hero .lt3-cap.on{opacity:1;transform:none;pointer-events:auto}
#sec-hero .lt3-payoff{max-width:min(720px,52vw)}
@media (max-width:1024px),(prefers-reduced-motion:reduce){
#sec-hero{min-height:0!important}
#sec-hero .lt3-stage{position:static;height:auto;overflow:visible;display:flex;flex-direction:column}
#sec-hero .lt3-stage>.elementor-widget-html{display:none}
#sec-hero .lt3-cap,#sec-hero .lt3-payoff{position:relative;left:auto;bottom:auto;max-width:none;width:100%;opacity:1;transform:none;pointer-events:auto;min-height:92svh;justify-content:flex-end;padding:120px 24px 56px;box-sizing:border-box;transition:none}
#sec-hero .lt3-cap-1{background:linear-gradient(180deg,rgba(13,43,25,.12),rgba(13,43,25,.78)),url(__POSTER__) center/cover}
#sec-hero .lt3-cap-2{background:linear-gradient(180deg,rgba(13,43,25,.12),rgba(13,43,25,.78)),url(__MESO__) center/cover}
#sec-hero .lt3-cap-3{background:linear-gradient(180deg,rgba(13,43,25,.1),rgba(13,43,25,.78)),url(__SUN__) center/cover}
#sec-hero .lt3-payoff{background:#0D2B19;min-height:0;padding:72px 24px 88px}
}
</style>"""

HERO_JS = r"""<script>
document.addEventListener('DOMContentLoaded',function(){
var root=document.getElementById('sec-hero');if(!root)return;
if(matchMedia('(max-width:1024px),(prefers-reduced-motion:reduce)').matches)return;
var v=root.querySelector('.lt3-vid'),sun=root.querySelector('.lt3-sun'),bar=root.querySelector('.lt3-load i'),media=root.querySelector('.lt3-media'),scrim=root.querySelector('.lt3-scrim'),hint=root.querySelector('.lt3-hint');
var caps=[].slice.call(root.querySelectorAll('.lt3-cap'));
var B=[[0,.30],[.33,.60],[.66,.86],[.90,1.01]],MP=[[0,0],[.30,5.4],[.62,12.2],[.88,15.125],[1,15.125]];
var tgt=0,cur=0,dur=0,seeking=false,ready=false,last=0,raf=0,shown=-2;
function clamp(x){return x<0?0:x>1?1:x}
function vt(p){for(var i=1;i<MP.length;i++){if(p<=MP[i][0]){var a=MP[i-1],b=MP[i];return a[1]+(b[1]-a[1])*((p-a[0])/(b[0]-a[0]))}}return MP[MP.length-1][1]}
function prog(){var h=root.offsetHeight-innerHeight*1.4;return h>0?clamp(-root.getBoundingClientRect().top/h):0}
function bands(p){var k=-1;for(var i=0;i<B.length;i++){if(p>=B[i][0]&&p<B[i][1]){k=i;break}}
if(k!==shown){shown=k;caps.forEach(function(c,i){c.classList.toggle('on',i===k)});scrim.style.opacity=k<0?0:(k===3?.7:1)}
sun.style.opacity=clamp((p-.58)/.07);sun.style.transform='scale('+(1+.06*clamp((p-.58)/.42))+')';
hint.style.opacity=p<.02?1:0}
function frame(t){raf=0;var dt=Math.min(.1,((t-last)/1000)||.016);last=t;
tgt=prog();cur+=(tgt-cur)*(1-Math.exp(-dt*9));if(Math.abs(tgt-cur)<.0004)cur=tgt;
bands(tgt);
if(ready&&!seeking){var want=Math.min(vt(cur),dur-.02);if(Math.abs(v.currentTime-want)>.012){seeking=true;v.currentTime=want}}
if(Math.abs(tgt-cur)>.0004||seeking)raf=requestAnimationFrame(frame)}
function kick(){if(!raf){last=performance.now();raf=requestAnimationFrame(frame)}}
addEventListener('scroll',kick,{passive:true});addEventListener('resize',kick);
v.addEventListener('seeked',function(){seeking=false;kick()});
function done(){bar.parentNode.style.opacity=0}
var x=new XMLHttpRequest();x.open('GET','__VIDEO__');x.responseType='blob';
x.onprogress=function(e){if(e.lengthComputable)bar.style.width=(e.loaded/e.total*100)+'%'};
x.onload=function(){if(x.status<200||x.status>=300)return done();v.src=URL.createObjectURL(x.response);
v.addEventListener('loadedmetadata',function(){dur=v.duration;ready=true;media.classList.add('ok');done();kick()},{once:true});v.load()};
x.onerror=done;x.send();
bands(0);kick()});
</script>"""


def hero():
    css = HERO_CSS.replace("__POSTER__", M["poster"][0]).replace("__MESO__", M["meso"][0]).replace("__SUN__", M["sun"][0])
    css = "".join(l.strip() for l in css.splitlines())
    html = (css + '<div class="lt3-media"><video class="lt3-vid" muted playsinline preload="auto" aria-hidden="true"></video>'
            f'<img class="lt3-sun" src="{M["sun"][0]}" alt="" aria-hidden="true" width="1920" height="1086" decoding="async">'
            '<div class="lt3-scrim"></div><div class="lt3-load" aria-hidden="true"><i></i></div>'
            '<div class="lt3-hint" aria-hidden="true">SCORRI</div></div>' + "".join(l.strip() for l in HERO_JS.replace("__VIDEO__", M["video"]).splitlines()))

    def cap(n, lab, body):
        return col([label(lab, "lt3sage"), para(f"<p>{body}</p>", 19, "lt3white", 300, 17, None, None, 1.55)],
                   css_classes=f"lt3-cap lt3-cap-{n}")

    caps = [cap(1, "01 — La cura nasce nel dettaglio",
                "Ogni decisione terapeutica e ogni gesto clinico richiedono certezze. Non facciamo semplice divulgazione: costruiamo le basi per rendere quel singolo momento di cura più sicuro, efficace e aggiornato."),
            cap(2, "02 — La conoscenza diventa metodo",
                "Dietro ogni competenza c'è un percorso strutturato. Con il nostro Comitato Scientifico progettiamo esperienze di apprendimento — residenziali, FAD e sul campo — che trasformano le più recenti evidenze della letteratura in protocolli applicabili sul lavoro."),
            cap(3, "03 — La garanzia istituzionale",
                "Eventi e comunicazione valgono di più quando poggiano su una progettazione scientifica solida. Come Provider accreditato AGENAS, LT3 può erogare crediti ECM e rendiconta direttamente a Co.Ge.A.P.S., con piena conformità normativa.")]
    btns = g.C([g.btn("Progettiamo il tuo prossimo evento", "/contatti/", False, "lt3white", "lt3dark", "lt3white", "lt3sage", "lt3dark", (16, 32)),
                g.btn("Scopri il metodo", "/metodo/", False, "lt3dark", "lt3white", "lt3sage", "lt3sage", "lt3dark", (16, 32))],
               flex_direction="row", flex_direction_mobile="column", flex_wrap="wrap", flex_gap=g.gap(14), padding=g.sp(8, 0, 0, 0))
    payoff = col([head("Dal gesto del singolo alla salute di tutti: progettiamo eventi scientifici, comunicazione e formazione per il mondo Pharma.",
                       42, "h2", "lt3white", 30, 26, -1.0, 1.12), btns], 28, css_classes="lt3-cap lt3-payoff")
    stage = g.C([g.W("html", {"html": html})] + caps + [payoff], css_classes="lt3-stage", flex_direction="column",
                padding=g.sp(0), min_height={"unit": "vh", "size": 100})
    st = {"css_id": "sec-hero", "_element_id": "sec-hero", "content_width": "full", "flex_direction": "column",
          "flex_gap": g.gap(0), "padding": g.sp(0), "min_height": {"unit": "vh", "size": 700},
          "min_height_tablet": {"unit": "px", "size": 0}, "min_height_mobile": {"unit": "px", "size": 0},
          "background_background": "classic", **g.gl(background_color="lt3dark")}
    return {"id": g.rid(), "elType": "container", "isInner": False, "settings": st, "elements": [stage]}


# ---------------------------------------------------------------- TRE ANIME
def anime():
    def card(n, name, key, alt, body, offset, href):
        pic = {"image": {"url": M[key][0], "id": M[key][1], "alt": alt}, "image_size": "full", "width": {"unit": "%", "size": 100},
               "image_border_radius": {"unit": "px", "top": "2", "right": "2", "bottom": "2", "left": "2", "isLinked": True},
               "link_to": "custom", "link": g.link(href)}
        return col([g.W("image", pic), rowc([marker(), label(f"{n} — {name}")], 12, False),
                    head(name, 44, "h3", "lt3dark", 36, 34, -1.0, 1.05), para(f"<p>{body}</p>", 18, "lt3text2", 400, 16),
                    linkbtn(f"Scopri {name}", href)], 18,
                   width={"unit": "%", "size": 31.5}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100},
                   padding=g.sp(offset, 0, 0, 0), padding_tablet=g.sp(0))
    top = col([label("Le tre anime di LT3"), head("Eventi, comunicazione, scienza. Un solo metodo.", 64, "h2", "lt3dark", 46, 36, -1.8, 1.04),
               para("<p>Ogni anima lavora da sola o insieme alle altre: è Global Care, dall'idea alla chiusura dell'evento.</p>", 18, "lt3text2", 400, 16, 640)])
    cards = g.C([card("01", "Events", "events", "Foyer luminoso di un centro congressi con grandi vetrate, piante verdi e partecipanti sfocati in movimento",
                      "Congressi, residenziali, convention e format esperienziali, dall'ideazione alla logistica fino alla chiusura.", 0, "/events/"),
                 card("02", "Communication", "comm", "Scrivania luminosa con laptop e tablet che mostrano impaginati editoriali e grafici",
                      "Comunicazione scientifica e di marca per il Pharma: materiali medico-scientifici, campagne di prodotto, progetti editoriali e digitali.", 80, "/communication/"),
                 card("03", "Scientific", "sci", "Biblioteca scientifica con tavolo di lettura e lampada verde",
                      "Progettazione scientifica, Comitato Scientifico indipendente e alta formazione. Crediti ECM come Provider accreditato AGENAS.", 160, "/scientific/")],
                flex_direction="row", flex_direction_tablet="column", flex_direction_mobile="column", flex_justify_content="space-between",
                flex_align_items="flex-start", flex_gap=g.gap(32), padding=g.sp(0))
    return section("sec-anime", [top, cards], "lt3mist")


# ---------------------------------------------------------------- METODO
def metodo():
    pillars = ["Provider accreditato AGENAS", "Comitato Scientifico indipendente", "Rendicontazione a Co.Ge.A.P.S.", "Conformità normativa"]
    pill = [rowc([marker("lt3sage"), head(p, 22, "h3", "lt3white", 20, 19, -0.2, 1.2)], 16, False, padding=g.sp(18, 0),
                 border_border="solid", border_width={"unit": "px", "top": "0", "right": "0", "bottom": "1", "left": "0", "isLinked": False},
                 border_color="rgba(169,199,176,.28)") for p in pillars]
    left = col([label("Il metodo", "lt3sage"),
                head("Logistica, comunicazione e area scientifica lavorano insieme su ogni progetto: è Global Care.", 46, "h2", "lt3white", 34, 30, -1.2, 1.1),
                g.btn("Scopri il metodo", "/metodo/", False, "lt3white", "lt3dark", "lt3white", "lt3sage", "lt3dark", (16, 32))], 22,
               width={"unit": "%", "size": 52}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100})
    right = col(pill, 0, width={"unit": "%", "size": 40}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100})
    top = g.C([left, right], flex_direction="row", flex_direction_tablet="column", flex_direction_mobile="column",
              flex_justify_content="space-between", flex_gap=g.gap(56), padding=g.sp(0))

    def counter(n, title):
        st = {"starting_number": 0, "ending_number": n, "duration": 1800, "thousand_separator": "yes", "thousand_separator_char": ".",
              "title": title, "number_color": g.HEX["lt3sage"], "title_color": g.HEX["lt3white"],
              "__globals__": {"number_color": "globals/colors?id=lt3sage", "title_color": "globals/colors?id=lt3white"},
              **T(64, 300, -1.5, False, 1.0, 52, 44, "typography_number_"), **T(15, 400, 0, False, 1.4, None, 14, "typography_title_")}
        return col([g.W("counter", st)], 0, width={"unit": "%", "size": 23.5}, width_tablet={"unit": "%", "size": 48}, width_mobile={"unit": "%", "size": 100},
                   padding=g.sp(28, 0, 0, 0), border_border="solid",
                   border_width={"unit": "px", "top": "1", "right": "0", "bottom": "0", "left": "0", "isLinked": False}, border_color="rgba(169,199,176,.3)")
    nums = g.C([counter(23, "anni di attività"), counter(330, "eventi l'anno (media degli ultimi 3 anni)"),
                counter(6668, "medici ai corsi ECM l'anno (media degli ultimi 3 anni)"), counter(11396, "partecipanti agli eventi nell'ultimo anno")],
               flex_direction="row", flex_direction_mobile="column", flex_wrap="wrap", flex_justify_content="space-between",
               flex_gap=g.gap(32), padding=g.sp(0))

    def step(n, name):
        return col([label(n, "lt3sage"), head(name, 26, "h3", "lt3white", 22, 22, -0.4, 1.15)], 14,
                   width={"unit": "%", "size": 23.5}, width_tablet={"unit": "%", "size": 48}, width_mobile={"unit": "%", "size": 100},
                   padding=g.sp(24, 0, 0, 0), border_border="solid",
                   border_width={"unit": "px", "top": "1", "right": "0", "bottom": "0", "left": "0", "isLinked": False}, border_color="rgba(169,199,176,.3)")
    steps = g.C([step("01", "Brief"), step("02", "Progetto scientifico"), step("03", "Evento o esperienza"), step("04", "Accreditamento e report")],
                flex_direction="row", flex_direction_mobile="column", flex_wrap="wrap", flex_justify_content="space-between",
                flex_gap=g.gap(32), padding=g.sp(0))
    return section("sec-metodo", [top, nums, steps], "lt3dark")


# ---------------------------------------------------------------- CONTATTI (invito)
def contatti():
    left = col([label("Contatti"), head("Raccontaci il tuo progetto.", 60, "h2", "lt3dark", 44, 36, -1.6, 1.04)], 22,
               width={"unit": "%", "size": 50}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100})
    right = col([rowc([marker(), para("<p><strong>LT3 S.r.l.</strong><br>Via Regina, 61<br>22012 Cernobbio (CO)</p>", 18, "lt3dark", 400, 16)], 14, False, "flex-start"),
                 rowc([marker(), para('<p><a href="tel:+39031511626" style="color:inherit">+39 031 511626</a></p>', 18, "lt3dark", 400, 16)], 14, False, "flex-start"),
                 g.btn("Scrivici", "/contatti/", False, "lt3green", "lt3white", "lt3sage", "lt3dark", "lt3white", (16, 32))], 22,
                width={"unit": "%", "size": 40}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100})
    row = g.C([left, right], flex_direction="row", flex_direction_tablet="column", flex_direction_mobile="column",
              flex_justify_content="space-between", flex_align_items="flex-start", flex_gap=g.gap(56), padding=g.sp(0))
    return section("sec-contatti", [row], "lt3mist", 112, 112)


if __name__ == "__main__":
    for name, fn in (("hero", hero), ("anime", anime), ("metodo", metodo), ("contatti", contatti)):
        write(name, fn())
