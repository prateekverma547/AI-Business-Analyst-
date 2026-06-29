# Skills Inventory

A catalog of every skill in [skills/](skills/), grouped by BA / Product workflow stage, followed by a per-skill summary.

---

## Grouped Summary by BA Workflow Stage

### 1. Discovery & Customer Research
Gather context, run interviews, and explore the problem space.
- [company-research](skills/company-research/SKILL.md)
- [discovery-interview-prep](skills/discovery-interview-prep/SKILL.md)
- [discovery-process](skills/discovery-process/SKILL.md) (workflow)
- [jobs-to-be-done](skills/jobs-to-be-done/SKILL.md)
- [customer-journey-map](skills/customer-journey-map/SKILL.md)
- [customer-journey-mapping-workshop](skills/customer-journey-mapping-workshop/SKILL.md)
- [proto-persona](skills/proto-persona/SKILL.md)

### 2. Problem Definition & Framing
Convert raw insight into clear problem statements and frames.
- [problem-statement](skills/problem-statement/SKILL.md)
- [problem-framing-canvas](skills/problem-framing-canvas/SKILL.md)
- [lean-ux-canvas](skills/lean-ux-canvas/SKILL.md)
- [opportunity-solution-tree](skills/opportunity-solution-tree/SKILL.md)
- [recommendation-canvas](skills/recommendation-canvas/SKILL.md)

### 3. Strategy, Market & Positioning
Articulate where you play, who you serve, and how you win.
- [positioning-statement](skills/positioning-statement/SKILL.md)
- [positioning-workshop](skills/positioning-workshop/SKILL.md)
- [pestel-analysis](skills/pestel-analysis/SKILL.md)
- [tam-sam-som-calculator](skills/tam-sam-som-calculator/SKILL.md)
- [product-strategy-session](skills/product-strategy-session/SKILL.md) (workflow)

### 4. Validation & Experimentation
Test risky assumptions before committing engineering effort.
- [epic-hypothesis](skills/epic-hypothesis/SKILL.md)
- [pol-probe](skills/pol-probe/SKILL.md)
- [pol-probe-advisor](skills/pol-probe-advisor/SKILL.md)

### 5. Prioritization & Investment Decisions
Decide what to build, scale, or kill — backed by evidence and economics.
- [prioritization-advisor](skills/prioritization-advisor/SKILL.md)
- [feature-investment-advisor](skills/feature-investment-advisor/SKILL.md)
- [acquisition-channel-advisor](skills/acquisition-channel-advisor/SKILL.md)
- [finance-based-pricing-advisor](skills/finance-based-pricing-advisor/SKILL.md)

### 6. Delivery Artifacts (Backlog → Release)
Translate decisions into engineering-ready work.
- [prd-development](skills/prd-development/SKILL.md) (workflow)
- [user-story](skills/user-story/SKILL.md)
- [user-story-splitting](skills/user-story-splitting/SKILL.md)
- [user-story-mapping](skills/user-story-mapping/SKILL.md)
- [user-story-mapping-workshop](skills/user-story-mapping-workshop/SKILL.md)
- [epic-breakdown-advisor](skills/epic-breakdown-advisor/SKILL.md)
- [nfr-document](skills/nfr-document/SKILL.md)
- [figjam-storyboard](skills/figjam-storyboard/SKILL.md)
- [roadmap-planning](skills/roadmap-planning/SKILL.md) (workflow)

### 7. Communication & Storytelling
Make the work legible to stakeholders, customers, and the market.
- [press-release](skills/press-release/SKILL.md)
- [storyboard](skills/storyboard/SKILL.md)
- [eol-message](skills/eol-message/SKILL.md)

### 8. Finance & SaaS Metrics
Measure business health and ground decisions in numbers.
- [saas-revenue-growth-metrics](skills/saas-revenue-growth-metrics/SKILL.md)
- [saas-economics-efficiency-metrics](skills/saas-economics-efficiency-metrics/SKILL.md)
- [finance-metrics-quickref](skills/finance-metrics-quickref/SKILL.md)
- [business-health-diagnostic](skills/business-health-diagnostic/SKILL.md)

### 9. AI Maturity & Context Engineering
Help teams operate as "AI-shaped," not just "AI-first."
- [ai-shaped-readiness-advisor](skills/ai-shaped-readiness-advisor/SKILL.md)
- [context-engineering-advisor](skills/context-engineering-advisor/SKILL.md)

### 10. Career & Leadership Transitions
Coach the PM → Director → VP → CPO progression.
- [altitude-horizon-framework](skills/altitude-horizon-framework/SKILL.md)
- [director-readiness-advisor](skills/director-readiness-advisor/SKILL.md)
- [vp-cpo-readiness-advisor](skills/vp-cpo-readiness-advisor/SKILL.md)
- [executive-onboarding-playbook](skills/executive-onboarding-playbook/SKILL.md) (workflow)
- [product-sense-interview-answer](skills/product-sense-interview-answer/SKILL.md)

### 11. Facilitation & Skill Authoring (Meta)
Skills about how to run sessions and how to add skills to the repo.
- [workshop-facilitation](skills/workshop-facilitation/SKILL.md)
- [skill-authoring-workflow](skills/skill-authoring-workflow/SKILL.md) (workflow)

---

## Skill Details

## acquisition-channel-advisor
**Purpose:** Evaluate whether to scale, test, or kill a customer-acquisition channel using unit economics, customer quality, and scalability.
**Input it needs:** Channel name, monthly spend, customers acquired/month, channel CAC, blended CAC/LTV, current MRR/ARR, target growth rate, retention/NRR by channel.
**Output it produces:** Channel verdict (Scale aggressively / Test & optimize / Kill or pause / Strategic-cap) with LTV:CAC, payback, Magic Number math and a budget-reallocation recommendation.
**Key instructions summary:**
- Walk through 4 lenses sequentially: unit economics, customer quality, scalability, strategic fit.
- Apply the decision matrix (>3:1 LTV:CAC and <12mo payback = scale; <2:1 or >18mo = kill).
- Flag anti-patterns: scaling broken channels, vanity metrics, ignoring payback, blended-only thinking.
- Use [workshop-facilitation](skills/workshop-facilitation/SKILL.md) protocol; ask up to 4 adaptive questions and offer 3-5 numbered recommendations at decision points.

---

## ai-shaped-readiness-advisor
**Purpose:** Diagnose whether a product team is "AI-first" (faster automation) or genuinely "AI-shaped" (redesigned around AI as co-intelligence) and recommend the next capability to build.
**Input it needs:** Current AI tools and usage patterns, team composition/stage, primary bottleneck, competitive intent.
**Output it produces:** Maturity scorecard across 5 competencies (Context Design, Agent Orchestration, Outcome Acceleration, Team-AI Facilitation, Strategic Differentiation) with a prioritized 4-week action plan.
**Key instructions summary:**
- Score each of the 5 competencies from Level 1 (AI-first) to Level 4 (AI-shaped).
- Apply dependency logic: Context Design is foundational; Strategic Differentiation requires the others at L3+.
- Recommend ONE priority + tailored phase plan (Weeks 1-4).
- Hand off to [context-engineering-advisor](skills/context-engineering-advisor/SKILL.md) when context-stuffing is the root cause.

---

## altitude-horizon-framework
**Purpose:** Two-axis mental model (Altitude = scope, Horizon = time) that distinguishes Director-level thinking from PM-level thinking.
**Input it needs:** Current role and a transition friction point (or a vague company priority needing translation).
**Output it produces:** A diagnosis of which transition zone is creating friction and (when applicable) a Cascading Context Map that translates company priority → BU → portfolio → team accountability.
**Key instructions summary:**
- Frame the role shift as Waiter (PM) → Restaurant Operator (Director).
- Diagnose against 4 transition zones: Thinking Altitude, Persona Shift, Hero Syndrome Recovery, Direction Creation.
- Name failure modes (Hero Syndrome, Allergic to Process, People-Pleaser, Instant Gratification, Black-and-White).
- Apply the 6-step Cascading Context Map when direction from above is vague.
- Component skill — used as the underlying model by [director-readiness-advisor](skills/director-readiness-advisor/SKILL.md).

---

## business-health-diagnostic
**Purpose:** Diagnose overall SaaS health across growth, retention, unit economics, and capital efficiency, then prioritize urgent fixes.
**Input it needs:** Stage (Pre-$10M / $10-50M / $50M+ ARR), business model, MRR/ARR, growth rate, churn, NRR, CAC, LTV, payback, gross margin, runway, Rule of 40, Magic Number.
**Output it produces:** Health scorecard (Healthy / Moderate / Concerning / Critical), red-flag list by priority, and a stage-appropriate 30/60/90 action plan with target metrics.
**Key instructions summary:**
- Evaluate 4 dimensions together — never single-metric.
- Apply stage-specific benchmarks (early-stage tolerates burn; scale-stage demands efficiency).
- Categorize red flags: Critical (fix now) / High (fix this quarter) / Medium (next 6 months).
- Sequence fixes — don't try to fix everything at once; retention before acquisition.
- Match output pattern to severity (Healthy / Moderate / Concerning / Critical).

---

## company-research
**Purpose:** Build a strategic intelligence brief on a company — executive vision, product strategy, transformation initiatives, and PM organizational impact — from public sources.
**Input it needs:** Company name, research purpose (competitive analysis, partnership eval, interview prep), key questions to answer.
**Output it produces:** Structured company profile with executive quotes, product insights, transformation strategies, organizational impact, future roadmap signals, and PLG insights, all source-cited.
**Key instructions summary:**
- Synthesize across 7 lenses: overview, exec quotes, product insights, transformation, org impact of PM, future roadmap, PLG.
- Always cite source and date — prioritize quotes <24 months old.
- Document `what they do`, not whether it's good — analysis lives in "Key Takeaways."
- Avoid surface scraping — pull from earnings calls, podcasts, eng/product blogs, Glassdoor.

---

## context-engineering-advisor
**Purpose:** Diagnose context stuffing vs. real context engineering and prescribe memory architecture and Research → Plan → Reset → Implement workflows.
**Input it needs:** Current AI tools and prompt patterns, symptoms (vague outputs, retries, runaway tokens), agent-chain architecture if applicable.
**Output it produces:** Diagnosis (healthy / early stuffing / Context Hoarding Disorder), Context Manifest scaffold, two-layer memory recommendations, and an action plan with success metrics (token reduction, output consistency).
**Key instructions summary:**
- Apply the 5 diagnostic questions: decision purpose, retrieval vs. persistence, ownership, falsification ("what fails if we exclude this?"), structural masking.
- Persist only what is referenced 80%+ of the time; retrieve the rest.
- Implement two-layer memory (short-term conversational + long-term persistent/vector) and the Reset phase to prevent context rot.
- Optimize Efficiency = (Accuracy × Coherence) / (Tokens × Latency); RAG with 25% of tokens preserves 95% accuracy.

---

## customer-journey-map
**Purpose:** Build a comprehensive journey map across stages (Awareness → Consideration → Decision → Service → Loyalty) capturing actions, touchpoints, emotions, KPIs, business goals, and teams.
**Input it needs:** Cross-functional stakeholders, validated personas, defined stages, full touchpoint inventory.
**Output it produces:** Stage-by-stage table or diagram with KPIs, business goals, and team ownership; prioritized list of pain points and opportunities.
**Key instructions summary:**
- One persona per map — don't blend.
- Use real customer quotes for emotions; avoid generic "happy/sad."
- Include digital AND offline touchpoints.
- Tie every stage to KPIs + business goals — not just empathy.
- Refresh quarterly; validate with analytics, surveys, and tickets.

---

## customer-journey-mapping-workshop
**Purpose:** Facilitate a journey-mapping workshop using NNGroup's 5-component framework (Actor, Scenario, Phases, Actions/Mindsets/Emotions, Opportunities).
**Input it needs:** Persona, scenario/goal, prior research (interviews, support tickets, analytics), and willingness to do a multi-turn workshop.
**Output it produces:** Full journey map with phase-by-phase actions/thoughts/emotions/pain points + a ranked opportunity list (HIGH/MEDIUM/LOW impact) with proposed solutions.
**Key instructions summary:**
- Ask up to 5 adaptive questions; offer 3-4 numbered options at each step.
- Map from customer POV, not internal sales process.
- Always include thoughts AND emotions, not just actions.
- Rank opportunities by evidence + emotional intensity.
- Hand off to [discovery-interview-prep](skills/discovery-interview-prep/SKILL.md), [problem-statement](skills/problem-statement/SKILL.md), and [opportunity-solution-tree](skills/opportunity-solution-tree/SKILL.md) for next steps.

---

## director-readiness-advisor
**Purpose:** Coach the PM → Director transition with situation-specific guidance (preparing, interviewing, newly landed, recalibrating).
**Input it needs:** Current situation (1 of 4), specific friction (gap, hero syndrome, unclear direction, etc.), runway/tenure context.
**Output it produces:** 3-5 enumerated, branch-specific recommendations grounded in war stories — not a generic checklist.
**Key instructions summary:**
- Diagnose the transition situation FIRST — applying "newly landed" advice to a 2-year Director is the #1 failure mode.
- Use [altitude-horizon-framework](skills/altitude-horizon-framework/SKILL.md) as the underlying mental model.
- Branch logic — distinct recommendations for each of the 4 situations.
- Name failure modes precisely (Hero Syndrome, Allergic to Process, People-Pleaser, Instant Gratification, Black-and-White).
- Don't issue ready/not-ready verdicts — there's no readiness test, only behavior changes.

---

## discovery-interview-prep
**Purpose:** Design a customer discovery interview plan tailored to research goal, segment, constraints, and methodology.
**Input it needs:** Research goal, target segment, access constraints, prior research/hypotheses, product context.
**Output it produces:** Interview plan with methodology (Mom Test / JTBD / Switch / Timeline), 5-7 questions with rationale + biases-to-avoid, recruitment plan, and success criteria.
**Key instructions summary:**
- Ask up to 4 adaptive questions, offering 3-4 enumerated options.
- Pick methodology based on goal: problem validation → Mom Test, switching → Switch interviews, etc.
- Focus on past behavior, never hypotheticals or "would you use…"
- Aim for saturation (5-10 interviews); record + synthesize immediately.
- Reject leading/yes-no questions and pitching disguised as research.

---

## discovery-process
**Purpose:** Workflow that orchestrates the full 6-phase discovery cycle — Frame → Research-Plan → Conduct → Synthesize → Generate/Validate → Decide & Document.
**Input it needs:** Initial problem hypothesis, customer research access, 2-4 weeks of capacity.
**Output it produces:** Validated problem statement, prioritized pain points, opportunity solution tree, experiment results, and a GO/PIVOT/KILL decision with epic hypotheses + PRD if GO.
**Key instructions summary:**
- Run 6 phases over 2-4 weeks; orchestrates 10+ component/interactive skills.
- Insert decision points after each phase — saturate research, validate solutions, etc.
- Continuous discovery (1 interview/week), not waterfall.
- Time-box to 3-4 weeks to prevent analysis paralysis.
- Calls into problem-framing-canvas, problem-statement, proto-persona, JTBD, discovery-interview-prep, customer-journey-mapping-workshop, opportunity-solution-tree, lean-ux-canvas, epic-hypothesis, prd-development.

---

## eol-message
**Purpose:** Draft a customer-empathetic End-of-Life announcement for a product, feature, or plan.
**Input it needs:** What's being discontinued, replacement solution, timeline (announce → freeze → shutdown → export deadline), customer-impact analysis, support plan, rationale.
**Output it produces:** Structured EOL message with company context, announcement, customer-benefit rationale, current product context, customer-impact acknowledgment, transition solution, support measures, timeline, and CTA.
**Key instructions summary:**
- Frame rationale around customer benefit, not cost-cutting.
- Always provide specific dates, never "soon."
- Acknowledge disruption explicitly before pitching the replacement.
- Don't send until a complete transition plan exists; offer migration help, training, discounts.
- Reuses [positioning-statement](skills/positioning-statement/SKILL.md) format for the transition solution.

---

## epic-breakdown-advisor
**Purpose:** Apply Richard Lawrence's complete Humanizing Work flowchart for splitting epics into thin vertical user stories.
**Input it needs:** Epic title/description/AC, target persona, rough estimate.
**Output it produces:** Split breakdown with stories applying the chosen pattern, INVEST validation per story, and split-quality evaluation (low-value work revealed? equal sizing?).
**Key instructions summary:**
- Pre-validate INVEST first — STOP if "Valuable" fails (not a user story).
- Walk through 9 patterns in order: Workflow Steps → CRUD → Business Rules → Data Variations → Data Entry → Major Effort → Simple/Complex → Defer Performance → Spike.
- Slice vertically (full workflow, simpler version) NOT horizontally (front-end / back-end).
- Apply meta-pattern: identify core complexity, list variations, reduce to one slice, separate the rest.
- Restart at Pattern 1 for any story still >5 days.

---

## epic-hypothesis
**Purpose:** Frame an epic as a testable If/Then hypothesis with target persona, expected outcome, and validation method.
**Input it needs:** Validated problem, target persona, JTBD insight, current alternatives.
**Output it produces:** Hypothesis statement (If we [action] for [persona] Then we will [outcome]) + Tiny Acts of Discovery experiments + measurable validation criteria with timeframe.
**Key instructions summary:**
- Frame outcome, not output — "respond 50% faster," not "have notifications."
- Define lightweight experiments (prototype, concierge, landing page, Wizard of Oz, A/B) that take days/weeks, not months.
- Make validation measures specific, falsifiable, and time-boxed (2-4 weeks).
- Treat epics as bets — if invalidated, kill or pivot, not "build anyway."

---

## executive-onboarding-playbook
**Purpose:** Structure the first 90 days of a new VP/CPO role as a 3-phase diagnostic protocol (Diagnose → Validate → Act with Evidence) — not an execution sprint.
**Input it needs:** Whether you're pre-acceptance, newly landed, or 2 months in; org context.
**Output it produces:** A month-by-month plan: detailed evidence notebook (Month 1) → interpreted org assessment + people map (Month 2) → 3-5 high-leverage changes underway (Month 3).
**Key instructions summary:**
- Adopt the consultant mindset — "don't throw the big red switch."
- Surface unwritten strategy through indirect questions and triangulation with the boss.
- Build a body of evidence — only act on patterns from 3+ independent sources.
- Distinguish "diamonds in the rough" from "strong people in wrong roles."
- Use the 5 pre-acceptance CEO questions to filter bad offers before saying yes.

---

## feature-investment-advisor
**Purpose:** Evaluate whether a specific feature deserves investment using revenue impact, cost structure, ROI, and strategic value.
**Input it needs:** Feature description, target segment, current MRR/ARPU/churn/margin, dev cost estimate, COGS/OpEx implications.
**Output it produces:** Recommendation pattern (Build now / Build for strategic / Don't build / Build later & validate) with explicit ROI, payback, contribution-margin math.
**Key instructions summary:**
- Identify revenue connection: direct, retention, conversion, expansion, or none.
- Always factor margin — $1M revenue at 20% margin ≠ $1M.
- Check payback period vs. customer lifetime — slow payback kills good LTV:CAC.
- Use conservative adoption (10-20% for add-ons); validate with WTP research.
- Compare opportunity cost across the backlog before committing.

---

## figjam-storyboard
**Purpose:** Turn UI screens into an annotated user-flow storyboard in the house "Internal File" format — sections per flow, screens connected by labelled arrows, numbered badges, colour-coded annotation cards, decision pills, a user-journey timeline, and security/design-decision notes.
**Input it needs:** Either (A) a Figma design URL / file key, or (B) a PDF of screens or screenshot images.
**Output it produces:** Path A → an editable FigJam/Figma board (clones the real screens). Path B → the same storyboard rendered to a PDF + JPEG via a local Pillow renderer.
**Key instructions summary:**
- Group screens into flows (by row / name prefix), then confirm the grouping with the user before building — the highest-leverage checkpoint.
- Audit each flow against the edge-case checklist and generate sample screens only for missing states (loading, empty, error, timeout, expired link, locked).
- Annotations must be specific to each screen's real content — capture per-field validation rules for form screens.
- Colour-code consistently by state (neutral / error / warning / success / secure / entry).
- Ships with `references/` (format spec, edge cases, validation rules, Figma helpers) and `scripts/render_storyboard.py` for offline rendering.

---

## finance-based-pricing-advisor
**Purpose:** Evaluate the financial impact of a specific pricing change (price increase, new tier, add-on, usage-based, discount, packaging).
**Input it needs:** Current ARPU/ARPA/churn/conversion, proposed change, affected segment, total customers/MRR, CAC, NRR.
**Output it produces:** Net revenue impact, conversion + churn risk, NRR effects, CAC payback impact, and a go/no-go recommendation with risk assessment.
**Key instructions summary:**
- This is impact evaluation, NOT pricing strategy design.
- Adapt questions by change type (6 branches: increase / new tier / add-on / usage / discount / packaging).
- Factor conversion AND churn together — net revenue, not gross.
- Recommend grandfathering and gradual rollout when churn risk is high.
- Test with a segment before broad rollout when possible.

---

## finance-metrics-quickref
**Purpose:** One-page cheat-sheet for SaaS finance metrics — formulas, benchmarks, and red flags. Optimized for speed, not teaching.
**Input it needs:** A specific metric or decision (e.g., "What's a good NRR?" "Should we scale this channel?").
**Output it produces:** Lookup table for 30+ metrics with formula, definition, benchmark, and red-flag, plus 4 quick decision frameworks (build feature, scale channel, change pricing, business healthy).
**Key instructions summary:**
- Cheat-sheet — don't teach, just look up.
- Metrics organized into 4 families: Revenue & Growth, Unit Economics, Capital Efficiency, Efficiency Ratios.
- For deep dives, point users to [saas-revenue-growth-metrics](skills/saas-revenue-growth-metrics/SKILL.md) or [saas-economics-efficiency-metrics](skills/saas-economics-efficiency-metrics/SKILL.md).
- Red-flag tables grouped by category with required action.

---

## jobs-to-be-done
**Purpose:** Structured framework for uncovering customer functional, social, and emotional jobs, plus pains and gains.
**Input it needs:** Target segment, situation context, current solutions/alternatives.
**Output it produces:** Documented JTBD with functional/social/emotional jobs, pains (challenges, costliness, mistakes, unresolved), and gains.
**Key instructions summary:**
- Use verbs and stay solution-agnostic — "communicate with team," not "use email."
- Capture all three job types — social/emotional often drive adoption more than functional.
- Surface non-obvious competition (pen and paper, spreadsheets, "doing nothing").
- Ground in research — quotes from interviews, not fabrication.

---

## lean-ux-canvas
**Purpose:** Facilitate Jeff Gothelf's Lean UX Canvas v2 — an 8-box, problem-first, hypothesis-driven framing tool.
**Input it needs:** Stakeholder request or initiative, business metrics/OKRs, customer research, competitor intel.
**Output it produces:** Filled 8-box canvas (Business Problem, Business Outcomes, Users, User Outcomes, Solutions, Hypotheses, Learn First, Least Work) with hypotheses in If/Then format.
**Key instructions summary:**
- Walk 8 questions in order — start with Business Problem ("what changed in the world?"), not solutions.
- Distinguish Box 2 (measurable behavior change) from Box 4 (human emotions/benefits).
- Solutions are hypotheses to test, not commitments to build.
- Surface the single riskiest assumption (Box 7) and design the smallest experiment (Box 8).
- Use [workshop-facilitation](skills/workshop-facilitation/SKILL.md) protocol.

---

## nfr-document
**Purpose:** Generate a comprehensive, client-ready Non-Functional Requirements (NFR) document covering quality attributes, constraints, and operational standards the system must meet — independent of functional features.
**Input it needs:** Any BA artefact — SOW (richest signal), BRD/FRD/SRS, sales deck, user flows, feature listing, minutes of meeting, or risk register. Falls back to user-provided project context (assumptions flagged) when no file is given.
**Output it produces:** Structured NFR document (.md + .html twin) across up to 10+ categories (Performance, Scalability, Availability, Security, Usability, Compatibility, Data Integrity, Privacy, Maintainability, Third-Party Integration), each NFR with ID, measurable statement, metric, MoSCoW priority, and notes; plus a summary table and open-questions log.
**Key instructions summary:**
- Every NFR must be measurable — a concrete number, threshold, or standard reference (WCAG 2.1 AA, TLS 1.2+, OWASP Top 10); no vague adjectives.
- Derive every entry from the source — reference real platform, integration, and data names; never copy boilerplate.
- Quantity scales with project type (20-30 simple web → 50-70 complex multi-role / multi-region platform).
- Apply NFR intelligence rules (admin panel → MFA + audit trail; EU/UK → GDPR + soft-delete; mobile apps → launch time + cert pinning; payments → PCI-DSS scope).

---

## opportunity-solution-tree
**Purpose:** Build Teresa Torres-style OST connecting Outcome → Opportunities → Solutions → Experiments and select the best PoC.
**Input it needs:** Stakeholder request/initiative, OKRs, customer complaints, research findings.
**Output it produces:** OST with 1 outcome, 3 opportunities, 3 solutions per opportunity, plus a Feasibility/Impact/Market-Fit scored PoC recommendation.
**Key instructions summary:**
- Phase 1: extract outcome → identify opportunities (problems, NOT features) → generate solutions.
- Phase 2: score solutions on Feasibility, Impact, Market Fit (1-5 each) and pick a PoC.
- Diverge before converging — explore multiple opportunities before solutions.
- Solutions must map to experiments, not just "build it."
- OSTs evolve — re-run as you learn.

---

## pestel-analysis
**Purpose:** Macro-environmental scan across Political, Economic, Social, Technological, Environmental, Legal forces.
**Input it needs:** Project/product name, analysis purpose, geographic scope, time horizon (12-24 months typical).
**Output it produces:** Six-section analysis with product-specific implications and actionable insights for strategic planning, market entry, or risk assessment.
**Key instructions summary:**
- Scope analysis — geography + time horizon — before starting.
- Make every factor product-specific — generic regulation lists are useless.
- Use real economic indicators and trend data, not assumptions.
- Reassess regularly; macro environment shifts.
- Best paired with strategic planning, market entry, or annual roadmapping.

---

## pol-probe
**Purpose:** Define and document a "Proof of Life" probe — a lightweight, disposable validation artifact designed to surface harsh truth before expensive build.
**Input it needs:** Hypothesis, the specific risk being eliminated, target users, available tools, timeline.
**Output it produces:** Filled PoL probe template with hypothesis, probe type (1 of 5), success criteria (pass/fail/learn), tools, timeline, disposal plan, and owner.
**Key instructions summary:**
- Use the cheapest prototype that tells the harshest truth.
- Probe must satisfy 5 criteria: Lightweight, Disposable, Narrow Scope, Brutally Honest, Tiny.
- Distinguish PoL probe from MVP — probes are pre-MVP reconnaissance, deleted after learning.
- Define falsifiable success criteria BEFORE testing — what would prove you wrong?
- Match probe type to learning goal (5 flavors), not tooling comfort.

---

## pol-probe-advisor
**Purpose:** Interactive selector that recommends which of the 5 PoL probe types fits a hypothesis, risk, and resources.
**Input it needs:** Hypothesis, specific risk, timeline, available resources (engineers, design tools, AI/no-code tools, user access, budget).
**Output it produces:** Recommended probe type (Feasibility / Task-Focused / Narrative / Synthetic Data / Vibe-Coded) with methods, tools, success-criteria template, and offer to generate the [pol-probe](skills/pol-probe/SKILL.md) artifact.
**Key instructions summary:**
- Identify the core question (1 of 5) — that selects the probe type.
- Push back on tooling-comfort choices — match method to hypothesis, not skillset.
- Veto if hypothesis isn't clear yet — route to [problem-statement](skills/problem-statement/SKILL.md) or [problem-framing-canvas](skills/problem-framing-canvas/SKILL.md) first.
- Code is a last resort, not a first move.

---

## positioning-statement
**Purpose:** Create a Geoffrey Moore-style positioning statement (Value Proposition + Differentiation).
**Input it needs:** Specific target persona, underserved need (pains/gains/JTBD), product category, competitive alternatives.
**Output it produces:** Two-part statement: For [target] that need [need], [product] is a [category] that [benefit]. Unlike [competitor], [product] provides [differentiation].
**Key instructions summary:**
- Force specificity — "for everyone" or "unlike all competitors" is positioning theater.
- State outcome benefits, not features.
- Include substitute behaviors as competitors (Excel, doing nothing).
- Use after problem validation — never before.
- Reused as the foundation for [eol-message](skills/eol-message/SKILL.md) transition section, [press-release](skills/press-release/SKILL.md), [recommendation-canvas](skills/recommendation-canvas/SKILL.md).

---

## positioning-workshop
**Purpose:** Multi-turn workshop that derives a positioning statement through adaptive questions about target customer, need, category, benefits, and differentiation.
**Input it needs:** Current website copy/messaging, customer testimonials, sales objections, competitor materials.
**Output it produces:** Geoffrey Moore positioning statement, backed by evidence and explicit strategic choices, ready for stakeholder review.
**Key instructions summary:**
- Ask up to 5 adaptive questions, offering 3-4 enumerated context-aware options.
- Adapts for B2B vs. B2C, new product vs. repositioning.
- Produces the same artifact as [positioning-statement](skills/positioning-statement/SKILL.md) — but interactively.
- Use [workshop-facilitation](skills/workshop-facilitation/SKILL.md) as the protocol layer.

---

## prd-development
**Purpose:** Workflow for building a structured 10-section PRD that connects problem, users, solution, and success criteria.
**Input it needs:** Discovery findings, persona, problem statement, strategic goals, solution direction, success metrics.
**Output it produces:** Standard 10-section PRD: Exec Summary, Problem, Personas, Strategic Context, Solution Overview, Success Metrics, User Stories, Out of Scope, Dependencies/Risks, Open Questions.
**Key instructions summary:**
- Treat PRD as a living document, not a frozen spec.
- Always include "What we're NOT building" and "Open Questions" sections.
- Tie features to outcomes via the success-metrics section.
- Synthesizes outputs from problem-statement, proto-persona, JTBD, positioning-statement, epic-hypothesis, user-story.
- 60-120 minutes of effort.

---

## press-release
**Purpose:** Write an Amazon-style "Working Backwards" press release before building, to forcing-function the customer value story.
**Input it needs:** Product/feature description, target persona, problem statement, key benefits, competitive context, company mission.
**Output it produces:** Full press release: headline, dateline, intro, problem, solution, exec quote, supporting details, boilerplate, CTA, media contact.
**Key instructions summary:**
- Customer-first — write from their perspective, not yours.
- Outcomes, not features — "cut report time from 8 hrs to 10 min," not "added analytics."
- Be specific and honest — no marketing spin, no internal jargon.
- Treat as a planning tool, not launch copy. If you can't write it compellingly, your idea may be weak.

---

## prioritization-advisor
**Purpose:** Help PMs choose the right prioritization framework (RICE / ICE / Value-vs-Effort / Kano / MoSCoW / Cost of Delay / Story Mapping / Impact Mapping etc.) for their stage and context.
**Input it needs:** Product stage, team/stakeholder context, decision-making style, data availability.
**Output it produces:** Recommended framework with implementation steps tailored to context.
**Key instructions summary:**
- Ask up to 4 adaptive questions across product stage, team context, decision needs, stakeholder dynamics.
- No single "best" framework — match to context.
- Avoid framework whiplash — recommend reassessment cadence.
- Don't substitute framework for strategic vision.

---

## problem-framing-canvas
**Purpose:** Run MITRE Innovation Toolkit's 3-phase Problem Framing Canvas (Look Inward → Look Outward → Reframe) to produce a bias-resistant problem statement and "How Might We" question.
**Input it needs:** Initial problem area, willingness to challenge assumptions, ideally diverse perspectives.
**Output it produces:** Problem statement + HMW question, surfacing biases, overlooked stakeholders, and equity considerations.
**Key instructions summary:**
- Look Inward — interrogate own assumptions and biases first.
- Look Outward — explicitly ask "who's been left out?" and "who benefits when problem persists?"
- Reframe — synthesize insights into actionable HMW.
- Don't solution — this frames the problem only.
- Designed for cross-functional groups, not solo work.

---

## problem-statement
**Purpose:** Articulate a user-centered problem narrative using empathy structure: I am / Trying to / But / Because / Which makes me feel.
**Input it needs:** User research, JTBD insights, persona, constraints data.
**Output it produces:** Persona-voiced problem narrative + context/constraints + concise final problem statement.
**Key instructions summary:**
- Persona-centric — write from user's POV.
- "Trying to" = outcomes, not tasks.
- "Because" = root cause, not symptom.
- "Which makes me feel" — humanize the problem.
- Avoid solutions disguised as problems ("the problem is we lack AI analytics").

---

## product-sense-interview-answer
**Purpose:** Coach PM candidates through product-sense interview questions ("How would you improve X?", "Design a product for Y", "What would you build next?") using a 6-part spoken answer spine.
**Input it needs:** A product-sense prompt, time-box, optional company context.
**Output it produces:** Six-part spoken answer: Clarify → Rationale → Product Goal → Segmentation → Pain Points → Solution with MVP tradeoffs.
**Key instructions summary:**
- State your structure early so the interviewer can follow.
- Limit clarifying questions to 1-2 — more feels like stalling.
- MECE everywhere — segments distinct, pain points non-overlapping, solutions truly different.
- Pick ONE pain point worth solving first; commit to ONE MVP with explicit exclusions.
- Skip TAM theater and memorized scripts.

---

## product-strategy-session
**Purpose:** Workflow that orchestrates an end-to-end strategy session — Positioning, Problem Framing, Customer Discovery, Solution Exploration, Roadmap — over 2-4 weeks.
**Input it needs:** Strategic ambiguity to resolve, exec sponsorship, cross-functional participants.
**Output it produces:** Complete strategy package — positioning statement, validated problem statements, opportunity solution tree, prioritized roadmap, executable initiatives.
**Key instructions summary:**
- 6 phases over 2-4 weeks, with decision points after each.
- Calls into positioning-workshop, proto-persona, JTBD, problem-framing-canvas, discovery-interview-prep, opportunity-solution-tree, prioritization-advisor, roadmap-planning.
- Prevent solution-jumping; require validated problems before solutions.
- Cross-functional participation is mandatory; PM-only sessions don't stick.

---

## proto-persona
**Purpose:** Create a hypothesis-driven persona profile from existing research, market data, and stakeholder knowledge — to align teams before deep validation.
**Input it needs:** Available user research, analytics, market data, sales/support insights, product context.
**Output it produces:** Proto-persona with name, demographics, behaviors, goals, pains, motivations, and explicit "assumptions to validate" notes.
**Key instructions summary:**
- Treat as hypothesis, not fact — flag what needs validation.
- Use alliterative, memorable names.
- Identify gaps explicitly — don't fabricate to fill them.
- Evolve into a validated persona as research lands.
- Avoid demographic-only personas — capture behaviors and motivations.

---

## recommendation-canvas
**Purpose:** Build a 10-section strategic recommendation for an AI product/feature spanning outcomes, hypotheses, risks, positioning, and value justification.
**Input it needs:** Discovery findings, persona, market context, business constraints.
**Output it produces:** Recommendation Canvas: Business Outcome, Product Outcome, Problem Statement, Solution Hypothesis, Positioning, Assumptions, PESTEL Risks, Value Justification, SMART Metrics, What's Next.
**Key instructions summary:**
- Outcome-driven — articulate both business AND customer value.
- Hypothesis-centric — solution is a bet, not a commitment.
- Surface PESTEL risks explicitly for AI features (where uncertainty is high).
- Use after discovery — don't fabricate context.
- Best-suited for AI product proposals to execs.

---

## roadmap-planning
**Purpose:** Workflow for translating strategy into a sequenced, communicated roadmap (Now/Next/Later, Theme-Based, or Timeline).
**Input it needs:** Customer problems, business goals, technical constraints, defined epics, validated initiatives.
**Output it produces:** Strategic roadmap with theme/quarter sequencing, dependencies mapped, stakeholder narrative, and execution plan.
**Key instructions summary:**
- Outcome-driven, not feature-driven — frame problems, not just deliverables.
- Pick the right roadmap type for the audience (Now/Next/Later for agile teams; Theme-Based for execs).
- Treat roadmap as a strategic plan, not a contract; reset quarterly.
- Reject feature-only roadmaps as anti-pattern.
- Calls into prioritization-advisor, epic-hypothesis, and stakeholder-alignment activities.

---

## saas-economics-efficiency-metrics
**Purpose:** Master SaaS unit economics and capital efficiency — gross margin, CAC, LTV, payback, contribution margin, burn, runway, Rule of 40, Magic Number — to evaluate viability and scale-vs-optimize tradeoffs.
**Input it needs:** Revenue, S&M spend, customer counts, churn, ARPU, COGS, OpEx breakdown, cash balance.
**Output it produces:** Calculated metrics with interpretation, benchmarks, and recommended actions for fundraising, board reporting, or investment decisions.
**Key instructions summary:**
- Evaluate unit economics and capital efficiency together — not one or the other.
- LTV:CAC alone misleads; pair with payback period.
- Use gross-margin payback, not simple revenue payback, for true cash recovery.
- CAC by channel reveals where to allocate when cash-constrained.
- Pair with [saas-revenue-growth-metrics](skills/saas-revenue-growth-metrics/SKILL.md) for top-line context.

---

## saas-revenue-growth-metrics
**Purpose:** Calculate and interpret SaaS revenue and retention metrics — Revenue, ARPU, ARPA, ACV, MRR/ARR, churn, NRR, expansion — to diagnose momentum and PMF signals.
**Input it needs:** Subscription revenue, customer/user counts, contract data, retention/expansion/contraction movements.
**Output it produces:** Calculated metrics with stage-appropriate benchmarks, trend interpretation, and quality flags (logo vs. revenue churn, expansion under/overweight).
**Key instructions summary:**
- Track MRR components separately: new, expansion, churned, contracted.
- NRR > 100% is the holy-grail signal — investors love it.
- Logo churn ≠ revenue churn — track both.
- Compounding effect: 5% monthly churn = 46% annual.
- Pair with [saas-economics-efficiency-metrics](skills/saas-economics-efficiency-metrics/SKILL.md) for the full picture.

---

## skill-authoring-workflow
**Purpose:** Workflow for creating or updating a repo-compliant skill (`skills/<skill-name>/SKILL.md`) without breaking standards.
**Input it needs:** Source content (notes, prompts, workshop materials), skill type (component / interactive / workflow), repo scripts.
**Output it produces:** Validated skill folder with SKILL.md, examples/, template.md as appropriate, plus updates to README catalog.
**Key instructions summary:**
- Dogfood repo scripts: find-a-skill.sh, add-a-skill.sh, build-a-skill.sh, test-a-skill.sh, check-skill-metadata.py.
- Pick creation path: guided wizard (idea), content-first generator (have content), manual edit (refine existing).
- Definition of Done is non-negotiable: valid frontmatter, section order, metadata limits (name ≤64, description ≤200), trigger-oriented description, resolvable cross-refs, README updated.
- Run preflight to avoid duplicate skills.

---

## storyboard
**Purpose:** Create a 6-frame visual narrative arc — main character → problem → "oh crap" moment → solution → "aha" moment → improved life — for empathy-driven communication.
**Input it needs:** Validated persona, defined problem, solution concept, desired outcome.
**Output it produces:** 6-frame storyboard (with optional sketches in fat-marker / monochrome style by default).
**Key instructions summary:**
- Answer the 7 storyboard questions — character, problem, "oh crap," solution, "aha," after, style.
- Focus on user outcomes, not product features.
- Low-fidelity is fine — sketches over polished design.
- Use for stakeholder pitches, all-hands, validating emotional resonance — not implementation specs.

---

## tam-sam-som-calculator
**Purpose:** Calculate citation-backed Total / Serviceable / Obtainable Market estimates with adaptive questioning.
**Input it needs:** Product idea, target geography, customer segment (B2B/B2C/firmographics), pricing assumptions, competitive landscape.
**Output it produces:** TAM / SAM / SOM with explicit assumptions, methods (top-down vs. bottom-up), and citations from Census, Statista, World Bank, or industry reports.
**Key instructions summary:**
- Up to 4 adaptive questions, enumerated context-aware options.
- Make assumptions and methods explicit — investors will probe.
- Top-down validation — TAM → SAM → SOM is a funnel, not 3 separate guesses.
- Cite real data sources. Avoid the "$10B market" hand-wave.
- Optional helper: scripts/market-sizing.py.

---

## user-story
**Purpose:** Create a user story combining Mike Cohn use-case format with Gherkin acceptance criteria.
**Input it needs:** Target persona, problem context, desired outcome, technical/scope constraints.
**Output it produces:** Story with "As a / I want to / so that" + Gherkin "Given/When/Then" acceptance criteria.
**Key instructions summary:**
- User-centric — focus on who benefits and why.
- Outcome-focused — "so that" must capture user value, not just action.
- Stories are conversation starters, not frozen specs.
- Reject technical tasks framed as user stories.
- Optional helper: scripts/user-story-template.py.

---

## user-story-mapping
**Purpose:** Build a Jeff Patton story map — 2D structure with horizontal user-journey backbone (activities → steps → tasks) and vertical priority/release slices.
**Input it needs:** Defined segment, persona, narrative/user goal.
**Output it produces:** Story map with backbone activities, supporting steps and tasks, and horizontal release lines defining MVP / Release 2 / Future.
**Key instructions summary:**
- Horizontal = user journey (narrative flow); vertical = priority.
- Top row = walking skeleton / MVP.
- Build incrementally across activities — don't complete one fully before starting another.
- Story maps are strategic artifacts; they inform stories but don't replace them.
- Refresh as user workflows evolve.

---

## user-story-mapping-workshop
**Purpose:** Interactive workshop that produces a story map by asking adaptive questions about system, users, workflow, and priorities.
**Input it needs:** A scope to map (product, feature, redesign), users, prior user-flow understanding.
**Output it produces:** Generated story map with backbone, ribs, walking skeleton, and proposed release slices.
**Key instructions summary:**
- Ask adaptive questions (not a rigid script); use [workshop-facilitation](skills/workshop-facilitation/SKILL.md) protocol.
- Map by user workflow, NOT technical architecture (UI → API → DB is wrong).
- Surface gaps — flat backlogs hide them; story maps reveal them.
- Use horizontal release slices to communicate MVP and increments.

---

## user-story-splitting
**Purpose:** Break a large story or epic into smaller, independently deliverable stories using 8 systematic patterns.
**Input it needs:** Original oversized story or epic in user-story format.
**Output it produces:** Split stories with the chosen pattern named, each preserving user value and INVEST-compliant.
**Key instructions summary:**
- Try 8 patterns in order: Workflow Steps → Business Rule Variations → Data Variations → Acceptance Criteria → Major Effort → External Dependencies → DevOps Steps → Tiny Acts of Discovery.
- Slice vertically — never split into "front-end" vs. "back-end."
- Don't decompose into tasks; preserve user value in every story.
- Stop at the first applicable pattern (rather than running all 8).
- More tactical/general than [epic-breakdown-advisor](skills/epic-breakdown-advisor/SKILL.md), which adds Humanizing Work flowchart logic.

---

## vp-cpo-readiness-advisor
**Purpose:** Coach the Director → VP and VP → CPO transition with situation-specific guidance (preparing, evaluating/interviewing, newly landed, recalibrating).
**Input it needs:** Current situation (1 of 4), specific friction (Three Ps gap, Empowerment Myth, executive language failure, alliance issues, etc.), tenure/runway.
**Output it produces:** Situation-specific recommendations on the Three Ps, language-switching, executive alliance building, and time-horizon expansion.
**Key instructions summary:**
- Diagnose situation first — VP/CPO ≠ "bigger Director."
- Use the Three Ps framework — Product, Practice, People — with People as the hardest dimension.
- Bust the Empowerment Myth — constraints don't disappear; the Rubik's Cube grows from 3×3 to 9×9.
- Switch language: business vocabulary in exec forums, product vocabulary only with the product team.
- Build executive alliances weekly — not annually — or become "dead man walking."
- Pair with [executive-onboarding-playbook](skills/executive-onboarding-playbook/SKILL.md) for newly-landed support.

---

## workshop-facilitation
**Purpose:** Canonical interaction protocol for all interactive PM skills — one step at a time, progress visibility, decision-point recommendations, and interruption-safe flow.
**Input it needs:** Used by other skills as their facilitation source-of-truth; the user just enters one of 3 modes (Guided / Context dump / Best guess).
**Output it produces:** Consistent multi-turn workshop flow: heads-up → entry mode → one question per turn with progress label → decision-point recommendations → final summary with assumptions to validate (if best-guess used).
**Key instructions summary:**
- One question per turn — never batch.
- Show progress every turn (e.g., `Context Q3/8`, `Scoring Q2/5`).
- Numbered recommendations ONLY at decision points (after synthesis, after profile, at action-plan selection) — not after every answer.
- Quick-select numbered options for regular questions; accept `1`, `#1`, `1,3`, `1 and 3`, or custom text.
- Interruption-safe — answer meta questions, restate progress, resume.
- Used as the protocol layer by every interactive skill in this repo.
