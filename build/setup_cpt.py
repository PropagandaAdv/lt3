#!/usr/bin/env python3
"""Registra CPT case_history, tassonomia area e campi ACF (tutti anonimi: nessun cliente)."""
import json, mcpcall as m

r = m.ability("acf/register-custom-post-type", {
    "post_type": "case_history", "label": "Case History", "plural_label": "Case History",
    "description": "Progetti realizzati da LT3, descritti in forma anonima (nessun nome o logo di aziende clienti).",
    "public": True, "hierarchical": False, "supports": ["title", "editor", "thumbnail", "excerpt", "revisions"],
    "show_in_rest": True, "enable_acf_abilities": True, "has_archive": True, "has_archive_slug": "case-history",
    "menu_icon": "dashicons-portfolio", "taxonomies": ["area"],
    "ai_description": "Case history anonime. Non inserire mai nomi o loghi di aziende farmaceutiche clienti."})
print("CPT:", json.dumps(r, ensure_ascii=False)[:400])

r = m.ability("acf/register-custom-taxonomy", {
    "taxonomy": "area", "label": "Area", "plural_label": "Aree", "public": True, "hierarchical": True,
    "post_types": ["case_history"], "show_in_rest": True, "show_ui": True, "show_admin_column": True,
    "enable_acf_abilities": True, "description": "Area di competenza: Events, Communication, Scientific, Global Care."})
print("TAX:", json.dumps(r, ensure_ascii=False)[:400])

F = lambda label, name, typ, **kw: {"label": label, "name": name, "type": typ, **kw}
fields = [
    F("Tipologia", "tipologia", "select", choices={"congresso": "Congresso", "residenziale": "Residenziale", "convention": "Convention",
        "corso-ecm": "Corso ECM", "simulazione": "Simulazione", "campagna": "Campagna", "altro": "Altro"}, allow_null=True, ui=True),
    F("Luogo", "luogo", "text", instructions="Facoltativo. Mai il nome del cliente."),
    F("Anno", "anno", "text", instructions="Facoltativo."),
    F("Partecipanti", "partecipanti", "number", instructions="Numero di partecipanti o medici, facoltativo."),
    F("La sfida", "sfida", "textarea", rows=3),
    F("Cosa abbiamo fatto", "cosa_abbiamo_fatto", "textarea", rows=4),
    F("Risultato", "risultato", "textarea", rows=3),
    F("Galleria 1", "galleria_1", "image", return_format="id"),
    F("Galleria 2", "galleria_2", "image", return_format="id"),
    F("Galleria 3", "galleria_3", "image", return_format="id"),
]
r = m.ability("acf/register-field-group", {
    "title": "Case History – dettagli", "fields": fields, "show_in_rest": True, "enable_acf_abilities": True,
    "location": [[{"param": "post_type", "operator": "==", "value": "case_history"}]]})
print("FIELDS:", json.dumps(r, ensure_ascii=False)[:500])
