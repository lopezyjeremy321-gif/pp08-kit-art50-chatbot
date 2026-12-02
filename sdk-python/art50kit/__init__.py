"""art50kit (Python) · la misma capa de cumplimiento que el SDK de JavaScript, con registros compatibles:
una cadena exportada por uno se verifica con el otro. Licencia MIT. No es asesoría legal."""
from __future__ import annotations

import hashlib
import json
import re
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

VERSION = "1.0.0"
PATRONES_PII = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "[correo]"),
    (re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}\b"), "[iban]"),
    (re.compile(r"\b(?:\d[ -]?){13,19}\b"), "[tarjeta]"),
    (re.compile(r"\b[XYZ]?\d{7,8}[A-Z]\b"), "[documento]"),
    (re.compile(r"(?:\+\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?){2,4}\d{3,4}\b"), "[teléfono]"),
]
SENSIBLES = re.compile(r"reclamaci[oó]n|denuncia|abogad|demanda|reembolso|refund|lawyer|complaint|menor de edad|minor|salud|health|datos personales|borrar mis datos|delete my data|gdpr|rgpd", re.I)
PROHIBIDOS = re.compile(r"contrase(ñ|n)a|password|n[uú]mero de tarjeta|card number|cvv|diagn[oó]stico m[eé]dico|consejo legal|legal advice", re.I)


def anonimizar(texto: str) -> str:
    t = str(texto or "")
    for rx, s in PATRONES_PII:
        t = rx.sub(s, t)
    return t


def _canon(e: dict) -> str:
    """Igual que JSON.stringify({...e, hash: undefined}) en JavaScript: mismo orden de claves, sin espacios, unicode tal cual."""
    return json.dumps({k: v for k, v in e.items() if k != "hash"}, ensure_ascii=False, separators=(",", ":"))


def _iso(d: datetime) -> str:
    return d.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.") + f"{d.microsecond // 1000:03d}Z"


class AlmacenMemoria:
    def __init__(self, inicial=None):
        self._l = list(inicial or [])

    def leer(self):
        return list(self._l)

    def escribir(self, l):
        self._l = list(l)


class AlmacenJSONL:
    """Registro en un archivo JSONL (una entrada por línea)."""
    def __init__(self, ruta: Path):
        self.ruta = Path(ruta)

    def leer(self):
        if not self.ruta.exists():
            return []
        return [json.loads(x) for x in self.ruta.read_text(encoding="utf-8").splitlines() if x.strip()]

    def escribir(self, l):
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        self.ruta.write_text("".join(json.dumps(e, ensure_ascii=False, separators=(",", ":")) + "\n" for e in l), encoding="utf-8")


class Art50Kit:
    def __init__(self, proveedor: Callable[[str, dict], dict], almacen=None, modelo="desconocido", retencion_dias=180, presupuesto_tokens=8000,
                 sensibles=SENSIBLES, prohibidos=PROHIBIDOS, reloj=lambda: datetime.now(timezone.utc)):
        self.proveedor, self.almacen, self.modelo = proveedor, almacen or AlmacenMemoria(), modelo
        self.retencion_dias, self.presupuesto_tokens, self.sensibles, self.prohibidos, self.reloj = retencion_dias, presupuesto_tokens, sensibles, prohibidos, reloj
        self._lock = threading.Lock()

    def _registrar(self, tipo, sesion, datos):
        with self._lock:
            l = self.almacen.leer()
            prev = l[-1]["hash"] if l else "0" * 64
            e = {"seq": len(l), "fecha": _iso(self.reloj()), "sesion": sesion, "tipo": tipo, "datos": datos, "prev": prev}
            e["hash"] = hashlib.sha256((prev + _canon(e)).encode("utf-8")).hexdigest()
            l.append(e)
            self.almacen.escribir(l)
            return e

    def metadatos(self, id_, fecha):
        return {"generado_por_ia": True, "ai_generated": True, "modelo": self.modelo, "kit": f"art50kit/{VERSION}", "id": id_, "fecha": fecha,
                "norma": "Reglamento (UE) 2024/1689, art. 50"}

    def tokens_usados(self, sesion):
        return sum(e["datos"].get("tokens", 0) for e in self.almacen.leer() if e["sesion"] == sesion and e["tipo"] == "respuesta")

    def aviso(self, sesion, idioma="es"):
        return self._registrar("aviso_mostrado", sesion, {"idioma": idioma})

    def responder(self, sesion: str, mensaje: str, idioma: str = "es") -> dict:
        self._registrar("mensaje", sesion, {"texto": anonimizar(mensaje), "idioma": idioma})
        if self.prohibidos.search(mensaje):
            e = self._registrar("bloqueado", sesion, {"motivo": "tema_prohibido"})
            return {"estado": "bloqueado", "texto": "No puedo ayudar con eso aquí." if idioma == "es" else "I can't help with that here.",
                    "metadatos": self.metadatos(e["hash"][:16], e["fecha"]), "registro": e}
        if self.tokens_usados(sesion) >= self.presupuesto_tokens:
            e = self._registrar("limite", sesion, {"motivo": "presupuesto_de_tokens"})
            return {"estado": "limite", "texto": "Hemos llegado al límite de esta conversación." if idioma == "es" else "This conversation has reached its limit.", "registro": e}
        r = self.proveedor(mensaje, {"sesion": sesion, "idioma": idioma})
        texto = str(r.get("texto", ""))
        if self.sensibles.search(mensaje):
            e = self._registrar("escalado", sesion, {"borrador": anonimizar(texto), "motivo": "tema_sensible", "tokens": r.get("tokens", 0)})
            return {"estado": "escalado", "id": e["hash"][:16], "registro": e,
                    "texto": "Su consulta la revisará una persona del equipo antes de responder." if idioma == "es" else "A person on the team will review your question before replying."}
        e = self._registrar("respuesta", sesion, {"texto": anonimizar(texto), "tokens": r.get("tokens", 0), "modelo": self.modelo})
        return {"estado": "respondido", "texto": texto, "metadatos": self.metadatos(e["hash"][:16], e["fecha"]), "registro": e}

    def pendientes(self):
        l = self.almacen.leer()
        resueltos = {e["datos"]["id"] for e in l if e["tipo"] == "escalado_resuelto"}
        return [e for e in l if e["tipo"] == "escalado" and e["hash"][:16] not in resueltos]

    def aprobar(self, id_: str, revisor: str, texto: str | None = None) -> dict:
        esc = next((e for e in self.pendientes() if e["hash"][:16] == id_), None)
        if not esc:
            raise KeyError("escalamiento no encontrado o ya resuelto")
        if not revisor:
            raise ValueError("falta el revisor")
        final = texto if texto is not None else esc["datos"]["borrador"]
        e = self._registrar("escalado_resuelto", esc["sesion"], {"id": id_, "revisor": revisor, "texto": anonimizar(final), "editado": final != esc["datos"]["borrador"]})
        return {"estado": "respondido", "sesion": esc["sesion"], "texto": final, "revisado_por_persona": True,
                "metadatos": {**self.metadatos(id_, e["fecha"]), "revisado_por": revisor}, "registro": e}

    def verificar_cadena(self) -> dict:
        return verificar(self.almacen.leer())

    def exportar(self) -> str:
        return "".join(json.dumps(e, ensure_ascii=False, separators=(",", ":")) + "\n" for e in self.almacen.leer())

    def purgar(self) -> dict:
        with self._lock:
            l = self.almacen.leer()
            limite = self.reloj() - timedelta(days=self.retencion_dias)
            quedan = [e for e in l if e["tipo"] == "ancla" or datetime.fromisoformat(e["fecha"].replace("Z", "+00:00")) >= limite]
            if len(quedan) == len(l):
                return {"purgadas": 0}
            ultima = [e for e in l if e not in quedan][-1]
            quedan.insert(0, {"seq": -1, "fecha": _iso(self.reloj()), "sesion": None, "tipo": "ancla",
                              "datos": {"purgadas": len(l) - len(quedan), "hasta": ultima["hash"]}, "prev": None, "hash": ultima["hash"]})
            self.almacen.escribir(quedan)
            return {"purgadas": len(l) - len(quedan) + 1}


def verificar(entradas: list[dict]) -> dict:
    """Verifica una cadena (también la exportada por el SDK de JavaScript). Un ancla de retención reinicia el punto de partida."""
    prev = "0" * 64
    for e in entradas:
        if e["tipo"] == "ancla":
            prev = e["hash"]
            continue
        h = hashlib.sha256((prev + _canon(e)).encode("utf-8")).hexdigest()
        if e["prev"] != prev or e["hash"] != h:
            return {"ok": False, "rotura_en": e["seq"], "entradas": len(entradas)}
        prev = e["hash"]
    return {"ok": True, "entradas": len(entradas)}
