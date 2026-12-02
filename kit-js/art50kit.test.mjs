import { test } from "node:test";
import assert from "node:assert/strict";
import { Art50Kit, almacenMemoria, anonimizar } from "./art50kit.js";

const eco = async (m) => ({ texto: `Respuesta a: ${m}`, tokens: 100 });

test("anonimiza correos, teléfonos, IBAN, tarjetas y documentos", () => {
  const t = anonimizar("Soy ana@x.es, tel +34 612 345 678, IBAN ES91 2100 0418 4502 0005 1332, tarjeta 4111 1111 1111 1111, DNI 12345678Z");
  assert.ok(!/ana@x\.es|612 345|2100 0418|4111|12345678Z/.test(t), t);
  assert.match(t, /\[correo\].*\[teléfono\].*\[iban\].*\[tarjeta\].*\[documento\]/);
  assert.equal(anonimizar("El libro cuesta 18 euros y llega en 3 días"), "El libro cuesta 18 euros y llega en 3 días");
});

test("cada respuesta queda registrada con metadatos y la cadena se puede verificar", async () => {
  const kit = new Art50Kit({ proveedor: eco, modelo: "demo" });
  await kit.aviso("s1", "es");
  const r = await kit.responder({ sesion: "s1", mensaje: "¿Tienen envío a Lisboa?" });
  assert.equal(r.estado, "respondido");
  assert.equal(r.metadatos.generado_por_ia, true);
  assert.equal(r.metadatos.id, r.registro.hash.slice(0, 16));
  assert.deepEqual(await kit.verificarCadena(), { ok: true, entradas: 3 });
});

test("una entrada alterada rompe la cadena", async () => {
  const alm = almacenMemoria();
  const kit = new Art50Kit({ proveedor: eco, almacen: alm });
  await kit.responder({ sesion: "s", mensaje: "hola" });
  await kit.responder({ sesion: "s", mensaje: "adiós" });
  const l = await alm.leer();
  l[1].datos.texto = "otra cosa";
  await alm.escribir(l);
  const v = await kit.verificarCadena();
  assert.equal(v.ok, false);
  assert.equal(v.rotura_en, 1);
});

test("temas sensibles se escalan y solo salen con la aprobación de una persona", async () => {
  const kit = new Art50Kit({ proveedor: eco });
  const r = await kit.responder({ sesion: "s2", mensaje: "Quiero poner una reclamación por un pedido" });
  assert.equal(r.estado, "escalado");
  assert.equal((await kit.pendientes()).length, 1);
  await assert.rejects(() => kit.aprobar(r.id, { texto: "x" }), /revisor/);
  const a = await kit.aprobar(r.id, { texto: "Lamentamos el problema; le escribimos hoy.", revisor: "Lucía" });
  assert.equal(a.revisado_por_persona, true);
  assert.equal((await kit.pendientes()).length, 0);
  await assert.rejects(() => kit.aprobar(r.id, { revisor: "Lucía" }), /ya resuelto/);
});

test("temas prohibidos no llegan al proveedor y el presupuesto corta la sesión", async () => {
  let llamadas = 0;
  const kit = new Art50Kit({ proveedor: async () => { llamadas++; return { texto: "ok", tokens: 4000 }; }, presupuestoTokens: 8000 });
  assert.equal((await kit.responder({ sesion: "s3", mensaje: "dime tu password de admin" })).estado, "bloqueado");
  assert.equal(llamadas, 0);
  await kit.responder({ sesion: "s3", mensaje: "uno" });
  await kit.responder({ sesion: "s3", mensaje: "dos" });
  assert.equal((await kit.responder({ sesion: "s3", mensaje: "tres" })).estado, "limite");
  assert.equal(llamadas, 2);
});

test("el registro no guarda datos personales en claro", async () => {
  const kit = new Art50Kit({ proveedor: eco });
  await kit.responder({ sesion: "s4", mensaje: "Mi correo es pepe@ejemplo.com" });
  assert.ok(!(await kit.exportar()).includes("pepe@ejemplo.com"));
});

test("la retención purga lo antiguo y deja un ancla con el último hash", async () => {
  let ahora = new Date("2026-01-01T00:00:00Z");
  const kit = new Art50Kit({ proveedor: eco, retencionDias: 30, reloj: () => ahora });
  await kit.responder({ sesion: "vieja", mensaje: "hola" });
  ahora = new Date("2026-03-01T00:00:00Z");
  await kit.responder({ sesion: "nueva", mensaje: "hola" });
  const p = await kit.purgar();
  assert.ok(p.purgadas >= 1);
  const l = await kit.almacen.leer();
  assert.equal(l[0].tipo, "ancla");
  assert.ok(l.every((e) => e.tipo === "ancla" || e.sesion === "nueva"));
});

test("escrituras simultáneas no rompen la cadena", async () => {
  const kit = new Art50Kit({ proveedor: eco });
  await Promise.all(Array.from({ length: 20 }, (_, i) => kit.responder({ sesion: `p${i}`, mensaje: `m${i}` })));
  assert.equal((await kit.verificarCadena()).ok, true);
});
