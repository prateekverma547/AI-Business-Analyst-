# Offline Path — PDF / Screenshots → Storyboard PDF + JPEG

Use this path when there is **no live Figma file to clone from** — the user
provides a **PDF of screens** or **screenshot images**. The visual system
(colours, element catalog, annotation taxonomy) is identical to the Figma
version; only the renderer differs. Output is a multi-page **PDF** (one flow per
page) plus a **JPEG per flow**, produced by `scripts/render_storyboard.py`.

## 1. Extract the screens

**PDF input** — render each page to a PNG (one screen per page is typical):
```bash
pip install pymupdf -q   # if not already available
python3 - <<'PY'
import fitz, os
doc = fitz.open("inputs/{project}/screens.pdf")
os.makedirs("screens", exist_ok=True)
for i, pg in enumerate(doc):
    pix = pg.get_pixmap(matrix=fitz.Matrix(2, 2))   # 2x for crispness
    pix.save(f"screens/page_{i+1:02d}.png")
print(len(doc), "pages")
PY
```
(Alternatively `pdftoppm -png -r 150 screens.pdf screens/page`.) If a page packs
several screens in a grid, crop them into separate PNGs before continuing.

**Image input** — use the PNG/JPEGs supplied in the project folder, e.g.
`inputs/{project}/`. Keep their order.

**View every screen** (they're images — you can see them) so your annotations
describe the *real* content, not guesses.

## 2. Group into flows + infer state

There is **no x/y layout** to cluster by here, so grouping comes from:
- **Filenames / captions** — a shared prefix groups a flow
  (`login-default.png`, `login-error.png` → "Login"); suffix keywords give state
  (`-error`, `-success`, `-empty`, `-loading`).
- **Page order** — consecutive pages usually belong to the same flow until the
  subject changes.
- **What you see** — the screen's heading/title.

Because this is ambiguous, **propose the grouping (flows, order, and the state
of each screen) to the user and let them confirm/rename** before rendering.
Map states to the palette exactly as in `format-spec.md` (§ State → colour map).

## 3. Build the spec JSON

Assemble one object per flow. Write **specific** annotation bullets from what you
see on each screen — trigger, what changes, validation rules, recovery — matching
the reference's depth. Include a `timeline` and a `security` list for auth/data
flows. Schema (full example in the script's docstring):

```json
{
  "title": "Law Stream — Storyboard",
  "flows": [{
    "name": "Login Flow",
    "happy_path": "Open App -> Enter Email -> Sign In -> Dashboard",
    "entry": {"title": "Entry Point", "sub": "Returning user opens the app"},
    "exit":  {"title": "Exit Point",  "sub": "Valid credentials -> Dashboard"},
    "screens": [
      {"image": "screens/page_01.png", "num": "01", "title": "Login (Default)",
       "state": "neutral", "arrow": "Open app",
       "anno_title": "Step 1 — Login Default",
       "anno": ["Triggered: returning user lands here",
                "Fields: Email + Password (masked by default)",
                "CTA: 'Sign In' full-width"],
       "validation": ["Email: required; valid format; error on submit",
                      "Password: required; min 8 chars; not empty"]},
      // SAMPLE edge case with no image -> synthesized mock screen
      {"num": "1c", "title": "Account Locked", "state": "error",
       "arrow": "5 failed attempts", "generate": true,
       "ph_title": "Account Temporarily Locked",
       "ph_message": "Too many failed attempts. Try again in 15 minutes or reset your password.",
       "ph_cta": "Reset Password",
       "anno_title": "Edge case — Account Locked (SAMPLE)",
       "anno": ["Triggered: 5 consecutive failed logins",
                "Lockout window: 15 min","Offer reset path"],
       "validation": ["Disable Sign In during lockout",
                      "Show countdown to retry"]}
    ],
    "timeline": ["T+0s — opens app", "T+9s — submits"],
```
    "security": ["Lockout after 5 attempts", "httpOnly cookie for token"]
  }]
}
```

Notes:
- `state` ∈ `neutral | error | warning | secure | entry | success | meta`.
- `arrow` is the transition label shown before the screen (skipped on the first).
- Pictographic emoji are auto-stripped by the renderer (Pillow can't composite
  colour emoji); `->`/`→` render fine. Keep titles in plain text + `→`.

## 4. Render

```bash
python3 skills/figjam-storyboard/scripts/render_storyboard.py spec.json outputs/{project}
```
Produces `outputs/{project}/<flow>.jpg` for each flow and a combined
`<title>.pdf`. **View one JPEG** to sanity-check layout, then present
the PDF (first) and the JPEGs to the user.

## 5. Finish

Summarise (flows, screen count) and offer to adjust grouping, annotation depth,
states/colours, or screen scale. If the user later wants an editable board
instead, switch to the Figma path (needs the source design file).

## Notes & limits
- Tall screens make tall pages — that's expected; the PDF is one flow per page.
- For very wide flows (many screens), the page gets wide; that's fine for the
  PDF/JPEG. If the user wants it to fit a fixed page, suggest splitting the flow
  or reducing `SCREEN_W` in the script.
- This path is fully offline (Pillow only); no Figma access or network needed.
