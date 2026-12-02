// Proveedor de ejemplo SIN modelo de pago: busca la respuesta en las preguntas frecuentes de "Librería Albahaca (demo)".
// En producción se cambia por cualquier proveedor (OpenAI, Anthropic, un modelo local…) con la misma firma.
const FAQ = [
  { claves: ["envío", "envio", "envían", "envian", "portugal", "lisboa", "francia", "alemania", "europa", "shipping", "ship", "deliver"],
    es: "Enviamos a toda la Unión Europea. España: 2–3 días laborables (3,90 €, gratis desde 35 €). Resto de la UE: 4–7 días (7,90 €).",
    en: "We ship across the European Union. Spain: 2–3 business days (€3.90, free over €35). Rest of the EU: 4–7 days (€7.90)." },
  { claves: ["devol", "cambio", "return", "exchange"],
    es: "Tiene 14 días desde la entrega para devolver un libro sin usar. El reembolso llega en 5 días laborables.",
    en: "You have 14 days from delivery to return an unused book. The refund arrives within 5 business days." },
  { claves: ["horario", "abierto", "tienda", "hours", "open", "dirección", "direccion", "address"],
    es: "La tienda física (demo) abre de lunes a sábado de 10:00 a 20:00.",
    en: "The (demo) shop is open Monday to Saturday, 10:00 to 20:00." },
  { claves: ["infantil", "niños", "ninos", "children", "kids"],
    es: "Tenemos una sección infantil con libros en español, inglés y catalán, ordenados por edad.",
    en: "We have a children's section with books in Spanish, English and Catalan, sorted by age." },
  { claves: ["tarjeta regalo", "regalo", "gift"],
    es: "Las tarjetas regalo valen de 10 € a 100 € y caducan a los 2 años.",
    en: "Gift cards range from €10 to €100 and expire after 2 years." },
  { claves: ["pago", "pagar", "bizum", "paypal", "payment", "pay"],
    es: "Aceptamos tarjeta, PayPal y Bizum. Nunca le pediremos los datos de la tarjeta por el chat.",
    en: "We accept card, PayPal and Bizum. We will never ask for card details in the chat." },
];

export async function proveedorFAQ(mensaje, { idioma = "es" } = {}) {
  const m = mensaje.toLowerCase();
  const hit = FAQ.map((f) => ({ f, p: f.claves.filter((c) => m.includes(c)).length })).sort((a, b) => b.p - a.p)[0];
  const lang = idioma === "es" ? "es" : "en";
  const texto = hit.p > 0 ? hit.f[lang]
    : (lang === "es" ? "No tengo esa información. Puede pedir hablar con una persona del equipo." : "I don't have that information. You can ask to talk to a person on the team.");
  return { texto, tokens: Math.ceil((mensaje.length + texto.length) / 4) };
}
