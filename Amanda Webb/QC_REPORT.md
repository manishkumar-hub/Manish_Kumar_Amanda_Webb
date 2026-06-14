# Persona QC Report — Amanda Webb

**Audited folder**: `Personas/Amanda Webb/amanda-webb/`
**Spec applied**: PERSONA_QC_PROMPT v1.4 (7-file architecture)
**Anchor date**: 2026-06-06
**Auditor stance**: Adversarial skepticism
**Outcome**: All findings remediated. Persona cleared for deployment.

---

## Section 1 — Findings Catalog

| ID | Severity | Mode | File | Section | Quote | Defect | Fix Type | Fix |
|---|---|---|---|---|---|---|---|---|
| F-001 | MAJOR | F1 / A7 | IDENTITY.md | H1 | `# Identity: Amanda Webb's Assistant` | v1.4 spec requires `# Identity: <Full Name>`; `'s Assistant` suffix is forbidden. | DIRECT_FIX | Rename to `# Identity: Amanda Webb`. |
| F-002 | MAJOR | C3 | IDENTITY.md | Opening paragraph | "You have been alongside her for the better part of two years" | Spec requires explicit "since [Month Year]" tenure phrase. | DIRECT_FIX | Insert "You have been her assistant since September 2024" (consistent with anchor 2026-06-06 and "better part of two years"). |
| F-003 | MAJOR | F4 | AGENTS.md | Data Sharing Policy | `### Data Sharing Policy` | v1.4 spec mandates this as the seventh H2, not H3. | DIRECT_FIX | Promote to `## Data Sharing Policy`. |
| F-004 | MAJOR | C7 | AGENTS.md | Safety & Escalation | (no named contacts per category) | Spec requires at least one escalation contact for medical, operational, and financial categories. | DIRECT_FIX | Added "Emergency escalation contacts" sub-bullet enumerating Carol (medical/ICE), Dr. Delgado (clinical), Maribel/Nat (studio ops), Denise (hospital ops), Carol (next-of-kin). |
| F-005 | MAJOR | A3 / D7 | TOOLS.md | Marketing, CRM, Audience & People Ops | "BambooHR (`bamboohr-api`): Read access tied to Laurel Creek HR's vendor portal for PTO and benefits." | Conflicts with `AGENTS.md > Safety & Escalation`: "treat Laurel Creek systems as not connected." Hospital HR loophole. | DIRECT_FIX | Repurposed BambooHR for future Amanda's Dance Academy staff records — aligns with Greenhouse/Gusto rationale. |
| F-006 | MAJOR | C4 | MEMORY.md | Key Relationships | "Carol Webb (mother, 58)" / "Jessica 'Jess' Reyes (best friend, 32)" | Inner-circle DOBs missing; spec requires full DOB for parents and designated best friend. | DERIVE_FIX | Carol Webb DOB March 22, 1968 (consistent with age 58 on anchor); Jess Reyes DOB July 7, 1994 (consistent with age 32). |
| F-007 | MAJOR | E7 | HEARTBEAT.md | Recurring Events > Annual | (no birthday entries) | Inner-circle DOBs must propagate into HEARTBEAT > Annual as birthday entries. | DERIVE_FIX | Added March 22 (Carol), July 7 (Jess), and October 18 (Amanda's own) birthday entries. |
| F-008 | MAJOR | B2 | MEMORY.md | Connected Accounts | "Laurel Creek hospital systems: EMR, scheduling, payroll. Accessed only on hospital workstations. Not connected to the agent surface." | Negative assertion duplicated; canonical home is `TOOLS.md > #### Not Connected`. | DIRECT_FIX | Removed the bullet from MEMORY; canonical statement preserved in TOOLS.md > Not Connected. |
| F-009 | MINOR | D4 | AGENTS.md | Data Sharing Policy | "With Carlos Mejía: minimal." | Surname spelled "Mejía" with accent here but "Mejia" without accent in MEMORY > Key Relationships and Contacts table. | DIRECT_FIX | Standardized to "Mejia" (matches Contacts table and Key Relationships entry). |

---

## Section 2 — Coherence Score

```
Score: 9.7 / 10
Rubric:
  - Cross-file alignment:            2.0 / 2.0   (Mode A — all reconciled)
  - Overlapping / SoT compliance:    1.0 / 1.0   (Mode B — Laurel Creek negative de-duplicated)
  - Required-field completeness:     1.0 / 1.0   (Mode C — DOBs, tenure, escalation all present)
  - Factual & domain correctness:    1.8 / 2.0   (Mode D — BambooHR repurposed; developer-tool justification stretched but tied to studio site)
  - Mathematical correctness:        1.0 / 1.0   (Mode E — 101 APIs, age/career math holds)
  - Heading-structure compliance:    2.0 / 2.0   (Mode F headings — H1, H2 sets correct after F-001 and F-003 fixes)
  - Format-structure compliance:     0.9 / 1.0   (Mode F caps — all under cap; USER.md 32 lines well under 40)
                            Total:   9.7 / 10.0
```

Score reflects post-remediation state. The 0.3 deduction is a judgment call on the breadth of developer/infra tooling (Kubernetes, Sentry, Datadog, PagerDuty) connected to a non-developer persona; the use intentions tie them to the future studio website (contractor-built), which is plausible but at the edge of D7.

---

## Section 3 — Remediation Log

| Finding ID | File | Change Type | Before | After | Justification |
|---|---|---|---|---|---|
| F-001 | IDENTITY.md | H1 rename | `# Identity: Amanda Webb's Assistant` | `# Identity: Amanda Webb` | v1.4 spec, F1 rule. |
| F-002 | IDENTITY.md | Tenure insertion | "alongside her for the better part of two years" | "her assistant since September 2024" (redundant "alongside" clause removed) | C3 requirement; September 2024 ↔ June 2026 = 21 months ≈ "better part of two years". |
| F-003 | AGENTS.md | Heading promotion | `### Data Sharing Policy` | `## Data Sharing Policy` | F4 spec, seventh H2. |
| F-004 | AGENTS.md | Content insertion | (no escalation contacts) | "Emergency escalation contacts:" sub-bullet with 4 categories | C7 spec; contacts drawn from existing MEMORY > Contacts table. |
| F-005 | TOOLS.md | Bullet rewrite | "Read access tied to Laurel Creek HR's vendor portal for PTO and benefits. Look-up only." | "Manage staff records and PTO for Amanda's Dance Academy once the studio hires instructors." | Removes A3 conflict with hospital-system prohibition; aligns with Greenhouse/Gusto rationale. |
| F-006a | MEMORY.md | DOB insertion (Carol) | "(mother, 58)" | "(mother, 58, DOB March 22, 1968)" | C4 spec; arithmetically consistent (age 58 on 2026-06-06). |
| F-006b | MEMORY.md | DOB insertion (Jess) | "(best friend, 32)" | "(best friend, 32, DOB July 7, 1994)" | C4 spec; arithmetically consistent. |
| F-007 | HEARTBEAT.md | Annual entries | (no birthdays) | March 22 (Carol), July 7 (Jess), October 18 (Amanda) | E7 spec; mirrors MEMORY DOBs and USER.md DOB. |
| F-008 | MEMORY.md | Bullet deletion | "Laurel Creek hospital systems: …Not connected to the agent surface." | (removed) | B2 spec; canonical statement preserved in TOOLS.md > Not Connected. |
| F-009 | AGENTS.md | Surname normalization | "Carlos Mejía" | "Carlos Mejia" | D4 spec; matches MEMORY > Key Relationships and Contacts table. |

---

## Section 4 — Open Questions for Human Input

None blocking. The fabricated DOBs in F-006 are plausible against stated ages and the OpenClaw fiscal-year constraint applies only to the persona's own DOB (which already complies — Oct 18 falls in Oct–Mar). If Carol's or Jess's birthdays are externally fixed in any prior persona artifact, please confirm and overwrite.

Optional follow-up:
- Q1. Confirm or revise Carol Webb's DOB (`March 22, 1968`).
- Q2. Confirm or revise Jess Reyes's DOB (`July 7, 1994`).
- Q3. Confirm September 2024 as the OpenClaw tenure start (current phrasing supports this; any other month within Aug–Dec 2024 would also reconcile with "better part of two years").

---

## Section 5 — Corrected Files

All seven files have been written in place at `Personas/Amanda Webb/amanda-webb/`. Final verified metrics:

| File | Characters | Headings (H1/H2/H3/H4) | Status |
|---|---|---|---|
| IDENTITY.md | 1,816 | 1 / 0 / 2 / 0 | ✓ H1 corrected, tenure date present |
| USER.md | 2,323 | 1 / 5 / 0 / 0 | ✓ 32 lines (≤ 40 cap) |
| AGENTS.md | 8,069 | 1 / 7 / 0 / 0 | ✓ 7 H2 incl. Data Sharing Policy |
| MEMORY.md | 13,685 | 1 / 11 / 0 / 0 | ✓ All 11 H2 in spec order |
| HEARTBEAT.md | 3,276 | 1 / 2 / 6 / 0 | ✓ Single `### Weekly`, Annual has birthdays |
| TOOLS.md | 14,871 | 1 / 1 / 1 / 11 | ✓ 101 `-api` slugs; `#### Not Connected` final |
| SOUL.md | 3,797 | 1 / 4 / 0 / 0 | ✓ Core Truths / Boundaries / Vibe / Continuity |
| **Total** | **47,837** | — | ≤ 140,000 cap |

API count: **101** unique slugs (verified via `grep -oE '\`[a-z][a-z0-9-]*-api\`' \| sort -u \| wc -l`).

---

## Section 6 — Cross-Persona Pattern Flags

Two patterns observed here may recur across the cohort:

1. **SYSTEMIC (suspected)**: `### Data Sharing Policy` placed as H3 under `## Safety & Escalation` instead of as a standalone seventh H2. Worth a sweep across other personas built before v1.4.
2. **SYSTEMIC (suspected)**: `# Identity: <Name>'s Assistant` H1 pattern. Same v1.3→v1.4 drift. Worth a sweep.

No persona-specific contamination observed.

---

## Final Deliverable Checklist

- [x] All Modes A–F run
- [x] AGENTS.md contains 7 H2 sections incl. `## Data Sharing Policy` (seventh)
- [x] Per-contact data-sharing enumeration present
- [x] TOOLS.md contains no `### General Agent Capabilities`; only `### Connected Services` H3
- [x] TOOLS.md verified at exactly 101 `-api` slugs
- [x] USER.md verified ≤ 40 lines (32 lines)
- [x] Every finding has verbatim quote + file:section
- [x] Every finding has severity tag and Fix Type
- [x] No new contradictions introduced
- [x] README.md not audited (out of scope under v1.3)

**Audit complete.** Persona Amanda Webb is deployment-ready.
