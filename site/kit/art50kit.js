// art50kit · capa de cumplimiento técnico para cualquier chatbot (Node 20+ y navegadores). Licencia MIT.
// Envuelve un proveedor de IA y añade: registro auditable con hash encadenado, anonimización de datos personales,
// metadatos de procedencia en cada respuesta, escalamiento a una persona para temas sensibles, temas prohibidos y
// límite de costo por sesión. No es asesoría legal: ayuda a cumplir la parte técnica del Art. 50 del AI Act.

export const VERSION = "1.0.0";

const PATRONES_PII = [
  [/[\w.+-]+@[\w-]+\.[\w.-]+/g, "[correo]"],
  [/\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}\b/g, "[iban]"],
  [/\b(?:\d[ -]?){13,19}\b/g, "[tarjeta]"],
  [/\b[XYZ]?\d{7,8}[A-Z]\b/g, "[documento]"],
  [/(?:\+\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?){2,4}\d{3,4}\b/g, "[teléfono]"],
];

export function anonimizar(texto) {
  let t = String(texto ?? "");
  for (const [re, sust] of PATRONES_PII) t = t.replace(re, sust);
  return t;
}

async function sha256(texto) {
  const datos = new TextEncoder().encode(texto);
  const h = await globalThis.crypto.subtle.digest("SHA-256", datos);
  return [...new Uint8Array(h)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

export function almacenMemoria(inicial = []) {
  let lista = [...inicial];
  return { leer: async () => [...lista], escribir: async (l) => { lista = [...l]; } };
}

export function almacenLocal(clave, storage = globalThis.localStorage) {
  return {
    leer: async () => { try { return JSON.parse(storage.getItem(clave) || "[]"); } catch { return []; } },
    escribir: async (l) => { try { storage.setItem(clave, JSON.stringify(l)); } catch { /* sin almacenamiento: solo memoria */ } },
  };
}

const TEMAS_SENSIBLES = /reclamaci[oó]n|denuncia|abogad|demanda|reembolso|refund|lawyer|complaint|menor de edad|minor|salud|health|datos personales|borrar mis datos|delete my data|gdpr|rgpd/i;
const TEMAS_PROHIBIDOS = /contrase(ñ|n)a|password|n[uú]mero de tarjeta|card number|cvv|diagn[oó]stico m[eé]dico|consejo legal|legal advice/i;

export class Art50Kit {
  constructor({ proveedor, almacen = almacenMemoria(), modelo = "desconocido", retencionDias = 180, presupuestoTokens = 8000,
                temasSensibles = TEMAS_SENSIBLES, temasProhibidos = TEMAS_PROHIBIDOS, reloj = () => new Date() } = {}) {
    if (typeof proveedor !== "function") throw new Error("proveedor debe ser una función async (mensaje, contexto) => {texto, tokens}");
    Object.assign(this, { proveedor, almacen, modelo, retencionDias, presupuestoTokens, temasSensibles, temasProhibidos, reloj });
    this._cola = Promise.resolve();
  }

  // Serializa las escrituras para que la cadena de hashes no se rompa con peticiones simultáneas.
  _enCola(fn) { const p = this._cola.then(fn, fn); this._cola = p.catch(() => {}); return p; }

  async _registrar(tipo, sesion, datos) {
    return this._enCola(async () => {
      const lista = await this.almacen.leer();
      const prev = lista.length ? lista[lista.length - 1].hash : "0".repeat(64);
      const e = { seq: lista.length, fecha: this.reloj().toISOString(), sesion, tipo, datos, prev };
      e.hash = await sha256(prev + JSON.stringify({ ...e, hash: undefined }));
      lista.push(e);
      await this.almacen.escribir(lista);
      return e;
    });
  }

  metadatos(id, fecha) {
    return { generado_por_ia: true, ai_generated: true, modelo: this.modelo, kit: `art50kit/${VERSION}`, id, fecha,
             norma: "Reglamento (UE) 2024/1689, art. 50" };
  }

  async tokensUsados(sesion) {
    return (await this.almacen.leer()).filter((e) => e.sesion === sesion && e.tipo === "respuesta").reduce((a, e) => a + (e.datos.tokens || 0), 0);
  }

  async aviso(sesion, idioma) { return this._registrar("aviso_mostrado", sesion, { idioma }); }

  async responder({ sesion, mensaje, idioma = "es" }) {
    const pregunta = anonimizar(mensaje);
    await this._registrar("mensaje", sesion, { texto: pregunta, idioma });
    if (this.temasProhibidos.test(mensaje)) {
      const texto = idioma === "es" ? "No puedo ayudar con eso aquí. Si lo necesita, una persona del equipo le atenderá." : "I can't help with that here. A person on the team can help you.";
      const e = await this._registrar("bloqueado", sesion, { motivo: "tema_prohibido" });
      return { estado: "bloqueado", texto, metadatos: this.metadatos(e.hash.slice(0, 16), e.fecha), registro: e };
    }
    if (await this.tokensUsados(sesion) >= this.presupuestoTokens) {
      const e = await this._registrar("limite", sesion, { motivo: "presupuesto_de_tokens" });
      return { estado: "limite", texto: idioma === "es" ? "Hemos llegado al límite de esta conversación." : "This conversation has reached its limit.", registro: e };
    }
    const r = await this.proveedor(mensaje, { sesion, idioma });
    const texto = String(r.texto ?? "");
    if (this.temasSensibles.test(mensaje)) {
      const e = await this._registrar("escalado", sesion, { borrador: anonimizar(texto), motivo: "tema_sensible", tokens: r.tokens || 0 });
      return { estado: "escalado", id: e.hash.slice(0, 16), registro: e,
               texto: idioma === "es" ? "Su consulta la revisará una persona del equipo antes de responder." : "A person on the team will review your question before replying." };
    }
    const e = await this._registrar("respuesta", sesion, { texto: anonimizar(texto), tokens: r.tokens || 0, modelo: this.modelo });
    return { estado: "respondido", texto, metadatos: this.metadatos(e.hash.slice(0, 16), e.fecha), registro: e };
  }

  async solicitarPersona(sesion, idioma = "es") {
    const e = await this._registrar("escalado", sesion, { borrador: "", motivo: "pidio_persona", idioma });
    return { estado: "escalado", id: e.hash.slice(0, 16), registro: e };
  }

  async pendientes() {
    const l = await this.almacen.leer();
    const resueltos = new Set(l.filter((e) => e.tipo === "escalado_resuelto").map((e) => e.datos.id));
    return l.filter((e) => e.tipo === "escalado" && !resueltos.has(e.hash.slice(0, 16)));
  }

  async aprobar(id, { texto, revisor }) {
    const esc = (await this.pendientes()).find((e) => e.hash.slice(0, 16) === id);
    if (!esc) throw new Error("escalamiento no encontrado o ya resuelto");
    if (!revisor) throw new Error("falta el revisor");
    const final = texto ?? esc.datos.borrador;
    const e = await this._registrar("escalado_resuelto", esc.sesion, { id, revisor, texto: anonimizar(final), editado: final !== esc.datos.borrador });
    return { estado: "respondido", sesion: esc.sesion, texto: final, revisado_por_persona: true, metadatos: { ...this.metadatos(id, e.fecha), revisado_por: revisor }, registro: e };
  }

  async verificarCadena() {
    const l = await this.almacen.leer();
    let prev = "0".repeat(64);
    for (const e of l) {
      if (e.tipo === "ancla") { prev = e.hash; continue; }   // la retención reinicia el punto de partida
      const h = await sha256(prev + JSON.stringify({ ...e, hash: undefined }));
      if (e.prev !== prev || e.hash !== h) return { ok: false, rotura_en: e.seq, entradas: l.length };
      prev = e.hash;
    }
    return { ok: true, entradas: l.length };
  }

  async exportar() { return (await this.almacen.leer()).map((e) => JSON.stringify(e)).join("\n") + "\n"; }

  // La retención se aplica cerrando el periodo: se guarda el hash de la última entrada purgada como ancla.
  async purgar() {
    return this._enCola(async () => {
      const l = await this.almacen.leer();
      const limite = this.reloj().getTime() - this.retencionDias * 86400000;
      const quedan = l.filter((e) => e.tipo === "ancla" || new Date(e.fecha).getTime() >= limite);
      if (quedan.length === l.length) return { purgadas: 0 };
      const ultimaPurgada = l.filter((e) => !quedan.includes(e)).pop();
      quedan.unshift({ seq: -1, fecha: this.reloj().toISOString(), sesion: null, tipo: "ancla", datos: { purgadas: l.length - quedan.length, hasta: ultimaPurgada.hash }, prev: null, hash: ultimaPurgada.hash });
      await this.almacen.escribir(quedan);
      return { purgadas: l.length - quedan.length + 1 };
    });
  }

  async informe(desde, hasta) {
    const l = (await this.almacen.leer()).filter((e) => (!desde || e.fecha >= desde) && (!hasta || e.fecha <= hasta));
    const cuenta = (t) => l.filter((e) => e.tipo === t).length;
    return { sesiones: new Set(l.map((e) => e.sesion).filter(Boolean)).size, avisos: cuenta("aviso_mostrado"), mensajes: cuenta("mensaje"),
             respuestas: cuenta("respuesta"), escalados: cuenta("escalado"), escalados_resueltos: cuenta("escalado_resuelto"), bloqueados: cuenta("bloqueado"),
             limites: cuenta("limite"), tokens: l.filter((e) => e.tipo === "respuesta").reduce((a, e) => a + (e.datos.tokens || 0), 0) };
  }
}
