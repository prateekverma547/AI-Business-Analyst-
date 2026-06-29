---
name: nfr-document
description: Generate a comprehensive, professional Non-Functional Requirements (NFR) document as a client-ready .md file saved to the output folder. Use this skill whenever the user mentions "NFR", "non-functional requirements", "quality attributes", "system requirements", "performance requirements", "security requirements", or asks to document how the system should behave (not what it should do). Also trigger when the user uploads ANY BA artefact — SOW, BRD, FRD, SRS, sales deck, user flows, feature listing, minutes of meeting, or any project document — and asks to generate, extract, or produce NFRs from it. Always produce both the .md file and an .html file.
---

# NFR Document Skill

Generates a **Non-Functional Requirements (NFR) document** covering all quality attributes, constraints, and operational standards the system must meet — independent of functional features.

Outputs (file placement follows the workspace harness in `workspace/CLAUDE.md`):
1. `nfr-document.md` — structured, detailed Markdown NFR document → `outputs/{project}/nfr-document.md`
2. `nfr-document.html` — polished, client-ready HTML twin → `outputs/{project}/html/nfr-document.html`

The MD file is the source of truth; the HTML is its presentation twin and is never hand-edited.

---

## Step 1 — Read the Input

Read everything in `inputs/{project}/` — `PROJECT.md` first for context, then every source artefact. Read appropriately per file type:

| File Type | How to Read |
|---|---|
| `.txt` / `.md` | Read directly with the Read tool |
| `.pdf` | Read with the Read tool; for large or scanned PDFs, extract text with `python3` + `fitz` (PyMuPDF), page by page |
| `.docx` / `.pptx` | Extract text with `python3` (`python-docx` / `python-pptx`), or convert via `pandoc` / `textutil` |
| `.xlsx` / `.csv` | Read with `pandas`, or open `.csv` directly |
| images (wireframes, mockups) | Read with the Read tool — it renders images so you can describe them |

If no source artefact exists in the project folder, generate NFRs from the `PROJECT.md` context and any detail the user gives, flagging every assumption clearly.

### Supported input artefact types:
- **Scope of Work (SOW)** — primary source; contains technical assumptions, integrations, platform scope
- **BRD / FRD / SRS** — extract tech stack, platform coverage, integration needs
- **Sales Deck / Pitch Deck** — extract product vision, target market, scale expectations
- **User Flows / Wireframes descriptions** — infer device targets, load expectations, UX quality needs
- **Feature Listing** — infer category-level NFRs from feature complexity
- **Minutes of Meeting** — extract client-stated constraints, non-negotiables, preferences
- **Risk Register** — cross-reference risks that imply NFR obligations

If no file is provided, generate NFRs based on any project context given by the user, noting assumptions clearly.

---

## Step 2 — Analyse the Input for NFR Signals

Read the full document. Extract signals for each NFR category by scanning for:

### Performance signals
- Page types mentioned (homepage, search, detail pages, dashboards)
- Media handling (images, video, file uploads)
- Real-time features (live tracking, auto-suggest, notifications)
- API endpoints described
- User-facing interactions that imply latency sensitivity

### Scalability signals
- Expected user volumes (stated or implied by market size)
- Data volumes (listings, records, transactions)
- Multi-region or multi-market scope
- API-first or B2B integration features
- Growth phases (MVP → V1 → V2 roadmap)

### Availability & Reliability signals
- Business criticality of the platform (transactional vs informational)
- Third-party service dependencies
- Scheduled vs real-time operations
- Any SLA commitments mentioned

### Security signals
- User roles and authentication types mentioned
- Sensitive data types (PII, payment data, identity documents, medical, legal)
- Admin panel or privileged access
- Public-facing forms or unauthenticated actions
- Regulatory environments implied (GDPR, CCPA, HIPAA, PCI-DSS)
- Multi-factor authentication referenced

### Usability & Accessibility signals
- Platform types (mobile app, web, admin panel, kiosk)
- Target audiences (consumers, professionals, enterprise, accessibility-sensitive)
- Responsive design requirements
- Internationalisation / multi-language references

### Browser & Device Compatibility signals
- Platforms listed (iOS, Android, web, desktop)
- Admin panel vs user-facing separation
- Minimum OS or browser versions implied

### Data Integrity signals
- Delete behaviour (hard vs soft delete referenced)
- Audit trail or history requirements
- Multi-entity data relationships (foreign key complexity)
- Real-time consistency requirements (e.g., inventory, listing status)

### Privacy & Compliance signals
- User types and data collected
- Geographic markets (EU = GDPR, California = CCPA, Health = HIPAA)
- Cookie or consent references
- Data retention or deletion rights mentioned

### Maintainability & Supportability signals
- Multi-environment references (dev, staging, prod)
- CI/CD or DevOps mentions
- API documentation references (Swagger, Postman)
- Logging, monitoring, alerting references
- Handover or operational runbook mentions

### Third-Party Integration signals
- Named third-party services and their functions
- Communication services (email, SMS, push)
- Maps, payments, identity verification, analytics, support
- Any SLA or delivery time expectations for integrations

---

## Step 3 — Structure the NFR Data

Use the **10 standard NFR categories** below. Add or remove categories based on what the project actually requires — do not include empty categories.

### Standard NFR Categories

| Code | Category | Description |
|------|----------|-------------|
| PERF | Performance | Response times, load times, throughput, latency |
| SCAL | Scalability | Capacity, concurrent users, data volumes, growth |
| AVAIL | Availability & Reliability | Uptime, RTO, RPO, graceful degradation |
| SEC | Security | Auth, encryption, RBAC, OWASP, input validation |
| USE | Usability & Accessibility | UX quality, responsive design, WCAG, error states |
| COMPAT | Browser & Device Compatibility | Supported browsers, OS, screen sizes |
| DATA | Data Integrity & Consistency | Validation, referential integrity, audit trails |
| PRIV | Privacy & Compliance | GDPR, CCPA, consent, data retention |
| MAINT | Maintainability & Supportability | CI/CD, environments, docs, logging, secrets |
| INT | Third-Party Integration | Delivery SLAs, fallback behaviour, quota management |

### Additional categories (add when relevant)
| Code | Category | When to include |
|------|----------|-----------------|
| LOC | Localisation & Internationalisation | Multi-language, multi-currency, multi-timezone platforms |
| PERF-MOB | Mobile Performance | Native mobile apps — battery, memory, offline mode |
| COMP | Regulatory Compliance | HIPAA, PCI-DSS, SOC 2, ISO 27001 when explicitly required |

### Priority Classification (use MoSCoW)
- **Must Have** — non-negotiable; failure = system unacceptable
- **Should Have** — important but not blocking; include unless de-scoped
- **Could Have** — desirable; include if no trade-offs
- **Won't Have** — explicitly out of scope this phase

---

## Step 4 — Write Each NFR Entry

Every NFR must follow this exact table structure:

```markdown
### NFR-[CODE]-[NN] — [Short Title]
| Field | Detail |
|-------|--------|
| **ID** | NFR-[CODE]-[NN] |
| **Statement** | The [component] must [verb] [measurable outcome] |
| **Metric** | [Specific, measurable acceptance criterion] |
| **Priority** | Must Have / Should Have / Could Have |
| **Notes** | [Context, rationale, cross-references to SOW sections, risks, or open questions] |
```

### NFR writing rules:
- **Statement** must be measurable — avoid vague language like "fast" or "secure"
- **Metric** must be a number, a threshold, a pass/fail criterion, or a standard reference (e.g., WCAG 2.1 AA, TLS 1.2+, OWASP Top 10)
- **Notes** should cross-reference SOW sections, risk register items, or open questions where relevant
- **ID** must be sequential within each category: NFR-PERF-01, NFR-PERF-02, etc.
- Tailor every NFR to the specific project — reference actual platform names, real integration names, real data types from the source document
- Do NOT copy generic boilerplate NFRs — every entry must reflect something derivable from the input

### Quantity guidance per project type:
- Simple web platform (informational): 20–30 NFRs
- Marketplace / e-commerce: 35–55 NFRs
- Mobile app (iOS + Android): 40–60 NFRs
- Complex platform (multi-role, multi-region, integrations): 50–70 NFRs

---

## Step 5 — Generate the Markdown File

Save to `outputs/{project}/nfr-document.md`. First check whether it already exists — if so, summarise what's there and ask whether to revise it, per the harness rules.

Follow this exact document structure:

```markdown
# Non-Functional Requirements — [Project Name]

**Client:** [Client Name]
**Prepared by:** [Team Name] — Business Analysis
**Version:** 1.0 | **Date:** [Today's Date]
**Reference:** [Source artefact name(s)]

---

## 1. Purpose and Scope

[2–3 paragraphs explaining:
- What this document defines
- What platform components it covers (list each surface: buyer app, seller portal, admin panel, APIs, etc.)
- Which release/phase it applies to]

---

## 2. NFR Categories

| # | Category | Description |
|---|----------|-------------|
[Table of all categories used in this document]

---

## 3. Performance
[NFR entries]

## 4. Scalability
[NFR entries]

## 5. Availability & Reliability
[NFR entries]

## 6. Security
[NFR entries]

## 7. Usability & Accessibility
[NFR entries]

## 8. Browser & Device Compatibility
[NFR entries]

## 9. Data Integrity & Consistency
[NFR entries]

## 10. Privacy & Compliance
[NFR entries]

## 11. Maintainability & Supportability
[NFR entries]

## 12. Third-Party Integration NFRs
[NFR entries — one per named integration]

## 13. NFR Summary Table

| ID | Category | Requirement Summary | Priority |
|----|----------|---------------------|----------|
[One row per NFR — concise one-line summary]

**Total: [N] NFRs | Must Have: [N] | Should Have: [N] | Could Have: [N]**

---

## 14. Open Questions

| # | Question | Owner | Resolution Deadline |
|---|----------|-------|---------------------|
[Any NFRs where a client decision is needed to finalise the metric]

---

*Prepared by [Team] Business Analysis | NFR Document v1.0 | [Date]*
*Source: [artefact list]*
```

---

## Step 6 — Generate the HTML File

Save to `outputs/{project}/html/nfr-document.html`. Never modify the MD file when generating the HTML.

### Required CDN Links
```html
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=DM+Serif+Display&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
```

### HTML Structure (in order)

1. **Page Header** — Project name, client, version, date, prepared by, source artefacts
2. **Purpose paragraph** — 2–3 sentences on what this document covers
3. **Summary KPI Cards** (4 cards): Total NFRs | Must Have | Should Have | Open Questions
4. **NFR Distribution Chart** — Chart.js donut or bar chart showing Must Have vs Should Have breakdown per category
5. **NFR Category Navigation** — clickable category pills linking to each section
6. **NFR Sections** — one section per category, each containing:
   - Category heading with icon and count badge
   - NFR cards: each card showing ID badge, title, Statement, Metric, Priority badge, Notes
7. **NFR Summary Table** — full table with ID, category badge, one-line summary, priority badge
8. **Open Questions** — styled table with question, owner, deadline
9. **Footer** — prepared by, source, date, confidential

### NFR Card Design
Each NFR renders as a card with:
- Left border colour matching priority: Must Have = `#1e3a5f` navy, Should Have = `#2563eb` blue, Could Have = `#6b7280` grey
- ID badge in top-left (monospace font)
- Priority badge (Must Have = navy pill, Should Have = blue pill)
- Statement in readable body text
- Metric in a subtle highlighted box (light grey background)
- Notes in smaller italic text

### Design Rules
- Background: `#ffffff`, max-width: `1100px`, centered
- Header: `#1e3a5f` dark navy gradient
- Section headings: DM Serif Display
- Body text: DM Sans
- All CSS in a single `<style>` block — no external CSS files
- `@media print` CSS for clean A4 printing

---

## Step 7 — Save, Log and Summarise

1. Write `nfr-document.md` to `outputs/{project}/`
2. Write `nfr-document.html` to `outputs/{project}/html/`
3. Append a session entry to `outputs/{project}/SESSIONS.md` (artefact, status, key assumptions, input files used, suggested next artefact) per the harness rules
4. Give the user a brief summary:
   - Source artefact used
   - Total NFRs generated and breakdown by priority
   - Number of open questions requiring client decisions
   - Note any categories that were especially NFR-rich for this project

---

## Quality Checklist

Before saving, verify:
- [ ] Every NFR Statement is specific and measurable — no vague adjectives
- [ ] Every Metric has a concrete number, threshold, or standard reference
- [ ] NFR IDs are sequential and unique within each category
- [ ] All named integrations from the source document have at least one NFR-INT entry
- [ ] Security NFRs reflect actual auth types and sensitive data mentioned in the source
- [ ] Privacy NFRs reflect the actual geographic markets and regulatory obligations
- [ ] Open Questions table covers any NFR where a client decision is needed
- [ ] Summary Table count matches actual NFR count in the document body
- [ ] MD saved to `outputs/{project}/` and HTML twin to `outputs/{project}/html/`; session logged in `SESSIONS.md`

---

## NFR Intelligence Rules

Apply these rules when deriving NFRs from the source document:

**If the platform has a public-facing homepage → always include:**
- NFR-PERF: homepage LCP, search response time
- NFR-SCAL: concurrent user baseline, CDN for media

**If the platform has an admin panel → always include:**
- NFR-SEC: mandatory MFA for admin login
- NFR-COMPAT: admin browser support (typically desktop-only)
- NFR-DATA: audit trail for admin actions

**If the platform collects PII from unauthenticated users → always include:**
- NFR-PRIV: PII handling on public forms
- NFR-SEC: CAPTCHA / bot protection on unauthenticated forms

**If the platform operates in EU or UK → always include:**
- NFR-PRIV: GDPR consent, cookie banner, right-to-erasure
- NFR-DATA: soft-delete with admin anonymisation capability

**If the platform operates in US → consider:**
- NFR-PRIV: CCPA opt-out rights (if California users targeted)

**If the platform handles financial transactions → always include:**
- NFR-SEC: PCI-DSS scope clarification
- NFR-DATA: transactional data integrity, payment audit trail

**If the platform has native mobile apps → always include:**
- NFR-PERF: app launch time, screen transition, offline behaviour
- NFR-COMPAT: minimum OS versions (iOS, Android)
- NFR-SEC: secure local storage, certificate pinning

**If the platform has real-time features (live tracking, chat, notifications) → always include:**
- NFR-PERF: WebSocket / push notification latency
- NFR-SCAL: real-time connection scalability

**If the platform has third-party KYC / identity verification → always include:**
- NFR-INT: KYC turnaround time SLA, failure handling
- NFR-SEC: PII data minimisation in KYC flow
- NFR-DATA: KYC status consistency across views

**If the platform uses a subscription billing model → always include:**
- NFR-INT: payment gateway reliability, retry logic
- NFR-DATA: billing event audit trail

---

## Example NFR Entries (for reference, not to be copied)

```markdown
### NFR-PERF-01 — Homepage Load Time
| Field | Detail |
|-------|--------|
| **ID** | NFR-PERF-01 |
| **Statement** | The customer-facing homepage must fully load (Largest Contentful Paint) within 3 seconds on a standard broadband connection (25 Mbps) |
| **Metric** | LCP ≤ 3s on desktop; ≤ 4s on mobile 4G equivalent |
| **Priority** | Must Have |
| **Notes** | Homepage includes hero search, category tiles, and featured listings. Images must be lazy-loaded below the fold. |

### NFR-SEC-04 — Admin Multi-Factor Authentication
| Field | Detail |
|-------|--------|
| **ID** | NFR-SEC-04 |
| **Statement** | MFA using TOTP (Google Authenticator) is mandatory for all admin and sub-admin logins — no bypass path must exist |
| **Metric** | Admin login without valid MFA token blocked at authentication layer; no bypass via cookie, header, or token manipulation |
| **Priority** | Must Have |
| **Notes** | Defined in SOW Section 5.1. Admin sessions expire after 24 hours absolute timeout. |

### NFR-INT-01 — Email Delivery Reliability
| Field | Detail |
|-------|--------|
| **ID** | NFR-INT-01 |
| **Statement** | All transactional emails must be delivered within 2 minutes of the triggering event |
| **Metric** | Email delivery latency ≤ 2 minutes at P95; bounced/failed deliveries must be logged and retried |
| **Priority** | Must Have |
| **Notes** | Covers: OTP emails, account verification, approval notifications, password reset, lead notifications. |
```

---

## Supported Input Artefacts

- **Scope of Work (SOW)** — primary; richest signal for NFRs
- **Business Requirements Document (BRD)** — business constraints and platform scope
- **Functional Requirements Specification (FRS/FRD)** — feature depth informs performance and security needs
- **System Requirements Specification (SRS)** — technical constraints, integrations, non-functionals already defined
- **Sales Deck / Pitch Deck** — product vision, market, scale aspirations
- **User Flows / UX Wireframe descriptions** — device scope, interaction latency needs
- **Feature Listing** — infer NFR category coverage from feature complexity
- **Minutes of Meeting** — client-stated constraints, preferences, non-negotiables
- **Risk Register** — cross-reference risks that imply NFR obligations
