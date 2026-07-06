# C.R.A.F.T.

**Client Requirements Automation & Framing Tool**

A structured workspace where **Claude Code acts as the BA Brain** for a senior Business Analyst / Product Manager, generating professional business analysis artefacts — story maps, user stories, discovery questions, journey maps, problem statements, and more — grounded in a project's actual inputs (RFPs, transcripts, wireframes, discovery sheets) rather than generic templates.

The workflow is **session-based**: one artefact per session, driven by what you need today, using a curated library of 49 BA / Product skills.

---

## ✨ What's new

*Full notes in [CHANGELOG.md](CHANGELOG.md).*

- **Two new artefacts** — generate **NFR documents** (non-functional requirements from your SOW/BRD/FRD, measurable and MoSCoW-prioritised) and **FigJam storyboards** (turn Figma screens or a PDF of screens into an annotated user-flow board).
- **Per-project output formats** — drop a sample artefact into a project's `formats/` folder and Claude matches that layout for that artefact type. Style only, never content. *(See "Set the output format" below.)*
- **Consistent, connected artefacts** — new documents now read your existing outputs and stay consistent with them (same terminology, scope, personas — no contradictions).
- **Richer session log** — `SESSIONS.md` now records the skill used, what each artefact was built from, what changed, and any open questions.
- **New name** — Smart BA Workspace is now **C.R.A.F.T.**

---

## How it works

1. You drop a client's raw inputs into `workspace/inputs/{project}/`.
2. You open Claude Code in this directory and tell it which project you want to work on and which artefact you need.
3. Claude reads `workspace/CLAUDE.md` (the harness rules), reads the project's inputs, picks the matching skill from `SKILLS-INVENTORY.md`, and produces the artefact in `workspace/outputs/{project}/`.
4. Both a Markdown and an HTML version of every artefact are written automatically.
5. A running session log is kept in `outputs/{project}/SESSIONS.md`.

---

## Folder structure

```
CRAFT/
├── README.md                       (this file)
├── .gitignore                      (ignores client inputs and generated outputs)
├── SKILLS-INVENTORY.md             (catalogue of all 49 skills with purpose + outputs)
├── skills/                         (the skill library — one folder per skill)
│   ├── user-story-mapping-workshop/
│   │   ├── SKILL.md                (instructions Claude follows)
│   │   └── template.md             (output template)
│   ├── discovery-interview-prep/
│   ├── jobs-to-be-done/
│   ├── prd-development/
│   └── … (45 more)
└── workspace/
    ├── CLAUDE.md                   (harness rules — how Claude behaves in every session)
    ├── inputs/
    │   ├── _template/
    │   │   ├── PROJECT.md          (copy this into every new project folder)
    │   │   └── formats/            (drop output-format samples here — optional)
    │   └── {project-name}/         (one folder per client project — git-ignored)
    │       ├── PROJECT.md
    │       ├── RFP.pdf
    │       ├── discovery-call.txt
    │       ├── formats/            (sample artefacts that template the output, by type)
    │       └── … any raw materials
    └── outputs/                    (git-ignored — local artefacts)
        └── {project-name}/
            ├── SESSIONS.md         (running log of every artefact generated)
            ├── user-story-map.md
            ├── client-discovery-questions.md
            └── html/
                ├── user-story-map.html
                └── client-discovery-questions.html
```

**What's in git:** the `skills/` library, `SKILLS-INVENTORY.md`, the harness file `workspace/CLAUDE.md`, and the project template `workspace/inputs/_template/`.

**What's not in git:** every real client's `inputs/{project}/` folder and the entire `outputs/` tree. Client material stays local.

---

## Setting up a new project

1. **Copy the template folder.** From the workspace root:
   ```bash
   cp -r workspace/inputs/_template workspace/inputs/{ClientName}
   ```
2. **Fill in `PROJECT.md`.** Open `workspace/inputs/{ClientName}/PROJECT.md` and complete:
   - Basic info (client, industry, project type, stage)
   - Available inputs checklist
   - Key constraints (timeline, tech stack, team, budget)
   - Stakeholder table
   - A 3–5 sentence "Key Context for Claude" summary — this is what Claude will lean on when generating artefacts
3. **Drop the raw materials in.** Put RFPs, sales-call transcripts, meeting notes, wireframes, discovery sheets, competitor links, anything relevant into the same folder. Any format is fine: `.pdf`, `.docx`, `.xlsx`, `.txt`, `.png`, etc.
4. **(Optional) Set the output format.** Drop sample artefacts into the project's `formats/` folder to control how generated outputs *look*. Samples are matched by type — a `prd-sample.md` formats PRDs, an `nfr-document-sample.md` formats NFR documents — and govern layout only, never content. If no sample exists for a given artefact type, Claude uses that skill's default template. See `formats/README.md` for details.
5. **(Optional) Verify with Claude.** Open Claude Code and ask: *"Read the new {ClientName} project and tell me what you understand about it."* Claude will summarise its read of `PROJECT.md` plus all input files and flag missing context before you spend time generating artefacts.

---

## Working with Claude Code to generate an artefact

Run Claude Code from the C.R.A.F.T. root and tell it the **project** and **what you want today**.

### Pattern that works

> *"Today I want to work on a User Story Map for {Project}."*
> *"Help me prepare discovery interview questions for {Project}."*
> *"Draft a PRD section for the onboarding feature for {Project}."*
> *"Build a problem statement for {Project} based on the discovery transcript."*

### What Claude does on every session

Per the harness rules in `workspace/CLAUDE.md`, Claude will:

1. Read `inputs/{project}/PROJECT.md` and **all** other source files in the project folder (the `formats/` folder is read separately — see step 6).
2. Read `outputs/{project}/` — both to see what's already been generated **and as context**, so the new artefact stays consistent with and builds on what's already there.
3. Match your stated intent to a skill in `SKILLS-INVENTORY.md`.
4. Load that skill's `SKILL.md` from `skills/{skill-name}/SKILL.md`.
5. Check whether the artefact already exists — if yes, summarise it and ask whether to revise; if no, generate fresh.
6. Check `inputs/{project}/formats/` for a sample of this artefact type — if found, match its format; if not, use the skill's default template.
7. Write the result to `outputs/{project}/{artefact-name}.md`.
8. Generate an HTML twin at `outputs/{project}/html/{artefact-name}.html`.
9. Append a session entry to `outputs/{project}/SESSIONS.md` — skill used, what it was built from, key decisions, anything that changed or is still open, and a suggested next artefact.

### Rules Claude follows (so you can hold it accountable)

- One artefact per session — no batching.
- No invented context — everything ties back to the input files and existing outputs.
- New artefacts stay consistent with what's already in `outputs/{project}/` — no contradictions or duplication.
- If inputs are thin, Claude will tell you exactly what's missing before generating.
- Format samples in `formats/` template the *look* only — Claude never copies their content or client details.
- The MD file is the source of truth; the HTML version is a presentation layer and is never edited by hand.

### Picking a skill

You don't need to memorise the skill catalogue — describe the artefact in plain English and Claude will pick. If you do want to browse, open `SKILLS-INVENTORY.md`. The 49 skills are grouped by BA workflow stage:

1. **Discovery & Customer Research** — interviews, JTBD, journey maps, personas
2. **Problem Definition & Framing** — problem statements, framing canvases, positioning
3. **Strategy & Vision** — product strategy sessions, opportunity-solution trees
4. **Validation & Probes** — proof-of-life probes, lean UX canvases
5. **Prioritization & Investment** — RICE, ICE, value-vs-effort, prioritisation advisor
6. **Definition & Planning** — PRDs, NFR documents, epic hypotheses, story maps, story splitting
7. **Communication & Roadmaps** — roadmap planning, FigJam storyboards, press releases, EOL messages
8. **Career & Readiness** — interview prep, executive onboarding, readiness advisors

---

## Tips for getting good output

- **Front-load context.** The richer your `PROJECT.md` and raw inputs, the sharper the artefact. A two-line PROJECT.md will produce a generic artefact.
- **Be specific about today's goal.** *"User Story Map for the buyer journey, V2 scope only"* is more useful than *"some BA stuff"*.
- **Trust the session log.** Read `SESSIONS.md` between sessions to remind yourself what's been done and what's coming next.
- **Iterate.** Claude expects a back-and-forth. After the first draft, redirect: *"Move auto-cancellation to R1 — it's a regulatory requirement, not polish."*

---

## What's not included

- No automated CI, no scheduled jobs, no API calls. This is a local workspace driven by a human + Claude Code.
- No client inputs or outputs are committed to this repo. Each BA keeps their own client material locally.
- No multi-user collaboration features. One BA at a time per machine.
