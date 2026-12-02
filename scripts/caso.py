"""Páginas del caso (EN en /, ES en /es/) con la tabla «requisito → cómo lo cubre el kit»."""
from __future__ import annotations

import html
import json

E = html.escape
URL = "https://pp08-kit-art50-chatbot.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/pp08-kit-art50-chatbot"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"

REQ = [
    ({"es": "Informar a la persona de que interactúa con una IA (art. 50.1), de forma clara y a más tardar en la primera interacción", "en": "Tell people they are interacting with an AI (Art. 50(1)), clearly and at the latest at the first interaction"},
     {"es": "El widget muestra el aviso al abrirse, antes del primer mensaje, fijo arriba y en el idioma del usuario (ES, EN, FR, DE). Se registra cuándo se mostró.", "en": "The widget shows the notice on open, before the first message, pinned at the top and in the user's language (ES, EN, FR, DE). When it was shown is logged."}),
    ({"es": "Marcar como generado por IA el contenido sintético en formato legible por máquina (art. 50.2, obligación del proveedor del sistema)", "en": "Mark synthetic content as AI-generated in a machine-readable format (Art. 50(2), a provider obligation)"},
     {"es": "Cada respuesta lleva metadatos (generado_por_ia, modelo, versión del kit, id y fecha) y el HTML del mensaje lleva data-ai-generated. Las imágenes necesitarían C2PA (pendiente).", "en": "Each answer carries metadata (ai_generated, model, kit version, id, date) and the message HTML carries data-ai-generated. Images would need C2PA (pending)."}),
    ({"es": "Poder demostrarlo ante una autoridad o un auditor", "en": "Being able to prove it to an authority or auditor"},
     {"es": "Registro de cada interacción con hash encadenado (SHA-256): una entrada alterada rompe la cadena. Exportación JSONL compatible entre los SDK de Node y Python.", "en": "Log of every interaction with a SHA-256 hash chain: an altered entry breaks the chain. JSONL export, compatible between the Node and Python SDKs."}),
    ({"es": "Minimización de datos y conservación limitada (RGPD, art. 5)", "en": "Data minimization and storage limitation (GDPR Art. 5)"},
     {"es": "Correos, teléfonos, IBAN, tarjetas y DNI/NIE se ocultan antes de guardar. Retención configurable (180 días por defecto) con un ancla que mantiene verificable la cadena.", "en": "Emails, phones, IBANs, cards and IDs are masked before storage. Configurable retention (180 days by default) with an anchor that keeps the chain verifiable."}),
    ({"es": "Supervisión humana y vía para hablar con una persona", "en": "Human oversight and a way to reach a person"},
     {"es": "Botón «Hablar con una persona» siempre visible. Los temas sensibles (reclamaciones, reembolsos, datos personales) no reciben respuesta automática: van a una cola y salen solo cuando una persona aprueba.", "en": "A “Talk to a person” button is always visible. Sensitive topics (complaints, refunds, personal data) get no automatic answer: they queue and go out only when a person approves."}),
    ({"es": "Límites de costo y temas fuera de alcance", "en": "Cost limits and out-of-scope topics"},
     {"es": "Presupuesto de tokens por sesión y lista de temas prohibidos (contraseñas, tarjetas, consejo legal o médico) que nunca llegan al modelo.", "en": "Per-session token budget and a blocklist (passwords, cards, legal or medical advice) that never reaches the model."}),
    ({"es": "Aviso de privacidad y consentimiento para guardar la conversación", "en": "Privacy notice and consent to save the conversation"},
     {"es": "Enlace al aviso de privacidad dentro del widget y casilla de consentimiento, más plantillas de aviso, DPA y registro de actividades.", "en": "Privacy-notice link inside the widget and a consent checkbox, plus templates for the notice, DPA and record of processing."}),
]

T = {
    "en": {"path": "/", "other": "/es/", "ol": "Español", "title": "AI Act Article 50 compliance kit for any chatbot · PP08",
           "desc": "Open-source compliance layer for chatbots used by people in the EU: AI notice before the first message, hash-chained audit log, PII masking, human escalation, cost limits, provenance metadata. JavaScript widget, Node and Python SDKs.",
           "skip": "Skip to content", "tag": "PP08 · Art. 50 kit", "chip": "EU AI Act Art. 50 · in force since August 2, 2026",
           "h1": "Your chatbot already talks to Europeans. Does it say it's an AI?",
           "hero": "Not another chatbot: the compliance layer you put around the one you have. A widget that shows the AI notice before the first message, an audit log no one can quietly edit, and a queue where a person approves sensitive answers.",
           "cta": "Try it in the demo shop", "cta2": "Open the supervision panel",
           "why_h": "Why now", "why": ["Article 50 of the AI Act applies from August 2, 2026: whoever deploys a chatbot for people in the EU must tell them they are dealing with an AI. Machine-readable marking of synthetic content for generative systems already on the market has until December 2, 2026.",
                                     "The Commission published Article 50 guidelines on July 20, 2026.",
                                     "Fines under Article 99 of Regulation (EU) 2024/1689 for breaching obligations such as Article 50 reach €15 million or 3% of worldwide turnover; for SMEs and startups the cap is the lower of the two. Check the text on EUR-Lex.",
                                     "High-risk obligations were pushed to December 2, 2027 and August 2, 2028 by the Digital Omnibus on AI (Regulation (EU) 2026/1744): this kit does not sell them as urgent."],
           "tbl": "Requirement → how the kit covers it", "th": ["Requirement", "How the kit covers it"],
           "res_h": "Measured", "stats": ["sessions with the AI notice before the first message (automated end-to-end test)", "answers with a log entry and metadata", "escalation from chat to person to customer, end to end", "axe violations in the widget, shop and panel"],
           "how_h": "How to add it", "steps": ["Load chat-art50.js and add <chat-art50 lang=\"es\" empresa=\"…\" privacidad=\"…\">.", "Wrap your AI provider with new Art50Kit({ proveedor }) — OpenAI, Anthropic, a local model or an FAQ like the demo.",
                                                "Store the log where you want: browser for the demo, a JSONL file or Postgres in production (Node or Python SDK).", "A person reviews the queue in the panel and exports the log for the auditor."],
           "dl_h": "Templates (technical templates, review with a lawyer)", "dl": [("plantillas/AVISO-IA.md", "AI notice text (ES/EN/FR/DE)"), ("plantillas/AVISO-PRIVACIDAD.md", "Privacy notice"), ("plantillas/DPA.md", "Data processing agreement (DPA)"), ("plantillas/REGISTRO-ACTIVIDADES.md", "Record of processing activities")],
           "price_h": "Price", "price": "The kit is open source (MIT). Installing it on your chatbot, adapting the notice and templates and training the team that approves escalations: from €900. Hosting in the EU (Frankfurt) available.",
           "note_h": "What this is not", "notes": ["Not legal advice. It covers the technical side of Article 50; whether you comply is for your lawyer to decide.", "The shop and its conversations are invented. The demo chat answers from an FAQ, without a paid AI model, and keeps the log only in your browser.", "Publishing the SDKs on npm and PyPI is pending Jeremy's approval."],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)", "book": "Book 15 minutes"},
    "es": {"path": "/es/", "other": "/", "ol": "English", "title": "Kit de cumplimiento del art. 50 del Reglamento de IA para cualquier chatbot · PP08",
           "desc": "Capa de cumplimiento de código abierto para chatbots que atienden a personas en la UE: aviso de IA antes del primer mensaje, registro auditable con hash encadenado, datos personales ocultos, escalamiento a una persona, límites de costo y metadatos de procedencia. Widget en JavaScript y SDK para Node y Python.",
           "skip": "Saltar al contenido", "tag": "PP08 · Kit del art. 50", "chip": "Reglamento de IA de la UE · art. 50 · en vigor desde el 2 de agosto de 2026",
           "h1": "Su chatbot ya habla con europeos. ¿Dice que es una IA?",
           "hero": "No es otro chatbot: es la capa de cumplimiento que se pone alrededor del que ya tiene. Un widget que muestra el aviso de IA antes del primer mensaje, un registro que nadie puede editar sin que se note y una cola donde una persona aprueba las respuestas delicadas.",
           "cta": "Pruébelo en la tienda demo", "cta2": "Abrir el panel de supervisión",
           "why_h": "Por qué ahora", "why": ["El art. 50 del Reglamento de IA aplica desde el 2 de agosto de 2026: quien despliega un chatbot para personas en la UE debe informar de que interactúan con una IA. El marcado legible por máquina del contenido sintético de sistemas generativos ya en el mercado tiene hasta el 2 de diciembre de 2026.",
                                             "La Comisión publicó las directrices del art. 50 el 20 de julio de 2026.",
                                             "Las multas del art. 99 del Reglamento (UE) 2024/1689 por incumplir obligaciones como el art. 50 llegan a 15 millones de euros o el 3 % de la facturación mundial; para pymes y startups el tope es el MENOR de los dos. Compruebe el texto en EUR-Lex.",
                                             "Las obligaciones de alto riesgo se retrasaron al 2 de diciembre de 2027 y al 2 de agosto de 2028 con el Digital Omnibus on AI (Reglamento (UE) 2026/1744): este kit no las vende como urgentes."],
           "tbl": "Requisito → cómo lo cubre el kit", "th": ["Requisito", "Cómo lo cubre el kit"],
           "res_h": "Medido", "stats": ["sesiones con el aviso de IA antes del primer mensaje (prueba automática de punta a punta)", "respuestas con su entrada en el registro y sus metadatos", "escalamiento del chat a una persona y de vuelta al cliente, de punta a punta", "violaciones de axe en el widget, la tienda y el panel"],
           "how_h": "Cómo se añade", "steps": ["Cargar chat-art50.js y poner <chat-art50 lang=\"es\" empresa=\"…\" privacidad=\"…\">.", "Envolver su proveedor de IA con new Art50Kit({ proveedor }): OpenAI, Anthropic, un modelo local o unas preguntas frecuentes como en la demo.",
                                                  "Guardar el registro donde quiera: el navegador en la demo, un archivo JSONL o Postgres en producción (SDK de Node o de Python).", "Una persona revisa la cola en el panel y exporta el registro para el auditor."],
           "dl_h": "Plantillas (plantillas técnicas: revisar con un abogado)", "dl": [("plantillas/AVISO-IA.md", "Texto del aviso de IA (ES/EN/FR/DE)"), ("plantillas/AVISO-PRIVACIDAD.md", "Aviso de privacidad"), ("plantillas/DPA.md", "Acuerdo de tratamiento de datos (DPA)"), ("plantillas/REGISTRO-ACTIVIDADES.md", "Registro de actividades de tratamiento")],
           "price_h": "Precio", "price": "El kit es de código abierto (MIT). Instalarlo en su chatbot, adaptar el aviso y las plantillas y formar al equipo que aprueba los escalamientos: desde 900 €. Alojamiento en la UE (Fráncfort) disponible.",
           "note_h": "Lo que esto no es", "notes": ["No es asesoría legal. Cubre la parte técnica del art. 50; si cumple o no lo decide su abogado.", "La tienda y sus conversaciones son inventadas. El chat de la demo responde con preguntas frecuentes, sin un modelo de IA de pago, y guarda el registro solo en su navegador.", "Publicar los SDK en npm y PyPI está pendiente de la aprobación de Jeremy."],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)", "book": "Agenda 15 minutos"},
}


def page(lang: str, res: dict | None) -> str:
    t = T[lang]
    filas = "".join(f"<tr><th scope='row'>{E(a[lang])}</th><td>{E(b[lang])}</td></tr>" for a, b in REQ)
    if res:
        c = res["criterios"]
        vals = [f"{c['aviso_antes_del_primer_mensaje']['ok']} / {c['aviso_antes_del_primer_mensaje']['sesiones']}", f"{c['respuestas_con_registro_y_metadato']['ok']} / {c['respuestas_con_registro_y_metadato']['total']}",
                "✓" if c["escalamiento_de_punta_a_punta"] else "✗", str(c["axe_total"])]
        stats = f'<section aria-labelledby="h-res"><h2 id="h-res">{t["res_h"]}</h2><div class="stats">' + "".join(f'<div class="stat"><b>{v}</b><span>{E(l)}</span></div>' for v, l in zip(vals, t["stats"])) + "</div></section>"
    else:
        stats = ""
    dl = "".join(f'<li><a href="/{u}">{E(l)}</a></li>' for u, l in t["dl"])
    ld = {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": t["title"], "description": t["desc"], "license": "https://opensource.org/licenses/MIT",
          "codeRepository": REPO, "programmingLanguage": ["JavaScript", "Python"], "author": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}">
<link rel="canonical" href="{URL}{t["path"]}"><link rel="alternate" hreflang="en" href="{URL}/"><link rel="alternate" hreflang="es" href="{URL}/es/">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}{t["path"]}">
<meta name="theme-color" content="#0b1a3d"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag"><span class="estrella" aria-hidden="true">★</span>{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><span class="chip">{t["chip"]}</span><h1>{t["h1"]}</h1><p>{E(t["hero"])}</p>
<p><a class="cta" href="{"/ejemplo/en/" if lang == "en" else "/ejemplo/"}">{t["cta"]}</a><a class="cta sec" href="/panel/">{t["cta2"]}</a></p></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-why"><h2 id="h-why">{t["why_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["why"])}</ul></section>
<section aria-labelledby="h-tbl"><h2 id="h-tbl">{t["tbl"]}</h2><div class="scroll"><table><thead><tr>{"".join(f'<th scope="col">{x}</th>' for x in t["th"])}</tr></thead><tbody>{filas}</tbody></table></div></section>
{stats}
<section aria-labelledby="h-how"><h2 id="h-how">{t["how_h"]}</h2><ol class="steps">{"".join(f"<li>{E(x)}</li>" for x in t["steps"])}</ol>
<h3 class="h-sub">{t["dl_h"]}</h3><ul class="descargas">{dl}<li><a href="/media/demo.mp4">{"Video (70 s)" if lang == "en" else "Video (70 s)"}</a></li><li><a href="{REPO}">GitHub</a></li></ul></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><p>{E(t["price"])}</p><p><a class="cta" href="{CAL}">{t["book"]}</a></p></section>
<section aria-labelledby="h-note"><h2 id="h-note">{t["note_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["notes"])}</ul></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="mailto:{MAIL}">{MAIL}</a></p></footer></body></html>
"""
