# Edge Cases & Missing-State Coverage

After grouping the provided screens, **audit each flow for missing edge cases**
and **generate sample screens** for the important gaps so the storyboard
documents the *whole* flow, not just the happy path. Mark every generated screen
clearly as a **SAMPLE / proposed** state.

## How to use this

1. Classify each flow into an archetype below.
2. Compare the provided screens against that archetype's checklist.
3. For each **missing** state that matters, add a screen to the flow:
   - **Path A (Figma):** build a simple mock frame with `SB.sampleScreen({...})`
     (heading + message + CTA, tinted by state) and tag its name `SAMPLE: …`.
   - **Path B (offline):** add a screen object **without an image** and with
     `"generate": true` + `ph_title` / `ph_message` / `ph_cta`; the renderer
     synthesizes a clean mock and stamps a **SAMPLE** ribbon.
4. Give each sample the right **state colour** (usually `error`, `warning`, or
   `secure`) and a normal annotation card describing trigger + behaviour.
5. **List the proposed samples for the user to confirm** before finalising —
   they may already exist elsewhere or be out of scope.

## Universal states (check on almost every screen/flow)
- **Loading / submitting** — CTA disabled + spinner, fields locked, prevents
  double-submit.
- **Empty state** — no data yet / first run.
- **Inline validation error** — see `references/validation-rules.md`.
- **Server / network error (5xx, timeout, offline)** — preserve input, retry.
- **Success / confirmation** — what the user sees after the action.
- **Session / token expired** — re-auth or restart.
- **Permission denied / not authorised** — role can't access this.

## Archetype checklists

### Authentication (login, set/reset/forgot password, OTP, signup)
- Empty/default · field validation error · invalid credentials ·
  **account locked** (after N attempts) · loading · success ·
  **expired / used link or token** · **server error** · password strength
  (weak/medium/strong) · password mismatch · email-enumeration-safe success ·
  rate-limited · 2FA/OTP entry + wrong/expired OTP.

### Form / multi-step wizard (create/edit entities, checkout)
- Empty · per-field validation errors · required-field block ·
  **unsaved-changes warning** on exit · step navigation (back/next) ·
  file upload: wrong type / too large / upload failed / processing ·
  review/confirm · submit loading · success · server error · duplicate detected.

### List / table (listings, search, results)
- Default populated · **empty / no results** · **loading skeleton** ·
  filtered (each filter) · search no-match · pagination / load-more ·
  row actions (edit/delete) + **delete confirm** · **error loading** ·
  bulk-select + bulk action · sort states.

### Dashboard / overview
- Default · empty (new account, no data) · loading · partial-data /
  metric error · role-specific variants · notification/alert banner.

### Detail / document view
- Default · loading · not-found (404) · error · empty section ·
  generated/export state (e.g. PDF) · status variants (draft/review/complete) ·
  restore/undo for a deleted/rejected item.

### Profile / settings
- View · edit · validation error · save loading · save success ·
  change-password · destructive action (delete account) + confirm.

## Sample-screen content tips
Keep generated mocks minimal and realistic: a top bar with the screen title, a
centred status card with a short **heading**, a one–two-line **message**, and a
single **CTA**. Use error red for failures, warning amber for recoverable
issues, secure teal for loading/processing, success green for confirmations.
The message should read like real product copy (e.g. *"This setup link has
expired for security reasons. Request a new one to continue."*).
