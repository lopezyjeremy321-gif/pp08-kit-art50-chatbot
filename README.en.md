# AI Act Article 50 kit for any chatbot (PP08) · open source

Not another chatbot: the **compliance layer** around the one you have. A `<chat-art50>` widget with the **AI notice before the first message**, **JavaScript (Node and browser)** and **Python** SDKs with a **hash-chained audit log**, PII masking, **human escalation**, cost limits, blocked topics and provenance metadata; a **supervision panel** and **templates** (AI notice, privacy notice, DPA, record of processing).

Demo: https://pp08-kit-art50-chatbot.vercel.app/ · Shop with the widget: https://pp08-kit-art50-chatbot.vercel.app/ejemplo/en/ · Panel: https://pp08-kit-art50-chatbot.vercel.app/panel/ · [README en español](README.md)

> **Demo.** “Librería Albahaca (demo)” is invented; its chat answers from an FAQ, without paid AI, and the log stays in the visitor's browser. **Not legal advice.**

## Requirement → how the kit covers it
| Requirement | How the kit covers it |
|---|---|
| Tell people they are interacting with an AI (Art. 50(1)), clearly and at the latest at the first interaction | The widget shows the notice on open, before the first message, pinned at the top and in the user's language (ES, EN, FR, DE). When it was shown is logged. |
| Mark synthetic content as AI-generated in a machine-readable format (Art. 50(2), a provider obligation) | Each answer carries metadata (ai_generated, model, kit version, id, date) and the message HTML carries data-ai-generated. Images would need C2PA (pending). |
| Being able to prove it to an authority or auditor | Log of every interaction with a SHA-256 hash chain: an altered entry breaks the chain. JSONL export, compatible between the Node and Python SDKs. |
| Data minimization and storage limitation (GDPR Art. 5) | Emails, phones, IBANs, cards and IDs are masked before storage. Configurable retention (180 days by default) with an anchor that keeps the chain verifiable. |
| Human oversight and a way to reach a person | A “Talk to a person” button is always visible. Sensitive topics (complaints, refunds, personal data) get no automatic answer: they queue and go out only when a person approves. |
| Cost limits and out-of-scope topics | Per-session token budget and a blocklist (passwords, cards, legal or medical advice) that never reaches the model. |
| Privacy notice and consent to save the conversation | Privacy-notice link inside the widget and a consent checkbox, plus templates for the notice, DPA and record of processing. |

## Measured (`verificacion/resultados.json`)
| Measurement | Result |
|---|---|
| Sessions with the AI notice shown and logged before the first message | **20 / 20** |
| Answers with log entry and metadata | **20 / 20** |
| Escalation end to end | **yes** |
| axe violations (widget, shop, panel, case; light and dark) | **0** |
| Tests | 8 JavaScript, 6 Python (cross-language chain verification) |

Commands: [AGENTS.md](AGENTS.md) · Decisions: [DECISIONES.md](DECISIONES.md) · Pending: [PENDIENTES.md](PENDIENTES.md). MIT.
