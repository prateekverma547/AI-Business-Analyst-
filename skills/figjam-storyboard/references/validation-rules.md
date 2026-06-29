# Standard Field Validation Rules

Every screen that contains inputs should carry a **Validation** block in its
annotation card (Path B: the screen's `"validation": [...]` list; Path A: a
`— Validation` sub-section in the annotation card text). Document the rules per
field actually present on that screen — required-ness, format, limits, when the
error fires, and the exact message. Pull the **real** field labels from the
screen; use the defaults below where the design doesn't specify.

Convention: validate on **submit / blur**, not on every keystroke (less anxious
UX), except live meters like password strength. Trim leading/trailing spaces
before validating. Show one concise error per field, inline, below/beside it.

## Common fields

**Name (full / first / last)**
- Required; 2–50 chars; letters, spaces, hyphen, apostrophe (e.g. O'Brien, Anne-Marie).
- Reject digits/symbols; collapse double spaces.
- Msg: "Please enter your name" · "Name can only contain letters, spaces, - and '".

**Email**
- Required; RFC-5322-ish format (`local@domain.tld`); lowercased; ≤254 chars.
- Fires on submit/blur. Msg: "Please enter a valid email address".
- Do **not** reveal whether an email is registered (enumeration-safe).

**Password (create)**
- Required; min 8 chars; ≥1 uppercase, ≥1 lowercase, ≥1 number, ≥1 special.
- Live strength meter (Weak → Medium/Fair → Strong); block submit until Strong.
- Not equal to email/username; not a common/breached password (optional check).
- Msgs per rule met/unmet; meter colour red→amber→green.

**Confirm password**
- Required; must exactly equal the password field.
- Fires on submit (or on blur of confirm). Msg: "Passwords do not match".

**Password (login)** — required, non-empty; no rule hints (security). Generic
"Invalid credentials" on failure; never say which field was wrong.

**Phone**
- Required (if used); E.164 or local format per region; digits/space/+/- /().
- Msg: "Please enter a valid phone number".

**OTP / verification code**
- Required; exact length (e.g. 6 digits); numeric only; expiry (e.g. 5–10 min).
- Msgs: "Enter the 6-digit code" · "Code is incorrect" · "Code has expired".

**Date**
- Required (if used); valid calendar date; format `DD/MM/YYYY` (state it);
  range rules (e.g. hearing date ≥ today, DOB ≤ today, age ≥ 18).
- Msg: "Select a valid date" · "Date must be in the future".

**Number / amount / units**
- Required (if used); numeric; min/max; decimals/precision; non-negative for money.
- Msg: "Enter a valid amount" · "Value must be between X and Y".

**Select / dropdown / radio**
- Required → "Please select an option"; no placeholder as a valid choice.

**Checkbox (terms/consent)**
- Required to proceed where applicable. Msg: "You must accept the terms".

**File upload**
- Allowed types (e.g. PDF, XLSX/XLS, CSV, DOCX); max size (state it, e.g. 10 MB);
  max count; show progress; handle wrong-type / too-large / upload-failed.
- Msgs: "Unsupported file type" · "File exceeds the 10 MB limit" · "Upload failed — try again".

**Search**
- Min length to trigger (optional); debounce; handle no-results separately.

## Cross-field & form-level
- Required-field summary; block submit while any field invalid; keep entered
  values on error; focus first invalid field; disable CTA during submit;
  duplicate / uniqueness checks (e.g. email already in use) handled server-side
  with a clear message.

## How to phrase it in the annotation card
Add a `— Validation` sub-section, then short bullets, e.g.:
- `Email: required; valid format; error on submit`
- `Password: 8+ chars, upper/lower/number/special; strength meter`
- `Confirm: must match; "Passwords do not match"`
