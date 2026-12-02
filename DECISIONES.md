# Decisiones · PP08

1. **Capa, no chatbot.** El kit envuelve cualquier proveedor con la firma `async (mensaje, contexto) => {texto, tokens}`. La demo usa preguntas frecuentes (sin IA de pago); en producción se pone OpenAI, Anthropic o un modelo local sin cambiar nada más.
2. **Un solo SDK de JavaScript para Node y navegador** (Web Crypto para SHA-256) y un SDK de Python con la **misma serialización**: una cadena exportada por uno se verifica con el otro (prueba `test_cadena_del_sdk_js_se_verifica_en_python`).
3. **Registro con hash encadenado**: cada entrada guarda el hash de la anterior; una entrada editada rompe la cadena desde ese punto. Escrituras en cola para que dos peticiones simultáneas no la rompan.
4. **Retención con ancla**: al purgar lo antiguo queda una entrada «ancla» con el último hash purgado, y la cadena sigue verificándose desde ahí.
5. **Datos personales ocultos antes de guardar** (correo, teléfono, IBAN, tarjeta, DNI/NIE). El borrador de un escalamiento también.
6. **Escalamiento**: los temas sensibles (reclamaciones, reembolsos, datos personales) no reciben respuesta automática; el borrador va a una cola y solo sale con un revisor identificado. El botón «Hablar con una persona» crea un escalamiento sin borrador.
7. **Aviso antes del primer mensaje**: el widget lo muestra y lo registra al abrirse, antes de habilitar nada; la prueba de punta a punta lo comprueba en 20 sesiones (ES y EN).
8. **Marcado**: metadatos legibles por máquina en cada respuesta y `data-ai-generated` en el HTML. C2PA para imágenes queda pendiente (la demo no genera imágenes).
9. **Demo sin servidor**: el registro vive en `localStorage` del visitante; el panel lo lee en el mismo navegador. Así la demo no guarda datos de nadie. En producción, JSONL o Postgres.
10. **Panel estático** en lugar de Next.js: mismo código del kit, sin compilación.
11. **Prospección solo con el texto del chat**: se compara el texto visible antes y después de abrir el chat (y el de los iframes del chat); buscar en toda la página daba falsos positivos.
12. **Fechas y multas** tal como las dan las fuentes del encargo (art. 50 desde el 2 de agosto de 2026; art. 99, 15 M€ o 3 %, el menor para pymes; alto riesgo aplazado por el Reglamento (UE) 2026/1744), con la recomendación de comprobarlas en EUR-Lex.
