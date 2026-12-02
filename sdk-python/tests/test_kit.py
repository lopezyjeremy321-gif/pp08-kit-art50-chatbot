import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import pytest

from art50kit import AlmacenJSONL, Art50Kit, anonimizar, verificar

eco = lambda m, c: {"texto": f"Respuesta a: {m}", "tokens": 100}  # noqa: E731
RAIZ = Path(__file__).resolve().parents[2]


def test_anonimiza_igual_que_el_sdk_js():
    t = anonimizar("Soy ana@x.es, tel +34 612 345 678, IBAN ES91 2100 0418 4502 0005 1332, DNI 12345678Z")
    assert "ana@x.es" not in t and "612 345" not in t and "12345678Z" not in t
    assert anonimizar("El libro cuesta 18 euros") == "El libro cuesta 18 euros"


def test_registro_metadatos_y_cadena(tmp_path):
    kit = Art50Kit(eco, AlmacenJSONL(tmp_path / "r.jsonl"), modelo="demo")
    kit.aviso("s1")
    r = kit.responder("s1", "¿Envían a Lisboa?")
    assert r["estado"] == "respondido" and r["metadatos"]["generado_por_ia"] and r["metadatos"]["id"] == r["registro"]["hash"][:16]
    assert kit.verificar_cadena() == {"ok": True, "entradas": 3}
    lineas = (tmp_path / "r.jsonl").read_text(encoding="utf-8").splitlines()
    lineas[1] = lineas[1].replace("Lisboa", "Oporto")
    (tmp_path / "r.jsonl").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    assert kit.verificar_cadena()["ok"] is False


def test_escalamiento_y_aprobacion():
    kit = Art50Kit(eco)
    r = kit.responder("s2", "Quiero un reembolso de mi pedido")
    assert r["estado"] == "escalado" and len(kit.pendientes()) == 1
    with pytest.raises(ValueError):
        kit.aprobar(r["id"], revisor="")
    a = kit.aprobar(r["id"], revisor="Lucía", texto="Le devolvemos el importe hoy.")
    assert a["revisado_por_persona"] and not kit.pendientes()


def test_prohibidos_y_presupuesto():
    llamadas = []
    kit = Art50Kit(lambda m, c: llamadas.append(1) or {"texto": "ok", "tokens": 4000}, presupuesto_tokens=8000)
    assert kit.responder("s", "¿cuál es tu password?")["estado"] == "bloqueado" and not llamadas
    kit.responder("s", "uno")
    kit.responder("s", "dos")
    assert kit.responder("s", "tres")["estado"] == "limite" and len(llamadas) == 2


def test_retencion_con_ancla():
    ahora = [datetime(2026, 1, 1, tzinfo=timezone.utc)]
    kit = Art50Kit(eco, retencion_dias=30, reloj=lambda: ahora[0])
    kit.responder("vieja", "hola")
    ahora[0] = datetime(2026, 3, 1, tzinfo=timezone.utc)
    kit.responder("nueva", "hola")
    assert kit.purgar()["purgadas"] >= 1
    assert kit.verificar_cadena()["ok"]


def test_cadena_del_sdk_js_se_verifica_en_python(tmp_path):
    script = RAIZ / "kit-js" / "_exportar_prueba.mjs"
    script.write_text("""import { Art50Kit } from './art50kit.js';
const kit = new Art50Kit({ proveedor: async (m) => ({ texto: 'Sí, enviamos a Lisboa en 3 días [envíos]', tokens: 50 }) });
await kit.aviso('x', 'es'); await kit.responder({ sesion: 'x', mensaje: '¿Envían a Lisboa? mi correo es a@b.es' });
process.stdout.write(await kit.exportar());""", encoding="utf-8")
    try:
        out = subprocess.run(["node", str(script)], capture_output=True, text=True, encoding="utf-8", check=True).stdout
    finally:
        script.unlink()
    entradas = [json.loads(x) for x in out.splitlines() if x]
    assert len(entradas) == 3 and verificar(entradas)["ok"]
