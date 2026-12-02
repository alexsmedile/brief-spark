# Brief Spark

A lightweight MIT skill for turning scattered notes, messages and materials into a brief. It clarifies what is missing, preserves approved wording and distinguishes requests, suggestions and unresolved decisions.

## Use it in your own AI

Use `SKILL.md` with the six bundled references. Ask for a brief, review or revision; bring your notes and any explicitly shareable questions. No supplier setup, private qualification method, pricing context, other skill or backend is required.

For an ordinary chat, attach or paste the self-contained document generated with:

```sh
python3 scripts/export_chat.py > brief-spark-chat.md
```

The recipient can attach or paste the generated document directly into their chat. Reading attachments and creating Word/PDF files depend on the host. The assistant can also return structured text in chat.

## Scope

Use Brief Spark to prepare, review or revise the requester's project brief. Supplier setup, internal qualification, price calculation, commercial proposals and sending messages belong to the relevant separate workflows. Brief Spark works independently with its bundled references.

The instructions are written in English. The conversation and brief follow the language of the user's request, including explicit language choices for the deliverable.

[Behavioral checks](tests/universal-cases.md) · [MIT license](LICENSE)
