# Kit del art. 50 del Reglamento de IA para cualquier chatbot (PP08) · código abierto

No es otro chatbot: es la **capa de cumplimiento** que se pone alrededor del que ya tiene. Widget `<chat-art50>` con el **aviso de IA antes del primer mensaje**, SDK de **JavaScript (Node y navegador)** y **Python** con **registro auditable de hash encadenado**, datos personales ocultos, **escalamiento a una persona**, límites de costo, temas prohibidos y metadatos de procedencia; **panel de supervisión** y **plantillas** (aviso de IA, privacidad, DPA, registro de actividades).

Demo: https://pp08-kit-art50-chatbot.vercel.app/es/ · Tienda con el widget: https://pp08-kit-art50-chatbot.vercel.app/ejemplo/ · Panel: https://pp08-kit-art50-chatbot.vercel.app/panel/ · [English README](README.en.md)

> **Es una demo.** «Librería Albahaca (demo)» es inventada; su chat responde con preguntas frecuentes, sin IA de pago, y el registro se guarda solo en el navegador de quien la prueba. **No es asesoría legal.**

![Tienda con el widget](docs/capturas/tienda-widget.png)

## Requisito → cómo lo cubre el kit
| Requisito | Cómo lo cubre el kit |
|---|---|
| Informar a la persona de que interactúa con una IA (art. 50.1), de forma clara y a más tardar en la primera interacción | El widget muestra el aviso al abrirse, antes del primer mensaje, fijo arriba y en el idioma del usuario (ES, EN, FR, DE). Se registra cuándo se mostró. |
| Marcar como generado por IA el contenido sintético en formato legible por máquina (art. 50.2, obligación del proveedor del sistema) | Cada respuesta lleva metadatos (generado_por_ia, modelo, versión del kit, id y fecha) y el HTML del mensaje lleva data-ai-generated. Las imágenes necesitarían C2PA (pendiente). |
| Poder demostrarlo ante una autoridad o un auditor | Registro de cada interacción con hash encadenado (SHA-256): una entrada alterada rompe la cadena. Exportación JSONL compatible entre los SDK de Node y Python. |
| Minimización de datos y conservación limitada (RGPD, art. 5) | Correos, teléfonos, IBAN, tarjetas y DNI/NIE se ocultan antes de guardar. Retención configurable (180 días por defecto) con un ancla que mantiene verificable la cadena. |
| Supervisión humana y vía para hablar con una persona | Botón «Hablar con una persona» siempre visible. Los temas sensibles (reclamaciones, reembolsos, datos personales) no reciben respuesta automática: van a una cola y salen solo cuando una persona aprueba. |
| Límites de costo y temas fuera de alcance | Presupuesto de tokens por sesión y lista de temas prohibidos (contraseñas, tarjetas, consejo legal o médico) que nunca llegan al modelo. |
| Aviso de privacidad y consentimiento para guardar la conversación | Enlace al aviso de privacidad dentro del widget y casilla de consentimiento, más plantillas de aviso, DPA y registro de actividades. |

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Sesiones con el aviso de IA visible y registrado **antes** del primer mensaje (prueba de punta a punta, ES y EN) | **20 / 20** |
| Respuestas con su entrada en el registro y sus metadatos (`data-ai-generated`, id = hash) | **20 / 20** |
| Escalamiento: el cliente pide un reembolso → cola → una persona aprueba en el panel → el cliente ve «Revisada por una persona» | **sí** (y el correo del cliente no queda en claro en el registro) |
| axe (WCAG 2.2 AA) en la tienda con el widget abierto, el panel y el caso, claro y oscuro | **0 violaciones** · sin scroll horizontal en móvil |
| Pruebas | 8 del SDK de JavaScript, 6 del SDK de Python (una verifica en Python una cadena exportada por JavaScript) |
| Modo prospección | tienda demo: «aviso visible»; página de prueba sin aviso: «sin aviso visible» |

## Uso
```html
<link rel="stylesheet" href="/kit/chat-art50.css">
<chat-art50 lang="es" empresa="Su empresa" privacidad="/privacidad"></chat-art50>
<script type="module">
  import { Art50Kit, almacenLocal } from "/kit/art50kit.js";
  import "/kit/chat-art50.js";
  const kit = new Art50Kit({ proveedor: async (mensaje) => ({ texto: await suIA(mensaje), tokens: 0 }), almacen: almacenLocal("registro") });
  document.querySelector("chat-art50").conectar(kit);
</script>
```
```python
from art50kit import Art50Kit, AlmacenJSONL
kit = Art50Kit(proveedor=lambda m, ctx: {"texto": su_ia(m), "tokens": 0}, almacen=AlmacenJSONL("registro.jsonl"))
kit.aviso("sesion-1"); kit.responder("sesion-1", "¿Envían a Lisboa?")
```

Comandos y reglas: [AGENTS.md](AGENTS.md) · Decisiones: [DECISIONES.md](DECISIONES.md) · Pendientes: [PENDIENTES.md](PENDIENTES.md) · Plantillas: [plantillas/](plantillas/)

## Lo que todavía no está resuelto
- Los paquetes no están publicados en npm ni PyPI: requiere la aprobación de Jeremy.
- Sin adaptador de Postgres ni marcado C2PA de imágenes todavía.
- La demo usa preguntas frecuentes, no un modelo de IA; el kit está probado con un proveedor de prueba.

## Licencia
MIT. Fuentes Calistoga y Figtree bajo SIL Open Font License.

Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
