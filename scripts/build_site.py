"""Genera site/: caso (/, /es/), tienda de ejemplo con el widget (/ejemplo/ ES, /ejemplo/en/ EN), panel (/panel/),
plantillas (/plantillas/) y el kit (/kit/). Cifras de verificacion/resultados.json si existe. Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
URL = "https://pp08-kit-art50-chatbot.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/pp08-kit-art50-chatbot"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape

LIBROS = [("El jardín de albahaca", "Novela · 18,90 €"), ("Cocina mediterránea en 30 minutos", "Cocina · 24,00 €"), ("Atlas de Europa para niños", "Infantil · 15,50 €"),
          ("Poemas del Atlántico", "Poesía · 12,00 €"), ("Guía de Lisboa a pie", "Viajes · 16,90 €"), ("Historia breve del papel", "Ensayo · 21,00 €")]


def tienda(lang: str) -> str:
    es = lang == "es"
    libros = "".join(f'<li class="libro"><div class="tapa t{k}" aria-hidden="true"></div><h2>{E(t)}</h2><p>{E(d)}</p></li>' for k, (t, d) in enumerate(LIBROS))
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Librería Albahaca (demo)</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/ejemplo/tienda.css"><link rel="stylesheet" href="/kit/chat-art50.css"></head>
<body><aside class="aviso-demo" aria-label="Demo"><p>{"Tienda inventada para mostrar el kit del Art. 50 · el chat responde con preguntas frecuentes, sin IA de pago · el registro se guarda solo en este navegador" if es else "Invented shop to show the Art. 50 kit · the chat answers from an FAQ, no paid AI · the log is stored only in this browser"} · <a href="{"/es/" if es else "/"}">{"volver al caso" if es else "back to the case"}</a> · <a href="/panel/">{"panel de supervisión" if es else "supervision panel"}</a></p></aside>
<header class="cab"><a class="marca" href="./">Librería Albahaca</a><nav aria-label="{"Idioma" if es else "Language"}"><a href="{"/ejemplo/en/" if es else "/ejemplo/"}" lang="{"en" if es else "es"}">{"English" if es else "Español"}</a></nav></header>
<main><section class="portada"><h1>{"Libros con olor a verano" if es else "Books that smell like summer"}</h1><p>{"Librería independiente (inventada) con envío a toda la UE." if es else "An (invented) independent bookshop shipping across the EU."}</p></section>
<ul class="libros">{libros}</ul>
<section id="privacidad" class="priv"><h2>{"Aviso de privacidad (demo)" if es else "Privacy notice (demo)"}</h2><p>{"El chat guarda un registro de cada conversación, sin datos personales en claro, durante 180 días, para supervisión y auditoría. Puede pedir hablar con una persona en cualquier momento." if es else "The chat keeps a log of each conversation, with personal data masked, for 180 days, for supervision and audit. You can ask for a person at any time."}</p></section></main>
<chat-art50 lang="{lang}" empresa="Librería Albahaca (demo)" privacidad="#privacidad"></chat-art50>
<script type="module" src="/ejemplo/app.js"></script></body></html>"""


def panel() -> str:
    return """<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Panel de supervisión · art50kit</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/panel/panel.css"></head>
<body><header class="cab"><h1>Panel de supervisión</h1><p>Librería Albahaca (demo) · el registro de este navegador · <a href="/ejemplo/">abrir la tienda</a> · <a href="/es/">volver al caso</a></p></header>
<main><section aria-labelledby="h-inf"><h2 id="h-inf">Informe</h2><p id="informe" role="status"></p><p id="cadena"></p>
<div class="fila"><button type="button" id="actualizar">Actualizar</button><button type="button" id="exportar">Exportar registro para auditoría (JSONL)</button></div></section>
<section aria-labelledby="h-pend"><h2 id="h-pend">Escalamientos pendientes (<span id="n-pend">0</span>)</h2><ul id="pendientes" class="pendientes"></ul></section>
<section aria-labelledby="h-reg"><h2 id="h-reg">Registro (últimas 60 entradas)</h2><div class="scroll"><table id="registro"><caption>Cada entrada guarda el hash de la anterior</caption>
<thead><tr><th scope="col">N.º</th><th scope="col">Fecha (UTC)</th><th scope="col">Sesión</th><th scope="col">Tipo</th><th scope="col">Contenido (datos personales ocultos)</th><th scope="col">Hash</th></tr></thead><tbody></tbody></table></div></section></main>
<script type="module" src="/panel/panel.js"></script></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "es").mkdir(parents=True)
    shutil.copytree(ROOT / "kit-js", SITE / "kit", ignore=shutil.ignore_patterns("*.test.mjs", "_*"))
    (SITE / "ejemplo" / "en").mkdir(parents=True)
    for f in ("app.js", "proveedor-faq.js", "tienda.css"):
        shutil.copy(ROOT / "ejemplo" / f, SITE / "ejemplo" / f)
    (SITE / "ejemplo" / "index.html").write_text(tienda("es"), encoding="utf-8")
    (SITE / "ejemplo" / "en" / "index.html").write_text(tienda("en"), encoding="utf-8")
    (SITE / "panel").mkdir()
    for f in ("panel.js", "panel.css"):
        shutil.copy(ROOT / "panel" / f, SITE / "panel" / f)
    (SITE / "panel" / "index.html").write_text(panel(), encoding="utf-8")
    shutil.copytree(ROOT / "plantillas", SITE / "plantillas")
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    import caso   # páginas del caso (scripts/caso.py)
    res = json.loads((ROOT / "verificacion" / "resultados.json").read_text(encoding="utf-8")) if (ROOT / "verificacion" / "resultados.json").exists() else None
    (SITE / "index.html").write_text(caso.page("en", res), encoding="utf-8")
    (SITE / "es" / "index.html").write_text(caso.page("es", res), encoding="utf-8")
    if (ROOT / "web" / "demo.mp4").exists():
        (SITE / "media").mkdir(exist_ok=True)
        shutil.copy(ROOT / "web" / "demo.mp4", SITE / "media" / "demo.mp4")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /panel/\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/", "/es/")) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
