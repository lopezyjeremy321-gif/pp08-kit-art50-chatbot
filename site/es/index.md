---
title: "Kit del art. 50 del AI Act para chatbots | Jeiperd"
description: "Capa de código abierto (MIT) del art. 50 para chatbots en la UE: aviso de IA antes del primer mensaje, registro con hash y datos ocultos. Pruebe la demo."
url: "https://pp08-kit-art50-chatbot.vercel.app/es/"
lang: "es"
updated: "2026-12-04"
---

## Por qué ahora

- El art. 50 del Reglamento de IA aplica desde el 2 de agosto de 2026: quien despliega un chatbot para personas en la UE debe informar de que interactúan con una IA. El marcado legible por máquina del contenido sintético de sistemas generativos ya en el mercado tiene hasta el 2 de diciembre de 2026.
- La Comisión publicó las directrices del art. 50 el 20 de julio de 2026.
- Las multas del art. 99 del Reglamento (UE) 2024/1689 por incumplir obligaciones como el art. 50 llegan a 15 millones de euros o el 3 % de la facturación mundial; para pymes y startups el tope es el MENOR de los dos. Compruebe el texto en EUR-Lex.
- Las obligaciones de alto riesgo se retrasaron al 2 de diciembre de 2027 y al 2 de agosto de 2028 con el Digital Omnibus on AI (Reglamento (UE) 2026/1744): este kit no las vende como urgentes.

## Cada requisito y cómo lo cubre el kit

| Requisito | Cómo lo cubre el kit |
| Informar a la persona de que interactúa con una IA (art. 50.1), de forma clara y a más tardar en la primera interacción | El widget muestra el aviso al abrirse, antes del primer mensaje, fijo arriba y en el idioma del usuario (ES, EN, FR, DE). Se registra cuándo se mostró. |
| Marcar como generado por IA el contenido sintético en formato legible por máquina (art. 50.2, obligación del proveedor del sistema) | Cada respuesta lleva metadatos (generado_por_ia, modelo, versión del kit, id y fecha) y el HTML del mensaje lleva data-ai-generated. Las imágenes necesitarían C2PA (pendiente). |
| Poder demostrarlo ante una autoridad o un auditor | Registro de cada interacción con hash encadenado (SHA-256): una entrada alterada rompe la cadena. Exportación JSONL compatible entre los SDK de Node y Python. |
| Minimización de datos y conservación limitada (RGPD, art. 5) | Correos, teléfonos, IBAN, tarjetas y DNI/NIE se ocultan antes de guardar. Retención configurable (180 días por defecto) con un ancla que mantiene verificable la cadena. |
| Supervisión humana y vía para hablar con una persona | Botón «Hablar con una persona» siempre visible. Los temas sensibles (reclamaciones, reembolsos, datos personales) no reciben respuesta automática: van a una cola y salen solo cuando una persona aprueba. |
| Límites de costo y temas fuera de alcance | Presupuesto de tokens por sesión y lista de temas prohibidos (contraseñas, tarjetas, consejo legal o médico) que nunca llegan al modelo. |
| Aviso de privacidad y consentimiento para guardar la conversación | Enlace al aviso de privacidad dentro del widget y casilla de consentimiento, más plantillas de aviso, DPA y registro de actividades. |

## Medido

**20 / 20**sesiones con el aviso de IA antes del primer mensaje (prueba automática de punta a punta)

**20 / 20**respuestas con su entrada en el registro y sus metadatos

**✓**escalamiento del chat a una persona y de vuelta al cliente, de punta a punta

**0**violaciones de axe en el widget, la tienda y el panel

## Cómo se añade

- Cargar chat-art50.js y poner <chat-art50 lang="es" empresa="…" privacidad="…">.
- Envolver su proveedor de IA con new Art50Kit({ proveedor }): OpenAI, Anthropic, un modelo local o unas preguntas frecuentes como en la demo.
- Guardar el registro donde quiera: el navegador en la demo, un archivo JSONL o Postgres en producción (SDK de Node o de Python).
- Una persona revisa la cola en el panel y exporta el registro para el auditor.

### Plantillas (plantillas técnicas: revisar con un abogado)

- [Texto del aviso de IA (ES/EN/FR/DE)](https://pp08-kit-art50-chatbot.vercel.app/plantillas/AVISO-IA.md)
- [Aviso de privacidad](https://pp08-kit-art50-chatbot.vercel.app/plantillas/AVISO-PRIVACIDAD.md)
- [Acuerdo de tratamiento de datos (DPA)](https://pp08-kit-art50-chatbot.vercel.app/plantillas/DPA.md)
- [Registro de actividades de tratamiento](https://pp08-kit-art50-chatbot.vercel.app/plantillas/REGISTRO-ACTIVIDADES.md)
- [Video (70 s)](https://pp08-kit-art50-chatbot.vercel.app/media/demo.mp4)
- [GitHub](https://github.com/lopezyjeremy321-gif/pp08-kit-art50-chatbot)

## Precio

El kit es de código abierto (MIT). Instalarlo en su chatbot, adaptar el aviso y las plantillas y formar al equipo que aprueba los escalamientos: desde 900 €. Alojamiento en la UE (Fráncfort) disponible.

[Agenda 15 minutos](https://cal.com/viralclip-studio/15min)

## Lo que esto no es

- No es asesoría legal. Cubre la parte técnica del art. 50; si cumple o no lo decide su abogado.
- La tienda y sus conversaciones son inventadas. El chat de la demo responde con preguntas frecuentes, sin un modelo de IA de pago, y guarda el registro solo en su navegador.
- Publicar los SDK en npm y PyPI está pendiente de la aprobación de Jeremy.

## Preguntas frecuentes

### ¿El kit del art. 50 del Reglamento de IA para chatbots es de código abierto y gratis?

Sí, el kit es de código abierto con licencia MIT y el código está en GitHub. Solo se paga si quiere que se lo instalen, desde 900 €.

### ¿Cuánto cuesta que instalen el kit del art. 50 en el chatbot que ya tengo?

Desde 900 €, e incluye instalarlo en su chatbot, adaptar el aviso de IA y las plantillas y formar al equipo que aprueba los escalamientos. Hay alojamiento en la UE (Fráncfort) disponible.

### ¿Funciona el kit del art. 50 con un chatbot hecho con OpenAI, Anthropic o un modelo local?

Sí, se envuelve su proveedor con new Art50Kit({ proveedor }) y funciona con OpenAI, Anthropic, un modelo local o unas preguntas frecuentes como en la demo. Es una capa alrededor del chatbot que ya tiene, no otro chatbot.

### ¿Dónde se guarda el registro del chatbot y se puede editar sin que se note?

En la demo queda en su navegador; en producción el SDK de Node o de Python lo escribe en un archivo JSONL, y el adaptador de Postgres está pendiente. Cada entrada va encadenada con SHA-256, así que una entrada alterada rompe la cadena.

### ¿Qué datos personales oculta el kit antes de guardar las conversaciones del chatbot?

Correos, teléfonos, IBAN, tarjetas y DNI/NIE se ocultan antes de guardar. La retención es configurable, 180 días por defecto, con un ancla que mantiene verificable la cadena.

### ¿Instalar el kit hace que mi chatbot quede en regla con el art. 50 del Reglamento de IA?

No, el kit cubre la parte técnica del art. 50 y no es asesoría legal. Si cumple o no lo decide su abogado, y las plantillas de aviso, privacidad y DPA también hay que revisarlas con uno.

### ¿Qué exige el artículo 50 del Reglamento de IA de la UE a un chatbot de atención al cliente?

En resumen, que se informe a las personas de forma clara, a más tardar en la primera interacción, de que hablan con una IA, salvo que resulte evidente por el contexto. Es un resumen técnico, no asesoría legal.

### ¿Desde cuándo aplica la obligación de transparencia del Reglamento de IA a los chatbots?

El art. 50 aplica desde el 2 de agosto de 2026. El marcado legible por máquina del contenido sintético de sistemas generativos ya en el mercado tiene hasta el 2 de diciembre de 2026. Compruebe las fechas en EUR-Lex.

### ¿De cuánto pueden ser las multas por incumplir el art. 50 del Reglamento de IA?

Según el art. 99 del Reglamento (UE) 2024/1689 pueden llegar a 15 millones de euros o al 3 % de la facturación mundial; para pymes y startups el tope es el menor de los dos. Compruebe el texto en EUR-Lex.

### ¿La Comisión Europea ha publicado directrices sobre el art. 50?

Sí, la página indica que la Comisión publicó las directrices del art. 50 el 20 de julio de 2026. Conviene que su abogado las lea frente a su caso concreto.

### ¿También se aplazaron los plazos del Reglamento de IA para los chatbots?

El aplazamiento del Digital Omnibus on AI (Reglamento (UE) 2026/1744) movió las obligaciones de alto riesgo al 2 de diciembre de 2027 y al 2 de agosto de 2028. La transparencia del art. 50 sigue aplicando desde el 2 de agosto de 2026.

### ¿El chatbot de atención al cliente de una tienda online es un sistema de IA de alto riesgo?

Normalmente se trata bajo las normas de transparencia, no las de alto riesgo, y este kit no vende el alto riesgo como urgente. Si su caso es de alto riesgo es una valoración legal.

### ¿El art. 50 afecta a una empresa de fuera de la UE cuyo chatbot habla con europeos?

El kit está pensado para cualquier chatbot que usen personas en la UE, esté donde esté la empresa. Si el Reglamento se aplica a su empresa es una pregunta para su abogado.

### ¿Basta con una línea en mis condiciones de uso para avisar de que el chatbot es una IA?

El kit toma la vía más prudente: un aviso visible antes del primer mensaje, fijo durante la conversación y registrado. Si otra ubicación bastaría lo valora su abogado.

### ¿Qué dice exactamente el aviso de IA del widget?

La plantilla dice, en resumen: está hablando con un asistente de inteligencia artificial de su empresa, no con una persona, y puede pedir una persona en cualquier momento. Viene en español, inglés, francés y alemán.

### ¿En qué idiomas está el aviso de IA del widget?

Español, inglés, francés y alemán. El widget usa el atributo lang o el idioma de la página y, si no lo reconoce, cae al español.

### ¿Cómo demuestro ante un auditor que el aviso de IA se mostró antes del primer mensaje?

El widget registra el momento en que se muestra el aviso, antes de habilitar nada, como una entrada del registro encadenado, y el panel exporta ese registro en JSONL.

### ¿Qué significa marcar en formato legible por máquina el contenido generado por IA de un chatbot?

Que cada respuesta lleve datos que un programa pueda leer indicando que la generó una IA. El kit añade metadatos a cada respuesta y el atributo data-ai-generated al HTML del mensaje.

### ¿Qué metadatos añade el kit a cada respuesta del chatbot?

Si la generó una IA, el modelo, la versión del kit, un id y la fecha. El id es el hash de la entrada del registro, así que la respuesta se puede rastrear hasta el registro.

### ¿El kit marca con C2PA las imágenes generadas por IA?

Todavía no. El marcado C2PA de imágenes está pendiente; la demo no genera imágenes, así que hoy el kit solo marca respuestas de texto.

### ¿Qué es un registro con hash encadenado y para qué sirve en un chatbot?

Cada entrada guarda el hash de la anterior, así que cambiar o borrar una entrada rompe la cadena desde ese punto. Permite mostrar a un auditor que el registro de conversaciones no se editó a escondidas.

### ¿Un registro exportado con el SDK de JavaScript se puede verificar en Python?

Sí. Los dos SDK usan la misma serialización, y una prueba verifica en Python una cadena exportada por JavaScript.

### ¿Qué pasa con la cadena de hash cuando se borran las conversaciones de más de 180 días?

Una entrada ancla guarda el último hash purgado, así que la cadena que queda se sigue verificando desde ese punto.

### ¿Dos peticiones simultáneas al chat pueden romper el registro?

No. Las escrituras van en cola para que dos peticiones a la vez no rompan la cadena.

### ¿Por qué ocultar los datos personales antes de guardar el registro y no después?

Porque un dato que nunca se guarda en claro no se puede filtrar desde el registro. Además va en línea con la minimización del RGPD; hasta el borrador de un escalamiento se guarda oculto.

### ¿El RGPD se aplica a los registros de conversaciones de un chatbot?

Si los registros contienen datos personales, su tratamiento en general entra en el RGPD; por eso el kit oculta datos, limita la conservación e incluye plantilla de registro de actividades. Confirme su caso con un abogado.

### ¿Cómo pide un cliente hablar con una persona en lugar del chatbot?

El botón «Hablar con una persona» está siempre visible en el widget. Al pulsarlo se crea un escalamiento en la cola sin borrador automático.

### ¿Qué preguntas del chatbot nunca reciben una respuesta automática?

Los temas sensibles, como reclamaciones, reembolsos y datos personales. El borrador va a una cola y solo sale cuando lo aprueba una persona identificada.

### ¿Qué ve el cliente después de que una persona aprueba una respuesta escalada?

La respuesta llega con la etiqueta «Revisada por una persona». Las respuestas que nadie revisó llevan la etiqueta «Respuesta generada por IA».

### ¿Qué temas se bloquean antes de llegar al modelo de IA?

Por defecto, contraseñas, números de tarjeta y peticiones de consejo legal o médico. La lista es configurable y esos mensajes nunca llegan al modelo.

### ¿Cómo evita el kit que una sesión del chatbot dispare el gasto en IA?

Cada sesión tiene un presupuesto de tokens, 8.000 por defecto y configurable. Al agotarse, el kit deja de llamar al modelo y registra el límite.

### ¿El widget pide consentimiento antes de guardar la conversación?

Sí. Tiene un enlace a su aviso de privacidad y una casilla de consentimiento para guardar la conversación, y el kit incluye una plantilla de aviso de privacidad.

### ¿Qué es un acuerdo de tratamiento de datos (DPA) y por qué viene en un kit de chatbot?

El DPA es el contrato del RGPD entre la empresa responsable de los datos y el proveedor que los trata por su cuenta. El kit incluye una plantilla técnica de DPA para revisar con un abogado.

### ¿Qué es el registro de actividades de tratamiento y lo necesito para mi chatbot?

Es el documento del RGPD que lista qué datos personales trata, para qué y durante cuánto tiempo. El kit trae una plantilla para el chatbot; si está obligado a llevarlo lo confirma su abogado.

### ¿Cómo añado el widget del art. 50 a mi web?

Cargue chat-art50.js y su CSS, ponga el elemento chat-art50 con su idioma, el nombre de la empresa y la URL de privacidad, y conéctelo a una instancia de Art50Kit que envuelva a su proveedor de IA.

### ¿Qué firma de función necesita mi proveedor de IA para conectarse al kit?

Una función async que recibe el mensaje y un contexto y devuelve un objeto con el texto de la respuesta y los tokens usados.

### ¿Qué versión de Node.js necesita el SDK de JavaScript?

Node 20 o posterior, y también funciona en el navegador, porque el hash usa Web Crypto.

### ¿Hay un SDK de Python para backends hechos en Python?

Sí, con la misma API y registros compatibles. Escribe el registro en un archivo JSONL y tiene sus propias pruebas.

### ¿Puedo instalar el kit desde npm o PyPI?

Todavía no. Publicar los paquetes en npm y PyPI está pendiente de aprobación, así que hoy el código se toma del repositorio de GitHub.

### ¿Qué muestra el panel de supervisión?

Los escalamientos pendientes de aprobar, las últimas 60 entradas del registro con su hash y el contenido con datos ocultos, la verificación de la cadena, un informe y la exportación del registro en JSONL para auditoría.

### ¿La librería de la demo es un negocio real?

No. Librería Albahaca es inventada; su chat responde con preguntas frecuentes, sin un modelo de IA de pago, y guarda el registro solo en el navegador de quien la prueba.

### ¿Cómo se probó el kit?

Una prueba de punta a punta comprobó 20 de 20 sesiones con el aviso antes del primer mensaje y 20 de 20 respuestas registradas con metadatos, más un escalamiento completo, 8 pruebas de JavaScript y 6 de Python.

### ¿El widget de chat es accesible?

axe encontró 0 violaciones de WCAG 2.2 AA en la tienda con el widget abierto, el panel y la página del caso, en modo claro y oscuro, sin scroll horizontal en móvil.

### ¿Cómo puedo comprobar si el chatbot de una web muestra un aviso de IA?

El kit tiene un modo prospección que visita una vez una página pública, abre el chat sin escribir y busca un aviso de IA visible, y genera un PDF de dos páginas. Es una comprobación visual, no una auditoría.

### ¿El kit se puede alojar en la UE?

Sí, el alojamiento en la UE (Fráncfort) está disponible como parte del servicio de instalación.

### ¿Cómo reservo una llamada para instalar el kit?

La página tiene un botón para agendar 15 minutos; también puede escribir por correo o WhatsApp. Se trabaja desde República Dominicana (UTC-4).

### ¿Puedo cancelar la instalación después de pagar?

Si cancela antes de que empiece el trabajo, se devuelve lo pagado menos las comisiones del procesador de pago; una vez empezado, se cobra el trabajo hecho hasta ese día.

### ¿De quién son la instalación y las plantillas adaptadas?

Al pagar por completo, lo hecho para usted pasa a ser suyo. El kit en sí sigue siendo código abierto con licencia MIT.

### ¿El kit se ha probado con un modelo de IA de pago real?

Todavía no. Está probado con un proveedor de prueba y la demo usa preguntas frecuentes; la prueba con un proveedor real está en pendientes.

### ¿Hay un video que muestre el kit funcionando?

Sí, la página enlaza un video de 70 segundos del kit, junto al repositorio de GitHub.
