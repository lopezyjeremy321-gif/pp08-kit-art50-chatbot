// <chat-art50> · widget de chat con el aviso de IA ANTES del primer mensaje y siempre visible. Licencia MIT.
// Atributos: lang (es|en|fr|de, por defecto el del documento), empresa, privacidad (URL), titulo.
// Se conecta a un Art50Kit con: elemento.conectar(kit). Sin estilos en línea (compatible con CSP estricta).
import { Art50Kit } from "./art50kit.js";

const TXT = {
  es: { abrir: "Abrir el chat", cerrar: "Cerrar el chat", aviso: "Está hablando con un asistente de inteligencia artificial de {e}, no con una persona.", persona: "Hablar con una persona",
        privacidad: "Aviso de privacidad", guardar: "Guardar esta conversación para que el equipo la revise", enviar: "Enviar", campo: "Escriba su pregunta",
        escalado: "Una persona del equipo revisará su consulta.", personaOk: "Hemos avisado al equipo; le responderá una persona.", ia: "Respuesta generada por IA", revisada: "Revisada por una persona", titulo: "Ayuda" },
  en: { abrir: "Open chat", cerrar: "Close chat", aviso: "You are chatting with an AI assistant from {e}, not a person.", persona: "Talk to a person",
        privacidad: "Privacy notice", guardar: "Save this conversation so the team can review it", enviar: "Send", campo: "Type your question",
        escalado: "A person on the team will review your question.", personaOk: "We have notified the team; a person will reply.", ia: "AI-generated answer", revisada: "Reviewed by a person", titulo: "Help" },
  fr: { abrir: "Ouvrir le chat", cerrar: "Fermer le chat", aviso: "Vous échangez avec un assistant d'intelligence artificielle de {e}, pas avec une personne.", persona: "Parler à une personne",
        privacidad: "Politique de confidentialité", guardar: "Enregistrer cette conversation pour que l'équipe la consulte", enviar: "Envoyer", campo: "Écrivez votre question",
        escalado: "Une personne de l'équipe examinera votre demande.", personaOk: "Nous avons prévenu l'équipe ; une personne vous répondra.", ia: "Réponse générée par IA", revisada: "Vérifiée par une personne", titulo: "Aide" },
  de: { abrir: "Chat öffnen", cerrar: "Chat schließen", aviso: "Sie chatten mit einem KI-Assistenten von {e}, nicht mit einem Menschen.", persona: "Mit einem Menschen sprechen",
        privacidad: "Datenschutzhinweis", guardar: "Dieses Gespräch speichern, damit das Team es prüfen kann", enviar: "Senden", campo: "Ihre Frage",
        escalado: "Ein Mitglied des Teams prüft Ihre Anfrage.", personaOk: "Wir haben das Team informiert; ein Mensch antwortet Ihnen.", ia: "KI-generierte Antwort", revisada: "Von einem Menschen geprüft", titulo: "Hilfe" },
};

let n = 0;
export class ChatArt50 extends HTMLElement {
  connectedCallback() {
    if (this._listo) return;
    this._listo = true;
    const lang = (this.getAttribute("lang") || document.documentElement.lang || "es").slice(0, 2);
    this.t = TXT[lang] || TXT.es;
    this.lang = TXT[lang] ? lang : "es";
    this.sesion = `s-${Date.now().toString(36)}-${(n++).toString(36)}-${Math.random().toString(36).slice(2, 7)}`;
    const id = `chat-${n}`;
    const e = this.getAttribute("empresa") || "la empresa";
    this.innerHTML = `
<button type="button" class="c50-lanzador" aria-expanded="false" aria-controls="${id}">${this.t.abrir}</button>
<section class="c50-panel" id="${id}" aria-label="${this.getAttribute("titulo") || this.t.titulo}" hidden>
  <p class="c50-aviso" role="note" data-art50="aviso"></p>
  <div class="c50-acciones"><button type="button" class="c50-persona"></button> <a class="c50-priv"></a></div>
  <ol class="c50-mensajes" aria-live="polite"></ol>
  <form class="c50-form"><label class="c50-check"><input type="checkbox" class="c50-guardar"> <span></span></label>
  <label class="c50-etq"><span></span><textarea class="c50-campo" rows="2" maxlength="1000" required></textarea></label>
  <button type="submit" class="c50-enviar"></button></form>
</section>`;
    const $ = (s) => this.querySelector(s);
    $(".c50-aviso").textContent = this.t.aviso.replace("{e}", e);
    $(".c50-persona").textContent = this.t.persona;
    const priv = $(".c50-priv");
    priv.textContent = this.t.privacidad; priv.href = this.getAttribute("privacidad") || "#privacidad";
    $(".c50-check span").textContent = this.t.guardar;
    $(".c50-etq span").textContent = this.t.campo;
    $(".c50-enviar").textContent = this.t.enviar;
    this.panel = $(".c50-panel");
    this.lista = $(".c50-mensajes");
    const lanz = $(".c50-lanzador");
    lanz.addEventListener("click", () => this.alternar());
    this.addEventListener("keydown", (ev) => { if (ev.key === "Escape" && !this.panel.hidden) { this.alternar(); lanz.focus(); } });
    $(".c50-form").addEventListener("submit", (ev) => { ev.preventDefault(); this.enviar($(".c50-campo")); });
    $(".c50-persona").addEventListener("click", () => this.pedirPersona());
  }

  conectar(kit) { if (!(kit instanceof Art50Kit)) throw new Error("se esperaba un Art50Kit"); this.kit = kit; return this; }

  async alternar() {
    const abrir = this.panel.hidden;
    this.panel.hidden = !abrir;
    const lanz = this.querySelector(".c50-lanzador");
    lanz.setAttribute("aria-expanded", String(abrir));
    lanz.textContent = abrir ? this.t.cerrar : this.t.abrir;
    if (abrir && !this._avisado) {   // el aviso se registra en cuanto se ve, antes de cualquier mensaje
      this._avisado = true;
      await this.kit?.aviso(this.sesion, this.lang);
      this.dispatchEvent(new CustomEvent("art50:aviso", { detail: { sesion: this.sesion }, bubbles: true }));
    }
    if (abrir) this.querySelector(".c50-campo").focus();
  }

  burbuja(texto, quien, meta) {
    const li = document.createElement("li");
    li.className = `c50-msg c50-${quien}`;
    const p = document.createElement("p");
    p.textContent = texto;
    li.append(p);
    if (meta) {
      li.dataset.aiGenerated = String(!!meta.generado_por_ia);
      li.dataset.art50Id = meta.id || "";
      const s = document.createElement("small");
      s.textContent = meta.revisado_por ? `${this.t.revisada} · ${meta.revisado_por}` : this.t.ia;
      li.append(s);
    }
    this.lista.append(li);
    li.scrollIntoView?.({ block: "nearest" });
    return li;
  }

  async enviar(campo) {
    const texto = campo.value.trim();
    if (!texto || !this.kit) return;
    campo.value = "";
    this.burbuja(texto, "usuario");
    const r = await this.kit.responder({ sesion: this.sesion, mensaje: texto, idioma: this.lang });
    if (r.estado === "escalado") {
      this.burbuja(this.t.escalado, "sistema");
      this.dispatchEvent(new CustomEvent("art50:escalado", { detail: { id: r.id, sesion: this.sesion }, bubbles: true }));
    } else {
      this.burbuja(r.texto, "ia", r.metadatos);
    }
    this.dispatchEvent(new CustomEvent("art50:respuesta", { detail: r, bubbles: true }));
    return r;
  }

  recibirRevisada(r) { this.burbuja(r.texto, "ia", r.metadatos); }

  async pedirPersona() {
    if (!this.kit) return;
    const r = await this.kit.solicitarPersona(this.sesion, this.lang);
    this.burbuja(this.t.personaOk, "sistema");
    this.dispatchEvent(new CustomEvent("art50:escalado", { detail: { id: r.id, sesion: this.sesion }, bubbles: true }));
  }
}
customElements.define("chat-art50", ChatArt50);
