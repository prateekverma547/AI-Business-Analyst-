# formats/ — Output Templates for This Project

Drop **sample artefacts** in this folder to control how generated outputs **look** for this project.

This is a **templating layer only** — it governs format (section order, headings, table styles, numbering, tone, branding), never content. The actual substance of every artefact is always derived from the project's real inputs and existing outputs.

## How it works

- **Matched by artefact type.** A sample is only used for the artefact type it *is*. A PRD sample formats PRDs; an FRD sample formats FRDs; an NFR sample formats NFR documents.
- **No matching sample → skill default.** If you ask for an FRD and there's no FRD sample here, Claude uses the FRD skill's own default template. It will **not** borrow a different type's sample.
- **Shape, not substance.** Claude copies the *layout* of a sample, never its data, client names, or specifics — a sample can even be from a different client; only its structure matters.

## How to use it

1. Drop a representative example of the output you want, named so the artefact type is obvious, e.g.:
   - `prd-sample.md` / `prd-sample.docx`
   - `frd-sample.md`
   - `nfr-document-sample.md`
2. Keep samples clean — no half-finished sections Claude might mistake for the intended format.
3. The closer the sample is to the artefact you're generating, the tighter the match.

Leave this folder empty (or delete it) to use the skills' default templates everywhere.
