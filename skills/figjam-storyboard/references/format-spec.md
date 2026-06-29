# Storyboard Format Spec

Exact conventions reverse-engineered from the house "Internal File" storyboard.
Everything is built from styled **auto-layout frames** + **text** + **images**
(no native connectors or stickies), so it renders identically in FigJam and
design files.

## State → colour map

Every element is tinted by the **state** of the screen/transition it describes.
Fills are pale; pair with a darker text/heading colour.

| State / role                         | Fill (bg) | Heading/accent | When to use |
|--------------------------------------|-----------|----------------|-------------|
| Neutral / default / empty            | `#e5f0ff` | `#1f3a8a`      | first screen, default form, plain step |
| Error                                | `#ffe8e8` | `#b42318`      | error state, invalid input, server/network error |
| Warning / caution                    | `#fff5de` | `#8a6d00`      | invalid credentials, mismatch, "weak" |
| Secure / loading / decision / info   | `#def7f5` | `#0e7490`      | encrypted, loading/submitting, decision node |
| Entry / alternate / toggle           | `#f0e8ff` | `#6b21a8`      | entry point, password reveal, alt path |
| Success / valid / exit               | `#e0f7e8` | `#0f8547`      | success screen, valid match, exit point |
| Meta / "how it fits" note            | `#ebf0fc` | `#1f3a8a`      | cross-flow explanation cards |

Banners and pills are saturated, with white text:
- Title banner fill `#141f47`
- Happy-path banner fill `#2159d9`
- Pill YES fill `#0f8547`  ·  Pill NO fill `#d91f26`

## Element catalog (exact dimensions)

| Element            | Size (w×h)        | Fill                | Content |
|--------------------|-------------------|---------------------|---------|
| Title banner       | sectionW × 64–81  | `#141f47`           | `🗺 User Flow Storyboard — <Flow>` (white, bold 22) |
| Happy-path banner  | sectionW × 44–51  | `#2159d9`           | `HAPPY PATH ▸ A ➜ B ➜ C` (white, semibold 16) |
| Arrow strip        | gapW × 36–40      | transition colour   | `➜ <label>` (12–13, centred) |
| Screen badge       | 240 × 120         | state colour        | big number `01` (bold 40) + 2-line title (12) |
| Annotation card    | 420–520 × 190–340 | state colour        | emoji + title line (semibold 14) then 4–6 bullets (12) |
| Entry / Exit point | 210 × 96          | entry `#f0e8ff` / exit `#e0f7e8` | `🌐 Entry Point` / `🏁 Exit Point` + 1 line |
| Decision card      | 280 × 112         | `#def7f5`           | `<Question>?` (semibold 14, centred) |
| Pill               | 270–310 × 34      | YES `#0f8547` / NO `#d91f26` | `YES ✓ → …` / `NO ✗ → …` (white 12) |
| Screen image       | ~1440 × native    | image FILL          | screenshot of the source frame |

Cards/banners/badges: corner radius 12, padding 16–20, itemSpacing 6–8,
vertical auto-layout, 1px subtle border (use a slightly darker shade of the
fill, or `#00000014`).

## Section layout coordinate scheme

Let the section's top-left be `(ORX, ORY)` and `PAD = 80`. Use a fixed screen
gap `GAP = 400` and a row top baseline. Screen render width `TW` = **1440**
(native) in editable/clone mode, or ~1000 in image mode.

```
title banner   : x=ORX+PAD,  y=ORY+PAD,            w=contentW, h=64
happy banner   : x=ORX+PAD,  y=titleBottom+12,     w=contentW, h=44
entry point    : x=ORX+PAD,  y=rowTop, (210 wide)  ← rowTop = happyBottom+120
screen[i]      : x=screenX,  y=rowTop                (first screenX = entryRight+GAP)
                 screenX advances by (screenW + GAP)
arrow[i→i+1]   : x=screen[i].right + 24, y=rowTop + screenH/2 - 18, w=GAP-48
badge[i]       : x=screen[i].centerX-120, y=rowTop+screenH+60   (240 wide)
exit point     : x=lastScreen.right+GAP, y=rowTop
anno band      : y=badgeRow.bottom+80; anno[i].x aligns under screen[i] (420 wide)
side band      : timeline + security cards below the anno band, y=annoBand.bottom+60
```

`contentW = (lastScreen.right) - (ORX+PAD)`. After placing everything,
`section.resizeWithoutConstraints(maxRight - ORX + PAD, maxBottom - ORY + PAD)`.

Stack sections vertically: next section `ORY = prevSection.y + prevSection.height + 600`.

Screens vary in height (e.g. 813 up to ~3500 for long review screens). Align all
screens in a flow to the **same top baseline**; the row height = tallest screen.
Badges/annotations go below the tallest screen's bottom to stay clear.

## Annotation card taxonomy

Mirror the reference's depth. Per screen, the annotation card has a title line
`<emoji> Step N — <State Title>` then bullets covering, as relevant:
- **Triggered:** what user action/condition produces this state
- **What changes:** fields, borders, meters, toasts, CTA label/disabled
- **Validation / rules:** the concrete rule(s) enforced here
- **Recovery / next:** how the user proceeds or recovers

Emoji by role (match reference): `🖥` default · `⚠️` warning · `🚫` error ·
`🔒` secure · `👁` reveal · `⏳` loading · `🎉`/`✅` success · `🌐` entry ·
`🏁` exit · `🔁` recovery path · `⏱` timeline · `🔐`/`🔒` security · `🔄` meta.

**Timeline card** (`⏱ User Journey Timeline`): 6–9 lines `T+Ns — <event>` tracing
the happy path with realistic seconds.

**Security / Design Decision card** for auth & data flows — include the relevant
items: token single-use + expiry, invalidate sessions on reset, no password
reuse, account lockout after N attempts, **email-enumeration prevention** (same
success screen + HTTP 200 regardless of whether the email exists), rate limiting,
role-based routing, httpOnly cookie for tokens.

## Parsing large metadata

`get_metadata` on a big page returns "too large" and stores JSON to a file. Parse
the top-level frames like this:

```python
import json, re, sys
blocks = json.load(open(sys.argv[1]))
text = "".join(b.get("text","") for b in blocks if isinstance(b, dict))
rows = []
for ln in text.split("\n"):
    m = re.match(r'^  <(frame|section)\s+id="([^"]+)"\s+name="([^"]*)"\s+'
                 r'x="(-?\d+(?:\.\d+)?)"\s+y="(-?\d+(?:\.\d+)?)"\s+'
                 r'width="(\d+(?:\.\d+)?)"\s+height="(\d+(?:\.\d+)?)"', ln)
    if m:  # exactly 2 leading spaces == direct child of the page/canvas
        rows.append({"id": m.group(2), "name": m.group(3),
                     "x": float(m.group(4)), "y": float(m.group(5)),
                     "w": float(m.group(6)), "h": float(m.group(7))})
rows.sort(key=lambda r:(r["y"], r["x"]))
```

Note: node ids in metadata use `:` (e.g. `1:2`); screenshot/use_figma accept
either `1:2` or `1-2`.

## Worked grouping example

A real source file produced these top-level rows (y bands → flows):

| y band   | Flow                  | Screens (ordered by x) |
|----------|-----------------------|------------------------|
| ≈ -2146  | Edge cases            | Reset Link Expired, Set-Password Server Error |
| ≈ -933   | Set Password          | Empty, Weak, Medium, Strong, Error, Success, Match |
| ≈ 280    | Login                 | Default, Email Error, Invalid Creds, Encrypted, Decrypted, Blocked |
| ≈ 1493   | Forgot Password       | Default, Error, Filled, Success |
| ≈ 2706   | Reset Password        | Default, Weak, Fair, Strong, Error, Match, Success |
| ≈ 3919   | Dashboard             | Default, Resend, Cancel Invite, Cancel Success |
| ≈ 5997   | Matter Listing        | Listing, Division/Status/Hearing filters |
| ≈ 7290   | New Matter Flow       | Court & Registry, Parties & Hearing, Billing Upload, Processing |
| ≈ 9593   | Review Flow           | Review item(s), multi-select, all-accepted, Cost Doc generated |
| ≈ 13637  | Review statuses       | Draft, Reviewed, Completed, Category dropdowns |
| ≈ 18800  | Profile / Nav         | Collapsed sidebar, Profile menu, Profile, Edit profile |

Frames named `… || Error State` → Error colour; `… || Success`/`Match` → Success;
`… || Filled`/`Encrypted` → Secure; default name → Neutral. Toasts (356×54) and
logos are overlays/assets, not standalone screens.
