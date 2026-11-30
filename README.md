# Brief Spark

Turn scattered messages, attachments and change requests into a project brief someone can act on. Brief Spark groups related questions and checks likely interpretations with the requester, tracks which materials are available and keeps unresolved decisions visible.

## Use the skill

Open [SKILL.md](SKILL.md) in your assistant, or place this folder in the skill directory supported by your host. Keep the [references](references/) beside the instructions. You can also call the skill from an existing agent workflow and pass the context you have already collected. It needs no account, API key or external service. Reading attachments depends on the host.

Start with your notes, for example:

> We need a flyer for the open day. The old artwork says Saturday and the organizer just mentioned Sunday. The photos are ready. Help me brief the designer.

A useful first question is “Which date should appear on the flyer?” If you need the document immediately, ask for a draft. The brief will preserve the unresolved date alongside the relevant deliverable.

Choose where you want to revise the brief: Word, a shared document, or the chat itself. Markdown works well for passing it to another agent; a PDF is useful for review or printing. File creation depends on the host.

The instructions are written in English. The conversation and the brief follow the language of your request, including any explicit language choice for the deliverable.

[Behavioral checks](tests/universal-cases.md) · [MIT license](LICENSE)
