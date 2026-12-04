---
title: "EU AI Act Article 50 kit for chatbots | Jeiperd"
description: "Open-source (MIT) EU AI Act Article 50 layer for chatbots: AI notice before the first message, hash-chained audit log and PII masking. Try the demo shop."
url: "https://pp08-kit-art50-chatbot.vercel.app/"
lang: "en"
updated: "2026-12-04"
---

## Why now

- Article 50 of the AI Act applies from August 2, 2026: whoever deploys a chatbot for people in the EU must tell them they are dealing with an AI. Machine-readable marking of synthetic content for generative systems already on the market has until December 2, 2026.
- The Commission published Article 50 guidelines on July 20, 2026.
- Fines under Article 99 of Regulation (EU) 2024/1689 for breaching obligations such as Article 50 reach €15 million or 3% of worldwide turnover; for SMEs and startups the cap is the lower of the two. Check the text on EUR-Lex.
- High-risk obligations were pushed to December 2, 2027 and August 2, 2028 by the Digital Omnibus on AI (Regulation (EU) 2026/1744): this kit does not sell them as urgent.

## Each requirement and how the kit covers it

| Requirement | How the kit covers it |
| Tell people they are interacting with an AI (Art. 50(1)), clearly and at the latest at the first interaction | The widget shows the notice on open, before the first message, pinned at the top and in the user's language (ES, EN, FR, DE). When it was shown is logged. |
| Mark synthetic content as AI-generated in a machine-readable format (Art. 50(2), a provider obligation) | Each answer carries metadata (ai_generated, model, kit version, id, date) and the message HTML carries data-ai-generated. Images would need C2PA (pending). |
| Being able to prove it to an authority or auditor | Log of every interaction with a SHA-256 hash chain: an altered entry breaks the chain. JSONL export, compatible between the Node and Python SDKs. |
| Data minimization and storage limitation (GDPR Art. 5) | Emails, phones, IBANs, cards and IDs are masked before storage. Configurable retention (180 days by default) with an anchor that keeps the chain verifiable. |
| Human oversight and a way to reach a person | A “Talk to a person” button is always visible. Sensitive topics (complaints, refunds, personal data) get no automatic answer: they queue and go out only when a person approves. |
| Cost limits and out-of-scope topics | Per-session token budget and a blocklist (passwords, cards, legal or medical advice) that never reaches the model. |
| Privacy notice and consent to save the conversation | Privacy-notice link inside the widget and a consent checkbox, plus templates for the notice, DPA and record of processing. |

## Measured

**20 / 20**sessions with the AI notice before the first message (automated end-to-end test)

**20 / 20**answers with a log entry and metadata

**✓**escalation from chat to person to customer, end to end

**0**axe violations in the widget, shop and panel

## How to add it

- Load chat-art50.js and add <chat-art50 lang="es" empresa="…" privacidad="…">.
- Wrap your AI provider with new Art50Kit({ proveedor }) — OpenAI, Anthropic, a local model or an FAQ like the demo.
- Store the log where you want: browser for the demo, a JSONL file or Postgres in production (Node or Python SDK).
- A person reviews the queue in the panel and exports the log for the auditor.

### Templates (technical templates, review with a lawyer)

- [AI notice text (ES/EN/FR/DE)](https://pp08-kit-art50-chatbot.vercel.app/plantillas/AVISO-IA.md)
- [Privacy notice](https://pp08-kit-art50-chatbot.vercel.app/plantillas/AVISO-PRIVACIDAD.md)
- [Data processing agreement (DPA)](https://pp08-kit-art50-chatbot.vercel.app/plantillas/DPA.md)
- [Record of processing activities](https://pp08-kit-art50-chatbot.vercel.app/plantillas/REGISTRO-ACTIVIDADES.md)
- [Video (70 s)](https://pp08-kit-art50-chatbot.vercel.app/media/demo.mp4)
- [GitHub](https://github.com/lopezyjeremy321-gif/pp08-kit-art50-chatbot)

## Price

The kit is open source (MIT). Installing it on your chatbot, adapting the notice and templates and training the team that approves escalations: from €900. Hosting in the EU (Frankfurt) available.

[Book 15 minutes](https://cal.com/viralclip-studio/15min)

## What this is not

- Not legal advice. It covers the technical side of Article 50; whether you comply is for your lawyer to decide.
- The shop and its conversations are invented. The demo chat answers from an FAQ, without a paid AI model, and keeps the log only in your browser.
- Publishing the SDKs on npm and PyPI is pending Jeremy's approval.

## Frequently asked questions

### Is the EU AI Act Article 50 kit for chatbots open source and free to use?

Yes, the kit is open source under the MIT licence and the code is on GitHub. Paying is only needed if you want it installed for you, from €900.

### How much does it cost to have the Article 50 kit installed on my existing chatbot?

From €900, which covers installing it on your chatbot, adapting the AI notice and templates, and training the team that approves escalations. Hosting in the EU (Frankfurt) is available.

### Does the Article 50 kit work with a chatbot built on OpenAI, Anthropic or a local model?

Yes, you wrap your provider with new Art50Kit({ proveedor }) and it works with OpenAI, Anthropic, a local model or an FAQ like the demo. It is a layer around the chatbot you already have, not another chatbot.

### Where is the chatbot audit log stored and can someone edit it without it showing?

In the demo it stays in your browser; in production the Node or Python SDK writes it to a JSONL file, and a Postgres adapter is on the to-do list. Every entry is chained with SHA-256, so an altered entry breaks the chain.

### What personal data does the kit mask before it stores chatbot conversations?

Emails, phone numbers, IBANs, cards and IDs are masked before storage. Retention is configurable, 180 days by default, with an anchor that keeps the chain verifiable.

### Does installing the kit make my chatbot compliant with Article 50 of the AI Act?

No, the kit covers the technical side of Article 50 and is not legal advice. Whether you comply is for your lawyer to decide, and the privacy, DPA and notice templates should be reviewed with one too.

### What does Article 50 of the EU AI Act require from a customer service chatbot?

In short, people must be told clearly, at the latest at their first interaction, that they are dealing with an AI, unless that is obvious from the context. This is a technical summary, not legal advice.

### When does the AI Act chatbot transparency obligation start to apply?

Article 50 applies from August 2, 2026. Machine-readable marking of synthetic content for generative systems already on the market has until December 2, 2026. Check the dates on EUR-Lex.

### How big can fines be for breaching Article 50 of the AI Act?

Under Article 99 of Regulation (EU) 2024/1689 they can reach €15 million or 3% of worldwide turnover; for SMEs and startups the cap is the lower of the two. Check the text on EUR-Lex.

### Has the European Commission published guidance on Article 50?

Yes, the page notes that the Commission published Article 50 guidelines on July 20, 2026. Your lawyer should read them against your own use case.

### Were the AI Act deadlines postponed for chatbots too?

The postponement by the Digital Omnibus on AI (Regulation (EU) 2026/1744) moved high-risk obligations to December 2, 2027 and August 2, 2028. Article 50 transparency still applies from August 2, 2026.

### Is an online shop's customer service chatbot a high-risk AI system?

Usually it is treated under the transparency rules, not the high-risk ones, and this kit does not sell high-risk compliance as urgent. Whether your case is high-risk is a legal assessment.

### Does Article 50 affect a company outside the EU whose chatbot talks to Europeans?

The kit is aimed at any chatbot used by people in the EU, wherever the business is based. Whether the Act applies to your company is a question for your lawyer.

### Is a line in my terms of service enough to tell users the chatbot is an AI?

The kit takes the safer route: a visible notice before the first message, pinned during the chat and logged. Whether another placement would be enough is for your lawyer to judge.

### What exactly does the AI notice in the widget say?

The template reads, in short: you are chatting with an AI assistant from your company, not a person, and you can ask for a person at any time. It comes in Spanish, English, French and German.

### Which languages does the chat widget's AI notice support?

Spanish, English, French and German. The widget takes the lang attribute or the page language and falls back to Spanish.

### How can I prove to an auditor that the AI notice was shown before the first message?

The widget logs the moment the notice is shown, before anything else is enabled, as an entry in the hash-chained log, and the panel exports that log as JSONL.

### What does machine-readable marking of AI-generated content mean for a chatbot?

That each answer carries data a program can read saying it was AI-generated. The kit adds metadata to every answer and a data-ai-generated attribute to the message HTML.

### What metadata does the kit attach to each chatbot answer?

Whether it was AI-generated, the model, the kit version, an id and the date. The id is the hash of the log entry, so the answer can be traced back to the log.

### Does the kit mark AI-generated images with C2PA?

Not yet. C2PA marking for images is pending; the demo does not generate images, so today the kit only marks text answers.

### What is a hash-chained audit log and why use one for a chatbot?

Each entry stores the hash of the previous one, so changing or deleting an entry breaks the chain from that point. It lets you show an auditor that the conversation log was not edited after the fact.

### Can a log exported by the JavaScript SDK be verified in Python?

Yes. Both SDKs use the same serialization, and a test verifies in Python a chain exported by JavaScript.

### What happens to the hash chain when old conversations are purged after 180 days?

An anchor entry keeps the last purged hash, so the remaining chain still verifies from that point.

### Can two simultaneous chat requests corrupt the audit log?

No. Writes are queued so that concurrent requests do not break the chain.

### Why mask personal data before storing the chat log instead of afterwards?

Because data that is never stored in clear cannot leak from the log. It also supports GDPR data minimization; even the draft of an escalated answer is masked.

### Does GDPR apply to chatbot conversation logs?

If the logs contain personal data, their processing generally falls under GDPR, which is why the kit masks data, limits retention and includes a record of processing template. Confirm your case with a lawyer.

### How does a customer reach a human instead of the chatbot?

A Talk to a person button is always visible in the widget. Pressing it creates an escalation in the queue with no automatic draft.

### Which chatbot questions never get an automatic answer?

Sensitive topics such as complaints, refunds and personal data. The draft goes to a queue and is sent only when an identified person approves it.

### What does the customer see after a person approves an escalated answer?

The answer arrives labeled Reviewed by a person. Answers nobody reviewed carry the label AI-generated answer.

### Which topics are blocked before they reach the AI model?

By default, passwords, card numbers and requests for legal or medical advice. The blocklist is configurable, and those messages never reach the model.

### How does the kit stop a chatbot session from running up AI costs?

Each session has a token budget, 8,000 tokens by default and configurable. Once it is used up, the kit stops calling the model and logs the limit.

### Does the widget ask for consent before saving the conversation?

Yes. It has a link to your privacy notice and a consent checkbox for saving the conversation, and the kit includes a privacy notice template.

### What is a data processing agreement and why is it in a chatbot kit?

A DPA is the GDPR contract between the business that controls the data and a provider that processes it for them. The kit includes a technical DPA template to review with a lawyer.

### What is a record of processing activities and do I need one for my chatbot?

It is the GDPR document that lists what personal data you process, why and for how long. The kit includes a template for the chatbot; whether you must keep one is for your lawyer to confirm.

### How do I add the Article 50 widget to my website?

Load chat-art50.js and its CSS, add the chat-art50 element with your language, company name and privacy URL, and connect it to an Art50Kit instance that wraps your AI provider.

### What function signature does my AI provider need to plug into the kit?

An async function that receives the message and a context and returns an object with the answer text and the tokens used.

### Which Node.js version does the JavaScript SDK need?

Node 20 or later, and it also runs in the browser, because the hashing uses Web Crypto.

### Is there a Python SDK for backends written in Python?

Yes, with the same API and compatible logs. It writes the log to a JSONL file and has its own tests.

### Can I install the kit from npm or PyPI?

Not yet. Publishing the packages on npm and PyPI is pending approval, so today you take the code from the GitHub repository.

### What does the supervision panel show?

Pending escalations to approve, the last 60 log entries with their hashes and masked content, a chain check, a report and a button to export the log for an audit as JSONL.

### Is the bookstore in the demo a real business?

No. Librería Albahaca is invented; its chat answers from an FAQ without a paid AI model and stores the log only in the visitor's browser.

### How was the kit tested?

An end-to-end test checked 20 of 20 sessions with the notice before the first message and 20 of 20 answers logged with metadata, plus a full escalation round trip, 8 JavaScript tests and 6 Python tests.

### Is the chat widget accessible?

axe found 0 WCAG 2.2 AA violations on the shop with the widget open, the panel and the case page, in light and dark mode, with no horizontal scroll on mobile.

### How can I check whether a chatbot on a website shows an AI notice?

The kit has a prospecting mode that visits one public page once, opens the chat without typing and checks for a visible AI notice, producing a two-page PDF. It is a visual check, not an audit.

### Can the kit be hosted in the EU?

Yes, hosting in the EU (Frankfurt) is available as part of the installation service.

### How do I book a call about installing the kit?

The page has a button to book 15 minutes; you can also write by email or WhatsApp. Work is done from the Dominican Republic (UTC-4).

### Can I cancel the installation after paying?

Before work starts you get back what you paid minus payment processor fees; once it has started, the work done up to that day is charged.

### Who owns the installation and the adapted templates?

Once paid in full, what was made for you is yours. The kit itself stays open source under the MIT license.

### Has the kit been tested with a real paid AI model?

Not yet. It is tested with a test provider and the demo uses an FAQ; testing with a real provider is on the to-do list.

### Is there a video showing the kit in action?

Yes, the page links a 70-second video of the kit, next to the GitHub repository.
