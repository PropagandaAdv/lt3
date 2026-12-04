#!/usr/bin/env python3
"""Kit globale LT3 (Elementor Site Settings): colori, font, tipografia H1–H4, testo e pulsanti.
Si applica con l'ability elementor/update-page-settings (post 5) e poi elementor/publish-document.
ATTENZIONE: scrivere sempre l'INSIEME COMPLETO delle chiavi; un aggiornamento parziale ha già riportato colori e font ai predefiniti."""
import json, sys
sys.path.insert(0, "/home/user/lt3/build")
import mcpcall as m

px = lambda v: {"unit": "px", "size": v}
em = lambda v: {"unit": "em", "size": v}
S = {
    "system_colors": [{"_id": "primary", "title": "Verde LT3", "color": "#175632"}, {"_id": "secondary", "title": "Verde notte", "color": "#0D2B19"},
                      {"_id": "text", "title": "Testo secondario", "color": "#3E5A4A"}, {"_id": "accent", "title": "Salvia", "color": "#A9C7B0"}],
    "custom_colors": [{"_id": "lt3green", "title": "LT3 Verde", "color": "#175632"}, {"_id": "lt3dark", "title": "LT3 Verde notte", "color": "#0D2B19"},
                      {"_id": "lt3mist", "title": "LT3 Nebbia", "color": "#F2F6F3"}, {"_id": "lt3white", "title": "LT3 Bianco", "color": "#FFFFFF"},
                      {"_id": "lt3sage", "title": "LT3 Salvia", "color": "#A9C7B0"}, {"_id": "lt3sagehv", "title": "LT3 Salvia hover", "color": "#8FB39A"},
                      {"_id": "lt3text2", "title": "LT3 Testo secondario", "color": "#3E5A4A"}],
    "system_typography": [
        {"_id": "primary", "title": "Titoli", "typography_typography": "custom", "typography_font_family": "Outfit", "typography_font_weight": "300"},
        {"_id": "secondary", "title": "Secondario", "typography_typography": "custom", "typography_font_family": "Outfit", "typography_font_weight": "400"},
        {"_id": "text", "title": "Testo", "typography_typography": "custom", "typography_font_family": "Outfit", "typography_font_weight": "400"},
        {"_id": "accent", "title": "Etichette", "typography_typography": "custom", "typography_font_family": "Outfit", "typography_font_weight": "600"}],
    "body_typography_typography": "custom", "body_typography_font_family": "Outfit", "body_typography_font_weight": "400",
    "body_typography_font_size": px(18), "body_typography_font_size_mobile": px(16), "body_typography_line_height": em(1.6), "body_color": "#0D2B19",
    "button_typography_typography": "custom", "button_typography_font_family": "Outfit", "button_typography_font_weight": "600",
    "button_typography_font_size": px(13), "button_typography_letter_spacing": px(0.6),
    "button_text_color": "#FFFFFF", "button_background_color": "#175632", "button_hover_background_color": "#A9C7B0", "button_hover_text_color": "#0D2B19",
    "button_border_radius": {"unit": "px", "top": "999", "right": "999", "bottom": "999", "left": "999", "isLinked": True},
    "button_padding": {"unit": "px", "top": "16", "right": "32", "bottom": "16", "left": "32", "isLinked": False},
    "button_padding_mobile": {"unit": "px", "top": "12", "right": "22", "bottom": "12", "left": "22", "isLinked": False},
    "container_width": {"unit": "px", "size": 1280},
    "site_name": "LT3", "site_description": "Eventi scientifici, comunicazione e formazione ECM per il mondo Pharma",
}
for tag, (d, t, mo, ls, lh) in {"h1": (64, 46, 36, -1.8, 1.04), "h2": (46, 34, 30, -1.2, 1.1), "h3": (34, 28, 24, -1.0, 1.1), "h4": (24, 22, 20, -0.4, 1.2)}.items():
    S.update({f"{tag}_typography_typography": "custom", f"{tag}_typography_font_family": "Outfit", f"{tag}_typography_font_weight": "300",
              f"{tag}_typography_font_size": px(d), f"{tag}_typography_font_size_tablet": px(t), f"{tag}_typography_font_size_mobile": px(mo),
              f"{tag}_typography_letter_spacing": px(ls), f"{tag}_typography_line_height": em(lh), f"{tag}_color": "#0D2B19"})

if __name__ == "__main__":
    print(json.dumps(m.ability("elementor/update-page-settings", {"post_id": 5, "settings": S}), ensure_ascii=False)[:200])
    print(json.dumps(m.ability("elementor/publish-document", {"post_id": 5}), ensure_ascii=False)[:120])
