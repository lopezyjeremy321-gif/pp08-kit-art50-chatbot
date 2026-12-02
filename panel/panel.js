// Panel de supervisión: conversaciones, escalamientos pendientes, verificación de la cadena, informe y exportación.
import { Art50Kit, almacenLocal } from "/kit/art50kit.js";

const CLAVE = "albahaca-art50-registro";
const kit = new Art50Kit({ proveedor: async () => ({ texto: "" }), almacen: almacenLocal(CLAVE), modelo: "panel" });
const $ = (s) => document.querySelector(s);
const ES = document.documentElement.lang === "es";

function fila(celdas) {
  const tr = document.createElement("tr");
  for (const c of celdas) { const td = document.createElement("td"); td.textContent = c; tr.append(td); }
  return tr;
}

async function pintar() {
  const l = await kit.almacen.leer();
  const inf = await kit.informe();
  $("#informe").textContent = ES
    ? `${inf.sesiones} sesiones · ${inf.avisos} avisos de IA mostrados · ${inf.respuestas} respuestas · ${inf.escalados} escalamientos (${inf.escalados_resueltos} resueltos) · ${inf.bloqueados} bloqueos · ${inf.tokens} tokens`
    : `${inf.sesiones} sessions · ${inf.avisos} AI notices shown · ${inf.respuestas} answers · ${inf.escalados} escalations (${inf.escalados_resueltos} resolved) · ${inf.bloqueados} blocked · ${inf.tokens} tokens`;
  const v = await kit.verificarCadena();
  $("#cadena").textContent = v.ok ? (ES ? `Cadena íntegra: ${v.entradas} entradas verificadas.` : `Chain intact: ${v.entradas} entries verified.`)
    : (ES ? `Cadena ROTA en la entrada ${v.rotura_en}.` : `Chain BROKEN at entry ${v.rotura_en}.`);
  $("#cadena").className = v.ok ? "ok" : "mal";
  const tb = $("#registro tbody");
  tb.textContent = "";
  for (const e of l.slice(-60).reverse()) tb.append(fila([e.seq, e.fecha.replace("T", " ").slice(0, 19), e.sesion || "—", e.tipo, (e.datos.texto || e.datos.borrador || e.datos.motivo || "").slice(0, 120), e.hash.slice(0, 12)]));
  const pend = await kit.pendientes();
  const ul = $("#pendientes");
  ul.textContent = "";
  $("#n-pend").textContent = String(pend.length);
  for (const p of pend) {
    const id = p.hash.slice(0, 16);
    const li = document.createElement("li");
    li.className = "pend";
    const preg = [...l].reverse().find((e) => e.sesion === p.sesion && e.tipo === "mensaje" && e.seq < p.seq);
    li.innerHTML = `<p class="q"></p><label>${ES ? "Respuesta que verá el cliente" : "Reply the customer will see"}<textarea rows="3"></textarea></label>
      <div class="fila"><label>${ES ? "Revisor" : "Reviewer"} <input type="text" class="rev" autocomplete="name"></label><button type="button" class="aprobar">${ES ? "Aprobar y enviar" : "Approve and send"}</button></div><p class="err" role="alert"></p>`;
    li.querySelector(".q").textContent = `${p.datos.motivo === "pidio_persona" ? (ES ? "Pidió hablar con una persona" : "Asked for a person") : (ES ? "Tema sensible" : "Sensitive topic")} · ${preg ? preg.datos.texto : ""}`;
    li.querySelector("textarea").value = p.datos.borrador || "";
    li.querySelector(".aprobar").addEventListener("click", async () => {
      try {
        await kit.aprobar(id, { texto: li.querySelector("textarea").value.trim() || undefined, revisor: li.querySelector(".rev").value.trim() });
        pintar();
      } catch (err) { li.querySelector(".err").textContent = err.message; }
    });
    ul.append(li);
  }
}

$("#exportar").addEventListener("click", async () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([await kit.exportar()], { type: "application/x-ndjson" }));
  a.download = `registro-art50-${new Date().toISOString().slice(0, 10)}.jsonl`;
  a.click();
});
$("#actualizar").addEventListener("click", pintar);
window.addEventListener("storage", (e) => { if (e.key === CLAVE) pintar(); });
pintar();
