#!/usr/bin/env python3
"""
render_storyboard.py — render a storyboard to JPEG(s) + a combined PDF, from a
JSON spec, when the input is a PDF/screenshots (no live Figma file).

Usage:
    python render_storyboard.py spec.json out_dir

The visual system (colours, element catalog) mirrors the Figma version. See
references/format-spec.md for the shared taxonomy. Emoji in titles are degraded
to short text tags because Pillow can't composite colour emoji; the "→" arrow
glyph is kept (DejaVuSans supports it).

SPEC SCHEMA (JSON):
{
  "title": "Law Stream — Storyboard",
  "flows": [
    {
      "name": "Login Flow",
      "happy_path": "Open App -> Enter Email -> Sign In -> Dashboard",
      "entry": {"title": "Entry Point", "sub": "Returning user opens the app"},
      "exit":  {"title": "Exit Point",  "sub": "Valid creds -> Dashboard"},
      "screens": [
        {"image": "login_default.png", "num": "01", "title": "Login (Default)",
         "state": "neutral", "arrow": "Open app",
         "anno_title": "Step 1 — Login Default",
         "anno": ["Triggered: returning user lands here",
                  "Fields: Email + Password (masked)",
                  "CTA: 'Sign In' full-width"],
         "validation": ["Email: required, RFC-5322 format",
                        "Password: required, not empty"]},

        // A MISSING edge case with NO image -> a sample screen is synthesized.
        {"num": "1c", "title": "Account Locked", "state": "error",
         "arrow": "5 failed attempts", "sample": true, "generate": true,
         "ph_title": "Account Temporarily Locked",
         "ph_message": "Too many failed attempts. Try again in 15 minutes or reset your password.",
         "ph_cta": "Reset Password",
         "anno_title": "Edge case — Account Locked",
         "anno": ["Triggered: 5 consecutive failed logins",
                  "Lockout window: 15 min; offer reset path"]},
        ...
      ],
      "timeline": ["T+0s — opens app", "T+9s — submits", ...],   # optional
      "security": ["Lockout after 5 attempts", "httpOnly cookie", ...]  # optional
    }
  ]
}
"""
import json, os, sys, glob, re

from PIL import Image, ImageDraw, ImageFont

# ---- colour system (shared with the Figma version) -------------------------
COL = {
    "neutral": {"bg": "#e5f0ff", "fg": "#1f3a8a"},
    "error":   {"bg": "#ffe8e8", "fg": "#b42318"},
    "warning": {"bg": "#fff5de", "fg": "#8a6d00"},
    "secure":  {"bg": "#def7f5", "fg": "#0e7490"},
    "entry":   {"bg": "#f0e8ff", "fg": "#6b21a8"},
    "success": {"bg": "#e0f7e8", "fg": "#0f8547"},
    "meta":    {"bg": "#ebf0fc", "fg": "#1f3a8a"},
}
TITLE_BG = "#141f47"
HAPPY_BG = "#2159d9"
PAGE_BG  = "#ffffff"
BODY_FG  = "#374151"

# ---- layout constants (px) -------------------------------------------------
PAD       = 64
SCREEN_W  = 520            # scaled screen width on the page
GAP       = 200           # horizontal gap between screens (room for arrow pills)
BANNER_H1 = 72             # title banner
BANNER_H2 = 50             # happy-path banner
BADGE_W, BADGE_H = 220, 104
CARD_W    = 480
POINT_W, POINT_H = 220, 104
ROW_LABEL_GAP = 48

def _font(paths, size):
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

REG  = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(size, bold=False):
    return _font([BOLD if bold else REG], size)

# emoji -> short tag (Pillow can't render colour emoji)
_EMOJI = {"🗺": "", "🏁": "", "🌐": "", "🖥": "", "⚠️": "!", "⚠": "!",
          "🚫": "x", "🔒": "", "👁": "", "⏳": "", "🎉": "", "✅": "",
          "🔁": "", "⏱": "", "🔐": "", "🔄": "", "💪": "", "🔶": "", "📧": "",
          "📋": "", "①": "1.", "②": "2.", "③": "3.", "④": "4.", "⑤": "5.",
          "▸": ">", "➜": "→", "✓": "✓", "✗": "✗"}
def clean(s):
    if s is None:
        return ""
    for k, v in _EMOJI.items():
        s = s.replace(k, v)
    return s.strip()

def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def fit(draw, text, fnt, max_w):
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + "…", font=fnt) > max_w:
        text = text[:-1]
    return text + "…"

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]

def rrect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def card_height(draw, anno_title, lines, w):
    tf, bf = font(20, True), font(15)
    h = 18
    h += len(wrap(draw, anno_title, tf, w - 36)) * 26 + 8
    for ln in lines:
        if ln.startswith("— "):
            h += 6 + len(wrap(draw, ln[2:], bf, w - 36)) * 22
        else:
            h += len(wrap(draw, ln, bf, w - 36 - 16)) * 21
    return h + 18

def make_placeholder(w, screen):
    """Synthesize a clean sample screen for a missing edge case."""
    st = screen.get("state", "neutral"); c = COL[st]
    h = int(w * 0.66)
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    barh = int(h * 0.11)
    d.rectangle([0, 0, w, barh], fill=hexrgb("#1c2a39"))
    d.text((20, barh // 2), clean(screen.get("title", "Sample Screen")),
           font=font(int(w * 0.034), True), fill=(255, 255, 255), anchor="lm")
    cw, ch = int(w * 0.72), int(h * 0.58)
    x0, y0 = (w - cw) // 2, int(h * 0.2)
    rrect(d, [x0, y0, x0 + cw, y0 + ch], 16, fill=hexrgb(c["bg"]), outline=hexrgb(c["fg"]), width=2)
    r, cxp, cyp = int(w * 0.04), w // 2, y0 + int(ch * 0.15)
    d.ellipse([cxp - r, cyp - r, cxp + r, cyp + r], fill=hexrgb(c["fg"]))
    d.text((cxp, y0 + int(ch * 0.42)), clean(screen.get("ph_title", screen.get("title", ""))),
           font=font(int(w * 0.046), True), fill=hexrgb(c["fg"]), anchor="mm")
    mf, my = font(int(w * 0.028)), y0 + int(ch * 0.56)
    for ln in wrap(d, clean(screen.get("ph_message", "")), mf, cw - 60)[:3]:
        d.text((cxp, my), ln, font=mf, fill=hexrgb(BODY_FG), anchor="mm"); my += int(w * 0.042)
    cta = clean(screen.get("ph_cta", ""))
    if cta:
        bw, bh = int(cw * 0.5), int(h * 0.075)
        bx, by = cxp - bw // 2, y0 + ch - bh - int(h * 0.05)
        rrect(d, [bx, by, bx + bw, by + bh], 10, fill=hexrgb(c["fg"]))
        d.text((cxp, by + bh // 2), cta, font=font(int(w * 0.03), True), fill=(255, 255, 255), anchor="mm")
    return im

# ----------------------------------------------------------------------------
def render_flow(flow, base_dir):
    # measuring pass on a scratch image
    scratch = Image.new("RGB", (10, 10))
    md = ImageDraw.Draw(scratch)

    screens = flow.get("screens", [])
    # load + scale screen images, or synthesize a sample for missing edge cases
    imgs = []
    for s in screens:
        ip = s.get("image")
        if ip and not os.path.isabs(ip):
            ip = os.path.join(base_dir, ip)
        if ip and os.path.exists(ip) and not s.get("generate"):
            im = Image.open(ip).convert("RGB")
            sh = int(SCREEN_W * im.height / im.width)
            imgs.append(im.resize((SCREEN_W, sh)))
        else:
            s["_sample"] = True            # mark for the SAMPLE ribbon
            imgs.append(make_placeholder(SCREEN_W, s))
    row_h = max([i.height for i in imgs], default=400)

    n = len(screens)
    content_w = POINT_W + GAP + n * (SCREEN_W + GAP) + POINT_W
    left = PAD
    banner_top = PAD
    row_top = banner_top + BANNER_H1 + 10 + BANNER_H2 + 90
    badge_top = row_top + row_h + 50

    # annotation cards (aligned under each screen)
    anno_top = badge_top + BADGE_H + 60
    anno_heights = []
    for s in screens:
        lines = [clean(x) for x in s.get("anno", [])]
        if s.get("validation"):
            lines += ["— Validation"] + [clean(z) for z in s["validation"]]
        anno_heights.append(card_height(md, clean(s.get("anno_title", s.get("title", ""))),
                                        lines, CARD_W))
    anno_band_h = max(anno_heights, default=0)

    # side band: timeline + security
    side_top = anno_top + anno_band_h + 70
    side_h = 0
    side_cards = []
    if flow.get("timeline"):
        side_cards.append(("Timeline — User Journey", [clean(x) for x in flow["timeline"]], "secure"))
    if flow.get("security"):
        side_cards.append(("Security / Design Decisions", [clean(x) for x in flow["security"]], "success"))
    for t, lines, st in side_cards:
        side_h = max(side_h, card_height(md, t, lines, CARD_W))

    total_h = (side_top + side_h + PAD) if side_cards else (anno_top + anno_band_h + PAD)
    total_w = left + content_w + PAD

    img = Image.new("RGB", (total_w, total_h), hexrgb(PAGE_BG))
    d = ImageDraw.Draw(img)

    # banners
    rrect(d, [left, banner_top, left + content_w, banner_top + BANNER_H1], 10, fill=hexrgb(TITLE_BG))
    d.text((left + 22, banner_top + BANNER_H1 // 2), clean("User Flow Storyboard — " + flow["name"]),
           font=font(28, True), fill=(255, 255, 255), anchor="lm")
    hb = banner_top + BANNER_H1 + 10
    rrect(d, [left, hb, left + content_w, hb + BANNER_H2], 8, fill=hexrgb(HAPPY_BG))
    d.text((left + 22, hb + BANNER_H2 // 2), clean("HAPPY PATH  >  " + flow.get("happy_path", "")),
           font=font(18, True), fill=(255, 255, 255), anchor="lm")

    # entry point
    def point(x, y, info, state):
        c = COL[state]
        rrect(d, [x, y, x + POINT_W, y + POINT_H], 12, fill=hexrgb(c["bg"]), outline=hexrgb(c["fg"]), width=2)
        d.text((x + 14, y + 16), clean(info.get("title", "")), font=font(17, True), fill=hexrgb(c["fg"]))
        for j, ln in enumerate(wrap(d, clean(info.get("sub", "")), font(13), POINT_W - 28)):
            d.text((x + 14, y + 44 + j * 18), ln, font=font(13), fill=hexrgb(BODY_FG))

    if flow.get("entry"):
        point(left, row_top + row_h // 2 - POINT_H // 2, flow["entry"], "entry")

    # pass 1: place every screen first (so nothing is later occluded)
    x = left + POINT_W + GAP
    geom = []
    for i, s in enumerate(screens):
        im = imgs[i]
        img.paste(im, (x, row_top))
        d.rectangle([x, row_top, x + SCREEN_W - 1, row_top + im.height - 1], outline=(210, 214, 220), width=1)
        if s.get("_sample"):
            rw, rh = 128, 30
            rxx = x + SCREEN_W - rw - 12
            rrect(d, [rxx, row_top + 12, rxx + rw, row_top + 12 + rh], 8, fill=hexrgb("#8a6d00"))
            d.text((rxx + rw / 2, row_top + 12 + rh / 2), "SAMPLE",
                   font=font(15, True), fill=(255, 255, 255), anchor="mm")
        geom.append((x, x + SCREEN_W // 2))
        x += SCREEN_W + GAP
    last_x = x

    # pass 2: arrows (on top of nothing — fully visible), badges, annotation cards
    for i, s in enumerate(screens):
        gx, cx = geom[i]
        st = s.get("state", "neutral"); c = COL[st]
        if i > 0:
            ay = row_top + min(row_h, 360) // 2 - 16
            af = font(12, True)
            midx = gx - GAP / 2
            label = fit(d, clean("→ " + s.get("arrow", "")), af, GAP - 24)
            tw = d.textlength(label, font=af)
            pw = min(tw + 20, GAP - 8)
            rrect(d, [midx - pw / 2, ay, midx + pw / 2, ay + 30], 15,
                  fill=hexrgb(c["bg"]), outline=hexrgb(c["fg"]), width=1)
            d.text((midx, ay + 15), label, font=af, fill=hexrgb(c["fg"]), anchor="mm")
        bx = cx - BADGE_W // 2
        rrect(d, [bx, badge_top, bx + BADGE_W, badge_top + BADGE_H], 12, fill=hexrgb(c["bg"]))
        d.text((cx, badge_top + 30), clean(s.get("num", str(i + 1))), font=font(38, True),
               fill=hexrgb(c["fg"]), anchor="mm")
        d.text((cx, badge_top + 76), clean(s.get("title", "")), font=font(13, True),
               fill=hexrgb(c["fg"]), anchor="mm")
        lines = [clean(z) for z in s.get("anno", [])]
        if s.get("validation"):
            lines += ["— Validation"] + [clean(z) for z in s["validation"]]
        draw_card(d, cx - CARD_W // 2, anno_top, CARD_W,
                  clean(s.get("anno_title", s.get("title", ""))), lines, st)
    x = last_x

    if flow.get("exit"):
        point(x, row_top + row_h // 2 - POINT_H // 2, flow["exit"], "success")

    # side cards
    if side_cards:
        sx = left + POINT_W + GAP
        for t, lines, st in side_cards:
            draw_card(d, sx, side_top, CARD_W, t, lines, st)
            sx += CARD_W + GAP

    return img

def draw_card(d, x, y, w, title, lines, state):
    c = COL[state]
    h = card_height(d, title, lines, w)
    rrect(d, [x, y, x + w, y + h], 12, fill=hexrgb(c["bg"]), outline=hexrgb(c["fg"]), width=2)
    yy = y + 16
    for ln in wrap(d, title, font(20, True), w - 36):
        d.text((x + 18, yy), ln, font=font(20, True), fill=hexrgb(c["fg"])); yy += 26
    yy += 6
    for item in lines:
        if item.startswith("— "):
            yy += 4
            for ln in wrap(d, item[2:], font(15, True), w - 36):
                d.text((x + 18, yy), ln, font=font(15, True), fill=hexrgb(c["fg"])); yy += 22
            continue
        wrapped = wrap(d, item, font(15), w - 36 - 16)
        for j, ln in enumerate(wrapped):
            prefix = "•  " if j == 0 else "    "
            d.text((x + 18, yy), prefix + ln, font=font(15), fill=hexrgb(BODY_FG)); yy += 21

# ----------------------------------------------------------------------------
def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    spec_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    spec = json.load(open(spec_path))
    base_dir = os.path.dirname(os.path.abspath(spec_path))

    pages, jpegs = [], []
    for i, flow in enumerate(spec["flows"]):
        im = render_flow(flow, base_dir)
        jp = os.path.join(out_dir, f"{i+1:02d}_{re.sub(r'[^A-Za-z0-9]+','_',flow['name']).strip('_')}.jpg")
        im.save(jp, "JPEG", quality=90)
        jpegs.append(jp); pages.append(im.convert("RGB"))
        print("wrote", jp, im.size)

    pdf_path = os.path.join(out_dir, re.sub(r'[^A-Za-z0-9]+', '_', spec.get("title", "storyboard")).strip("_") + ".pdf")
    if pages:
        pages[0].save(pdf_path, "PDF", save_all=True, append_images=pages[1:], resolution=150.0)
        print("wrote", pdf_path, f"({len(pages)} pages)")
    print(json.dumps({"pdf": pdf_path, "jpegs": jpegs}))

if __name__ == "__main__":
    main()
