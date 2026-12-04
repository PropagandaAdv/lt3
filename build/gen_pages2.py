#!/usr/bin/env python3
"""Pagine Metodo (Global Care) e Chi siamo. Stessi componenti delle pagine dei settori (gen_sectors).
Copy: proposta per il cliente; fatti verificati (AGENAS, Co.Ge.A.P.S., Comitato Scientifico, KPI del prototipo, P.IVA/sede/Meduspace da lt3.it)
e segnaposto [DA FORNIRE LT3: ...] per ciò che manca (storia, documenti 231).
Uso: python3 -I gen_pages2.py  ->  build/pages2/metodo.json, chi-siamo.json"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_site as g      # noqa: E402
import gen_sectors as s   # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages2")
os.makedirs(OUT, exist_ok=True)
UP = s.UP
s.HERO["metodo"] = (f"{UP}/lt3-hero-meso.webp", 87)
s.HERO["chi-siamo"] = (f"{UP}/lt3-hero-poster.webp", 18)
s.TERM["global-care"] = 9
MEDU = (f"{UP}/member-of-meduspace.png", 17)


def link_svc(n, title, text, href, label):
    c = s.svc(n, title, text)
    c["elements"].append(s.B(label, href, "lt3-link"))
    return c


def counters(dark=False):
    def one(n, title):
        st = {"starting_number": 0, "ending_number": n, "duration": 1800, "thousand_separator": "yes", "thousand_separator_char": ".", "title": title}
        return s.col([g.W("counter", st)], 0, css_classes="lt3-svc-dark" if dark else "lt3-svc")
    return s.grid([one(23, "anni di attività"), one(330, "eventi l'anno (media degli ultimi 3 anni)"),
                   one(6668, "medici ai corsi ECM l'anno (media degli ultimi 3 anni)"), one(11396, "partecipanti agli eventi nell'ultimo anno")], 2)


def metodo():
    three = s.sec([s.col([s.L("Come funziona"), s.H("Tre competenze che lavorano insieme.", "h2"),
                          s.P("<p>Su ogni progetto, logistica, comunicazione e area scientifica collaborano dall'inizio: è questo che chiamiamo Global Care. "
                              "Ogni competenza può anche lavorare da sola.</p>", "lt3-lead", "lt3text2")], 16),
                   s.grid([link_svc("01", "Gestione logistica ed eventi", "Congressi, residenziali, convention e format esperienziali, dall'ideazione alla chiusura.", "/events/", "Scopri Events"),
                           link_svc("02", "Comunicazione", "Comunicazione scientifica e di marca per il Pharma, su ogni canale.", "/communication/", "Scopri Communication"),
                           link_svc("03", "Progettazione scientifica", "Percorsi e contenuti costruiti con il Comitato Scientifico, con crediti ECM quando previsti.", "/scientific/", "Scopri Scientific")], 3)],
                  "lt3mist")
    phases = [("Brief", "Ascoltiamo obiettivi, pubblico e tempi del progetto."),
              ("Progetto scientifico", "Con il Comitato Scientifico definiamo contenuti e programma."),
              ("Evento o esperienza", "Logistica, comunicazione e contenuti convergono nella realizzazione."),
              ("Accreditamento e report", "Quando previsto accreditiamo i crediti ECM e rendicontiamo a Co.Ge.A.P.S.")]
    process = s.sec([s.col([s.L("Il processo", "lt3sage"), s.H("Dal brief alla rendicontazione, in quattro fasi.", "h2", "lt3white")], 16),
                     s.grid([s.svc(f"0{i}", t, d, True) for i, (t, d) in enumerate(phases, 1)], 2)], "lt3dark")
    guar = [("Provider accreditato AGENAS", "Crediti ECM con valore legale, certificati da un Provider accreditato."),
            ("Comitato Scientifico indipendente", "I contenuti scientifici sono progettati insieme a un comitato indipendente."),
            ("Rendicontazione a Co.Ge.A.P.S.", "Il percorso si chiude con la rendicontazione ufficiale dei crediti formativi."),
            ("Conformità normativa", "Modello 231, Codice Etico e canale di segnalazione: tutto nella pagina Trasparenza.")]
    guarantees = s.sec([s.col([s.L("Garanzie"), s.H("Un partner con le carte in regola.", "h2")], 16),
                        s.grid([s.svc(f"0{i}", t, d) for i, (t, d) in enumerate(guar, 1)], 2)], "lt3mist")
    faq = [("Che cos'è Global Care?", "È il metodo di LT3: logistica, comunicazione e area scientifica lavorano insieme su ogni progetto, dall'idea alla chiusura dell'evento."),
           ("Quali sono le fasi di un progetto?", "Quattro: brief, progetto scientifico, evento o esperienza, accreditamento e report."),
           ("Posso richiedere un solo servizio?", "Sì. Ogni competenza può lavorare da sola o insieme alle altre."),
           ("Chi garantisce la parte scientifica e la conformità?", "Un Comitato Scientifico indipendente, il nostro accreditamento come Provider AGENAS e la rendicontazione a Co.Ge.A.P.S."),
           ("Come si inizia?", "Con un brief, dalla pagina Contatti o chiamando il +39 031 511626.")]
    return [s.hero("metodo", "Il metodo", "Global Care: tre competenze, un solo metodo.",
                   "Logistica, comunicazione e area scientifica lavorano insieme, dal primo brief alla rendicontazione."),
            three, process, guarantees, s.cases("global-care", "Global Care"), s.faq(faq)]


def chi_siamo():
    story = s.sec([s.grid([s.col([s.L("Storia"), s.H("Da 23 anni accanto al mondo Pharma.", "h2"),
                                  s.P("<p>[DA FORNIRE LT3: storia di LT3 – fondazione, tappe principali, evoluzione]</p>", "lt3-copy", "lt3text2")], 20),
                           s.col([s.L("Valori"), s.H("Trasparenza, integrità, responsabilità.", "h2"),
                                  s.P("<p>Sono i principi centrali del modo in cui LT3 e il Gruppo Meduspace lavorano con le persone, i professionisti, i clienti, "
                                      "i partner e le comunità con cui entrano in relazione.</p>", "lt3-copy", "lt3text2")], 20)], 2)], "lt3mist")
    nums = s.sec([s.col([s.L("In numeri", "lt3sage"), s.H("Il lavoro di ogni anno.", "h2", "lt3white")], 16), counters(True)], "lt3dark")
    what = s.sec([s.col([s.L("Cosa facciamo"), s.H("Tre competenze, un solo metodo.", "h2"),
                         s.P("<p>LT3 è un'agenzia di eventi scientifici in ambito Pharma. Mettiamo in gioco la gestione logistica ed eventi, la comunicazione e la progettazione scientifica, "
                             "e siamo Provider ECM accreditato AGENAS.</p>", "lt3-lead", "lt3text2")], 16),
                  s.grid([link_svc("01", "Events", "Congressi, residenziali, convention e format esperienziali.", "/events/", "Scopri Events"),
                          link_svc("02", "Communication", "Comunicazione scientifica e di marca per il Pharma.", "/communication/", "Scopri Communication"),
                          link_svc("03", "Scientific", "Progettazione scientifica, ECM e alta formazione.", "/scientific/", "Scopri Scientific")], 3)], "lt3white")
    pic = g.W("image", {"image": {"url": MEDU[0], "id": MEDU[1], "alt": "Member of Meduspace"}, "image_size": "full",
                        "width": {"unit": "%", "size": 100}})
    group = s.sec([g.C([s.col([s.L("Gruppo"), s.H("Parte del Gruppo Meduspace.", "h2"),
                               s.P("<p>LT3 S.r.l. è soggetta a direzione e coordinamento da parte di Meduspace S.p.A. Società Benefit.</p>", "lt3-copy", "lt3text2")], 20,
                              width={"unit": "%", "size": 46}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100}),
                        s.col([pic], 0, width={"unit": "%", "size": 46}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100})],
                       flex_direction="row", flex_direction_tablet="column", flex_direction_mobile="column", flex_align_items="center",
                       flex_justify_content="space-between", flex_gap=g.gap(48), padding=g.sp(0))], "lt3mist", 112, 112)
    wb = g.W("button", {"text": "Whistleblowing", "link": g.link("https://lt3-srl.truespeak.eu/1", True), "_css_classes": "lt3-link"})
    compliance = s.sec([s.col([s.L("Conformità", "lt3sage"), s.H("Trasparenza e conformità normativa.", "h2", "lt3white"),
                               s.P("<p>Il Modello 231 e il Codice Etico sono raccolti nella pagina Trasparenza. Per segnalare comportamenti illeciti o contrari ai principi del Gruppo "
                                   "è disponibile il canale whistleblowing Meduspace Speak Up.</p>", "lt3-lead", "lt3sage"),
                               s.row([s.B("Modello 231 e Codice Etico", "/trasparenza/", "lt3-btn-white"), s.B("Whistleblowing", "https://lt3-srl.truespeak.eu/1", "lt3-btn-line")], 14)], 24)],
                       "lt3dark", 112, 112)
    compliance["elements"][0]["elements"][0]["elements"][-1]["elements"][1]["settings"]["link"] = g.link("https://lt3-srl.truespeak.eu/1", True)
    faq = [("Chi è LT3?", "Un'agenzia di eventi scientifici in ambito Pharma, con tre competenze: gestione logistica ed eventi, comunicazione e progettazione scientifica."),
           ("Dove ha sede LT3?", "A Cernobbio (CO), in Via Regina 61. Telefono +39 031 511626."),
           ("LT3 fa parte di un gruppo?", "Sì, è soggetta a direzione e coordinamento da parte di Meduspace S.p.A. Società Benefit."),
           ("LT3 è Provider ECM?", "Sì: è Provider accreditato AGENAS e rendiconta a Co.Ge.A.P.S."),
           ("Come si segnala un illecito?", "Con il canale whistleblowing Meduspace Speak Up, raggiungibile dal footer del sito e dalla pagina Trasparenza."),
           ("Dove trovo il Modello 231 e il Codice Etico?", "Nella pagina Trasparenza.")]
    return [s.hero("chi-siamo", "Chi siamo", "Da 23 anni, eventi, comunicazione e formazione per il mondo Pharma.",
                   "LT3 è un'agenzia di eventi scientifici con sede a Cernobbio: logistica, comunicazione e progettazione scientifica, in un unico metodo."),
            story, nums, what, group, compliance, s.faq(faq)]


if __name__ == "__main__":
    for name, fn in (("metodo", metodo), ("chi-siamo", chi_siamo)):
        p = os.path.join(OUT, name + ".json")
        with open(p, "w") as f:
            json.dump(s.h.lean(fn()), f, ensure_ascii=False, separators=(",", ":"))
        json.loads(open(p).read())
        print(name, os.path.getsize(p), "bytes")
