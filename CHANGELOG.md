# What's New in C.R.A.F.T.

*Client Requirements Automation & Framing Tool — formerly Smart BA Workspace*

---

## 2026-06-29 — C.R.A.F.T. release

### 🆕 Two new artefacts you can generate

- **NFR Documents** — Ask for "NFRs" or "non-functional requirements" and C.R.A.F.T. produces a full Non-Functional Requirements document from your SOW, BRD, FRD, or any project doc. Covers performance, security, scalability, privacy, compliance and more — every requirement measurable, prioritised (MoSCoW), and tied back to your actual project. Delivered as both Markdown and a polished client-ready HTML.
- **FigJam Storyboards** — Turn UI screens into an annotated user-flow storyboard. Feed it a Figma file *or* a PDF/screenshots of screens, and it maps your flows with labelled steps, decision points, edge cases, and validation notes. Great for documenting how a product actually works, screen by screen.

That brings the library to **49 BA / Product skills**.

### 🎨 Your output, your format

You can now control how generated documents *look*, per project:

- Drop a **sample artefact** into your project's new `formats/` folder (e.g. an old PRD you like the layout of).
- From then on, C.R.A.F.T. matches that format for that artefact type — section order, headings, tables, tone, branding.
- **Matched by type:** a PRD sample only styles PRDs; an NFR sample only styles NFRs. No sample for a type → it uses the standard template.
- **Format only, never content** — it copies the *look*, never the data. A sample from a different client is safe to use as a style guide.

### 🔗 Documents that build on each other

When you generate something new, C.R.A.F.T. now **reads what you've already produced** for that project and keeps the new artefact consistent with it — same terminology, scope, and personas. No more contradictions between your PRD and your FRD.

### 📓 Clearer session log

The running `SESSIONS.md` log now captures more of what matters each session: which skill was used, what the artefact was built from, what changed on a revision, and any open questions needing client input — so picking up where you left off is easier.

### ✨ New name

**Smart BA Workspace is now C.R.A.F.T.** — same workflow, sharper identity.
