// ===========================================================================
// figjam-storyboard helpers  —  PREPEND this block to every building use_figma
// call. Each use_figma call runs in a fresh context, so the helpers must be
// re-included each time. After the helpers, write the per-section build code.
// Call `await SB.fonts()` once at the top of your build code before using text.
// All node positions are absolute canvas coordinates (set x/y AFTER appendChild).
// ===========================================================================
const SB = (() => {
  const COL = {
    neutral:{bg:"#e5f0ff",fg:"#1f3a8a"}, error:{bg:"#ffe8e8",fg:"#b42318"},
    warning:{bg:"#fff5de",fg:"#8a6d00"}, secure:{bg:"#def7f5",fg:"#0e7490"},
    entry:{bg:"#f0e8ff",fg:"#6b21a8"},   success:{bg:"#e0f7e8",fg:"#0f8547"},
    meta:{bg:"#ebf0fc",fg:"#1f3a8a"},
    titleBanner:"#141f47", happyBanner:"#2159d9", pillYes:"#0f8547", pillNo:"#d91f26",
    white:"#ffffff"
  };
  const hex = h => {
    h = h.replace("#",""); return {r:parseInt(h.slice(0,2),16)/255,
      g:parseInt(h.slice(2,4),16)/255, b:parseInt(h.slice(4,6),16)/255};
  };
  const solid = h => [{type:"SOLID", color:hex(h)}];
  const fonts = async () => {
    for (const s of ["Regular","Medium","Semi Bold","Bold"])
      await figma.loadFontAsync({family:"Inter", style:s});
  };
  // text node
  const txt = (chars, {size=12, style="Regular", color="#111827", w=null}={}) => {
    const t = figma.createText();
    t.fontName = {family:"Inter", style};
    t.fontSize = size;
    t.characters = chars;
    t.fills = solid(color);
    if (w){ t.resize(w, t.height); t.textAutoResize = "HEIGHT"; }
    return t;
  };
  // generic auto-layout frame
  const box = ({w, h=null, fill, dir="VERTICAL", pad=16, gap=6, radius=12,
                stroke=null, name="box"}) => {
    const f = figma.createFrame();
    f.name = name;
    f.layoutMode = dir;
    f.primaryAxisSizingMode = h ? "FIXED" : "AUTO";
    f.counterAxisSizingMode = "FIXED";
    f.paddingLeft = f.paddingRight = pad;
    f.paddingTop = f.paddingBottom = pad;
    f.itemSpacing = gap;
    f.cornerRadius = radius;
    f.fills = solid(fill);
    if (stroke){ f.strokes = solid(stroke); f.strokeWeight = 1; }
    f.resize(w, h || f.height);
    return f;
  };
  // ---- elements ----------------------------------------------------------
  const banner = (text, w, {kind="title"}={}) => {
    const fill = kind==="title" ? COL.titleBanner : COL.happyBanner;
    const f = box({w, h: kind==="title"?64:44, fill, dir:"HORIZONTAL", pad:20, radius:8, name:"BANNER: "+text.slice(0,30)});
    f.primaryAxisAlignItems = "MIN"; f.counterAxisAlignItems = "CENTER";
    f.appendChild(txt(text, {size:kind==="title"?22:15, style:kind==="title"?"Bold":"Semi Bold", color:"#ffffff"}));
    return f;
  };
  const arrow = (label, w, state="neutral") => {
    const f = box({w, h:38, fill:COL[state].bg, dir:"HORIZONTAL", pad:10, radius:19, name:"ARROW: "+label.slice(0,28)});
    f.primaryAxisAlignItems="CENTER"; f.counterAxisAlignItems="CENTER";
    f.appendChild(txt("➜ "+label, {size:12, style:"Medium", color:COL[state].fg}));
    return f;
  };
  const badge = (num, title, state="neutral") => {
    const f = box({w:240, h:120, fill:COL[state].bg, gap:4, pad:14, name:"Screen "+num});
    f.counterAxisAlignItems="CENTER"; f.primaryAxisAlignItems="CENTER";
    f.appendChild(txt(num, {size:40, style:"Bold", color:COL[state].fg}));
    const t = txt(title, {size:12, style:"Medium", color:COL[state].fg, w:210}); t.textAlignHorizontal="CENTER";
    f.appendChild(t);
    return f;
  };
  const card = (title, lines, state="neutral", w=440) => {
    const f = box({w, fill:COL[state].bg, gap:6, pad:18, stroke:COL[state].fg, name:"ANNO: "+title.slice(0,28)});
    f.appendChild(txt(title, {size:14, style:"Semi Bold", color:COL[state].fg, w:w-36}));
    for (const ln of lines){
      const t = txt("•  "+ln, {size:12, style:"Regular", color:"#374151", w:w-36});
      f.appendChild(t);
    }
    return f;
  };
  const point = (text, sub, isExit=false) => {
    const state = isExit?"success":"entry";
    const f = box({w:210, h:96, fill:COL[state].bg, gap:6, pad:14, stroke:COL[state].fg, name:text});
    f.appendChild(txt(text, {size:14, style:"Semi Bold", color:COL[state].fg, w:182}));
    if (sub) f.appendChild(txt(sub, {size:11, style:"Regular", color:"#374151", w:182}));
    return f;
  };
  const decision = (question) => {
    const f = box({w:280, h:112, fill:COL.secure.bg, gap:4, pad:16, stroke:COL.secure.fg, name:"DECISION: "+question.slice(0,24)});
    f.counterAxisAlignItems="CENTER"; f.primaryAxisAlignItems="CENTER";
    const t = txt(question, {size:14, style:"Semi Bold", color:COL.secure.fg, w:248}); t.textAlignHorizontal="CENTER";
    f.appendChild(t);
    return f;
  };
  const pill = (text, yes=true) => {
    const f = box({w:300, h:34, fill:yes?COL.pillYes:COL.pillNo, dir:"HORIZONTAL", pad:10, radius:17, name:"PILL: "+text.slice(0,24)});
    f.primaryAxisAlignItems="CENTER"; f.counterAxisAlignItems="CENTER";
    f.appendChild(txt(text, {size:12, style:"Medium", color:"#ffffff"}));
    return f;
  };
  // screen image: loads the screenshot URL inside Figma and returns a frame
  // sized to (targetW × proportional height) with the image as a FILL.
  const screen = async (url, srcW, srcH, targetW=1000) => {
    const img = await figma.createImageAsync(url);
    const h = Math.round(targetW * (srcH/srcW));
    const f = figma.createFrame();
    f.name = "Screen";
    f.resize(targetW, h);
    f.cornerRadius = 10;
    f.fills = [{type:"IMAGE", scaleMode:"FILL", imageHash: img.hash}];
    f.strokes = solid("#e5e7eb"); f.strokeWeight = 1;
    return f;
  };
  // EDITABLE mode: clone a real screen frame (same file only) — native size,
  // fully editable, originals untouched. Returns the clone (not yet parented).
  const cloneScreen = async (nodeId) => {
    const orig = await figma.getNodeByIdAsync(nodeId);
    if (!orig) throw new Error("node not found: "+nodeId);
    const copy = orig.clone();
    return copy; // append to a section, then set x/y
  };
  // SAMPLE edge-case screen: synthesize a clean mock frame for a MISSING state
  // (e.g. Account Locked, Server Error, Expired Link). Tagged "SAMPLE: ..." so
  // it's obviously a proposed screen. state ∈ COL keys.
  const sampleScreen = async ({title="Sample Screen", message="", cta="", state="error",
                               w=1440, h=900}={}) => {
    const c = COL[state];
    const f = figma.createFrame();
    f.name = "SAMPLE: " + title;
    f.resize(w, h); f.fills = solid("#ffffff"); f.cornerRadius = 8;
    f.strokes = solid(c.fg); f.strokeWeight = 2; f.dashPattern = [10, 6];
    // top bar
    const bar = box({w, h:Math.round(h*0.10), fill:"#1c2a39", dir:"HORIZONTAL", pad:24, radius:0, name:"Top Bar"});
    bar.counterAxisAlignItems="CENTER";
    bar.appendChild(txt(title, {size:24, style:"Bold", color:"#ffffff"}));
    f.appendChild(bar); bar.x = 0; bar.y = 0;
    // SAMPLE pill (top-right)
    const tag = box({w:160, h:40, fill:"#8a6d00", dir:"HORIZONTAL", pad:8, radius:8, name:"SAMPLE tag"});
    tag.primaryAxisAlignItems="CENTER"; tag.counterAxisAlignItems="CENTER";
    tag.appendChild(txt("SAMPLE", {size:18, style:"Bold", color:"#ffffff"}));
    f.appendChild(tag); tag.x = w-180; tag.y = Math.round(h*0.10)+24;
    // centred message card
    const cardW = Math.round(w*0.5);
    const card = box({w:cardW, fill:c.bg, gap:14, pad:40, radius:16, stroke:c.fg, name:"Message"});
    card.counterAxisAlignItems="CENTER";
    const dot = figma.createEllipse(); dot.resize(56,56); dot.fills = solid(c.fg); card.appendChild(dot);
    const ht = txt(title, {size:30, style:"Bold", color:c.fg, w:cardW-80}); ht.textAlignHorizontal="CENTER"; card.appendChild(ht);
    if (message){ const m = txt(message, {size:18, style:"Regular", color:"#374151", w:cardW-80}); m.textAlignHorizontal="CENTER"; card.appendChild(m); }
    if (cta){
      const btn = box({w:Math.round(cardW*0.5), h:52, fill:c.fg, dir:"HORIZONTAL", pad:12, radius:10, name:"CTA"});
      btn.primaryAxisAlignItems="CENTER"; btn.counterAxisAlignItems="CENTER";
      btn.appendChild(txt(cta, {size:18, style:"Semi Bold", color:"#ffffff"}));
      card.appendChild(btn);
    }
    f.appendChild(card); card.x = Math.round((w-cardW)/2); card.y = Math.round(h*0.28);
    return f;
  };
  const section = (name, x, y) => {
    const s = figma.createSection();
    s.name = name; s.x = x; s.y = y;
    return s;
  };
  // append a node to a section/parent then place it at absolute (x,y)
  const place = (parent, node, x, y) => { parent.appendChild(node); node.x = x; node.y = y; return node; };
  return {COL, hex, solid, fonts, txt, box, banner, arrow, badge, card, point, decision, pill, screen, cloneScreen, sampleScreen, section, place};
})();

// ===========================================================================
// EXAMPLE build skeleton — EDITABLE mode (clone real frames into a new page):
// ===========================================================================
//
// // run once, in the FIRST build call, to create the storyboard page:
// // const sbPage = figma.createPage(); sbPage.name = "Storyboard";
// // await figma.setCurrentPageAsync(sbPage);
//
// await SB.fonts();
// const ORX = 0, ORY = 0, PAD = 80, GAP = 400, TW = 1440; // TW = native screen width
// const sec = SB.section("Login Flow", ORX, ORY);
// const screens = [ {id:"1:2", num:"01", title:"Login (Default)", state:"neutral",
//                    arrow:"Open app", anno:["Triggered: ...","CTA: 'Sign In'..."]}, /* ... */ ];
// const contentW = 210 + (screens.length)*(TW+GAP);
// SB.place(sec, SB.banner("🗺 User Flow Storyboard — Login Flow", contentW, {kind:"title"}), ORX+PAD, ORY+PAD);
// SB.place(sec, SB.banner("HAPPY PATH ▸ Open App ➜ Enter Email ➜ Sign In ➜ Dashboard", contentW, {kind:"happy"}), ORX+PAD, ORY+PAD+76);
// const rowTop = ORY+PAD+76+44+120;
// SB.place(sec, SB.point("🌐 Entry Point","Returning user opens the app"), ORX+PAD, rowTop);
// let cx = ORX+PAD+210+GAP, maxH = 0;
// for (let i=0;i<screens.length;i++){
//   const s = screens[i];
//   const node = await SB.cloneScreen(s.id);   // <-- editable real frame
//   SB.place(sec, node, cx, rowTop);
//   const h = node.height; maxH = Math.max(maxH, h);
//   if (i>0) SB.place(sec, SB.arrow(s.arrow, GAP-48, s.state), cx-GAP+24, rowTop+Math.min(h,400)/2-19);
//   SB.place(sec, SB.badge(s.num, s.title, s.state), cx+TW/2-120, rowTop+h+60);
//   cx += TW + GAP;
// }
// SB.place(sec, SB.point("🏁 Exit Point","Valid credentials → Dashboard", true), cx, rowTop);
// // annotation band under the badges:
// let ax = ORX+PAD+210+GAP, annoY = rowTop+maxH+60+120+40;
// for (const s of screens){ SB.place(sec, SB.card("🖥 Step "+s.num+" — "+s.title, s.anno, s.state, 440), ax, annoY); ax += TW+GAP; }
// // timeline + security cards below, then size the section:
// sec.resizeWithoutConstraints(cx - ORX + PAD + 220, annoY + 460 - ORY);
//
// For IMAGE mode, swap `await SB.cloneScreen(s.id)` for
// `await SB.screen(s.url, s.w, s.h, 1000)` and set TW=1000.
// Build subsequent sections in separate use_figma calls, each with
//   ORY = previousSection.y + previousSection.height + 600.
