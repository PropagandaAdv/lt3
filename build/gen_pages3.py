#!/usr/bin/env python3
"""Contatti (form GDPR) e pagine legali/trasparenza. Uso: python3 -I gen_pages3.py -> build/pages3/*.json"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_site as g      # noqa: E402
import gen_sectors as s   # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages3")
os.makedirs(OUT, exist_ok=True)
UP = s.UP
s.HERO["contatti"] = (f"{UP}/lt3-hero-poster.webp", 18)


def hero_plain(slug, label, title, lead):
    h = s.hero(slug, label, title, lead)
    inner = h["elements"][0]
    inner["elements"] = inner["elements"][:3]   # senza pulsanti
    return h


def field(cid, ftype, label, ph="", req=False, width="100", **kw):
    f = {"custom_id": cid, "field_type": ftype, "field_label": label, "placeholder": ph, "width": width, "_id": cid + "01"}
    if req:
        f["required"] = "true"
    f.update(kw)
    return f


def contatti():
    fields = [
        field("nome", "text", "Nome", "", True, "50"),
        field("cognome", "text", "Cognome", "", True, "50"),
        field("azienda", "text", "Azienda", "", True, "50"),
        field("ruolo", "select", "Ruolo", "", True, "50", field_options="Marketing\nMedical Affairs\nMarket Access\nAltro"),
        field("email", "email", "Email aziendale", "", True, "50"),
        field("telefono", "tel", "Telefono (facoltativo)", "", False, "50"),
        field("tipo_progetto", "select", "Tipo di progetto", "", True, "100", field_options="Evento\nComunicazione\nProgetto ECM\nAltro"),
        field("messaggio", "textarea", "Messaggio", "", True, "100", rows="5"),
        field("privacy", "acceptance", "Privacy", "", True, "100", checked_by_default="",
              acceptance_text='Ho letto l\'<a href="/privacy-policy/" target="_blank" rel="noopener">informativa privacy</a> e acconsento al trattamento dei miei dati per essere ricontattato.'),
        field("contatto_web", "honeypot", "Non compilare", "", False, "100"),
    ]
    st = {"form_name": "Contatti LT3", "form_fields": fields, "input_size": "md", "show_labels": "true", "mark_required": "yes",
          "button_text": "Invia la richiesta", "button_size": "md", "submit_actions": ["email", "save-to-database"],
          "email_to": "info@propagandaadv.com", "email_subject": "Nuova richiesta dal sito LT3 – [field id=\"tipo_progetto\"]",
          "email_content": "[all-fields]", "email_from": "email@lt3.propagandaadv.com", "email_from_name": "Sito LT3",
          "email_reply_to": "email", "form_metadata": ["date", "time", "page_url", "remote_ip"],
          "custom_messages": "yes", "success_message": "Grazie, abbiamo ricevuto la tua richiesta. Ti risponderemo il prima possibile.",
          "error_message": "Non è stato possibile inviare il modulo. Riprova o scrivici telefonicamente.",
          "server_message": "Non è stato possibile inviare il modulo. Riprova tra poco.",
          "required_field_message": "Questo campo è obbligatorio.", "_css_classes": "lt3-form"}
    form = g.W("form", st)
    info = s.col([s.L("Dove siamo"), s.H("LT3 S.r.l.", "h2"),
                  s.P("<p>Via Regina 61<br>22012 Cernobbio (CO)<br>Tel. <a href=\"tel:+39031511626\">+39 031 511626</a></p>", "lt3-copy", "lt3text2"),
                  s.P("<p>Raccontaci il progetto: ti rispondiamo in giornata lavorativa. [DA FORNIRE LT3: indirizzo email e orari di contatto da pubblicare]</p>", "lt3-copy", "lt3text2")], 20,
                 width={"unit": "%", "size": 36}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100})
    right = s.col([form], 0, width={"unit": "%", "size": 56}, width_tablet={"unit": "%", "size": 100}, width_mobile={"unit": "%", "size": 100})
    body = s.sec([g.C([info, right], flex_direction="row", flex_direction_tablet="column", flex_direction_mobile="column",
                      flex_align_items="flex-start", flex_justify_content="space-between", flex_gap=g.gap(56), padding=g.sp(0))], "lt3mist")
    return [hero_plain("contatti", "Contatti", "Raccontaci il tuo progetto.",
                       "Eventi scientifici, comunicazione, formazione ECM: scrivici di cosa hai bisogno."), body]


def legal(slug, label, title, lead, blocks):
    secs = []
    for h2, ps in blocks:
        secs.append(s.col([s.H(h2, "h2")] + [s.P(f"<p>{p}</p>", "lt3-copy", "lt3text2") for p in ps], 16))
    return [hero_plain("contatti", label, title, lead),
            s.sec([g.C(secs, flex_direction="column", flex_gap=g.gap(56), padding=g.sp(0))], "lt3mist", 96, 120)]


def privacy():
    return legal("privacy", "Privacy", "Privacy Policy", "Informativa sul trattamento dei dati personali ai sensi degli artt. 13-14 GDPR.", [
        ("Titolare del trattamento", ["LT3 S.r.l., Via Regina 61, 22012 Cernobbio (CO). Tel. +39 031 511626. LT3 S.r.l. è soggetta a direzione e coordinamento di Meduspace S.p.A. Società Benefit."]),
        ("Testo dell'informativa", ["[DA FORNIRE LT3: testo completo dell'informativa privacy redatto dal consulente legale – finalità, basi giuridiche, destinatari, tempi di conservazione, diritti dell'interessato, contatto DPO]"]),
        ("Modulo di contatto", ["I dati inviati dal modulo nella pagina Contatti sono trattati per rispondere alla richiesta. Il consenso è richiesto con una casella da selezionare in modo esplicito."])])


def cookie():
    return legal("cookie", "Cookie", "Cookie Policy", "Informazioni sui cookie utilizzati da questo sito.", [
        ("Cookie tecnici", ["Il sito utilizza cookie tecnici necessari al funzionamento. Non sono attivi cookie di profilazione o di analisi prima del consenso."]),
        ("Cookie di terze parti", ["[DA FORNIRE LT3: elenco dei cookie e dei servizi di terze parti, generato dalla piattaforma di gestione del consenso (iubenda o equivalente) dopo la sua attivazione]"]),
        ("Gestione del consenso", ["[DA FORNIRE LT3: collegamento alle preferenze cookie, attivo con la piattaforma di consenso e Google Analytics 4 in Consent Mode v2]"])])


def trasparenza():
    blocks = [("Modello di organizzazione, gestione e controllo (D.Lgs. 231/2001)", ["[DA FORNIRE LT3: PDF del Modello 231 da scaricare]"]),
              ("Codice Etico", ["[DA FORNIRE LT3: PDF del Codice Etico da scaricare]"]),
              ("Segnalazioni (whistleblowing)", ["Per segnalare comportamenti illeciti o contrari ai principi del Gruppo è disponibile il canale Meduspace Speak Up: <a href=\"https://lt3-srl.truespeak.eu/1\" target=\"_blank\" rel=\"noopener\">segnala tramite Speak Up</a>."])]
    return legal("trasparenza", "Trasparenza", "Trasparenza e conformità normativa.", "Modello 231, Codice Etico e canale di segnalazione.", blocks)


if __name__ == "__main__":
    for name, fn in (("contatti", contatti), ("privacy", privacy), ("cookie", cookie), ("trasparenza", trasparenza)):
        p = os.path.join(OUT, name + ".json")
        with open(p, "w") as f:
            json.dump(s.h.lean(fn()), f, ensure_ascii=False, separators=(",", ":"))
        json.loads(open(p).read())
        print(name, os.path.getsize(p), "bytes")
