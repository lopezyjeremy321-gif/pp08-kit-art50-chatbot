// Integración de ejemplo: la tienda carga el widget y le conecta un Art50Kit con registro en el navegador.
// (Con un servidor, el registro iría a Postgres o a un archivo JSONL con el SDK de Node o de Python.)
import { Art50Kit, almacenLocal } from "/kit/art50kit.js";
import "/kit/chat-art50.js";
import { proveedorFAQ } from "./proveedor-faq.js";

export const CLAVE = "albahaca-art50-registro";
const kit = new Art50Kit({ proveedor: proveedorFAQ, almacen: almacenLocal(CLAVE), modelo: "faq-albahaca (sin IA generativa en la demo)", presupuestoTokens: 6000 });
const chat = document.querySelector("chat-art50");
chat.conectar(kit);

// Cuando una persona aprueba un escalamiento en el panel (otra pestaña), la respuesta aparece aquí.
const vistos = new Set();
async function revisar() {
  for (const e of await kit.almacen.leer()) {
    if (e.tipo === "escalado_resuelto" && e.sesion === chat.sesion && !vistos.has(e.hash)) {
      vistos.add(e.hash);
      chat.recibirRevisada({ texto: e.datos.texto, metadatos: { ...kit.metadatos(e.datos.id, e.fecha), revisado_por: e.datos.revisor } });
    }
  }
}
window.addEventListener("storage", (ev) => { if (ev.key === CLAVE) revisar(); });
setInterval(revisar, 2000);
window.__art50 = { kit, chat };
