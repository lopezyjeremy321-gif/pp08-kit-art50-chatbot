# AGENTS.md · PP08 Kit del art. 50 (Reglamento de IA de la UE) para cualquier chatbot

## Estructura
| Carpeta | Qué es |
|---|---|
| `kit-js/` | SDK de JavaScript (`art50kit.js`, Node 20+ y navegador), widget `<chat-art50>` y su CSS. Pruebas: `node --test` |
| `sdk-python/` | SDK de Python con la misma API y registros compatibles. Pruebas: `python -m pytest -q sdk-python/tests` (desde `sdk-python/`) |
| `ejemplo/` | Tienda inventada «Librería Albahaca (demo)» con el widget y un proveedor de preguntas frecuentes (sin IA de pago) |
| `panel/` | Panel de supervisión: escalamientos, verificación de la cadena, informe y exportación JSONL |
| `plantillas/` | Aviso de IA (ES/EN/FR/DE), aviso de privacidad, DPA y registro de actividades (plantillas técnicas: revisar con un abogado) |
| `prospeccion/` | Modo prospección: una visita a una página pública, abre el chat sin escribir y busca el aviso de IA → PDF |

## Comandos (Python con `.venv/Scripts/python.exe`)
| Qué | Comando |
|---|---|
| Sitio | `python scripts/build_site.py` |
| Prueba de punta a punta + axe | `python scripts/verificar.py` → `verificacion/resultados.json` |
| Prospección | `python prospeccion/prospectar.py "Negocio|https://..." --lang es` |
| Desplegar | `git push` a `main` (Vercel `pp08-kit-art50-chatbot`, Root Directory `site`) |

## Reglas
- No es asesoría legal: el kit cubre la parte técnica. Nunca "certificado" ni "garantizado".
- El aviso de IA se muestra y se registra antes del primer mensaje; no quitarlo ni retrasarlo.
- Nada de datos personales en claro en el registro (`anonimizar`). Claves de proveedores de IA en `.env`.
- Publicar en npm o PyPI solo con la aprobación de Jeremy (los paquetes están marcados `private`).
- Prospección: solo listas aprobadas por Jeremy; una visita, sin escribir en el chat ni enviar datos.
