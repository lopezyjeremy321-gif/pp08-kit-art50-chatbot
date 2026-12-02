"""Modo prospección: visita UNA vez la página pública de un sitio con chatbot, como un visitante, abre el chat (sin
escribir nada ni enviar datos) y comprueba si hay un aviso visible de que es una IA. Genera un PDF de 2 páginas.
Uso: python prospeccion/prospectar.py "Negocio|https://..." [--lang es|en] [--salida carpeta]
Solo listas aprobadas por Jeremy. No es asesoría legal ni una auditoría: es una comprobación visual de una página."""
from __future__ import annotations

import argparse
import base64
import html
import re
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

PROVEEDORES = {"intercom": "Intercom", "drift.com": "Drift", "tidio": "Tidio", "crisp.chat": "Crisp", "zdassets": "Zendesk", "zopim": "Zendesk", "usemessages.com": "HubSpot",
               "livechatinc": "LiveChat", "tawk.to": "tawk.to", "freshchat": "Freshchat", "botpress": "Botpress", "voiceflow": "Voiceflow", "landbot": "Landbot",
               "chatbase": "Chatbase", "chatwoot": "Chatwoot", "/kit/chat-art50.js": "art50kit"}
AVISO = re.compile(r"inteligencia artificial|asistente (virtual|de ia)|\bIA\b|chatbot|\bbot\b|\bAI\b|artificial intelligence|virtual assistant|intelligence artificielle|\bKI\b|künstliche intelligenz", re.I)
LANZADOR = "button:has-text('chat'), [aria-label*='chat' i], [title*='chat' i], [class*='launcher' i], [id*='chat' i] button, button[class*='chat' i], .c50-lanzador"
E = html.escape
T = {"es": {"t": "Comprobación del aviso de IA en el chat", "sin": "No se encontró un chat en la página.", "si": "Hay un aviso visible de que el chat es una IA.",
            "no": "El chat no muestra un aviso visible de que es una IA.", "prov": "Chat detectado", "ev": "Texto encontrado", "por": "Por qué importa",
            "porq": "Desde el 2 de agosto de 2026, el art. 50 del Reglamento (UE) 2024/1689 exige informar a las personas en la UE de que interactúan con una IA, a más tardar en la primera interacción.",
            "cta": "El kit art50kit (código abierto) añade el aviso, un registro auditable y el escalamiento a una persona alrededor de su chatbot actual.",
            "aviso": "Comprobación automática de una sola página, visitada una vez como un visitante, sin escribir en el chat. No es asesoría legal ni una auditoría completa."},
     "en": {"t": "AI notice check on the chat", "sin": "No chat was found on the page.", "si": "There is a visible notice that the chat is an AI.",
            "no": "The chat shows no visible notice that it is an AI.", "prov": "Chat detected", "ev": "Text found", "por": "Why it matters",
            "porq": "Since August 2, 2026, Article 50 of Regulation (EU) 2024/1689 requires telling people in the EU that they are interacting with an AI, at the latest at the first interaction.",
            "cta": "The open-source art50kit adds the notice, an audit log and escalation to a person around your current chatbot.",
            "aviso": "Automated check of a single page, visited once as a visitor, without typing in the chat. Not legal advice or a full audit."}}


def comprobar(url: str, capturas: Path) -> dict:
    capturas.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 860}, locale="es-ES")
        urls = []
        pg.on("request", lambda r: urls.append(r.url))
        pg.goto(url, wait_until="load")
        time.sleep(3)
        prov = sorted({n for u in urls for k, n in PROVEEDORES.items() if k in u})
        lanz = pg.locator(LANZADOR).first
        hay_chat = bool(prov) or lanz.count() > 0
        antes = set(l.strip() for l in pg.inner_text("body").splitlines() if l.strip())
        marcos_antes = len(pg.frames)
        if lanz.count():
            try:
                lanz.click(timeout=3000)   # abrir el chat como un visitante; no se escribe nada
                time.sleep(2)
            except Exception:  # noqa: BLE001
                pass
        # solo cuenta el texto que aparece al abrir el chat y el de los iframes del chat (no el resto de la página)
        nuevos = [l.strip() for l in pg.inner_text("body").splitlines() if l.strip() and l.strip() not in antes]
        for f in pg.frames[1:]:
            try:
                if any(k in (f.url or "") for k in PROVEEDORES) or len(pg.frames) > marcos_antes or "chat" in (f.name or "").lower():
                    nuevos += [l.strip() for l in f.inner_text("body").splitlines() if l.strip()]
            except Exception:  # noqa: BLE001
                pass
        texto_chat = "\n".join(nuevos)
        m = AVISO.search(texto_chat)
        frag = ""
        if m:
            frag = texto_chat[max(0, m.start() - 80): m.end() + 80].replace("\n", " ").strip()
        pg.screenshot(path=str(capturas / "pagina.png"))
        b.close()
    estado = "sin_chat" if not hay_chat else ("aviso_visible" if m else "sin_aviso_visible")
    return {"url": url, "estado": estado, "proveedores": prov, "fragmento": frag, "fecha": time.strftime("%Y-%m-%d")}


def pdf(res: dict, negocio: str, lang: str, captura: Path, destino: Path):
    t = T[lang]
    img = base64.b64encode(captura.read_bytes()).decode() if captura.exists() else ""
    est = {"sin_chat": t["sin"], "aviso_visible": t["si"], "sin_aviso_visible": t["no"]}[res["estado"]]
    doc = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>@page{{size:A4;margin:16mm}}body{{font:11pt/1.5 Segoe UI,Arial,sans-serif;color:#141821}}
h1{{font-size:20pt;margin:0}}.e{{font-size:14pt;font-weight:700;padding:10px;border-radius:6px;background:{'#fde2e2' if res['estado'] == 'sin_aviso_visible' else '#e6f2e3'}}}
.av{{border-left:4px solid #163276;background:#eef2fb;padding:8px 10px;font-size:9.5pt}}img{{max-width:100%;border:1px solid #ccd}}</style></head><body>
<h1>{E(negocio)}</h1><p>{t['t']} · <code>{E(res['url'])}</code> · {res['fecha']}</p><p class="av">{t['aviso']}</p>
<p class="e">{E(est)}</p><p><b>{t['prov']}:</b> {E(', '.join(res['proveedores']) or '—')}</p><p><b>{t['ev']}:</b> {E(res['fragmento'] or '—')}</p>
<h2>{t['por']}</h2><p>{t['porq']}</p><p>{t['cta']}</p><p>Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com</p>
{f'<img alt="" src="data:image/png;base64,{img}">' if img else ''}</body></html>"""
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.set_content(doc)
        pg.pdf(path=str(destino), format="A4", print_background=True)
        b.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("objetivo", help='"Negocio|https://..."')
    ap.add_argument("--lang", default="es")
    ap.add_argument("--salida", default="prospeccion/salida")
    a = ap.parse_args()
    negocio, _, url = a.objetivo.partition("|")
    carpeta = Path(a.salida) / re.sub(r"[^a-z0-9]+", "-", negocio.lower()).strip("-")
    res = comprobar(url.strip(), carpeta)
    pdf(res, negocio.strip(), a.lang, carpeta / "pagina.png", carpeta / f"aviso-ia_{a.lang}.pdf")
    print(res)


if __name__ == "__main__":
    main()
