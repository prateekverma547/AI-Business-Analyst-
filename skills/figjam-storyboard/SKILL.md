---
name: figjam-storyboard
description: >-
  Turn UI screens into an annotated user-flow storyboard in the "Internal File"
  format — sections per flow, screens laid out left-to-right and connected by
  labelled arrows, numbered screen badges, colour-coded annotation cards,
  entry/exit points, decision + yes/no pills, a user-journey timeline, and
  security/design-decision notes. Works from TWO kinds of input: (A) a Figma
  design URL/file key → builds an editable FigJam/Figma board; (B) a PDF of
  screens or screenshot images → renders the same storyboard to a PDF + JPEG
  file. Use this skill WHENEVER the user provides Figma screens, a PDF of
  screens, or screenshots and asks to "storyboard" it, "map the user flows",
  "create a FigJam board", "document these screens", "make a flow board", or
  turn static screens into an annotated flow diagram — even if they don't say
  "storyboard", and even when the only input is a PDF or images. Also use it to
  reproduce an existing storyboard's format for new screens.
---

# FigJam Storyboard from UI Screens

This skill converts UI screens into a polished **user-flow storyboard** matching
the house "Internal File" format. It supports two inputs and two outputs:

- **Path A — Figma design file** (a live `figma.com/design/...` URL or file key)
  → builds an **editable FigJam/Figma board** by cloning the real screens.
- **Path B — PDF of screens or screenshot images** (no live Figma file) →
  renders the **same storyboard to a PDF + JPEG** file via a local renderer.

Decide the path from the input: a Figma design URL/key → Path A; an uploaded
**PDF or images** → Path B. If both are available, ask which output the user
wants. The **shared visual system** (colours, element catalog, annotation
taxonomy) lives in `references/format-spec.md` — read it for either path.

## What the output looks like (both paths)

The board is a vertical stack of **sections**, one per user flow (e.g. *Set
Password*, *Login Flow*, *Forgot Password*, *Dashboard*, *New Matter Flow*).
Each section contains, in this order:

1. A dark **title banner**: `🗺 User Flow Storyboard — <Flow Name>`
2. A blue **happy-path banner**: `HAPPY PATH ▸ Step ➜ Step ➜ …`
3. A row of the **actual screens** (cloned editable frames by default; images in standalone-board mode), left-to-right in flow order
4. Labelled **arrow strips** in the gaps between screens (`➜ transition label`)
5. A **numbered screen badge** under each screen (`01`, `02`, … + short title)
6. A **colour-coded annotation card** per screen (trigger + 4–6 behaviour bullets)
7. **Entry point** card before the first screen, **Exit point** card after the last
8. Where the flow branches: a **decision card** + green/red **outcome pills**
9. A **User Journey Timeline** card (T+0s … T+Ns) and a **Security / Design Decision** card

Everything is **colour-coded by state** (neutral / error / warning / success /
secure / entry). The full element catalog, exact dimensions, the colour system,
and ready-to-paste Figma Plugin API helpers are in the reference files — read
them before building (see "Reference files" below).

## Path A — Figma design file → editable board

### Tools required (Path A)

Load the Figma MCP tools first (they are deferred): call `tool_search` for
"figma design context metadata screenshot use_figma". You need:
`Figma:get_metadata`, `Figma:get_screenshot`, `Figma:use_figma`, and
`Figma:create_new_file`.

Two ways to render the screens onto the board:

- **Editable frames (default, preferred).** Build into a **new page of the
  source design file** and `clone()` each real screen frame into the storyboard
  sections. Screens stay fully editable vectors; originals are untouched. This
  only works **within the same file** (cross-file cloning isn't possible).
- **Embedded images (standalone board).** Use only when the output must be a
  separate FigJam board. Screenshot each screen and load it **inside**
  `use_figma` with `figma.createImageAsync(url)` (runs within Figma, so it can
  reach the asset URL; the bash sandbox usually cannot reach figma.com, so do
  not `curl` the URL). Screenshot URLs are short-lived — screenshot and place in
  the same pass.

Confirm the mode with the user before building.

### Workflow (Path A)

Follow these steps. Read `references/format-spec.md` and
`references/figma-helpers.js` before step 5.

### 1. Gather inputs
- The **source design file**: extract `fileKey` from the URL:
  - **Design file:** `figma.com/design/:fileKey/...?node-id=1-2` → fileKey `:fileKey`, node `1:2`.
  - **Figma Make:** `figma.com/make/:makeFileKey/...` → fileKey `:makeFileKey`. Enumerate frames
    via `Figma:get_metadata(fileKey=makeFileKey, nodeId="0:1")` (the page). For each frame found, call
    `Figma:get_design_context(fileKey=makeFileKey, nodeId=frameId)` to get a screenshot of that frame.
    Collect all frame screenshots. Proceed with the **same storyboard workflow as design files** —
    group into flows, audit for missing edge cases, generate samples **only** for missing states, and
    build the storyboard into a **new FigJam board** in **image mode** (since cross-file cloning
    into a Make source isn't possible).
- Confirm the **target / mode**:
  - **Design file, editable mode (default):** create a new page in the source file
    (`const p = figma.createPage(); p.name = "Storyboard"; await figma.setCurrentPageAsync(p);`)
    and clone screens into it.
  - **Design file, image mode OR Make file:** build a **new FigJam board** with screenshots as images.

### 2. Inventory the screens

**Design files:** Call `Figma:get_metadata` with no `nodeId` to list pages, then again with the
page id to dump the tree. If the result is "too large" it is saved to a file —
parse it with the snippet in `references/format-spec.md` (§ Parsing large
metadata). Collect every **top-level frame** (direct child of the page) with its
`name`, `x`, `y`, `width`, `height`. Treat frames narrower than ~600px or tiny
(toasts ~356×54, icons, logos) as **overlays/assets**, not standalone screens —
attach them to the nearest screen's annotation or drop them.

**Make files:** Use `get_metadata` on the page (already done in step 1 to enumerate frames).
For each frame, you've already called `get_design_context` to get its screenshot. Use the
frame names and screenshots to proceed with the same grouping/auditing workflow as design files.

### 3. Group screens into flows
Real design files usually cluster screens by **row**. Use this heuristic:
- Sort top-level screen frames by `y`, then `x`.
- Start a new flow whenever the `y` gap to the previous frame exceeds ~400px.
- Cross-check with the **name prefix** before `||` (e.g. `Login Screen || Error
  State` → flow "Login"). Frames sharing a prefix belong together.
- Order screens **within** a flow left-to-right by `x`.
- Name each flow from its common prefix (e.g. "Set Password", "Login Flow",
  "Forgot Password", "Reset Password", "Dashboard", "Matter Listing", "New Matter
  Flow", "Review Flow").

**Show the proposed flow grouping to the user and let them confirm/rename/merge
before building** — this is the highest-leverage checkpoint.

### 3b. Audit & generate missing edge cases (samples only where gaps exist)

The provided screens often cover only the **happy path**. To document the *full*
flow, **audit each flow against the archetype checklist** in
`references/edge-cases.md` and identify **missing standard states** (loading,
empty, error, timeout, locked, expired link, etc.). For each **missing** state
that's important to the flow, generate a sample screen. Do **not** generate
samples for every archetype case — only for the gaps in the *actual* provided
screens.

Propose each missing sample to the user for confirmation — they may already exist
elsewhere, be out of scope, or need refinement.

For each missing state: **Path A** → build a mock frame with `SB.sampleScreen({title, message, cta, state})` tagged `SAMPLE: ...`; **Path B** → add a screen object with `"generate": true` + `ph_title` / `ph_message` / `ph_cta`; the renderer synthesizes a clean mockup with a **SAMPLE** ribbon.

Mark samples with the right **state colour** (usually `error`, `warning`, or `secure`) and write a clear annotation describing the trigger and user impact.

### 4. Capture each screen + infer its state, write validation annotations

For each screen frame:
- **Editable mode:** keep the frame's **node id** — you'll `clone()` it during
  the build. (Optionally `Figma:get_screenshot` once just so you can *see* each
  screen to write accurate annotations.)
- **Image mode:** `Figma:get_screenshot(fileKey, nodeId, maxDimension≈1400)` →
  keep the returned image **URL** (default response; don't enable base64).
- Optionally pull text content with a read-only `use_figma` traversal to write
  *specific*, accurate annotations (see §5).
- Infer the **state** from the name suffix after `||` and map it to a colour +
  emoji using `references/format-spec.md` (§ State → colour map). Examples:
  default/empty → neutral blue; `Error State` → red; `Success`/`Match` → green;
  `Filled`/`Encrypted`/`Loading` → teal; `Blocked`/edge case → red/amber.
- **If the screen has input fields,** review `references/validation-rules.md` and
  **capture the per-field validation rules** (required, format, length, messages).
  Include these in the annotation card's optional **Validation** block.

### 5. Build the board, one section per flow
Read `references/figma-helpers.js` and **prepend its helper block to each
`use_figma` call** (each call runs fresh, so re-include the helpers). For each
flow, in its own `use_figma` call (keeps code well under the 50k limit):

1. Create a `SECTION`, name = flow name, positioned below the previous section.
2. Add the **title banner** and **happy-path banner** spanning the section width.
3. Place each screen left-to-right in a row at a shared top baseline with a
   consistent gap. **Editable mode:** `SB.cloneScreen(id)` — clones the real
   frame (native ~1440 width) into the section, originals untouched.
   **Image mode:** `SB.screen(url, srcW, srcH)` — a rectangle with the
   screenshot as an image FILL.
4. Drop an **arrow strip** in each gap, labelled with the transition.
5. Add a **numbered screen badge** under each screen and an **annotation card**
   below that. Write **real, screen-specific** bullets — trigger, what changes,
   validation rules (if inputs present), edge cases — not generic filler. **If the
   screen has inputs, include a Validation block** (per
   `references/validation-rules.md`) listing per-field rules and messages. Match
   the reference's depth and voice.
6. Add **entry/exit point** cards, and where error/success variants exist, a
   **decision card** with green (YES) and red (NO) **pills**.
7. Add a **User Journey Timeline** card and a **Security / Design Decision** card
   appropriate to the flow (auth flows → token expiry/single-use, session
   invalidation, account lockout, email-enumeration prevention, rate limiting).
8. `resizeWithoutConstraints` the section to fit its content.

Use the exact colours, dimensions, fonts, and layout constants from the
reference files so output matches the house style.

### 6. Finish
Lay sections out stacked vertically with ~600px gaps. Return the board URL
(`https://www.figma.com/board/<fileKey>/`). Briefly summarise what was created
(flows, screen count) and offer to refine layout, annotation depth, or add a
design-system / moodboard section.

## Path B — PDF / screenshots → storyboard PDF + JPEG

When the input is a **PDF of screens or screenshot images** (no live Figma
file), build the **same storyboard** and return it as a **PDF + JPEG**. The
visual system is identical; the renderer is local (Pillow only — no Figma or
network needed).

Read `references/offline-render.md` and follow it. In short:
1. **Extract** screens — PDF pages → PNGs (PyMuPDF/`pdftoppm`), or use the
   uploaded images directly. View each so annotations match real content.
2. **Group** into flows + infer each screen's **state** from filenames/captions/
   page order and what you see. There is no x/y to cluster by, so **propose the
   grouping and states to the user and confirm** before rendering.
3. **Audit & generate missing edge cases** (same as Path A, step 3b) per
   `references/edge-cases.md`, and **capture validation rules** per
   `references/validation-rules.md` for form screens.
4. **Build the spec JSON** (schema in `references/offline-render.md` and the
   script docstring) with specific per-screen annotation bullets, optional
   `"validation"` list, plus optional `timeline` and `security` lists.
5. **Render**: `python3 skills/figjam-storyboard/scripts/render_storyboard.py spec.json
   outputs/{project}` → one JPEG per flow + a combined PDF. View one JPEG
   to sanity-check, then present the PDF (first) and the JPEGs to the user. Append a
   session entry to `outputs/{project}/SESSIONS.md` per the harness rules. (This skill's
   artefact is a visual board, so it produces a PDF + JPEGs rather than the usual MD + HTML twin.)

## Quality bar — what "good" means
- Annotations are **specific to each screen's real content**, not boilerplate.
- Colour coding is **consistent** with the state taxonomy throughout.
- Every consecutive screen pair is connected by a labelled arrow; branches use a
  decision + pills.
- Banners span the full section; the section is sized to contain everything.
- Fonts are loaded before text is set (`Inter`; note "Semi Bold" has a space).

## Reference files
- `references/format-spec.md` — colour system, element catalog with exact
  dimensions, section layout coordinate scheme, annotation taxonomy, the
  metadata-parsing snippet, and a worked grouping example. **Shared by both paths.**
- `references/edge-cases.md` — checklist of common missing edge cases per flow
  archetype (auth, forms, lists, dashboards, etc.); when and how to generate
  sample screens for missing states. **Shared by both paths.**
- `references/validation-rules.md` — standard input-field validation rules (Email,
  Password, OTP, Phone, Date, File upload, etc.), error messages, and phrasing
  conventions. **Shared by both paths.**
- `references/figma-helpers.js` — (Path A) paste-ready Figma Plugin API helper
  functions (`SB.*`) for banners, arrows, badges, cards, entry/exit, decisions,
  pills, screens, and sample screens (`SB.sampleScreen`). Prepend to every building
  `use_figma` call.
- `references/offline-render.md` — (Path B) how to extract screens from a PDF or
  images, group them, build the spec JSON (including synthetic sample screens and
  validation blocks), and render.
- `scripts/render_storyboard.py` — (Path B) the Pillow renderer: spec JSON →
  per-flow JPEGs + a combined PDF. Supports synthetic sample screens (with SAMPLE
  ribbons) and validation blocks. Run as
  `python3 scripts/render_storyboard.py spec.json out_dir`.
