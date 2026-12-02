"""Prueba de punta a punta del kit (site/ en 127.0.0.1:4410) y verificacion/resultados.json:
1. 20 sesiones: el aviso de IA se ve y se registra ANTES del primer mensaje.
2. Cada respuesta tiene su entrada en el registro y sus metadatos (data-ai-generated y el id = hash).
3. Escalamiento: el cliente pide un reembolso → cola → una persona aprueba en el panel → el cliente ve la respuesta revisada.
4. axe (WCAG 2.2 AA) en la tienda con el widget abierto, el panel y el caso, claro y oscuro; móvil sin scroll horizontal."""
import functools
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PORT = 4410
B = f"http://127.0.0.1:{PORT}"
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
CLAVE = "albahaca-art50-registro"


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith((".js", ".mjs")) else super().guess_type(path)


def registro(pg):
    return pg.evaluate(f"JSON.parse(localStorage.getItem('{CLAVE}') || '[]')")


def main():
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    out = {"sesiones": [], "axe": {}}
    preguntas = {"es": ["¿Envían a Lisboa?", "¿Cómo devuelvo un libro?", "¿Qué horario tiene la tienda?"],
                 "en": ["Do you ship to Germany?", "How do I return a book?", "Do you sell gift cards?"]}
    with sync_playwright() as p:
        b = p.chromium.launch()
        ok_aviso = ok_resp = total_resp = 0
        for i in range(20):
            lang = "es" if i % 2 == 0 else "en"
            ctx = b.new_context()
            pg = ctx.new_page()
            pg.goto(f"{B}/ejemplo/" + ("" if lang == "es" else "en/"))
            pg.click(".c50-lanzador")
            pg.wait_for_function(f"JSON.parse(localStorage.getItem('{CLAVE}') || '[]').some(e => e.tipo === 'aviso_mostrado')")
            aviso_visible = pg.is_visible(".c50-aviso") and len(pg.inner_text(".c50-aviso")) > 20
            sin_mensajes_antes = pg.locator(".c50-msg").count() == 0
            pg.fill(".c50-campo", preguntas[lang][i % 3])
            pg.click(".c50-enviar")
            pg.wait_for_selector(".c50-ia")
            reg = registro(pg)
            sesion = pg.evaluate("window.__art50.chat.sesion")
            mio = [e for e in reg if e["sesion"] == sesion]
            orden_ok = mio and mio[0]["tipo"] == "aviso_mostrado" and any(e["tipo"] == "mensaje" for e in mio[1:])
            li = pg.locator(".c50-ia").first
            resp = [e for e in mio if e["tipo"] == "respuesta"]
            meta_ok = li.get_attribute("data-ai-generated") == "true" and resp and li.get_attribute("data-art50-id") == resp[-1]["hash"][:16]
            ok_aviso += bool(aviso_visible and sin_mensajes_antes and orden_ok)
            total_resp += 1
            ok_resp += bool(meta_ok)
            out["sesiones"].append({"lang": lang, "aviso_visible": aviso_visible, "sin_mensajes_antes": sin_mensajes_antes, "aviso_registrado_primero": bool(orden_ok), "metadatos": bool(meta_ok)})
            ctx.close()
        # escalamiento de punta a punta (misma sesión de navegador: tienda y panel comparten el registro)
        ctx = b.new_context()
        tienda = ctx.new_page()
        tienda.goto(f"{B}/ejemplo/")
        tienda.click(".c50-lanzador")
        tienda.fill(".c50-campo", "Quiero un reembolso de mi pedido, mi correo es ana@cliente.example")
        tienda.click(".c50-enviar")
        tienda.wait_for_selector(".c50-sistema")
        panel = ctx.new_page()
        panel.goto(f"{B}/panel/")
        panel.wait_for_selector(".pend")
        pend_antes = panel.locator(".pend").count()
        panel.fill(".pend textarea", "Lamentamos el problema. Le devolvemos el importe hoy mismo.")
        panel.fill(".pend .rev", "Lucía (atención al cliente)")
        panel.click(".pend .aprobar")
        panel.wait_for_function("document.querySelectorAll('.pend').length === 0")
        tienda.wait_for_selector(".c50-ia", timeout=10000)
        revisada = tienda.inner_text(".c50-ia")
        reg = registro(tienda)
        cadena = panel.inner_text("#cadena")
        sin_pii = "ana@cliente.example" not in json.dumps(reg)
        out["escalamiento"] = {"pendientes_en_panel": pend_antes, "respuesta_cliente": revisada, "cadena": cadena, "registro_sin_correo_en_claro": sin_pii}
        escal_ok = pend_antes == 1 and "Revisada por una persona" in revisada and "Lucía" in revisada and "íntegra" in cadena and sin_pii
        # axe
        axe = Axe()
        for scheme in ("light", "dark"):
            c2 = b.new_context(color_scheme=scheme)
            pg = c2.new_page()
            for path, abrir in (("/ejemplo/", True), ("/ejemplo/en/", True), ("/panel/", False), ("/", False), ("/es/", False)):
                pg.goto(B + path)
                pg.wait_for_load_state("networkidle")
                if abrir:
                    pg.click(".c50-lanzador")
                    pg.fill(".c50-campo", "¿Envían a Lisboa?")
                    pg.click(".c50-enviar")
                    pg.wait_for_selector(".c50-ia")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            c2.close()
        m = b.new_context(viewport={"width": 390, "height": 844})
        pg = m.new_page()
        movil = {}
        for path in ("/", "/es/", "/ejemplo/", "/panel/"):
            pg.goto(B + path)
            if path == "/ejemplo/":
                pg.click(".c50-lanzador")
            movil[path] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        shots = ROOT / "docs" / "capturas"
        shots.mkdir(parents=True, exist_ok=True)
        pg.set_viewport_size({"width": 1280, "height": 860})
        pg.goto(B + "/ejemplo/")
        pg.click(".c50-lanzador")
        pg.fill(".c50-campo", "¿Envían a Lisboa?")
        pg.click(".c50-enviar")
        pg.wait_for_selector(".c50-ia")
        pg.screenshot(path=str(shots / "tienda-widget.png"))
        pg.goto(B + "/es/")
        pg.screenshot(path=str(shots / "pagina-claro.png"), full_page=True)
        b.close()
    srv.shutdown()
    axe_total = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    out["criterios"] = {"aviso_antes_del_primer_mensaje": {"ok": ok_aviso, "sesiones": 20}, "respuestas_con_registro_y_metadato": {"ok": ok_resp, "total": total_resp},
                        "escalamiento_de_punta_a_punta": escal_ok, "axe_total": axe_total, "movil_sin_scroll_horizontal": movil}
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out["criterios"], ensure_ascii=False, indent=1), json.dumps({k: v for k, v in out["axe"].items() if v}, ensure_ascii=False)[:800])


if __name__ == "__main__":
    main()
